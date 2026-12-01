/**
 * Enregistrer les séries d'un chapitre, les rattacher au modèle de chapitre, les publier
 * ======================================================================================
 *
 * Chantier `bilan-chapitre` : les séries « Je vérifie que j'ai compris » d'un chapitre, validées
 * avec David, sont décrites dans un fichier (`scripts/series/chapitres/<nom>.json`, forme dans
 * `scripts/lib/series-chapitre.ts`). Pour chaque série, dans l'ordre du fichier :
 *
 *   1. elle est enregistrée au nom du professeur (titre, niveau, type, notion, groupe, partie,
 *      modèles), et son id est aussitôt écrit dans le fichier (à commiter) ;
 *   2. elle est rattachée au MODÈLE de chapitre, avec sa forme ; la base la diffuse d'elle-même,
 *      non publiée, dans chaque chapitre lié au modèle (ADR 0029, trigger `modele_ajout_diffuse`) ;
 *   3. elle est publiée dans chacun de ces chapitres (`published_at`).
 *
 * Chaque étape déjà faite est sautée : une relance après une panne reprend où elle s'était
 * arrêtée, sans doublon. Une série déjà enregistrée n'est jamais modifiée : un écart entre le
 * fichier et la base est signalé, à corriger dans l'appli.
 *
 * - Simulation par défaut : fichier validé, modèles contrôlés (existent, publiés, du niveau ou
 *   d'un niveau accepté), plan affiché. Rien n'est écrit.
 * - `--publier` : écrit.
 * - `--sans-publier` : enregistre et rattache, sans publier dans les chapitres.
 *
 *   pnpm tsx scripts/series/creer-series-chapitre.ts --fichier scripts/series/chapitres/1_SPE-quantifier-le-hasard.json
 *   pnpm tsx scripts/series/creer-series-chapitre.ts --fichier … --publier
 *
 * Base visée : `.env` (la PROD) ; en prod, l'écriture est lancée par David (`!`).
 *
 * Essai en base LOCALE (`set -a; . ./.env.local; set +a` avant), sur une COPIE du fichier (les ids
 * écrits sont ceux de la base locale ; le champ `base` du fichier empêche de les relancer ailleurs) :
 *   --modele-de-chapitre <uuid>  le modèle de chapitre local à la place de celui du fichier ;
 *   --modeles-par-titre          un modèle absent de la base est cherché par son titre.
 * Ces deux options sont refusées hors de la base locale.
 */

import { createScriptClient, hasFlag } from '../relecture/common';
import { valeurArgument } from '../lib/lot-questions';
import { controlerModeles, versLigneSerie } from '../lib/serie-fichier';
import {
	ecrireIdSerieChapitre,
	lireChapitre,
	refusBase,
	remplacerParTitre,
	type SerieChapitre
} from '../lib/series-chapitre';
import { toJson } from '../../src/lib/types/database-helpers';

// Types

type Client = ReturnType<typeof createScriptClient>['supabase'];

interface ChapitreLie {
	id: string;
	title: string;
	classe: string;
}

// Functions

function hoteDe(url: string | undefined): string {
	return url ? new URL(url).hostname : '';
}

/** Lignes de la série telle que la base l'enregistre, pour comparer fichier et base */
function empreinte(s: {
	title: string;
	series_type?: string | null;
	notion_node_id?: string | null;
	group_name?: string | null;
	part_name?: string | null;
	items: unknown;
}): string {
	return JSON.stringify([
		s.title,
		s.series_type ?? null,
		s.notion_node_id ?? null,
		s.group_name ?? null,
		s.part_name ?? null,
		s.items
	]);
}

async function chapitresLies(supabase: Client, modeleId: string): Promise<ChapitreLie[]> {
	const { data, error } = await supabase
		.from('chapter_template_instantiations')
		.select('chapter_id, class_chapters!inner(title, classes(name))')
		.eq('template_id', modeleId)
		.eq('is_detached', false);
	if (error) throw new Error(`lecture des chapitres liés impossible — ${error.message}`);
	return (data ?? []).map((l) => ({
		id: l.chapter_id,
		title: l.class_chapters.title,
		classe: l.class_chapters.classes?.name ?? '?'
	}));
}

/** Ligne de rattachement de la série au modèle (non retirée), `null` si absente */
async function lienModele(
	supabase: Client,
	modeleId: string,
	serieId: string
): Promise<{ id: string; form: string } | null> {
	const { data, error } = await supabase
		.from('chapter_series')
		.select('id, form')
		.eq('template_id', modeleId)
		.eq('series_id', serieId)
		.is('retired_at', null);
	if (error) throw new Error(`lecture du rattachement impossible — ${error.message}`);
	if ((data ?? []).length > 1) throw new Error(`série ${serieId} rattachée deux fois au modèle`);
	return data?.[0] ?? null;
}

async function main(): Promise<number> {
	const chemin = valeurArgument(process.argv, '--fichier');
	const publier = hasFlag('--publier');
	const sansPublier = hasFlag('--sans-publier');
	const modeleLocal = valeurArgument(process.argv, '--modele-de-chapitre');
	const parTitre = hasFlag('--modeles-par-titre');
	if (!chemin) {
		console.error(
			'Usage : pnpm tsx scripts/series/creer-series-chapitre.ts --fichier <fichier.json> [--publier [--sans-publier]]'
		);
		return 2;
	}
	const chapitre = lireChapitre(chemin);
	const { supabase, target } = createScriptClient(publier);
	const hote = hoteDe(process.env.PUBLIC_SUPABASE_URL);
	const local = target.startsWith('LOCAL');
	console.log(`${publier ? '✍️  ÉCRITURE' : '🔍 SIMULATION'} — base ${target}\n`);

	if ((modeleLocal || parTitre) && !local) {
		console.error(`⛔ --modele-de-chapitre et --modeles-par-titre : base locale seulement`);
		return 2;
	}
	const baseRefusee = refusBase(chapitre, hote);
	if (baseRefusee) {
		console.error(`⛔ ${baseRefusee}`);
		return 1;
	}

	// Les modèles de questions
	const ids = [...new Set(chapitre.series.flatMap((s) => s.items.map((i) => i.templateId)))];
	const lireModeles = async (liste: string[]) => {
		const { data, error } = await supabase
			.from('question_templates')
			.select('id, title, status, grades')
			.in('id', liste);
		if (error) throw new Error(`lecture des modèles impossible — ${error.message}`);
		return data ?? [];
	};
	let modeles = await lireModeles(ids);

	if (parTitre) {
		const titres = [
			...new Set(chapitre.series.flatMap((s) => s.items.map((i) => i.modele ?? '')))
		].filter(Boolean);
		const { data, error } = await supabase
			.from('question_templates')
			.select('id, title')
			.eq('status', 'published')
			.in('title', titres);
		if (error) throw new Error(`lecture des modèles par titre impossible — ${error.message}`);
		const index = new Map<string, string[]>();
		for (const m of data ?? []) index.set(m.title, [...(index.get(m.title) ?? []), m.id]);
		const { remplaces, refus } = remplacerParTitre(
			chapitre,
			new Set(modeles.map((m) => m.id)),
			index
		);
		console.log(`ℹ️  ${remplaces} modèle(s) pris par leur titre (base locale)`);
		for (const r of refus) console.error(`⛔ ${r}`);
		if (refus.length > 0) return 1;
		modeles = await lireModeles([
			...new Set(chapitre.series.flatMap((s) => s.items.map((i) => i.templateId)))
		]);
	}

	const refus = chapitre.series.flatMap((s) =>
		controlerModeles(
			{ grade: chapitre.grade, items: s.items },
			modeles,
			chapitre.niveauxAcceptes
		).map((r) => `${s.title} — ${r}`)
	);

	// Le professeur (modèle mono-professeur : un seul)
	const { data: profs, error: profsError } = await supabase
		.from('profiles')
		.select('id')
		.eq('role', 'teacher');
	if (profsError) throw new Error(`lecture des professeurs impossible — ${profsError.message}`);
	if (!profs || profs.length !== 1) {
		console.error(`⛔ il faut exactement 1 profil professeur, trouvé ${profs?.length ?? 0}`);
		return 1;
	}
	const profId = profs[0].id;

	// Le modèle de chapitre
	const modeleId = modeleLocal ?? chapitre.modeleDeChapitre.id;
	const { data: modele, error: modeleError } = await supabase
		.from('chapter_templates')
		.select('id, title, created_by')
		.eq('id', modeleId)
		.maybeSingle();
	if (modeleError) throw new Error(`lecture du modèle de chapitre — ${modeleError.message}`);
	if (!modele) {
		console.error(`⛔ modèle de chapitre ${modeleId} introuvable`);
		return 1;
	}
	if (modele.created_by !== profId) {
		console.error(`⛔ le modèle de chapitre n'appartient pas au professeur`);
		return 1;
	}
	if (!modeleLocal && modele.title !== chapitre.modeleDeChapitre.titre) {
		refus.push(
			`modèle de chapitre « ${modele.title} », le fichier attend « ${chapitre.modeleDeChapitre.titre} »`
		);
	}
	const chapitres = await chapitresLies(supabase, modele.id);
	console.log(`Modèle de chapitre « ${modele.title} » — ${chapitres.length} chapitre(s) lié(s) :`);
	for (const c of chapitres) console.log(`  - ${c.classe} · « ${c.title} »`);
	console.log('');

	// Les séries déjà enregistrées
	const existantes = new Map(
		(
			await (async () => {
				const idsSeries = chapitre.series.flatMap((s) => (s.id ? [s.id] : []));
				if (idsSeries.length === 0) return [];
				const { data, error } = await supabase
					.from('series')
					.select(
						'id, title, created_by, series_type, notion_node_id, group_name, part_name, items'
					)
					.in('id', idsSeries);
				if (error) throw new Error(`lecture des séries impossible — ${error.message}`);
				return data ?? [];
			})()
		).map((s) => [s.id, s])
	);

	const champs = (s: SerieChapitre) => ({
		title: s.title,
		grade: chapitre.grade,
		description: s.description ?? null,
		series_type: s.series_type ?? null,
		notion_node_id: s.notion_node_id ?? null,
		group_name: s.group_name ?? null,
		part_name: s.part_name ?? null,
		items: toJson(s.items.map(versLigneSerie))
	});

	// Le plan
	for (const [i, s] of chapitre.series.entries()) {
		const n = s.items.reduce((t, it) => t + it.quantity, 0);
		let etat = 'à créer';
		if (s.id) {
			const ex = existantes.get(s.id);
			if (!ex) refus.push(`${s.title} — id ${s.id} introuvable en base`);
			else if (ex.created_by !== profId) refus.push(`${s.title} — n'appartient pas au professeur`);
			else {
				etat = 'enregistrée';
				if (empreinte(ex) !== empreinte(champs(s))) {
					console.warn(`⚠️  ${s.title} : la base diffère du fichier (non modifiée par ce script)`);
				}
			}
		}
		console.log(
			`${String(i + 1).padStart(2)}. ${s.title} — ${n} q., ${s.form}, partie « ${s.part_name ?? '—'} » · ${etat}`
		);
	}
	console.log('');

	if (refus.length > 0) {
		for (const r of refus) console.error(`⛔ ${r}`);
		console.error(`\n⛔ ${refus.length} refus, rien n'est écrit`);
		return 1;
	}
	if (!publier) {
		console.log(`✅ simulation : ${chapitre.series.length} séries prêtes`);
		return 0;
	}

	// Rang suivant dans le modèle
	const { data: dernier, error: ordreError } = await supabase
		.from('chapter_series')
		.select('display_order')
		.eq('template_id', modele.id)
		.order('display_order', { ascending: false })
		.limit(1)
		.maybeSingle();
	if (ordreError) throw new Error(`rang suivant illisible — ${ordreError.message}`);
	let rang = (dernier?.display_order ?? -1) + 1;

	let creees = 0;
	let rattachees = 0;
	let publiees = 0;
	for (const [i, s] of chapitre.series.entries()) {
		// 1. Enregistrer
		let serieId = s.id;
		if (!serieId) {
			const { data, error } = await supabase
				.from('series')
				.insert({ ...champs(s), created_by: profId })
				.select('id')
				.single();
			if (error || !data) {
				throw new Error(
					`${s.title} : enregistrement impossible — ${error?.message ?? 'aucune ligne'}`
				);
			}
			serieId = data.id;
			try {
				ecrireIdSerieChapitre(chemin, i, serieId, hote);
			} catch (e) {
				console.error(
					`⛔ ${s.title} enregistrée (${serieId}) mais l'id n'a pas pu être écrit dans ${chemin} : ` +
						`l'ajouter à la main (et "base": "${hote}") avant toute relance — ` +
						(e instanceof Error ? e.message : String(e))
				);
				return 1;
			}
			creees++;
		}

		// 2. Rattacher au modèle de chapitre
		let lien = await lienModele(supabase, modele.id, serieId);
		if (!lien) {
			const { data, error } = await supabase
				.from('chapter_series')
				.insert({ template_id: modele.id, series_id: serieId, form: s.form, display_order: rang++ })
				.select('id, form');
			if (error) throw new Error(`${s.title} : rattachement impossible — ${error.message}`);
			if (!data || data.length !== 1) throw new Error(`${s.title} : rattachement refusé`);
			lien = data[0];
			rattachees++;
		} else if (lien.form !== s.form) {
			console.warn(`⚠️  ${s.title} : forme ${lien.form} dans le modèle, ${s.form} dans le fichier`);
		}

		// 3. Publier dans chaque chapitre lié
		if (sansPublier) continue;
		for (const c of chapitres) {
			const { data: copie, error: copieError } = await supabase
				.from('chapter_series')
				.select('id, published_at, hidden')
				.eq('chapter_id', c.id)
				.eq('source_id', lien.id)
				.maybeSingle();
			if (copieError)
				throw new Error(`${s.title} : lien du chapitre illisible — ${copieError.message}`);
			if (!copie)
				throw new Error(`${s.title} : absente du chapitre de ${c.classe} (diffusion ratée)`);
			if (copie.published_at) continue;
			// L'heure est remplacée par celle de la base (trigger `published_at_horloge_base`)
			const { data: maj, error: majError } = await supabase
				.from('chapter_series')
				.update({ published_at: new Date().toISOString() })
				.eq('id', copie.id)
				.is('published_at', null)
				.select('id');
			if (majError) throw new Error(`${s.title} : publication impossible — ${majError.message}`);
			if (!maj || maj.length !== 1)
				throw new Error(`${s.title} : publication sans effet (${c.classe})`);
			publiees++;
		}
		console.log(`✅ ${s.title}`);
	}

	console.log(
		`\n✅ ${creees} série(s) enregistrée(s), ${rattachees} rattachée(s) au modèle, ` +
			`${publiees} publication(s) dans ${chapitres.length} chapitre(s)` +
			(creees > 0 ? ` — ids écrits dans ${chemin}, à commiter` : '')
	);
	return 0;
}

main().then(
	(code) => process.exit(code),
	(e: unknown) => {
		console.error(`⛔ ${e instanceof Error ? e.message : String(e)}`);
		process.exit(1);
	}
);

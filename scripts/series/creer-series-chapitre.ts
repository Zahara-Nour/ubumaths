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
 *   3. elle est publiée dans chacun de ces chapitres (`published_at`) — seulement si elle vient
 *      d'être rattachée dans cette exécution : une relance ne republie jamais une série que le
 *      professeur a dépubliée ou masquée.
 *
 * Préparation (outil n° 121) : une série du fichier marquée `"section": "Préparation"` (sans type)
 * est rattachée au modèle rangée dans sa section « Préparation », après ce qui y est déjà ; ses
 * modèles peuvent être des niveaux de `niveauxPreparation` (niveaux antérieurs). Les autres séries,
 * typées, vont au bloc « Je vérifie que j'ai compris » (sans section), comme avant.
 * Une série de Préparation déjà rattachée mais rangée ailleurs (déplacée dans l'appli) est signalée
 * à chaque relance et laissée où elle est.
 *
 * Chaque étape déjà faite est sautée : une relance après une panne reprend où elle s'était
 * arrêtée, sans doublon. Une série déjà enregistrée n'est pas modifiée : un écart entre le
 * fichier et la base est signalé, à corriger dans l'appli. Seule exception (outil n° 123) : une
 * série de Préparation dont le fichier AJOUTE des modèles (en tête ou à une autre place, ceux de
 * la base gardant leur ordre et leurs réglages) est complétée — la simulation dit lesquels ; une
 * série verrouillée par une évaluation commencée est signalée et laissée telle quelle. Titre,
 * type, notion restent seulement signalés. Une série du professeur qui porte le
 * titre d'une série sans id du fichier (script arrêté entre l'enregistrement et l'écriture de
 * l'id) bloque tout : ajouter son id au fichier, ou la supprimer, puis relancer.
 * Panne entre le rattachement et la publication : `--publier --republier` publie les séries du
 * fichier encore non publiées et non masquées dans les chapitres liés.
 *
 * - Simulation par défaut : fichier validé, modèles contrôlés (existent, publiés, du niveau ou
 *   d'un niveau accepté), plan affiché. Rien n'est écrit.
 * - `--publier` : écrit.
 * - `--sans-publier` : enregistre et rattache, sans publier dans les chapitres.
 * - `--retoucher <id>[,<id>…]` : pour ces séries-là seulement, remplace la composition en base par celle
 *   du fichier (retraits, remplacements, variations) ; la simulation nomme chaque changement. Refusé si la
 *   série est verrouillée ; l'ancienne composition est affichée avant l'écriture. Le reste du fichier est
 *   traité comme sans l'option. Titre, type et notion ne sont jamais touchés.
 * - `--republier` : publie aussi les séries du fichier déjà rattachées, non publiées, non masquées.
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
 * Ces deux options sont refusées hors de la base locale ; `--publier` en local est refusé sur un
 * fichier de `scripts/series/chapitres/`.
 */

import { createScriptClient, hasFlag } from '../relecture/common';
import { valeurArgument } from '../lib/lot-questions';
import { controlerModeles, versLigneSerie } from '../lib/serie-fichier';
import {
	completionSerie,
	ecartsSerie,
	ecrireIdSerieChapitre,
	estFichierDuDepot,
	formeDe,
	lireChapitre,
	lireRetouches,
	memeComposition,
	niveauxAcceptesDe,
	refusBase,
	remplacerParTitre,
	retoucheSerie,
	SECTION_PREPARATION,
	sectionPreparation,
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

// Constantes

/**
 * Les cinq tables qu'une section range (miroir de `CONTENT_TABLES`, `server/chapter-sections.ts`).
 * `chapter_decks` a aussi un `section_order` mais n'est pas rangeable par l'appli : hors liste, comme là-bas.
 */
const TABLES_DE_SECTION = [
	'chapter_documents',
	'chapter_exercises',
	'chapter_checklist_items',
	'chapter_worksheets',
	'chapter_series'
] as const;

/** Code de l'erreur du trigger `series_lock_guard` (série d'une évaluation commencée) */
const SERIE_VERROUILLEE = 'UBS01';

// Functions

function hoteDe(url: string | undefined): string {
	return url ? new URL(url).hostname : '';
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

/**
 * Ligne de rattachement de la série au modèle, `null` si absente. Une ligne RETIRÉE compte :
 * l'index unique (`template_id`, `series_id`) ne regarde pas `retired_at`, on ne peut pas en
 * ajouter une seconde.
 */
async function lienModele(
	supabase: Client,
	modeleId: string,
	serieId: string
): Promise<{
	id: string;
	form: string;
	retired_at: string | null;
	section_id: string | null;
} | null> {
	const { data, error } = await supabase
		.from('chapter_series')
		.select('id, form, retired_at, section_id')
		.eq('template_id', modeleId)
		.eq('series_id', serieId);
	if (error) throw new Error(`lecture du rattachement impossible — ${error.message}`);
	if ((data ?? []).length > 1) throw new Error(`série ${serieId} rattachée deux fois au modèle`);
	return data?.[0] ?? null;
}

/**
 * Une série dont une évaluation a déjà une séance est verrouillée : la base refuse d'en changer
 * la composition (trigger `series_lock_guard`, code UBS01).
 */
async function estVerrouillee(supabase: Client, serieId: string): Promise<boolean> {
	const { data: evaluations, error } = await supabase
		.from('evaluations')
		.select('id')
		.eq('series_id', serieId);
	if (error) throw new Error(`lecture des évaluations impossible — ${error.message}`);
	const ids = (evaluations ?? []).map((e) => e.id);
	if (ids.length === 0) return false;
	const { data: seances, error: seancesError } = await supabase
		.from('test_sessions')
		.select('id')
		.in('evaluation_id', ids)
		.limit(1);
	if (seancesError) throw new Error(`lecture des séances impossible — ${seancesError.message}`);
	return (seances ?? []).length > 0;
}

/** Titres des modèles d'une composition lue en base (ceux qu'on retire ne sont plus dans le fichier) */
async function titresDe(supabase: Client, items: unknown): Promise<Map<string, string>> {
	const ids = (Array.isArray(items) ? items : []).flatMap((i: { templateId?: unknown } | null) =>
		typeof i?.templateId === 'string' ? [i.templateId] : []
	);
	if (ids.length === 0) return new Map();
	const { data, error } = await supabase
		.from('question_templates')
		.select('id, title')
		.in('id', ids);
	if (error) throw new Error(`lecture des titres impossible — ${error.message}`);
	return new Map((data ?? []).map((m) => [m.id, m.title]));
}

/** Évaluations bâties sur la série : non commencées, elles prendraient la nouvelle composition */
async function nombreEvaluations(supabase: Client, serieId: string): Promise<number> {
	const { data, error } = await supabase.from('evaluations').select('id').eq('series_id', serieId);
	if (error) throw new Error(`lecture des évaluations impossible — ${error.message}`);
	return (data ?? []).length;
}

/**
 * Rang suivant dans une section du modèle : `section_order` est partagé par les cinq types de
 * contenu, le dernier rang se cherche donc dans les cinq tables.
 */
async function rangSuivantDansSection(
	supabase: Client,
	modeleId: string,
	sectionId: string
): Promise<number> {
	let max = -1;
	for (const table of TABLES_DE_SECTION) {
		const { data, error } = await supabase
			.from(table)
			.select('section_order')
			.eq('template_id', modeleId)
			.eq('section_id', sectionId)
			.order('section_order', { ascending: false })
			.limit(1);
		if (error) throw new Error(`rang de la section illisible (${table}) — ${error.message}`);
		for (const l of data ?? []) max = Math.max(max, l.section_order);
	}
	return max + 1;
}

async function main(): Promise<number> {
	const chemin = valeurArgument(process.argv, '--fichier');
	const publier = hasFlag('--publier');
	const sansPublier = hasFlag('--sans-publier');
	const republier = hasFlag('--republier');
	const modeleLocal = valeurArgument(process.argv, '--modele-de-chapitre');
	const parTitre = hasFlag('--modeles-par-titre');
	const demande = lireRetouches(process.argv.slice(2));
	if ('refus' in demande) {
		console.error(`⛔ ${demande.refus}`);
		return 2;
	}
	const aRetoucher = new Set(demande.ids);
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
	if (publier && local && estFichierDuDepot(chemin)) {
		console.error(`⛔ essai local : travailler sur une COPIE du fichier, pas sur ${chemin}`);
		return 2;
	}

	// Sonde : la base visée a-t-elle les colonnes des séries de chapitre (migrations du chantier) ?
	const sonde = await supabase
		.from('series')
		.select('series_type, notion_node_id, group_name, part_name')
		.limit(1);
	if (sonde.error) {
		console.error(
			`⛔ la base n'a pas les colonnes des séries de chapitre (migrations à jouer) — ${sonde.error.message}`
		);
		return 1;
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
			niveauxAcceptesDe(chapitre, s)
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
	// La section Préparation du modèle, si le fichier a des séries à y ranger
	let preparationId: string | null = null;
	if (chapitre.series.some((s) => s.section === SECTION_PREPARATION)) {
		const { data, error } = await supabase
			.from('chapter_sections')
			.select('id, title')
			.eq('template_id', modele.id);
		if (error) throw new Error(`lecture des sections du modèle impossible — ${error.message}`);
		const trouvee = sectionPreparation(data ?? []);
		if ('refus' in trouvee) refus.push(trouvee.refus);
		else preparationId = trouvee.id;
	}
	const sectionDe = (s: SerieChapitre) =>
		s.section === SECTION_PREPARATION ? preparationId : null;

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

	// Les notions de l'arbre (clé étrangère : un id inconnu échouerait en pleine écriture)
	const notionsFichier = [
		...new Set(chapitre.series.flatMap((s) => (s.notion_node_id ? [s.notion_node_id] : [])))
	];
	if (notionsFichier.length > 0) {
		const { data, error } = await supabase
			.from('classification_nodes')
			.select('id')
			.in('id', notionsFichier);
		if (error) throw new Error(`lecture des notions impossible — ${error.message}`);
		const connues = new Set((data ?? []).map((n) => n.id));
		for (const id of notionsFichier.filter((n) => !connues.has(n))) {
			refus.push(`notion ${id} absente de la base`);
		}
	}

	// Séries du professeur au même titre qu'une série sans id : reste d'une exécution interrompue ?
	const titresSansId = chapitre.series.filter((s) => !s.id).map((s) => s.title);
	if (titresSansId.length > 0) {
		const { data, error } = await supabase
			.from('series')
			.select('id, title')
			.eq('created_by', profId)
			.in('title', titresSansId);
		if (error) throw new Error(`lecture des séries homonymes impossible — ${error.message}`);
		for (const h of data ?? []) {
			refus.push(
				`${h.title} — une série de ce titre existe déjà (${h.id}) : ajouter "id": "${h.id}" ` +
					`(et "base") au fichier si c'est elle, sinon la supprimer ou la renommer`
			);
		}
	}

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

	// Le plan ; les séries de Préparation à compléter (outil n° 123), par rang dans le fichier
	const aCompleter = new Set<number>();
	// Séries nommées par `--retoucher`, avec la composition lue en base au moment du plan
	const retouches = new Map<number, unknown>();
	for (const id of aRetoucher) {
		if (!chapitre.series.some((s) => s.id === id))
			refus.push(`--retoucher ${id} : pas dans le fichier`);
	}
	for (const [i, s] of chapitre.series.entries()) {
		const n = s.items.reduce((t, it) => t + it.quantity, 0);
		let etat = 'à créer';
		let complement = '';
		if (s.id) {
			const ex = existantes.get(s.id);
			if (!ex) refus.push(`${s.title} — id ${s.id} introuvable en base`);
			else if (ex.created_by !== profId) refus.push(`${s.title} — n'appartient pas au professeur`);
			else {
				etat = 'enregistrée';
				let ecarts = ecartsSerie(ex, s);
				if (aRetoucher.has(s.id)) {
					const lignes = retoucheSerie(ex.items, s, await titresDe(supabase, ex.items));
					if (lignes === null) refus.push(`${s.title} — composition illisible en base`);
					else if (lignes.length > 0) {
						ecarts = ecarts.filter((e) => e !== 'items');
						if (await estVerrouillee(supabase, s.id)) {
							refus.push(`${s.title} — verrouillée par une évaluation commencée`);
						} else {
							retouches.set(i, ex.items);
							complement = ` · à retoucher (${await nombreEvaluations(supabase, s.id)} évaluation(s) l'utilisent) :${lignes.map((l) => `\n      ${l}`).join('')}`;
						}
					}
				} else if (s.section === SECTION_PREPARATION && ecarts.includes('items')) {
					const completion = completionSerie(ex.items, s);
					if ('refus' in completion) {
						console.warn(`⚠️  ${s.title} : non complétée — ${completion.refus}`);
					} else if (completion.ajouts.length > 0) {
						ecarts = ecarts.filter((e) => e !== 'items');
						const liste = completion.ajouts
							.map((a) => `n° ${a.place + 1} « ${a.modele} »`)
							.join(', ');
						if (await estVerrouillee(supabase, s.id)) {
							console.warn(
								`⚠️  ${s.title} : verrouillée par une évaluation commencée, non complétée (${liste})`
							);
						} else {
							aCompleter.add(i);
							complement = ` · à compléter : + ${completion.ajouts.length} modèle(s) — ${liste}`;
						}
					}
				}
				if (ecarts.length > 0) {
					console.warn(
						`⚠️  ${s.title} : la base diffère du fichier (${ecarts.join(', ')}), non modifiée par ce script`
					);
				}
				const lien = await lienModele(supabase, modele.id, s.id);
				if (lien?.retired_at) {
					refus.push(`${s.title} — retirée du modèle de chapitre : la remettre dans l'appli`);
				} else if (lien) {
					etat = 'enregistrée, rattachée';
					if (s.section === SECTION_PREPARATION && lien.section_id !== preparationId) {
						console.warn(
							`⚠️  ${s.title} : rangée hors de « Préparation » dans le modèle, laissée où elle est`
						);
					}
				}
			}
		}
		const place =
			s.section === SECTION_PREPARATION
				? `section « ${SECTION_PREPARATION} »`
				: `partie « ${s.part_name ?? '—'} »`;
		console.log(
			`${String(i + 1).padStart(2)}. ${s.title} — ${n} q., ${formeDe(s)}, ${place} · ${etat}${complement}`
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
	let rangPreparation = preparationId
		? await rangSuivantDansSection(supabase, modele.id, preparationId)
		: 0;

	let creees = 0;
	let completees = 0;
	let retouchees = 0;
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
		} else if (retouches.has(i)) {
			// Relue juste avant : une retouche faite dans l'appli depuis le plan n'est pas écrasée
			const { data: lue, error: lueError } = await supabase
				.from('series')
				.select('items')
				.eq('id', serieId)
				.single();
			if (lueError) throw new Error(`${s.title} : relecture impossible — ${lueError.message}`);
			if (!memeComposition(lue.items, retouches.get(i))) {
				throw new Error(`${s.title} : changée depuis le plan, non retouchée`);
			}
			const voulue = champs(s).items;
			console.log(`ℹ️  ${s.title} : ancienne composition ${JSON.stringify(lue.items)}`);
			const { data, error } = await supabase
				.from('series')
				.update({ items: voulue })
				.eq('id', serieId)
				.select('items');
			if (error) throw new Error(`${s.title} : retouche impossible — ${error.message}`);
			if (!data || data.length !== 1 || !memeComposition(data[0].items, voulue)) {
				throw new Error(`${s.title} : retouche sans effet`);
			}
			retouchees++;
			console.log(`✅ ${s.title} : retouchée`);
		} else if (aCompleter.has(i)) {
			// Outil n° 123 : la composition du fichier, qui ne fait qu'ajouter à celle de la base.
			// Relue juste avant : une retouche faite dans l'appli depuis le plan n'est pas écrasée
			const { data: lue, error: lueError } = await supabase
				.from('series')
				.select('items')
				.eq('id', serieId)
				.single();
			if (lueError) throw new Error(`${s.title} : relecture impossible — ${lueError.message}`);
			const encore = completionSerie(lue.items, s);
			if ('refus' in encore || encore.ajouts.length === 0) {
				console.warn(`⚠️  ${s.title} : changée depuis le plan, non complétée`);
			} else {
				const { data, error } = await supabase
					.from('series')
					.update({ items: champs(s).items })
					.eq('id', serieId)
					.select('id');
				if (error?.code === SERIE_VERROUILLEE) {
					// Séance commencée depuis le plan : la série reste telle quelle, le lot continue
					console.warn(`⚠️  ${s.title} : verrouillée depuis le plan, non complétée`);
				} else {
					if (error) throw new Error(`${s.title} : complément impossible — ${error.message}`);
					if (!data || data.length !== 1) throw new Error(`${s.title} : complément sans effet`);
					completees++;
					console.log(`✅ ${s.title} : complétée`);
				}
			}
		}

		// 2. Rattacher au modèle de chapitre
		let lien = await lienModele(supabase, modele.id, serieId);
		let rattacheeIci = false;
		if (lien?.retired_at) {
			throw new Error(`${s.title} : retirée du modèle de chapitre, à remettre dans l'appli`);
		}
		if (!lien) {
			const sectionId = sectionDe(s);
			const { data, error } = await supabase
				.from('chapter_series')
				.insert({
					template_id: modele.id,
					series_id: serieId,
					form: formeDe(s),
					display_order: rang++,
					// Préparation : rangée à la suite de la section ; sinon le bloc « Je vérifie »
					...(sectionId ? { section_id: sectionId, section_order: rangPreparation++ } : {})
				})
				.select('id, form, section_id');
			if (error) throw new Error(`${s.title} : rattachement impossible — ${error.message}`);
			if (!data || data.length !== 1) throw new Error(`${s.title} : rattachement refusé`);
			lien = { ...data[0], retired_at: null };
			rattacheeIci = true;
			rattachees++;
		} else if (lien.form !== formeDe(s)) {
			console.warn(
				`⚠️  ${s.title} : forme ${lien.form} dans le modèle, ${formeDe(s)} dans le fichier`
			);
		}

		// 3. Publier dans chaque chapitre lié
		if (sansPublier || (!rattacheeIci && !republier)) {
			console.log(`✅ ${s.title}${rattacheeIci ? '' : ' (déjà rattachée, publication inchangée)'}`);
			continue;
		}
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
			if (copie.hidden) {
				// Masquée par le professeur : on respecte son choix
				console.warn(`⚠️  ${s.title} : masquée dans le chapitre de ${c.classe}, non publiée`);
				continue;
			}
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
		`\n✅ ${creees} série(s) enregistrée(s), ${completees} complétée(s), ${retouchees} retouchée(s), ` +
			`${rattachees} rattachée(s) au modèle, ` +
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

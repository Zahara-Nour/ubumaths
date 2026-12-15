/**
 * Créer des modèles de questions NEUFS (en brouillon) depuis des fichiers JSON
 * ============================================================================
 *
 * ⚠️ SIMULATION PAR DÉFAUT : rien n'est écrit sans `--publier`.
 *
 * Pour des questions écrites hors de l'éditeur (ex. automatismes de 1re) ; les
 * questions TinyMath passent, elles, par `pnpm relecture:import`.
 *
 * Chaque fichier `*.json` du dossier est un modèle brut (camelCase), avec ses `testSpecs`.
 * `checkTemplate` doit passer sur tous (structure, TOUTES les specs vertes, tirages sans
 * échec) avant la moindre écriture. Rédaction des énoncés (`statementStyleIssues`,
 * docs/pratiques/enonces-redaction.md) : un écart REFUSE un modèle neuf, il n'est qu'un
 * avertissement pour un modèle déjà en base.
 *  - Fichier SANS `id` : modèle à créer. Après la création, son `id` est écrit en tête du
 *    fichier (le reste du texte intact) : relancer ne crée pas de doublon. Un modèle de même
 *    titre et même niveau déjà en base BLOQUE tout le lot, avant la moindre écriture : c'est le
 *    plus souvent un fichier réécrit par son script de lot, qui a perdu son `id` (le remettre,
 *    `git diff`) ; un homonyme voulu passe avec `--malgre-homonyme`.
 *  - Fichier AVEC `id` : modèle déjà en base, retrouvé par cet id ; titre et niveau doivent
 *    concorder.
 * Les champs `theme`, `domain`, `subdomain` (ancien quadruplet, ADR 0035) sont refusés : le
 * rangement dans l'arbre se fait ensuite par migration (nœud + tag, démarche `couvrir-niveau`).
 * Statut forcé à `draft` (David publie lui-même) ; `test_specs` écrit ; chaque ligne
 * est relue après écriture. S'arrête à la première erreur.
 *
 * Le champ `points` (codes des anciens points) est abandonné : un fichier qui le porte est
 * refusé. Les points d'un modèle se rattachent dans sa page admin.
 *
 * Usage :
 *   pnpm tsx scripts/create-questions.ts --dir <dossier>            (simulation)
 *   pnpm tsx scripts/create-questions.ts --dir <dossier> --publier  (écrit)
 *   … --malgre-homonyme           crée même si un modèle de même titre et niveau existe
 *   … --publier --mettre-a-jour   remplace aussi le contenu des modèles DÉJÀ en base, s'ils
 *                                 sont encore en brouillon (un modèle publié n'est jamais touché).
 *                                 Contenu = description, délai, variations, shared, options, test_specs
 *                                 ET grades (comparés comme un ensemble).
 */
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { checkTemplate } from '#lib/questions/review/check-template.ts';
import { statementStyleIssues } from '#lib/questions/review/statement-style.ts';
import { toTemplateInsertRow } from '#lib/questions/review/template-insert-row.ts';
import { argValue, createScriptClient, findReviewerId, hasFlag } from './relecture/common';
import {
	readTemplateFile,
	sameGrades,
	sameTitleLevelGroups,
	withTemplateId
} from './lib/template-file';

/** Id de forme valide, pour vérifier qu'un id POURRA s'écrire dans le fichier */
const ID_FICTIF = '00000000-0000-4000-8000-000000000000';

interface Entree {
	fichier: string;
	texte: string;
	/** Id du modèle en base, porté par le fichier ; null = modèle à créer */
	id: string | null;
	modele: Omit<QuestionTemplate, 'id'>;
}

/** Sérialisation à clés triées : `jsonb` réordonne les clés, `JSON.stringify` seul verrait
 *  toujours une différence entre le fichier et la base */
function canonique(valeur: unknown): string {
	return JSON.stringify(valeur, (_cle, v: unknown) =>
		v && typeof v === 'object' && !Array.isArray(v)
			? Object.fromEntries(Object.entries(v).sort(([a], [b]) => a.localeCompare(b)))
			: v
	);
}

async function main(): Promise<number> {
	const publier = hasFlag('--publier');
	const mettreAJour = hasFlag('--mettre-a-jour');
	const dossier = argValue('--dir');
	if (!dossier) {
		console.error(
			'Usage : pnpm tsx scripts/create-questions.ts --dir <dossier> [--publier [--mettre-a-jour]]'
		);
		return 2;
	}
	const { supabase, target } = createScriptClient(publier);
	console.log(`${publier ? '✍️  ÉCRITURE' : '🔍 SIMULATION'} — base ${target}\n`);
	const auteur = await findReviewerId(supabase);

	const fichiers = readdirSync(dossier)
		.filter((f) => f.endsWith('.json'))
		.sort();
	if (fichiers.length === 0) {
		console.error(`⛔ aucun fichier .json dans ${dossier}`);
		return 2;
	}

	// 1. Tout vérifier avant la moindre écriture
	const entrees: Entree[] = [];
	for (const fichier of fichiers) {
		const texte = readFileSync(join(dossier, fichier), 'utf8');
		const extrait = readTemplateFile(JSON.parse(texte) as unknown, fichier);
		if (!extrait.ok) {
			console.error(`⛔ ${extrait.error}`);
			return 1;
		}
		const { id: brut, ...reste } = extrait.template;
		const modele = reste as unknown as Omit<QuestionTemplate, 'id'>;
		const rapport = checkTemplate(modele);
		if (!rapport.passed) {
			console.error(`⛔ ${fichier} refusé : ${rapport.reasons.join(' ; ')}`);
			return 1;
		}
		const id = typeof brut === 'string' && brut.length > 0 ? brut : null;
		// Rédaction des énoncés (enonces-redaction.md) : refus pour un modèle neuf, avertissement
		// pour un modèle déjà en base (repris par le lot de reprise, pas à chaque retouche)
		const ecarts = statementStyleIssues(modele);
		if (ecarts.length > 0 && id === null) {
			console.error(`⛔ ${fichier} refusé (rédaction, docs/pratiques/enonces-redaction.md) :`);
			for (const ecart of ecarts) console.error(`   - ${ecart}`);
			return 1;
		}
		for (const ecart of ecarts) console.warn(`⚠️ ${fichier} (déjà en base) : ${ecart}`);
		// L'id d'un modèle créé doit pouvoir s'écrire dans son fichier : vérifié AVANT l'insert
		if (id === null) {
			try {
				withTemplateId(texte, ID_FICTIF);
			} catch (e) {
				console.error(`⛔ ${fichier} : ${e instanceof Error ? e.message : String(e)}`);
				return 1;
			}
		}
		entrees.push({ fichier, texte, id, modele });
	}
	const malgreHomonyme = hasFlag('--malgre-homonyme');
	const doublons = sameTitleLevelGroups(
		entrees
			.filter((e) => e.id === null)
			.map((e) => ({ file: e.fichier, title: e.modele.title, level: e.modele.level }))
	);
	if (doublons.length > 0 && !malgreHomonyme) {
		for (const groupe of doublons)
			console.error(
				`⛔ ${groupe.join(', ')} : même titre et même niveau dans le lot — homonyme voulu : --malgre-homonyme`
			);
		return 1;
	}

	// Modèles déjà en base, retrouvés par l'id de leur fichier ; titre vérifié avant toute écriture
	const idsDuLot = entrees.flatMap((e) => (e.id === null ? [] : [e.id]));
	const { data: lignesDuLot, error: e0 } = idsDuLot.length
		? await supabase
				.from('question_templates')
				.select(
					'id, title, level, status, grades, description, delay, variations, shared, options, test_specs'
				)
				.in('id', idsDuLot)
		: { data: [], error: null };
	if (e0) throw new Error(`lecture des modèles impossible — ${e0.message}`);
	const existantsParId = new Map((lignesDuLot ?? []).map((l) => [l.id, l]));
	for (const { fichier, id, modele } of entrees) {
		if (id === null) continue;
		const existant = existantsParId.get(id);
		if (!existant) {
			console.error(`⛔ ${fichier} : id ${id.slice(0, 8)} absent de la base`);
			return 1;
		}
		if (existant.title !== modele.title) {
			console.error(
				`⛔ ${fichier} : titre « ${existant.title} » en base, « ${modele.title} » dans le fichier (${id.slice(0, 8)})`
			);
			return 1;
		}
	}

	// Homonymes des modèles à créer (même titre, même niveau) : tout le lot s'arrête
	const homonymesDe = new Map<string, string[]>();
	for (const { fichier, id, modele } of entrees) {
		if (id !== null) continue;
		const { data, error } = await supabase
			.from('question_templates')
			.select('id')
			.eq('title', modele.title)
			.eq('level', modele.level);
		if (error) throw new Error(`${fichier} : lecture impossible — ${error.message}`);
		if (data.length > 0)
			homonymesDe.set(
				fichier,
				data.map((h) => h.id.slice(0, 8))
			);
	}
	if (homonymesDe.size > 0 && !malgreHomonyme) {
		for (const [fichier, ids] of homonymesDe)
			console.error(
				`⛔ ${fichier} : sans id, mais même titre et même niveau déjà en base (${ids.join(', ')}) — fichier réécrit qui a perdu son id ? Le remettre ; homonyme voulu : --malgre-homonyme`
			);
		return 1;
	}

	// 2. Créer / mettre à jour
	let crees = 0;
	let deja = 0;
	let misAJour = 0;
	for (const { fichier, texte, id, modele } of entrees) {
		if (id !== null) {
			const existant = existantsParId.get(id);
			if (!existant) throw new Error(`${fichier} : id ${id.slice(0, 8)} absent de la base`);
			// Niveau renuméroté en base depuis la création : signalé, jamais réécrit par ce script
			const noteNiveau =
				existant.level === modele.level
					? ''
					: `\n      niveau ${existant.level} en base, ${modele.level} dans le fichier`;
			const ligne = toTemplateInsertRow(modele, auteur);
			// `grades` : comparé comme un ensemble (l'ordre ne compte pas)
			const memesGrades = sameGrades(existant.grades, ligne.grades);
			const identique =
				memesGrades &&
				existant.description === ligne.description &&
				existant.delay === ligne.delay &&
				canonique(existant.variations) === canonique(ligne.variations) &&
				canonique(existant.shared) === canonique(ligne.shared) &&
				canonique(existant.options) === canonique(ligne.options) &&
				canonique(existant.test_specs) === canonique(ligne.test_specs);
			const noteGrades = memesGrades
				? ''
				: `\n      grades : [${existant.grades.join(', ')}] → [${ligne.grades.join(', ')}]`;
			if (identique || !mettreAJour) {
				console.log(
					`  = ${fichier} : déjà en base (${existant.id})${identique ? '' : ' — CONTENU DIFFÉRENT (--mettre-a-jour)'}${noteGrades}${noteNiveau}`
				);
				deja++;
				continue;
			}
			if (existant.status !== 'draft') {
				console.error(`⛔ ${fichier} : modèle ${existant.status}, jamais modifié par ce script`);
				return 1;
			}
			if (!publier) {
				console.log(`  ↻ ${fichier} : contenu à mettre à jour (${existant.id})${noteGrades}`);
				continue;
			}
			const { data: maj, error: e3 } = await supabase
				.from('question_templates')
				.update({
					grades: ligne.grades,
					description: ligne.description,
					delay: ligne.delay,
					variations: ligne.variations,
					shared: ligne.shared,
					options: ligne.options,
					test_specs: ligne.test_specs
				})
				.eq('id', existant.id)
				.eq('status', 'draft')
				.select('id, grades');
			if (e3 || maj?.length !== 1 || !sameGrades(maj[0].grades, ligne.grades))
				throw new Error(
					`${fichier} : mise à jour non confirmée — ${e3?.message ?? 'aucune ligne'}`
				);
			console.log(`  ↻ ${fichier} : contenu mis à jour (${existant.id})${noteGrades}`);
			misAJour++;
			continue;
		}

		const homonymes = homonymesDe.get(fichier);
		const noteHomonymes = homonymes
			? `\n      homonyme voulu (même titre et niveau : ${homonymes.join(', ')})`
			: '';
		const specs = modele.testSpecs?.length ?? 0;
		if (!publier) {
			console.log(
				`  ✓ ${fichier} : « ${modele.title} » (${specs} specs) — à créer${noteHomonymes}`
			);
			continue;
		}
		const { data: cree, error: e2 } = await supabase
			.from('question_templates')
			.insert(toTemplateInsertRow(modele, auteur))
			.select('id, status, title')
			.single();
		// La RLS échoue en silence : exiger la ligne relue, en brouillon
		if (e2 || !cree || cree.status !== 'draft' || cree.title !== modele.title) {
			throw new Error(
				`${fichier} : création non confirmée — ${e2?.message ?? JSON.stringify(cree)}`
			);
		}
		// L'id écrit dans le fichier le désigne désormais : relancer ne crée pas de doublon
		try {
			writeFileSync(join(dossier, fichier), withTemplateId(texte, cree.id));
		} catch (e) {
			throw new Error(
				`${fichier} : « ${cree.title} » créé (${cree.id}) mais id NON écrit dans le fichier — l'y ajouter à la main avant de relancer (--malgre-homonyme créerait un doublon) (${e instanceof Error ? e.message : String(e)})`,
				{ cause: e }
			);
		}
		console.log(
			`  ✍️  ${fichier} : « ${cree.title} » créé en brouillon (${cree.id}), id écrit dans le fichier${noteHomonymes}`
		);
		crees++;
	}
	console.log(
		`\n${fichiers.length} fichiers — ${publier ? `${crees} créés, ${misAJour} mis à jour` : 'simulation'}, ${deja} déjà en base.`
	);
	return 0;
}

main()
	.then((code) => process.exit(code))
	.catch((e) => {
		console.error(`⛔ ${e instanceof Error ? e.message : String(e)}`);
		process.exit(1);
	});

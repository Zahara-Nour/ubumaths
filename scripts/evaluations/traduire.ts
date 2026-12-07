#!/usr/bin/env tsx

/**
 * Ajouter la traduction anglaise d'une évaluation DÉJÀ en base, depuis son dossier
 * =================================================================================
 *
 * Pour une évaluation créée sans anglais (avant que `creer.ts` ne l'exige) : pose, depuis
 * data/evaluations/<nom>/, la traduction que `creer.ts` aurait écrite (`contenu.ts`) :
 *  - fiche de chaque sujet : `translations.en` (titre, consigne) ;
 *  - exercice : `translations.en.title` ;
 *  - version de l'exercice que pointe la ligne de fiche : `translations.en` de la variation
 *    (énoncé, corrigé), écrite en place (`writeVersionContent`, ADR 0044).
 *
 * Garde-fous : base = prod ; chaque sujet retrouvé par son titre exact (une seule fiche
 * `assessment`) ; ses exercices, dans l'ordre, ont les titres du plan ; le français en base
 * (énoncé, corrigé) est identique au dossier, sinon arrêt : le dossier ne décrit plus ce qui
 * est en base ; une traduction déjà présente et différente arrête tout (jamais écrasée) ;
 * identique, elle est laissée. Chaque écriture doit rendre sa ligne ; en cas d'échec, tout ce
 * qui a été écrit est remis comme avant.
 *
 * Usage :
 *   pnpm evaluation:traduire data/evaluations/<nom>             # simulation
 *   pnpm evaluation:traduire data/evaluations/<nom> --publier   # écrit en prod (David)
 *
 * Guide : docs/pratiques/evaluations.md
 */

import { isDeepStrictEqual } from 'node:util';
import { resolve } from 'node:path';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import { config } from 'dotenv';
import { createExerciseSchema } from '#lib/server/validation/exercises.ts';
import { fetchVersion, writeVersionContent } from '#lib/server/exercise-versions.ts';
import type { Database, Json } from '#lib/types/database.ts';
import { chargerEvaluation, type EvaluationExercise } from './plan';
import { donneesExercice, traductionFiche } from './contenu';

config({ path: '.env' });

const PROJET_PROD = 'cnevnzsvixxpnurautls';
const args = process.argv.slice(2);
const PUBLIER = args.includes('--publier');
const DOSSIER = args.find((a) => !a.startsWith('--'));

type Objet = Record<string, unknown>;

/** Une écriture prévue : ce qu'il y a, ce qu'il y aura, et comment l'écrire */
type Ecriture = {
	libelle: string;
	ecrire: (valeur: Json) => Promise<void>;
	avant: Json;
	apres: Json;
};

const estObjet = (x: unknown): x is Objet =>
	typeof x === 'object' && x !== null && !Array.isArray(x);

/** `translations` avec `en` remplacé ; arrêt si un `en` différent est déjà là */
function avecAnglais(libelle: string, translations: unknown, en: Objet): Json | null {
	const actuelles = estObjet(translations) ? translations : {};
	if (actuelles.en !== undefined) {
		if (isDeepStrictEqual(actuelles.en, en)) return null;
		throw new Error(
			`${libelle} : une traduction anglaise différente est déjà en base (jamais écrasée)`
		);
	}
	return { ...actuelles, en } as Json;
}

async function ecrireUneLigne(
	requete: PromiseLike<{ data: unknown[] | null; error: { message: string } | null }>,
	libelle: string
) {
	const { data, error } = await requete;
	if (error || data?.length !== 1)
		throw new Error(
			`${libelle} : écriture refusée — ${error?.message ?? `${data?.length ?? 0} ligne(s)`}`
		);
}

async function preparer(supabase: SupabaseClient<Database>, dossier: string): Promise<Ecriture[]> {
	const { plan, subjects } = chargerEvaluation(dossier);
	const ecritures: Ecriture[] = [];

	for (const s of subjects) {
		const { data: fiches, error: ef } = await supabase
			.from('worksheets')
			.select('id, translations')
			.eq('title', s.title)
			.eq('type', 'assessment');
		if (ef) throw new Error(`Sujet ${s.label} : lecture impossible — ${ef.message}`);
		if (fiches?.length !== 1)
			throw new Error(
				`Sujet ${s.label} : ${fiches?.length ?? 0} fiche(s) « ${s.title} » (1 attendue)`
			);
		const fiche = fiches[0];

		const { data: lignes, error: el } = await supabase
			.from('worksheet_exercises')
			.select(
				'exercise_id, exercise_version_id, worksheet_version_id, exercises(title, translations)'
			)
			.eq('worksheet_id', fiche.id)
			.order('position');
		if (el) throw new Error(`Sujet ${s.label} : lignes illisibles — ${el.message}`);
		if (new Set((lignes ?? []).map((l) => l.worksheet_version_id)).size > 1)
			throw new Error(`Sujet ${s.label} : fiche à plusieurs versions, non gérée par ce script`);
		const titres = (lignes ?? []).map((l) => l.exercises?.title);
		const attendus = s.exercises.map((e) => e.title);
		if (!isDeepStrictEqual(titres, attendus))
			throw new Error(
				`Sujet ${s.label} : exercices en base ${JSON.stringify(titres)} ≠ plan ${JSON.stringify(attendus)}`
			);

		const tradFiche = avecAnglais(
			`Fiche « ${s.title} »`,
			fiche.translations,
			traductionFiche(plan, s).en
		);
		if (tradFiche)
			ecritures.push({
				libelle: `Fiche « ${s.title} »`,
				avant: fiche.translations,
				apres: tradFiche,
				ecrire: (valeur) =>
					ecrireUneLigne(
						supabase
							.from('worksheets')
							.update({ translations: valeur })
							.eq('id', fiche.id)
							.select('id'),
						`Fiche « ${s.title} »`
					)
			});

		for (const [i, ligne] of (lignes ?? []).entries()) {
			const e: EvaluationExercise = s.exercises[i];
			const donnees = donneesExercice(plan, e);
			const v = createExerciseSchema.safeParse(donnees);
			if (!v.success)
				throw new Error(
					`« ${e.title} » : Zod refuse — ${v.error.issues[0].path.join('.')} ${v.error.issues[0].message}`
				);

			// Titre anglais de l'exercice
			const tradTitre = avecAnglais(
				`Exercice « ${e.title} »`,
				ligne.exercises?.translations,
				donnees.translations.en
			);
			if (tradTitre)
				ecritures.push({
					libelle: `Exercice « ${e.title} » (titre)`,
					avant: ligne.exercises?.translations ?? null,
					apres: tradTitre,
					ecrire: (valeur) =>
						ecrireUneLigne(
							supabase
								.from('exercises')
								.update({ translations: valeur })
								.eq('id', ligne.exercise_id)
								.select('id'),
							`Exercice « ${e.title} »`
						)
				});

			// Énoncé et corrigé anglais, dans la version que pointe la fiche
			const version = await fetchVersion(supabase, ligne.exercise_id, ligne.exercise_version_id);
			if (!version) throw new Error(`« ${e.title} » : version illisible`);
			const variations = Array.isArray(version.variations) ? version.variations : [];
			const variation = variations[0];
			if (variations.length !== 1 || !estObjet(variation))
				throw new Error(`« ${e.title} » : ${variations.length} variation(s) en base (1 attendue)`);
			if (
				String(variation.statement_md ?? '').trim() !== e.statement ||
				String(variation.solution_md ?? '').trim() !== e.solution
			)
				throw new Error(`« ${e.title} » : le français en base diffère du dossier — arrêt`);
			const tradContenu = avecAnglais(
				`« ${e.title} » (contenu)`,
				variation.translations,
				donnees.variations[0].translations.en
			);
			if (tradContenu)
				ecritures.push({
					libelle: `Exercice « ${e.title} » (énoncé et corrigé)`,
					avant: variations as Json,
					apres: [{ ...variation, translations: tradContenu }] as Json,
					ecrire: async (valeur) => {
						await writeVersionContent(
							supabase,
							ligne.exercise_id,
							{ variations: valeur },
							ligne.exercise_version_id
						);
					}
				});
		}
	}
	return ecritures;
}

async function main() {
	if (!DOSSIER) throw new Error('Usage : pnpm evaluation:traduire <dossier> [--publier]');
	const url = process.env.PUBLIC_SUPABASE_URL;
	const cle = process.env.SUPABASE_SERVICE_ROLE_KEY;
	if (!url || !cle)
		throw new Error('PUBLIC_SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY manquants dans .env');
	if (!url.includes(PROJET_PROD))
		throw new Error(`Base inattendue : ${url} (attendu : ${PROJET_PROD})`);
	const supabase = createClient<Database>(url, cle);
	console.log(`${PUBLIER ? '✍️  ÉCRITURE' : '🔍 SIMULATION'} — ${url}\n`);

	const ecritures = await preparer(supabase, resolve(DOSSIER));
	if (ecritures.length === 0) {
		console.log('  ✓ Tout est déjà traduit, à l’identique : rien à écrire.');
		return;
	}
	for (const e of ecritures) console.log(`  + ${e.libelle}`);
	if (!PUBLIER) {
		console.log(`\nSimulation terminée (${ecritures.length} écritures) — relancer avec --publier.`);
		return;
	}

	const faites: Ecriture[] = [];
	try {
		for (const e of ecritures) {
			// Comptée AVANT l'appel : une écriture appliquée puis perdue (réseau) est aussi remise
			faites.push(e);
			await e.ecrire(e.apres);
			console.log(`  ✍️  ${e.libelle}`);
		}
		console.log('\n✅ Terminé.');
	} catch (err) {
		// Remettre comme avant, dans l'ordre inverse
		const restes: string[] = [];
		for (const e of faites.reverse()) {
			try {
				await e.ecrire(e.avant);
			} catch {
				restes.push(e.libelle);
			}
		}
		const bilan = restes.length
			? `⚠️ NON remis comme avant, à reprendre à la main : ${restes.join(', ')}`
			: 'tout a été remis comme avant';
		throw new Error(`${err instanceof Error ? err.message : String(err)} — ${bilan}`);
	}
}

main().catch((e) => {
	console.error(`\n⛔ ${e instanceof Error ? e.message : String(e)}`);
	process.exit(1);
});

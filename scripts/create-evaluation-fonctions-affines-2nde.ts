#!/usr/bin/env tsx

/**
 * Évaluation « fonctions affines », Seconde — deux sujets (2026-12-02)
 * =====================================================================
 *
 * À la demande de David : une évaluation de 20 minutes, en deux sujets de même difficulté
 * (signes inversés d'un sujet à l'autre), calculatrice interdite, sans barème (il le fixe
 * lui-même), sans version anglaise. Chaque sujet :
 *  1. question de cours (sujet A : le nombre m ; sujet B : le nombre p) ;
 *  2. une fonction affine donnée : image, antécédent, tableau de valeurs (x donnés, images à
 *     compléter), tracé dans un repère quadrillé vide (bloc `courbe` sans fonction) ;
 *  3. deux images données : coefficient directeur, ordonnée à l'origine, expression.
 *
 * Écrit : 6 exercices neufs (brouillons, topic « Fonctions affines » comme les fiches de
 * Seconde `18a394e6` et `e9bfec01`) et 2 fiches de type `assessment`, brouillons, 20 min.
 *
 * Contenu dans data/fiches/eval-fonctions-affines-2nde/ : énoncés et corrigés (md/ sol/),
 * plan.json, generic.txt, vérification des calculs (verif/assert_all.py). Rendu vérifié par
 * `pnpm check:ubumark` et `pnpm fiche:verifier` (compilateur de prod).
 *
 * Contenu des exercices écrit dans leur version 1 (`createExercise`, ADR 0044) ; chaque ligne de
 * fiche pointe la dernière version (`latestVersionId`).
 *
 * Garde-fous : base = prod ; tout validé (Zod) AVANT la moindre écriture ; arrêt si un titre
 * existe déjà dans le thème ou si une fiche de même titre existe ; chaque écriture doit rendre
 * sa ligne ; en cas d'échec, fiches et exercices créés sont supprimés.
 *
 * Réutilisé pour l'évaluation 2 (2026-12-18, 55 min) : `--dossier <nom>` choisit le dossier sous
 * data/fiches/ ; `duree_min` et `description` de son plan.json remplacent les valeurs par défaut.
 *
 * Usage :
 *   pnpm tsx scripts/create-evaluation-fonctions-affines-2nde.ts            # simulation
 *   pnpm tsx scripts/create-evaluation-fonctions-affines-2nde.ts --publier  # écrit en prod
 *   pnpm tsx scripts/create-evaluation-fonctions-affines-2nde.ts --dossier eval2-fonctions-affines-2nde
 */

import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { createClient } from '@supabase/supabase-js';
import { config } from 'dotenv';
import { createExerciseSchema } from '#lib/server/validation/exercises.ts';
import {
	validateCreateWorksheet,
	validateCreateWorksheetExercise
} from '#lib/server/validation/worksheets.ts';
import { createExercise } from '#lib/server/exercises.ts';
import { latestVersionId } from '#lib/server/exercise-versions.ts';
import type { Database } from '#lib/types/database.ts';

config({ path: '.env' });

const PROJET_PROD = 'cnevnzsvixxpnurautls';
const PUBLIER = process.argv.includes('--publier');
const DAVID = '97c1d5e4-5fa0-44ce-be83-ed5467f3a424';
const ECOLE = '05668b78-e4d2-4d85-85b6-183e75d24204';
const MODELE_FICHE_ELEVE = '00000000-0000-4000-8000-000000000012';
const TOPIC = 'Fonctions affines';
const GRADES = ['2'];
const CATEGORIE = 'automatisme';
const ARG_DOSSIER = process.argv.indexOf('--dossier');
const DOSSIER = ARG_DOSSIER > 0 ? process.argv[ARG_DOSSIER + 1] : 'eval-fonctions-affines-2nde';
if (!DOSSIER || !/^[a-z0-9-]+$/.test(DOSSIER)) throw new Error(`Dossier invalide : ${DOSSIER}`);
const DIR = join(import.meta.dirname, '..', 'data', 'fiches', DOSSIER);
const DESCRIPTION_PAR_DEFAUT =
	'Calculatrice interdite. Rédiger les calculs et justifier les réponses sur la copie ; compléter le tableau et tracer la droite sur le sujet.';
const CONFIG_FICHE = {
	language: 'fr',
	show_points: false,
	calculator: 'forbidden',
	answers_on_sheet: false,
	shuffle_exercises: false
} as const;

type Variation = { label: string; statement_md: string; solution_md: string; hints: [] };
type Exo = { title: string; key: string; generic: string[]; variations: Variation[] };
type Fiche = { sujet: string; title: string; exos: Exo[] };
type Plan = {
	duree_min?: number;
	description?: string;
	fiches: { sujet: string; title: string; exercises: { key: string; title: string }[] }[];
};

const lire = (p: string) => readFileSync(p, 'utf8').trim();
const PLAN = JSON.parse(readFileSync(join(DIR, 'plan.json'), 'utf8')) as Plan;
const DUREE_MIN = PLAN.duree_min ?? 20;
const DESCRIPTION = PLAN.description ?? DESCRIPTION_PAR_DEFAUT;

function variation(fichier: string): Variation {
	return {
		label: 'guided',
		statement_md: lire(join(DIR, 'md', fichier)),
		solution_md: lire(join(DIR, 'sol', fichier)),
		hints: []
	};
}

/** `generic.txt` : lignes « CLÉ: f,g » → lettres déclarées comme fonctions */
function lettresDeclarees(): Map<string, string[]> {
	const map = new Map<string, string[]>();
	for (const ligne of readFileSync(join(DIR, 'generic.txt'), 'utf8').split('\n')) {
		const [cle, lettres] = ligne.split(':');
		if (!cle || !lettres) continue;
		map.set(
			cle.trim(),
			lettres
				.split(',')
				.map((l) => l.trim())
				.filter(Boolean)
		);
	}
	return map;
}

function chargerFiches(): Fiche[] {
	const lettres = lettresDeclarees();
	return PLAN.fiches.map((f) => ({
		sujet: f.sujet,
		title: f.title,
		exos: f.exercises.map((e) => ({
			title: e.title,
			key: e.key,
			generic: lettres.get(e.key) ?? [],
			variations: [variation(`${e.key}-guided.md`)]
		}))
	}));
}

function donneesExercice(e: Exo) {
	return {
		title: e.title,
		topic: TOPIC,
		category: CATEGORIE,
		grades: GRADES,
		is_public: false,
		variations: e.variations,
		generic_functions: e.generic.length > 0 ? e.generic : null
	};
}

async function main() {
	const url = process.env.PUBLIC_SUPABASE_URL;
	const cle = process.env.SUPABASE_SERVICE_ROLE_KEY;
	if (!url || !cle)
		throw new Error('PUBLIC_SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY manquants dans .env');
	if (!url.includes(PROJET_PROD))
		throw new Error(`Base inattendue : ${url} (attendu : ${PROJET_PROD})`);
	const supabase = createClient<Database>(url, cle);
	console.log(`${PUBLIER ? '✍️  ÉCRITURE' : '🔍 SIMULATION'} — ${url}\n`);

	const fiches = chargerFiches();
	const exos = fiches.flatMap((f) => f.exos);

	// --- Phase 1a : exercices neufs ------------------------------------------
	for (const e of exos) {
		const v = createExerciseSchema.safeParse(donneesExercice(e));
		if (!v.success)
			throw new Error(
				`« ${e.title} » : Zod refuse — ${v.error.issues[0].path.join('.')} ${v.error.issues[0].message}`
			);
	}
	const titres = exos.map((e) => e.title);
	if (new Set(titres).size !== titres.length)
		throw new Error('Deux exercices portent le même titre');
	const { data: dejaLa, error: e0 } = await supabase
		.from('exercises')
		.select('title')
		.eq('topic', TOPIC)
		.in('title', titres);
	if (e0) throw new Error(`Lecture impossible : ${e0.message}`);
	if (dejaLa && dejaLa.length > 0)
		throw new Error(`Déjà présents : ${dejaLa.map((e) => e.title).join(', ')}`);
	console.log(`  ✓ ${exos.length} exercices neufs validés`);

	// --- Phase 1b : fiches -------------------------------------------------------
	const { data: fichesExistantes, error: e1 } = await supabase
		.from('worksheets')
		.select('title')
		.in(
			'title',
			fiches.map((f) => f.title)
		);
	if (e1) throw new Error(`Lecture des fiches impossible : ${e1.message}`);
	if (fichesExistantes && fichesExistantes.length > 0)
		throw new Error(`Fiche déjà présente : ${fichesExistantes.map((f) => f.title).join(', ')}`);
	for (const f of fiches) {
		const vf = validateCreateWorksheet({
			title: f.title,
			description: DESCRIPTION,
			type: 'assessment',
			config: CONFIG_FICHE,
			style_id: MODELE_FICHE_ELEVE,
			estimated_duration_minutes: DUREE_MIN,
			total_points: null,
			grades: GRADES
		});
		if (!vf.success)
			throw new Error(
				`Fiche ${f.sujet} : Zod refuse — ${vf.error.issues[0].path.join('.')} ${vf.error.issues[0].message}`
			);
		console.log(`\n  📄 ${f.title} — ${DUREE_MIN} min, sans barème`);
		for (const e of f.exos)
			console.log(`     - ${e.title}${e.generic.length ? ` (fonctions : ${e.generic})` : ''}`);
	}

	if (!PUBLIER) {
		console.log('\nSimulation terminée — relancer avec --publier pour écrire.');
		return;
	}

	// --- Phase 2 : exercices et fiches, en gardant trace pour tout défaire -------
	const creesExercices: string[] = [];
	const creesFiches: string[] = [];
	try {
		for (const f of fiches) {
			const lignes: { exercise_id: string; exercise_version_id: string }[] = [];
			for (const e of f.exos) {
				const { data, error } = await createExercise(supabase, donneesExercice(e) as never, DAVID);
				if (error || !data)
					throw new Error(
						`« ${e.title} » : création refusée — ${error?.message ?? 'aucune ligne'}`
					);
				creesExercices.push(data.id);
				const version = await latestVersionId(supabase, data.id);
				if (!version) throw new Error(`« ${e.title} » : version 1 introuvable`);
				lignes.push({ exercise_id: data.id, exercise_version_id: version });
				console.log(`  ✍️  Exercice « ${e.title} » : ${data.id}`);
			}

			const { data: fiche, error: ef } = await supabase
				.from('worksheets')
				.insert({
					title: f.title,
					description: DESCRIPTION,
					type: 'assessment',
					config: CONFIG_FICHE,
					status: 'draft',
					version: 1,
					style_id: MODELE_FICHE_ELEVE,
					estimated_duration_minutes: DUREE_MIN,
					total_points: null,
					grades: GRADES,
					created_by: DAVID,
					school_id: ECOLE
				})
				.select('id')
				.single();
			if (ef || !fiche)
				throw new Error(`Fiche ${f.sujet} refusée : ${ef?.message ?? 'aucune ligne'}`);
			creesFiches.push(fiche.id);

			lignes.forEach((l, i) => {
				const v = validateCreateWorksheetExercise({
					exercise_id: l.exercise_id,
					position: i + 1,
					variant_mode: 'none',
					section_id: null,
					points: null
				});
				if (!v.success)
					throw new Error(`Exercice de fiche refusé par Zod : ${v.error.issues[0].message}`);
			});
			const { data: ajoutees, error: ea } = await supabase
				.from('worksheet_exercises')
				.insert(
					lignes.map((l, i) => ({
						worksheet_id: fiche.id,
						exercise_id: l.exercise_id,
						exercise_version_id: l.exercise_version_id,
						section_id: null,
						position: i + 1,
						points: null,
						variant_mode: 'none',
						variant_config: {},
						custom_instructions: null,
						translations: null
					}))
				)
				.select('id');
			if (ea || ajoutees?.length !== lignes.length)
				throw new Error(
					`Ajout d'exercices refusé (${ajoutees?.length ?? 0}/${lignes.length}) : ${ea?.message ?? ''}`
				);
			console.log(`  ✍️  Fiche « ${f.title} » (${lignes.length} exercices) : ${fiche.id}`);
		}
		console.log('\n✅ Terminé.');
	} catch (err) {
		// Rien de partiel : fiches (lignes en cascade), puis exercices neufs (versions en cascade).
		const restes: string[] = [];
		if (creesFiches.length) {
			const { data } = await supabase
				.from('worksheets')
				.delete()
				.in('id', creesFiches)
				.select('id');
			const supprimees = new Set((data ?? []).map((l) => l.id));
			for (const id of creesFiches) if (!supprimees.has(id)) restes.push(`fiche ${id}`);
		}
		if (creesExercices.length) {
			const { data } = await supabase
				.from('exercises')
				.delete()
				.in('id', creesExercices)
				.select('id');
			const supprimes = new Set((data ?? []).map((l) => l.id));
			for (const id of creesExercices) if (!supprimes.has(id)) restes.push(`exercice ${id}`);
		}
		const bilan = restes.length
			? `⚠️ NON défait, à supprimer à la main : ${restes.join(', ')}`
			: 'tout a été défait';
		throw new Error(`${err instanceof Error ? err.message : String(err)} — ${bilan}`);
	}
}

main().catch((e) => {
	console.error(`\n⛔ ${e instanceof Error ? e.message : String(e)}`);
	process.exit(1);
});

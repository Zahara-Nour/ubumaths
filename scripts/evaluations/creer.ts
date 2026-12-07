#!/usr/bin/env tsx

/**
 * Créer une évaluation en base à partir de son dossier (data/evaluations/<nom>/)
 * ===============================================================================
 *
 * Une évaluation = un ou plusieurs sujets (A, B…), chacun écrit comme une fiche de type
 * `assessment`, brouillon, sans barème, à la durée et à la règle de calculatrice du plan.
 * Chaque exercice est créé neuf (brouillon, privé, au nom de David), version 1 par
 * `createExercise` (ADR 0044) ; chaque ligne de fiche pointe cette version.
 *
 * Garde-fous : base = prod ; tout validé (plan, Zod de l'application) AVANT la moindre
 * écriture ; arrêt si un titre d'exercice existe déjà dans le thème ou si une fiche de même
 * titre existe ; chaque écriture doit rendre sa ligne ; en cas d'échec, fiches et exercices
 * créés sont supprimés.
 *
 * Usage :
 *   pnpm evaluation:creer data/evaluations/<nom>             # simulation
 *   pnpm evaluation:creer data/evaluations/<nom> --publier   # écrit en prod (David)
 *
 * Guide : docs/pratiques/evaluations.md
 */

import { resolve } from 'node:path';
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
import { chargerEvaluation, type EvaluationExercise, type EvaluationPlan } from './plan';

config({ path: '.env' });

const PROJET_PROD = 'cnevnzsvixxpnurautls';
const DAVID = '97c1d5e4-5fa0-44ce-be83-ed5467f3a424';
const ECOLE = '05668b78-e4d2-4d85-85b6-183e75d24204';
const MODELE_FICHE_ELEVE = '00000000-0000-4000-8000-000000000012';

const args = process.argv.slice(2);
const PUBLIER = args.includes('--publier');
const DOSSIER = args.find((a) => !a.startsWith('--'));

function donneesExercice(plan: EvaluationPlan, e: EvaluationExercise) {
	return {
		title: e.title,
		topic: plan.topic,
		category: e.category,
		grades: plan.grades,
		is_public: false,
		variations: [
			{ label: 'guided', statement_md: e.statement, solution_md: e.solution, hints: [] }
		],
		generic_functions: e.generic_functions?.length ? e.generic_functions : null
	};
}

function configFiche(plan: EvaluationPlan) {
	return {
		language: 'fr',
		show_points: false,
		calculator: plan.calculator,
		answers_on_sheet: false,
		shuffle_exercises: false
	} as const;
}

async function main() {
	if (!DOSSIER) throw new Error('Usage : pnpm evaluation:creer <dossier> [--publier]');
	const evaluation = chargerEvaluation(resolve(DOSSIER));
	const { plan, subjects } = evaluation;

	const url = process.env.PUBLIC_SUPABASE_URL;
	const cle = process.env.SUPABASE_SERVICE_ROLE_KEY;
	if (!url || !cle)
		throw new Error('PUBLIC_SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY manquants dans .env');
	if (!url.includes(PROJET_PROD))
		throw new Error(`Base inattendue : ${url} (attendu : ${PROJET_PROD})`);
	const supabase = createClient<Database>(url, cle);
	console.log(`${PUBLIER ? '✍️  ÉCRITURE' : '🔍 SIMULATION'} — ${url}\n`);

	// --- Phase 1 : tout valider, rien écrire -------------------------------------
	const exos = subjects.flatMap((s) => s.exercises);
	for (const e of exos) {
		const v = createExerciseSchema.safeParse(donneesExercice(plan, e));
		if (!v.success)
			throw new Error(
				`« ${e.title} » : Zod refuse — ${v.error.issues[0].path.join('.')} ${v.error.issues[0].message}`
			);
	}
	const { data: dejaLa, error: e0 } = await supabase
		.from('exercises')
		.select('title')
		.eq('topic', plan.topic)
		.in(
			'title',
			exos.map((e) => e.title)
		);
	if (e0) throw new Error(`Lecture impossible : ${e0.message}`);
	if (dejaLa && dejaLa.length > 0)
		throw new Error(`Déjà présents : ${dejaLa.map((e) => e.title).join(', ')}`);
	console.log(`  ✓ ${exos.length} exercices neufs validés (thème « ${plan.topic} »)`);

	const { data: fichesExistantes, error: e1 } = await supabase
		.from('worksheets')
		.select('title')
		.in(
			'title',
			subjects.map((s) => s.title)
		);
	if (e1) throw new Error(`Lecture des fiches impossible : ${e1.message}`);
	if (fichesExistantes && fichesExistantes.length > 0)
		throw new Error(`Fiche déjà présente : ${fichesExistantes.map((f) => f.title).join(', ')}`);
	for (const s of subjects) {
		const vf = validateCreateWorksheet({
			title: s.title,
			description: plan.description,
			type: 'assessment',
			config: configFiche(plan),
			style_id: MODELE_FICHE_ELEVE,
			estimated_duration_minutes: plan.duration_minutes,
			total_points: null,
			grades: plan.grades
		});
		if (!vf.success)
			throw new Error(
				`Sujet ${s.label} : Zod refuse — ${vf.error.issues[0].path.join('.')} ${vf.error.issues[0].message}`
			);
		console.log(
			`\n  📄 ${s.title} — ${plan.duration_minutes} min, calculatrice ${plan.calculator === 'forbidden' ? 'interdite' : 'autorisée'}, sans barème`
		);
		for (const e of s.exercises) console.log(`     - ${e.title} (${e.category})`);
	}

	if (!PUBLIER) {
		console.log('\nSimulation terminée — relancer avec --publier pour écrire.');
		return;
	}

	// --- Phase 2 : exercices et fiches, en gardant trace pour tout défaire -------
	const creesExercices: string[] = [];
	const creesFiches: string[] = [];
	try {
		for (const s of subjects) {
			const lignes: { exercise_id: string; exercise_version_id: string }[] = [];
			for (const e of s.exercises) {
				const { data, error } = await createExercise(
					supabase,
					donneesExercice(plan, e) as never,
					DAVID
				);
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
					title: s.title,
					description: plan.description,
					type: 'assessment',
					config: configFiche(plan),
					status: 'draft',
					version: 1,
					style_id: MODELE_FICHE_ELEVE,
					estimated_duration_minutes: plan.duration_minutes,
					total_points: null,
					grades: plan.grades,
					created_by: DAVID,
					school_id: ECOLE
				})
				.select('id')
				.single();
			if (ef || !fiche)
				throw new Error(`Sujet ${s.label} refusé : ${ef?.message ?? 'aucune ligne'}`);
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
			console.log(`  ✍️  Fiche « ${s.title} » (${lignes.length} exercices) : ${fiche.id}`);
		}
		console.log('\n✅ Terminé.');
	} catch (err) {
		// Rien de partiel : fiches (lignes en cascade), puis exercices neufs (versions en cascade)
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

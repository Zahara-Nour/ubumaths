/**
 * Lecture d'un dossier d'évaluation (data/evaluations/<nom>/)
 * ===========================================================
 *
 * Disposition du dossier :
 *  - plan.json : niveau, thème, durée, consigne, calculatrice, sujets et leurs exercices ;
 *  - md/<clé>.md : énoncé de chaque exercice (ubumark) ;
 *  - sol/<clé>.md : corrigé de chaque exercice.
 *
 * Tout est vérifié ici, avant le moindre rendu ou la moindre écriture : forme du plan (Zod),
 * fichiers présents et non vides, clés et titres uniques. Guide : docs/pratiques/evaluations.md
 */

import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { z } from 'zod';

// Catégories d'exercice acceptées par l'application (createExerciseSchema)
const CATEGORIES = [
	'automatisme',
	'application',
	'adaptation',
	'recherche',
	'tache_complexe',
	'situation_probleme',
	'challenge',
	'mission',
	'synthese'
] as const;

const exerciseSchema = z
	.object({
		key: z.string().regex(/^[A-Za-z0-9_-]{1,40}$/, 'clé : lettres, chiffres, - ou _ (40 au plus)'),
		title: z.string().trim().min(1).max(200),
		category: z.enum(CATEGORIES),
		generic_functions: z.array(z.string().min(1).max(10)).max(20).optional()
	})
	.strict();

const subjectSchema = z
	.object({
		label: z.string().trim().min(1).max(20),
		title: z.string().trim().min(1).max(200),
		exercises: z.array(exerciseSchema).min(1).max(30)
	})
	.strict();

export const planSchema = z
	.object({
		grades: z.array(z.string().min(1).max(20)).min(1).max(10),
		topic: z.string().trim().min(1).max(100),
		duration_minutes: z.number().int().min(5).max(480),
		calculator: z.enum(['allowed', 'forbidden']),
		description: z.string().trim().min(1).max(1000),
		subjects: z.array(subjectSchema).min(1).max(10)
	})
	.strict();

export type EvaluationPlan = z.infer<typeof planSchema>;

export type EvaluationExercise = z.infer<typeof exerciseSchema> & {
	statement: string;
	solution: string;
};

export type EvaluationSubject = {
	label: string;
	title: string;
	exercises: EvaluationExercise[];
};

export type Evaluation = {
	plan: EvaluationPlan;
	subjects: EvaluationSubject[];
};

function lireNonVide(chemin: string): string {
	if (!existsSync(chemin)) throw new Error(`Fichier absent : ${chemin}`);
	const texte = readFileSync(chemin, 'utf8').trim();
	if (texte.length === 0) throw new Error(`Fichier vide : ${chemin}`);
	return texte;
}

/** Lit et vérifie un dossier d'évaluation ; lève une erreur en français au premier défaut. */
export function chargerEvaluation(dossier: string): Evaluation {
	const brut: unknown = JSON.parse(lireNonVide(join(dossier, 'plan.json')));
	const lu = planSchema.safeParse(brut);
	if (!lu.success) {
		const i = lu.error.issues[0];
		throw new Error(`plan.json refusé — ${i.path.join('.')} : ${i.message}`);
	}
	const plan = lu.data;

	const exos = plan.subjects.flatMap((s) => s.exercises);
	const doublon = <T>(liste: T[]) => liste.find((x, i) => liste.indexOf(x) !== i);
	const cleDoublon = doublon(exos.map((e) => e.key));
	if (cleDoublon) throw new Error(`Clé d'exercice en double : ${cleDoublon}`);
	const titreDoublon = doublon(exos.map((e) => e.title));
	if (titreDoublon) throw new Error(`Titre d'exercice en double : ${titreDoublon}`);
	const sujetDoublon = doublon(plan.subjects.map((s) => s.title));
	if (sujetDoublon) throw new Error(`Titre de sujet en double : ${sujetDoublon}`);

	return {
		plan,
		subjects: plan.subjects.map((s) => ({
			label: s.label,
			title: s.title,
			exercises: s.exercises.map((e) => ({
				...e,
				statement: lireNonVide(join(dossier, 'md', `${e.key}.md`)),
				solution: lireNonVide(join(dossier, 'sol', `${e.key}.md`))
			}))
		}))
	};
}

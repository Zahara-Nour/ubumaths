/**
 * Lecture d'un dossier d'évaluation (data/evaluations/<nom>/)
 * ===========================================================
 *
 * Disposition du dossier :
 *  - plan.json : niveau, thème, durée, consigne, calculatrice, sujets et leurs exercices ;
 *  - md/<clé>.md : énoncé de chaque exercice (ubumark) ;
 *  - sol/<clé>.md : corrigé de chaque exercice ;
 *  - en/<clé>.md, sol-en/<clé>.md : leur traduction anglaise (obligatoire, comme les titres
 *    `title_en` et la consigne `description_en` du plan).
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

// Titre libre, sans guillemet droit : il passe dans un filtre `in` de PostgREST (creer.ts)
const titreSchema = z
	.string()
	.trim()
	.min(1)
	.max(200)
	.refine((t) => !t.includes('"'), 'guillemet droit interdit, utiliser « »');

// Lettre de sujet et clé d'exercice deviennent des noms de fichier et de dossier
const nomDeFichier = (max: number) =>
	z
		.string()
		.regex(new RegExp(`^[A-Za-z0-9_-]{1,${max}}$`), `lettres, chiffres, - ou _ (${max} au plus)`);

const exerciseSchema = z
	.object({
		key: nomDeFichier(40),
		title: titreSchema,
		title_en: titreSchema,
		category: z.enum(CATEGORIES),
		generic_functions: z.array(z.string().min(1).max(10)).max(20).optional()
	})
	.strict();

const subjectSchema = z
	.object({
		label: nomDeFichier(20),
		title: titreSchema,
		title_en: titreSchema,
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
		description_en: z.string().trim().min(1).max(1000),
		subjects: z.array(subjectSchema).min(1).max(10)
	})
	.strict();

export type EvaluationPlan = z.infer<typeof planSchema>;

export type EvaluationExercise = z.infer<typeof exerciseSchema> & {
	statement: string;
	solution: string;
	statement_en: string;
	solution_en: string;
};

export type EvaluationSubject = {
	label: string;
	title: string;
	title_en: string;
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
	const cheminPlan = join(dossier, 'plan.json');
	let brut: unknown;
	try {
		brut = JSON.parse(lireNonVide(cheminPlan));
	} catch (e) {
		if (e instanceof SyntaxError)
			throw new Error(`plan.json illisible (${cheminPlan}) : ${e.message}`);
		throw e;
	}
	const lu = planSchema.safeParse(brut);
	if (!lu.success) {
		const i = lu.error.issues[0];
		throw new Error(`plan.json refusé — ${i.path.join('.')} : ${i.message}`);
	}
	const plan = lu.data;

	const exos = plan.subjects.flatMap((s) => s.exercises);
	// Premier élément déjà vu, comparé à la casse près (macOS : A1.md et a1.md sont un même fichier)
	const doublon = (liste: string[]) => {
		const vus = liste.map((x) => x.toLowerCase());
		return liste.find((_, i) => vus.indexOf(vus[i]) !== i);
	};
	const cleDoublon = doublon(exos.map((e) => e.key));
	if (cleDoublon) throw new Error(`Clé d'exercice en double : ${cleDoublon}`);
	const titreDoublon = doublon(exos.map((e) => e.title));
	if (titreDoublon) throw new Error(`Titre d'exercice en double : ${titreDoublon}`);
	const sujetDoublon = doublon(plan.subjects.map((s) => s.title));
	if (sujetDoublon) throw new Error(`Titre de sujet en double : ${sujetDoublon}`);
	const lettreDoublon = doublon(plan.subjects.map((s) => s.label));
	if (lettreDoublon) throw new Error(`Lettre de sujet en double : ${lettreDoublon}`);

	return {
		plan,
		subjects: plan.subjects.map((s) => ({
			label: s.label,
			title: s.title,
			title_en: s.title_en,
			exercises: s.exercises.map((e) => ({
				...e,
				statement: lireNonVide(join(dossier, 'md', `${e.key}.md`)),
				solution: lireNonVide(join(dossier, 'sol', `${e.key}.md`)),
				statement_en: lireNonVide(join(dossier, 'en', `${e.key}.md`)),
				solution_en: lireNonVide(join(dossier, 'sol-en', `${e.key}.md`))
			}))
		}))
	};
}

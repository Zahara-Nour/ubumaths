/**
 * Choisir des modèles de questions dans une liste
 * ===============================================
 *
 * La liste légère de tous les modèles, brouillons compris (`GET
 * /api/teacher/template-options`, prof seulement), et sa recherche par mots,
 * faite sur place : mêmes règles que le catalogue (`searchableWords` : sans
 * accents, singulier et pluriel confondus, chaque mot au début d'un mot).
 */

import { z } from 'zod';
import { searchableWords, SEARCH_MIN_CHARACTERS } from '#lib/questions/catalogue-search.ts';
import { gradeLabel } from '#lib/questions/template-fact-sheet.ts';

// Types
const templateOptionSchema = z.object({
	id: z.string(),
	title: z.string(),
	grades: z.array(z.string()),
	level: z.number().nullable(),
	draft: z.boolean(),
	/** Carte de cours : l'élève s'évalue lui-même */
	courseCard: z.boolean().optional(),
	/** Notion ou sous-notion où le modèle est rangé */
	notion: z.string().nullable()
});

export const templateOptionsResponseSchema = z.object({ templates: z.array(templateOptionSchema) });

export type TemplateOption = z.infer<typeof templateOptionSchema>;

// Constantes
/** Résultats montrés au plus : au-delà, préciser la recherche */
export const TEMPLATE_RESULTS_LIMIT = 30;

// Variables
/** Mots cherchés de chaque modèle, calculés une fois par liste reçue */
const words = new WeakMap<TemplateOption, string>();

// Functions
/** « 1ère Spé · niveau 2 · Second degré » */
export function templateOptionDetail(option: TemplateOption): string {
	return [
		option.grades.map(gradeLabel).join(', '),
		option.level === null ? '' : `niveau ${option.level}`,
		option.notion ?? ''
	]
		.filter(Boolean)
		.join(' · ');
}

function wordsOf(option: TemplateOption): string {
	let found = words.get(option);
	if (found === undefined) {
		found = searchableWords(
			[option.title, option.notion ?? '', ...option.grades.map(gradeLabel)].join(' ')
		);
		words.set(option, found);
	}
	return found;
}

/** Les modèles qui ont tous les mots cherchés ; `null` si la recherche est trop courte. */
export function searchTemplateOptions(
	options: readonly TemplateOption[],
	query: string
): TemplateOption[] | null {
	const wanted = searchableWords(query);
	if (wanted.trim().length < SEARCH_MIN_CHARACTERS) return null;
	const wantedWords = wanted.trim().split(' ');
	return options.filter((option) => {
		const text = wordsOf(option);
		return wantedWords.every((word) => text.includes(` ${word}`));
	});
}

/** @throws si la liste ne se lit pas */
export async function fetchTemplateOptions(): Promise<TemplateOption[]> {
	const response = await fetch('/api/teacher/template-options');
	if (!response.ok) throw new Error(`Modèles illisibles (${response.status})`);
	return templateOptionsResponseSchema.parse(await response.json()).templates;
}

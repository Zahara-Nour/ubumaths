/**
 * Sujets d'examen (ADR 0058) : listes fermées et texte affiché.
 *
 * Sans import : partagé entre le serveur et la page.
 * Le texte de la source d'un exercice est ÉCRIT PAR LA BASE (`exam_paper_label`,
 * trigger `exercises_exam_source`) ; ici, seulement l'aperçu de l'éditeur.
 */

/** Précision d'un sujet, en plus du centre (contrainte `exam_papers_variant_valid`). */
export const EXAM_PAPER_VARIANTS = [
	{ value: 'secours', label: 'secours' },
	{ value: 'groupe-1', label: 'groupe 1' },
	{ value: 'groupe-2', label: 'groupe 2' },
	{ value: 'devoile', label: 'sujet dévoilé' },
	{ value: 'sujet-zero', label: 'sujet zéro' }
] as const;

export type ExamPaperVariant = (typeof EXAM_PAPER_VARIANTS)[number]['value'];

export const EXAM_PAPER_VARIANT_VALUES = EXAM_PAPER_VARIANTS.map((v) => v.value) as [
	ExamPaperVariant,
	...ExamPaperVariant[]
];

export const EXAM_PAPER_MONTHS = [
	'janvier',
	'février',
	'mars',
	'avril',
	'mai',
	'juin',
	'juillet',
	'août',
	'septembre',
	'octobre',
	'novembre',
	'décembre'
] as const;

/** Jours d'épreuve possibles (contrainte `exam_papers_day_range`). */
export const EXAM_PAPER_DAYS = [1, 2, 3] as const;

export const EXAM_PAPER_YEAR_MIN = 2000;
export const EXAM_PAPER_YEAR_MAX = 2100;
export const EXAM_PAPER_CENTRE_MAX = 60;
export const EXAM_EXERCISE_NUMBER_MAX = 20;

/** Un sujet tel que l'éditeur le montre ; `label` vient de la base. */
export interface ExamPaperOption {
	id: string;
	year: number;
	month: number;
	centre: string | null;
	label: string;
}

/** Texte de la source d'un exercice de ce sujet (aperçu du texte écrit par la base). */
export function examSourceText(paperLabel: string, exerciseNumber: number): string {
	return `${paperLabel} · exercice ${exerciseNumber}`;
}

/** Centres déjà saisis, sans doublon de casse, dans l'ordre alphabétique. */
export function knownCentres(papers: readonly ExamPaperOption[]): string[] {
	const byKey = new Map<string, string>();
	for (const p of papers) {
		if (p.centre && !byKey.has(p.centre.toLowerCase())) byKey.set(p.centre.toLowerCase(), p.centre);
	}
	return [...byKey.values()].sort((a, b) => a.localeCompare(b, 'fr'));
}

/** Du plus récent au plus ancien : année, puis mois (septembre après juin), puis nom. */
export function sortPapers(papers: readonly ExamPaperOption[]): ExamPaperOption[] {
	return [...papers].sort(
		(a, b) => b.year - a.year || a.month - b.month || a.label.localeCompare(b.label, 'fr')
	);
}

/** Années des sujets, la plus récente d'abord. */
export function paperYears(papers: readonly ExamPaperOption[]): number[] {
	return [...new Set(papers.map((p) => p.year))].sort((a, b) => b - a);
}

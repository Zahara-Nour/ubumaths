/**
 * Filtres de la banque d'exercices (ADR 0058 point 9, chantier annales-bac, PR 5).
 *
 * Les mêmes pour la bibliothèque du prof et le sélecteur d'une fiche, gardés dans
 * l'adresse. Une valeur invalide (inconnue, UUID faux) est IGNORÉE : la page
 * s'affiche sans ce filtre, jamais d'erreur (comportements validés le 2026-12-21).
 *
 * Le tri se fait en base (`search_exercise_bank`) ; ce module lit et écrit l'adresse.
 */
import {
	EXERCISE_CATEGORY_VALUES,
	EXERCISE_FORMAT_VALUES,
	fromFormerCategory,
	type ExerciseCategory,
	type ExerciseFormat
} from '#lib/exercises/categories.ts';
import { isGradeCode, type GradeCode } from '#lib/types/grades.ts';
import { indexNodes, nodePathLabel, type TreeNode } from '#lib/questions/classification-tree.ts';

// ============================================================================
// Types
// ============================================================================

/** Niveau choisi : un code, ou `none` (exercices sans aucun niveau). */
export type ExerciseLevelFilter = GradeCode | 'none';
/** Type de source choisi : son identifiant, ou `none` (sans source). */
export type ExerciseSourceFilter = string | 'none';
export type ExerciseCorrectionFilter = 'with' | 'without';

export interface ExerciseFilterState {
	search: string;
	category: ExerciseCategory | null;
	format: ExerciseFormat | null;
	tags: string[];
	nodeIds: string[];
	themeIds: string[];
	level: ExerciseLevelFilter | null;
	newOnly: boolean;
	sourceType: ExerciseSourceFilter | null;
	year: number | null;
	centre: string;
	correction: ExerciseCorrectionFilter | null;
	unranked: boolean;
	/** Classe : cache ce qui lui est déjà donné (« Pas encore donné à… »). */
	notGivenTo: string | null;
}

/** Un groupe de thèmes et ses thèmes non archivés, dans leur ordre. */
export interface ThemeFilterGroup {
	id: string;
	name: string;
	themes: { id: string; name: string }[];
}

/** Un sujet d'examen, pour proposer années et centres d'un type de source. */
export interface ExamPaperFilterItem {
	sourceTypeId: string;
	year: number;
	centre: string | null;
}

/** Ce que le panneau de filtres propose (listes de référence, sans donnée personnelle). */
export interface ExerciseFilterOptions {
	nodes: TreeNode[];
	themeGroups: ThemeFilterGroup[];
	sourceTypes: { id: string; name: string }[];
	examPapers: ExamPaperFilterItem[];
	/** Classes actives du prof, pour « Pas encore donné à… » */
	classes: { id: string; name: string }[];
}

// ============================================================================
// Constantes
// ============================================================================

/** Noms des paramètres d'adresse. `non_rangees` existait avant la PR 5. */
export const FILTER_PARAMS = {
	search: 'search',
	category: 'category',
	format: 'format',
	tags: 'tags',
	nodeIds: 'nodes',
	themeIds: 'themes',
	level: 'level',
	newOnly: 'new_only',
	sourceType: 'source',
	year: 'year',
	centre: 'centre',
	correction: 'correction',
	unranked: 'non_rangees',
	notGivenTo: 'not_given_to'
} as const;

const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const MAX_IDS = 20;
const MAX_TAGS = 20;
const MAX_TEXT = 200;
const MAX_CENTRE = 100;
const MIN_YEAR = 1900;
const MAX_YEAR = 2100;

export const EMPTY_EXERCISE_FILTERS: ExerciseFilterState = {
	search: '',
	category: null,
	format: null,
	tags: [],
	nodeIds: [],
	themeIds: [],
	level: null,
	newOnly: false,
	sourceType: null,
	year: null,
	centre: '',
	correction: null,
	unranked: false,
	notGivenTo: null
};

// ============================================================================
// Functions
// ============================================================================

export function isUuid(value: string): boolean {
	return UUID_RE.test(value);
}

/** Texte d'un paramètre, sans le caractère nul : Postgres le refuse (22P05), d'où un 500. */
function text(params: URLSearchParams, name: string): string {
	return (params.get(name) ?? '').replaceAll('\0', '');
}

function list(params: URLSearchParams, name: string): string[] {
	return text(params, name)
		.split(',')
		.map((s) => s.trim())
		.filter(Boolean);
}

function uuidList(params: URLSearchParams, name: string): string[] {
	return [...new Set(list(params, name).filter(isUuid))].slice(0, MAX_IDS);
}

function parseLevel(params: URLSearchParams): ExerciseLevelFilter | null {
	const raw = params.get(FILTER_PARAMS.level);
	if (raw === 'none' || isGradeCode(raw)) return raw;
	// Ancienne adresse : `grades=2,1_SPE` → le premier niveau connu
	return list(params, 'grades').find(isGradeCode) ?? null;
}

function parseYear(raw: string | null): number | null {
	if (raw === null || !/^\d{4}$/.test(raw)) return null;
	const year = Number(raw);
	return year >= MIN_YEAR && year <= MAX_YEAR ? year : null;
}

/** Lit les filtres de l'adresse ; toute valeur invalide est ignorée. */
export function parseExerciseFilters(params: URLSearchParams): ExerciseFilterState {
	const categoryRaw = params.get(FILTER_PARAMS.category);
	const category = categoryRaw === null ? null : fromFormerCategory(categoryRaw);
	const format = params.get(FILTER_PARAMS.format);
	const source = params.get(FILTER_PARAMS.sourceType);
	const correction = params.get(FILTER_PARAMS.correction);
	const notGivenTo = params.get(FILTER_PARAMS.notGivenTo);
	const level = parseLevel(params);
	const sourceType = source === 'none' || (source !== null && isUuid(source)) ? source : null;
	const examType = sourceType !== null && sourceType !== 'none';
	return {
		search: text(params, FILTER_PARAMS.search).trim().slice(0, MAX_TEXT),
		category: EXERCISE_CATEGORY_VALUES.find((value) => value === category) ?? null,
		format: EXERCISE_FORMAT_VALUES.find((value) => value === format) ?? null,
		tags: [...new Set(list(params, FILTER_PARAMS.tags).map((tag) => tag.slice(0, MAX_TEXT)))].slice(
			0,
			MAX_TAGS
		),
		nodeIds: uuidList(params, FILTER_PARAMS.nodeIds),
		themeIds: uuidList(params, FILTER_PARAMS.themeIds),
		level,
		// « Nouveau à ce niveau » n'a de sens qu'avec un vrai niveau
		newOnly: level !== null && level !== 'none' && params.get(FILTER_PARAMS.newOnly) === '1',
		sourceType,
		// Année et centre d'un sujet d'examen : seulement sous un type de source choisi
		year: examType ? parseYear(params.get(FILTER_PARAMS.year)) : null,
		centre: examType ? text(params, FILTER_PARAMS.centre).trim().slice(0, MAX_CENTRE) : '',
		correction: correction === 'with' || correction === 'without' ? correction : null,
		unranked: params.get(FILTER_PARAMS.unranked) === '1',
		notGivenTo: notGivenTo !== null && isUuid(notGivenTo) ? notGivenTo.toLowerCase() : null
	};
}

/** Écrit les filtres actifs dans `params` (les autres paramètres restent). */
export function writeExerciseFilters(params: URLSearchParams, state: ExerciseFilterState): void {
	for (const name of [...Object.values(FILTER_PARAMS), 'grades']) params.delete(name);
	const set = (name: string, value: string | null | false) => {
		if (value) params.set(name, value);
	};
	set(FILTER_PARAMS.search, state.search.trim());
	set(FILTER_PARAMS.category, state.category);
	set(FILTER_PARAMS.format, state.format);
	set(FILTER_PARAMS.tags, state.tags.join(','));
	set(FILTER_PARAMS.nodeIds, state.nodeIds.join(','));
	set(FILTER_PARAMS.themeIds, state.themeIds.join(','));
	set(FILTER_PARAMS.level, state.level);
	set(
		FILTER_PARAMS.newOnly,
		state.newOnly && state.level !== null && state.level !== 'none' && '1'
	);
	set(FILTER_PARAMS.sourceType, state.sourceType);
	set(FILTER_PARAMS.year, state.year === null ? null : String(state.year));
	set(FILTER_PARAMS.centre, state.centre.trim());
	set(FILTER_PARAMS.correction, state.correction);
	set(FILTER_PARAMS.unranked, state.unranked && '1');
	set(FILTER_PARAMS.notGivenTo, state.notGivenTo);
}

/**
 * Retire une classe absente de la liste proposée (inconnue, inactive) : la base l'ignore
 * déjà, le panneau ne doit pas annoncer un filtre qu'il ne montre pas.
 */
export function withKnownClass(
	state: ExerciseFilterState,
	classes: ExerciseFilterOptions['classes']
): ExerciseFilterState {
	if (state.notGivenTo === null || classes.some((c) => c.id === state.notGivenTo)) return state;
	return { ...state, notGivenTo: null };
}

/** Au moins un filtre actif (hors recherche par mots). */
export function hasActiveExerciseFilters(state: ExerciseFilterState): boolean {
	const params = new URLSearchParams();
	writeExerciseFilters(params, { ...state, search: '' });
	return params.size > 0;
}

/** Années des sujets d'un type de source, de la plus récente à la plus ancienne. */
export function examYearsOf(
	papers: readonly ExamPaperFilterItem[],
	sourceTypeId: string
): number[] {
	const years = new Set(papers.filter((p) => p.sourceTypeId === sourceTypeId).map((p) => p.year));
	return [...years].sort((a, b) => b - a);
}

/** Centres des sujets d'un type de source (et d'une année si elle est choisie), sans doublon de casse. */
export function examCentresOf(
	papers: readonly ExamPaperFilterItem[],
	sourceTypeId: string,
	year: number | null
): string[] {
	const byKey = new Map<string, string>();
	for (const paper of papers) {
		if (paper.sourceTypeId !== sourceTypeId || paper.centre === null) continue;
		if (year !== null && paper.year !== year) continue;
		const key = paper.centre.toLocaleLowerCase('fr');
		if (!byKey.has(key)) byKey.set(key, paper.centre);
	}
	return [...byKey.values()].sort((a, b) => a.localeCompare(b, 'fr'));
}

/** Un nœud proposé par la recherche, avec son chemin « Branche › Notion › Sous-notion ». */
export interface NodeSuggestion {
	id: string;
	path: string;
}

/** Minuscules, sans accents (comme `search_fold` en base). */
function fold(text: string): string {
	return text
		.normalize('NFD')
		.replace(/[\u0300-\u036f]/g, '')
		.toLowerCase()
		.replaceAll('œ', 'oe')
		.replaceAll('æ', 'ae');
}

/**
 * Nœuds dont le nom contient tous les mots tapés (sans accents ni majuscules),
 * avec leur chemin ; les noms qui commencent par le texte d'abord.
 */
export function searchNodes(nodes: readonly TreeNode[], query: string, max = 12): NodeSuggestion[] {
	const words = fold(query).split(/\s+/).filter(Boolean);
	if (words.length === 0) return [];
	const byId = indexNodes(nodes);
	const whole = words.join(' ');
	return nodes
		.filter((node) => {
			const name = fold(node.name);
			return words.every((word) => name.includes(word));
		})
		.map((node) => ({
			id: node.id,
			path: nodePathLabel(node.id, byId) ?? node.name,
			starts: fold(node.name).startsWith(whole)
		}))
		.sort((a, b) => Number(b.starts) - Number(a.starts) || a.path.localeCompare(b.path, 'fr'))
		.slice(0, max)
		.map(({ id, path }) => ({ id, path }));
}

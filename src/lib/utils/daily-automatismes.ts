/**
 * « Automatismes du jour » dans l'encadré « Aujourd'hui »
 * ======================================================
 *
 * Une petite série quotidienne tirée des automatismes officiels du niveau de
 * l'élève, pour s'entraîner à l'exercice d'automatismes de l'épreuve anticipée.
 * Fonction pure : la lecture en base vit dans `#lib/server/student-today.ts`.
 *
 * Règles validées par David le 2026-12-15 et le 2026-12-16 (chantier
 * `aujourd-hui`, PR 2, journal `docs/wip/aujourd-hui-progress.md`) :
 * - 1re seulement (générale, spécialité, technologique) (Q4a) ;
 * - tous les automatismes du niveau, vus en classe ou non (Q4b) ;
 * - 5 questions (Q9), au hasard, une par point, 5 points différents (Q10) ;
 * - en Saisie (Q11) ; les mêmes toute la journée (graine du jour) ;
 * - la ligne quitte l'encadré une fois la série faite (Q12).
 */

import { createRandomSource, randomIndex, shuffled } from '#lib/utils/random.ts';
import { MAX_QUESTION_SEED } from '#lib/questions/series-draw.ts';
import { DEFAULT_QUESTION_DELAY_SECONDS } from '#lib/questions/series-items.ts';
import { buildSeriesLink, type SeriesItem } from '#lib/validation/series.ts';
import { FROM_PARAM, FROM_STUDENT_WORK } from '#lib/navigation/return-links.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Un modèle publié rattaché à un point ⚡ automatisme du niveau. */
export interface AutomatismeCandidate {
	pointId: string;
	templateId: string;
}

export interface DailyAutomatismesInput {
	studentId: string;
	/** Jour civil à Paris, `YYYY-MM-DD`. */
	today: string;
	candidates: readonly AutomatismeCandidate[];
	/** Modèles auxquels l'élève a déjà répondu aujourd'hui (jour de Paris). */
	answeredToday: ReadonlySet<string>;
}

// ============================================================================
// CONSTANTS
// ============================================================================

/** Niveaux qui ont la ligne « Automatismes du jour » (Q4a : la 1re seulement). */
export const AUTOMATISMES_GRADES: readonly string[] = ['1_GEN', '1_SPE', '1_TECHNO'];

/** Nombre de questions de la série du jour (Q9). */
export const DAILY_AUTOMATISMES_COUNT = 5;

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Le niveau d'automatismes de l'élève d'après les niveaux de ses classes :
 * le premier niveau de 1re (ordre alphabétique, pour rester le même d'un jour
 * à l'autre), `null` s'il n'est dans aucune classe de 1re.
 */
export function automatismesGradeOf(classGrades: readonly (string | null)[]): string | null {
	const grades = classGrades
		.filter((grade): grade is string => grade !== null && AUTOMATISMES_GRADES.includes(grade))
		.sort();
	return grades[0] ?? null;
}

/**
 * Graine du jour d'un élève (FNV-1a 32 bits de « élève:jour »), dans
 * [0, MAX_QUESTION_SEED] : la même toute la journée, une autre le lendemain.
 */
export function dailySeed(studentId: string, today: string): number {
	let hash = 0x811c9dc5;
	for (const char of `${studentId}:${today}`) {
		hash ^= char.charCodeAt(0);
		hash = Math.imul(hash, 0x01000193) >>> 0;
	}
	return hash % (MAX_QUESTION_SEED + 1);
}

/**
 * Les modèles du jour : `count` points différents au hasard (graine du jour),
 * un modèle au hasard dans chacun. Candidats rangés d'abord : le tirage ne
 * dépend pas de l'ordre de lecture en base.
 */
export function pickDailyTemplates(
	candidates: readonly AutomatismeCandidate[],
	seed: number,
	count: number = DAILY_AUTOMATISMES_COUNT
): string[] {
	const templatesByPoint = new Map<string, Set<string>>();
	for (const { pointId, templateId } of candidates) {
		const templates = templatesByPoint.get(pointId) ?? new Set<string>();
		templates.add(templateId);
		templatesByPoint.set(pointId, templates);
	}
	const random = createRandomSource(seed);
	const points = shuffled([...templatesByPoint.keys()].sort(), random);
	const picked: string[] = [];
	for (const pointId of points) {
		if (picked.length >= count) break;
		const templates = [...(templatesByPoint.get(pointId) ?? [])]
			.filter((templateId) => !picked.includes(templateId))
			.sort();
		if (templates.length === 0) continue;
		picked.push(templates[randomIndex(templates.length, random)]);
	}
	return picked;
}

/** Lien de la série du jour : Saisie, graine du jour, retour à « Mon travail ». */
export function dailyAutomatismesHref(templateIds: readonly string[], seed: number): string {
	const items: SeriesItem[] = templateIds.map((templateId) => ({
		templateId,
		quantity: 1,
		delay: DEFAULT_QUESTION_DELAY_SECONDS
	}));
	const link = buildSeriesLink('', items, { mode: 'typing', seed });
	return `${link}&${FROM_PARAM}=${FROM_STUDENT_WORK}`;
}

/**
 * Lien de la ligne « Automatismes du jour », ou `null` : aucun modèle, ou
 * série du jour faite (chaque modèle a une réponse aujourd'hui).
 */
export function dailyAutomatismesLine(input: DailyAutomatismesInput): string | null {
	const seed = dailySeed(input.studentId, input.today);
	const templateIds = pickDailyTemplates(input.candidates, seed);
	if (templateIds.length === 0) return null;
	if (templateIds.every((templateId) => input.answeredToday.has(templateId))) return null;
	return dailyAutomatismesHref(templateIds, seed);
}

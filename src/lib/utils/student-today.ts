/**
 * « Aujourd'hui » dans « Mon travail »
 * ====================================
 *
 * Ce que l'élève a à faire maintenant, tiré de « Mon travail » déjà rangé en
 * sections (`getStudentWorkInbox`), du calendrier de ses classes et de ses
 * révisions. Fonction pure : la lecture en base vit dans
 * `#lib/server/student-today.ts`.
 *
 * Règles validées par David le 2026-12-15 (chantier `aujourd-hui`, journal
 * `docs/wip/aujourd-hui-progress.md`) :
 * - travail en retard d'abord, puis dû au plus tard au prochain cours de SA
 *   classe ; sans classe ou sans emploi du temps : dû aujourd'hui ou demain (Q2) ;
 * - ligne des révisions seulement s'il y a des cartes à revoir, sans nombre (Q3, D54) ;
 * - rien d'urgent : le travail suivant (Q6) ;
 * - toutes les classes en vacances : seulement les révisions et les
 *   automatismes (comportement 5) ;
 * - PR 2 : ligne « Automatismes du jour » (élèves de 1re), règle dans
 *   `#lib/utils/daily-automatismes.ts`.
 */

import type { StudentWorkInbox, WorkItem } from '#lib/types/student-inbox.ts';
import { parseIsoDate, toIsoDate } from '#lib/utils/class-sessions.ts';

// ============================================================================
// TYPES
// ============================================================================

/**
 * Le calendrier d'une classe de l'élève, vu d'aujourd'hui. Une classe dont le
 * calendrier est illisible n'est PAS dans la table : son travail est urgent
 * aujourd'hui ou demain, et elle ne compte pas pour les vacances (une panne
 * retire des lignes, n'en ajoute jamais).
 */
export interface ClassCalendarToday {
	/**
	 * Premier jour de cours STRICTEMENT après aujourd'hui, vacances retirées.
	 * `null` : aucun (pas d'emploi du temps, fin de l'année) → urgent = demain au plus.
	 */
	nextSession: string | null;
	/** Aujourd'hui tombe dans des vacances de l'école de la classe. */
	onHoliday: boolean;
}

export interface TodayInput {
	inbox: StudentWorkInbox;
	/** Jour civil à Paris, `YYYY-MM-DD`. */
	today: string;
	/** Par id de classe active de l'élève dont le calendrier a pu être lu. */
	calendars: ReadonlyMap<string, ClassCalendarToday>;
	/** Au moins une carte à revoir ; `null` : révisions illisibles (panne). */
	hasCardsToReview: boolean | null;
	/**
	 * Lien de la série « Automatismes du jour » ; absent ou `null` : pas de ligne
	 * (hors 1re, aucun modèle, série du jour faite, panne).
	 */
	automatismesHref?: string | null;
}

export interface TodayLine {
	item: WorkItem;
	/** Échéance passée : affichée « En retard », en premier. */
	late: boolean;
}

export interface TodayView {
	/** `holidays` : toutes les classes de l'élève sont en vacances aujourd'hui. */
	mode: 'school' | 'holidays';
	/** Au plus {@link TODAY_MAX_ITEMS} lignes. */
	items: TodayLine[];
	/** Travaux urgents qui ne tiennent pas dans l'encadré. */
	hiddenCount: number;
	showReview: boolean;
	/** Rien d'urgent : le travail suivant à proposer, s'il y en a un. */
	nextUp: WorkItem | null;
	/** Lien de la ligne « Automatismes du jour », `null` : pas de ligne. */
	automatismesHref: string | null;
}

// ============================================================================
// CONSTANTS
// ============================================================================

/** L'encadré reste court : 3 travaux, puis « et N autres ». */
export const TODAY_MAX_ITEMS = 3;

const MS_PER_DAY = 86_400_000;

/** Jour civil des élèves (comme `srs/fsrs.ts`). */
const PARIS_DAY = new Intl.DateTimeFormat('en-CA', {
	timeZone: 'Europe/Paris',
	year: 'numeric',
	month: '2-digit',
	day: '2-digit'
});

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Jour civil à Paris d'un instant, `YYYY-MM-DD`. */
export function parisDate(instant: Date): string {
	return PARIS_DAY.format(instant);
}

/**
 * Jour d'échéance d'un travail. Un travail du cahier ou une série donnée porte une date,
 * stockée en fin de journée UTC (`homeworkDueAt`) : on garde cette date telle
 * quelle, l'heure de Paris la ferait glisser au lendemain. Une affectation
 * porte un vrai instant : on le lit à Paris.
 */
export function dueDateOf(item: WorkItem): string | null {
	if (item.dueAt === null) return null;
	if (item.source === 'homework' || item.source === 'series') return item.dueAt.slice(0, 10);
	const instant = new Date(item.dueAt);
	return Number.isNaN(instant.getTime()) ? null : parisDate(instant);
}

/** Le lendemain d'une date `YYYY-MM-DD` (la date même si illisible). */
function nextDay(date: string): string {
	const timestamp = parseIsoDate(date);
	return timestamp === null ? date : toIsoDate(timestamp + MS_PER_DAY);
}

/**
 * Dernier jour d'échéance qui rend un travail urgent : le prochain cours de sa
 * classe, sinon demain (Q2).
 */
function urgentUntil(item: WorkItem, input: TodayInput): string {
	const calendar = item.classId === null ? undefined : input.calendars.get(item.classId);
	return calendar?.nextSession ?? nextDay(input.today);
}

function allClassesOnHoliday(calendars: ReadonlyMap<string, ClassCalendarToday>): boolean {
	if (calendars.size === 0) return false;
	for (const calendar of calendars.values()) {
		if (!calendar.onHoliday) return false;
	}
	return true;
}

/** Ce que montre l'encadré « Aujourd'hui ». */
export function buildToday(input: TodayInput): TodayView {
	const showReview = input.hasCardsToReview === true;
	const automatismesHref = input.automatismesHref ?? null;

	if (allClassesOnHoliday(input.calendars)) {
		return {
			mode: 'holidays',
			items: [],
			hiddenCount: 0,
			showReview,
			nextUp: null,
			automatismesHref
		};
	}

	const { inbox } = input;
	const late: TodayLine[] = inbox.late
		.filter((item) => item.status === 'todo')
		.map((item) => ({ item, late: true }));

	// Échéance d'hier encore rangée « cette semaine » (l'heure qui suit minuit à
	// Paris, les sections comptent en UTC) : en retard ici aussi.
	const upcoming = [...inbox.thisWeek, ...inbox.later].filter((item) => item.status === 'todo');
	const dueSoon: TodayLine[] = [];
	for (const item of upcoming) {
		const due = dueDateOf(item);
		if (due === null || due > urgentUntil(item, input)) continue;
		if (due < input.today) late.push({ item, late: true });
		else dueSoon.push({ item, late: false });
	}

	const urgent = [...late, ...dueSoon];
	const nextUp =
		urgent.length > 0
			? null
			: ([...upcoming, ...inbox.noDeadline].find((item) => item.status === 'todo') ?? null);

	return {
		mode: 'school',
		items: urgent.slice(0, TODAY_MAX_ITEMS),
		hiddenCount: Math.max(0, urgent.length - TODAY_MAX_ITEMS),
		showReview,
		nextUp,
		automatismesHref
	};
}

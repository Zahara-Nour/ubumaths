/**
 * « Aujourd'hui » dans « Mon travail » (chantier aujourd-hui, PR 1)
 * Règles validées par David le 2026-12-15 : journal docs/wip/aujourd-hui-progress.md.
 */

import { describe, expect, it } from 'vitest';
import type { StudentWorkInbox, WorkItem } from '#lib/types/student-inbox.ts';
import {
	buildToday,
	dueDateOf,
	TODAY_MAX_ITEMS,
	type ClassCalendarToday
} from '#lib/utils/student-today.ts';

// Mercredi 16 décembre 2026 ; la 4e B a cours le lundi et le jeudi.
const TODAY = '2026-12-16';
const CLASS_B = 'classe-b';
const CLASS_SANS_EDT = 'classe-sans-edt';

function item(overrides: Partial<WorkItem>): WorkItem {
	return {
		source: 'homework',
		itemId: overrides.itemId ?? 'travail',
		assignmentId: overrides.itemId ?? 'travail',
		title: 'Exercices 3 et 4 p. 52',
		classId: CLASS_B,
		className: '4e B',
		via: 'class',
		dueAt: null,
		status: 'todo',
		viewed: false,
		doneAt: null,
		href: '',
		assignedAt: '2026-12-14T00:00:00.000Z',
		...overrides
	};
}

function homeworkDue(date: string): string {
	return `${date}T23:59:59.999Z`;
}

function inbox(overrides: Partial<StudentWorkInbox> = {}): StudentWorkInbox {
	return { late: [], thisWeek: [], later: [], noDeadline: [], doneRecently: [], ...overrides };
}

const calendrierB: ClassCalendarToday = {
	nextSession: '2026-12-17',
	onHoliday: false
};

function calendars(
	entries: [string, ClassCalendarToday][] = [[CLASS_B, calendrierB]]
): Map<string, ClassCalendarToday> {
	return new Map(entries);
}

describe('dueDateOf', () => {
	it("prend le jour d'échéance d'un travail du cahier tel quel (fin de journée UTC)", () => {
		expect(dueDateOf(item({ dueAt: homeworkDue('2026-12-17') }))).toBe('2026-12-17');
	});

	it("lit l'échéance d'une affectation à l'heure de Paris", () => {
		// 23 h 30 à Paris le 17, déjà le 17 à 22 h 30 UTC
		expect(dueDateOf(item({ source: 'worksheet', dueAt: '2026-12-17T22:30:00.000Z' }))).toBe(
			'2026-12-17'
		);
		// 0 h 30 à Paris le 18 = 23 h 30 UTC le 17
		expect(dueDateOf(item({ source: 'worksheet', dueAt: '2026-12-17T23:30:00.000Z' }))).toBe(
			'2026-12-18'
		);
	});

	it("lit l'échéance d'une affectation à l'heure d'été de Paris (UTC+2)", () => {
		// 0 h 30 à Paris le 2 juillet = 22 h 30 UTC le 1er
		expect(dueDateOf(item({ source: 'worksheet', dueAt: '2026-07-01T22:30:00.000Z' }))).toBe(
			'2026-07-02'
		);
	});

	it('rend null sans échéance', () => {
		expect(dueDateOf(item({ dueAt: null }))).toBeNull();
	});
});

describe('buildToday — dû au prochain cours', () => {
	it('met le travail dû au prochain cours de la classe', () => {
		const pourJeudi = item({ itemId: 'jeudi', dueAt: homeworkDue('2026-12-17') });
		const pourLundi = item({ itemId: 'lundi', dueAt: homeworkDue('2026-12-21') });
		const view = buildToday({
			inbox: inbox({ thisWeek: [pourJeudi, pourLundi] }),
			today: TODAY,
			calendars: calendars(),
			hasCardsToReview: false
		});
		expect(view.mode).toBe('school');
		expect(view.items.map((line) => line.item.itemId)).toEqual(['jeudi']);
		expect(view.items[0].late).toBe(false);
	});

	it("garde le travail dû aujourd'hui", () => {
		const view = buildToday({
			inbox: inbox({ thisWeek: [item({ itemId: 'auj', dueAt: homeworkDue(TODAY) })] }),
			today: TODAY,
			calendars: calendars(),
			hasCardsToReview: false
		});
		expect(view.items.map((line) => line.item.itemId)).toEqual(['auj']);
	});

	it('met le travail en retard en premier, marqué en retard', () => {
		const enRetard = item({ itemId: 'retard', dueAt: homeworkDue('2026-12-14') });
		const pourJeudi = item({ itemId: 'jeudi', dueAt: homeworkDue('2026-12-17') });
		const view = buildToday({
			inbox: inbox({ late: [enRetard], thisWeek: [pourJeudi] }),
			today: TODAY,
			calendars: calendars(),
			hasCardsToReview: false
		});
		expect(view.items.map((line) => [line.item.itemId, line.late])).toEqual([
			['retard', true],
			['jeudi', false]
		]);
	});

	it("travail d'hier encore rangé « cette semaine » : en retard, en premier", () => {
		const hier = item({ itemId: 'hier', dueAt: homeworkDue('2026-12-15') });
		const jeudi = item({ itemId: 'jeudi', dueAt: homeworkDue('2026-12-17') });
		const view = buildToday({
			inbox: inbox({ thisWeek: [jeudi, hier] }),
			today: TODAY,
			calendars: calendars(),
			hasCardsToReview: false
		});
		expect(view.items.map((line) => [line.item.itemId, line.late])).toEqual([
			['hier', true],
			['jeudi', false]
		]);
	});

	it("suit le prochain cours de CHAQUE classe de l'élève", () => {
		const option: ClassCalendarToday = {
			nextSession: '2026-12-18',
			onHoliday: false
		};
		const pourVendrediOption = item({
			itemId: 'option',
			classId: 'option',
			dueAt: homeworkDue('2026-12-18')
		});
		const pourVendrediB = item({ itemId: 'b-vendredi', dueAt: homeworkDue('2026-12-18') });
		const view = buildToday({
			inbox: inbox({ thisWeek: [pourVendrediB, pourVendrediOption] }),
			today: TODAY,
			calendars: calendars([
				[CLASS_B, calendrierB],
				['option', option]
			]),
			hasCardsToReview: false
		});
		// La 4e B a cours jeudi : son travail de vendredi attend ; l'option a cours vendredi.
		expect(view.items.map((line) => line.item.itemId)).toEqual(['option']);
	});

	it("classe sans emploi du temps : dû aujourd'hui ou demain (Q2)", () => {
		const demain = item({
			itemId: 'demain',
			classId: CLASS_SANS_EDT,
			dueAt: homeworkDue('2026-12-17')
		});
		const vendredi = item({
			itemId: 'vendredi',
			classId: CLASS_SANS_EDT,
			dueAt: homeworkDue('2026-12-18')
		});
		const view = buildToday({
			inbox: inbox({ thisWeek: [demain, vendredi] }),
			today: TODAY,
			calendars: calendars([[CLASS_SANS_EDT, { nextSession: null, onHoliday: false }]]),
			hasCardsToReview: false
		});
		expect(view.items.map((line) => line.item.itemId)).toEqual(['demain']);
	});

	it("travail donné à l'élève seul (sans classe) : aujourd'hui ou demain", () => {
		const view = buildToday({
			inbox: inbox({
				thisWeek: [
					item({
						itemId: 'seul',
						source: 'worksheet',
						classId: null,
						via: 'direct',
						dueAt: '2026-12-17T16:00:00.000Z'
					})
				]
			}),
			today: TODAY,
			calendars: calendars(),
			hasCardsToReview: false
		});
		expect(view.items.map((line) => line.item.itemId)).toEqual(['seul']);
	});

	it("plus de cours cette année : aujourd'hui ou demain", () => {
		const view = buildToday({
			inbox: inbox({ thisWeek: [item({ itemId: 'demain', dueAt: homeworkDue('2026-12-17') })] }),
			today: TODAY,
			calendars: calendars([[CLASS_B, { nextSession: null, onHoliday: false }]]),
			hasCardsToReview: false
		});
		expect(view.items.map((line) => line.item.itemId)).toEqual(['demain']);
	});

	it(`montre ${TODAY_MAX_ITEMS} lignes au plus et compte le reste`, () => {
		const retards = ['a', 'b', 'c', 'd', 'e'].map((id) =>
			item({ itemId: id, dueAt: homeworkDue('2026-12-14') })
		);
		const view = buildToday({
			inbox: inbox({ late: retards }),
			today: TODAY,
			calendars: calendars(),
			hasCardsToReview: false
		});
		expect(view.items).toHaveLength(TODAY_MAX_ITEMS);
		expect(view.hiddenCount).toBe(5 - TODAY_MAX_ITEMS);
	});

	it("n'y met jamais un travail fait ni un travail sans échéance", () => {
		const view = buildToday({
			inbox: inbox({
				noDeadline: [item({ itemId: 'sans' })],
				doneRecently: [
					item({
						itemId: 'fait',
						status: 'done',
						doneAt: '2026-12-15T10:00:00.000Z',
						dueAt: homeworkDue('2026-12-17')
					})
				]
			}),
			today: TODAY,
			calendars: calendars(),
			hasCardsToReview: false
		});
		expect(view.items).toEqual([]);
	});
});

describe('buildToday — révisions (Q3)', () => {
	it("montre la ligne des révisions s'il y a des cartes à revoir", () => {
		const view = buildToday({
			inbox: inbox(),
			today: TODAY,
			calendars: calendars(),
			hasCardsToReview: true
		});
		expect(view.showReview).toBe(true);
	});

	it('la cache sans carte à revoir, ou quand les révisions sont illisibles', () => {
		for (const hasCardsToReview of [false, null]) {
			const view = buildToday({
				inbox: inbox(),
				today: TODAY,
				calendars: calendars(),
				hasCardsToReview
			});
			expect(view.showReview).toBe(false);
		}
	});
});

describe("buildToday — rien d'urgent (Q6)", () => {
	it('propose le travail suivant quand rien ne presse', () => {
		const lundi = item({ itemId: 'lundi', dueAt: homeworkDue('2026-12-21') });
		const sans = item({ itemId: 'sans' });
		const view = buildToday({
			inbox: inbox({ thisWeek: [lundi], noDeadline: [sans] }),
			today: TODAY,
			calendars: calendars(),
			hasCardsToReview: false
		});
		expect(view.items).toEqual([]);
		expect(view.nextUp?.itemId).toBe('lundi');
	});

	it('prend un travail sans échéance quand il ne reste que lui', () => {
		const view = buildToday({
			inbox: inbox({ noDeadline: [item({ itemId: 'sans' })] }),
			today: TODAY,
			calendars: calendars(),
			hasCardsToReview: false
		});
		expect(view.nextUp?.itemId).toBe('sans');
	});

	it('ne propose rien quand un travail presse', () => {
		const view = buildToday({
			inbox: inbox({
				thisWeek: [
					item({ itemId: 'jeudi', dueAt: homeworkDue('2026-12-17') }),
					item({ itemId: 'lundi', dueAt: homeworkDue('2026-12-21') })
				]
			}),
			today: TODAY,
			calendars: calendars(),
			hasCardsToReview: false
		});
		expect(view.nextUp).toBeNull();
	});
});

describe('buildToday — vacances (comportement 5)', () => {
	const enVacances: ClassCalendarToday = {
		nextSession: '2027-01-04',
		onHoliday: true
	};

	it('toutes les classes en vacances : seulement les révisions', () => {
		const view = buildToday({
			inbox: inbox({
				late: [item({ itemId: 'retard', dueAt: homeworkDue('2026-12-14') })],
				thisWeek: [item({ itemId: 'rentree', dueAt: homeworkDue('2027-01-04') })]
			}),
			today: '2026-12-22',
			calendars: calendars([[CLASS_B, enVacances]]),
			hasCardsToReview: true
		});
		expect(view.mode).toBe('holidays');
		expect(view.items).toEqual([]);
		expect(view.nextUp).toBeNull();
		expect(view.showReview).toBe(true);
	});

	it('une classe encore en cours : pas en vacances', () => {
		const view = buildToday({
			inbox: inbox(),
			today: '2026-12-22',
			calendars: calendars([
				[CLASS_B, enVacances],
				['autre', calendrierB]
			]),
			hasCardsToReview: false
		});
		expect(view.mode).toBe('school');
	});

	it('une classe au calendrier illisible (absente) ne retire pas les vacances', () => {
		// L'élève a deux classes ; seule la 4e B a pu être lue, et elle est en vacances.
		const view = buildToday({
			inbox: inbox({
				thisWeek: [
					item({ itemId: 'illisible', classId: 'illisible', dueAt: homeworkDue('2026-12-23') })
				]
			}),
			today: '2026-12-22',
			calendars: calendars([[CLASS_B, enVacances]]),
			hasCardsToReview: false
		});
		expect(view.mode).toBe('holidays');
	});

	it('élève sans classe : jamais en vacances', () => {
		const view = buildToday({
			inbox: inbox(),
			today: TODAY,
			calendars: new Map(),
			hasCardsToReview: false
		});
		expect(view.mode).toBe('school');
	});
});

describe('buildToday — automatismes du jour (PR 2)', () => {
	const HREF = '/automaths/test?modeles=x&mode=typing&depuis=mon-travail';

	it('lien des automatismes du jour transmis à la ligne', () => {
		const view = buildToday({
			inbox: inbox(),
			today: TODAY,
			calendars: calendars(),
			hasCardsToReview: false,
			automatismesHref: HREF
		});
		expect(view.automatismesHref).toBe(HREF);
	});

	it('sans automatismes (hors 1re, série faite, panne) : pas de ligne', () => {
		const view = buildToday({
			inbox: inbox(),
			today: TODAY,
			calendars: calendars(),
			hasCardsToReview: false
		});
		expect(view.automatismesHref).toBeNull();
	});

	it('pendant les vacances : la ligne reste, avec les révisions (comportement 5)', () => {
		const view = buildToday({
			inbox: inbox(),
			today: '2026-12-22',
			calendars: calendars([[CLASS_B, { nextSession: '2027-01-04', onHoliday: true }]]),
			hasCardsToReview: true,
			automatismesHref: HREF
		});
		expect(view.mode).toBe('holidays');
		expect(view.automatismesHref).toBe(HREF);
	});
});

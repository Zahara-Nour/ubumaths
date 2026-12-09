/**
 * Cahier de texte — « Programme travaillé » sur l'arbre branche > notion > points
 * ================================================================================
 *
 * Comportements validés par David (C5, étape 3, B2, 2026-10-21) :
 *   - les cases à cocher sont les points du niveau de la classe, rangés par
 *     branche > notion (la sous-notion est nommée à côté du point) ;
 *   - un point sans niveau n'apparaît jamais ; la création d'une séance n'écrit
 *     pas un point archivé (B3) ;
 *   - un point archivé déjà coché reste affiché pour pouvoir le décocher ; non
 *     coché, il reste masqué (Q1).
 *
 * Chantier `cahier-de-texte`, PR 3 (David, 2026-12-08) : plus de case à cocher.
 * Le bilan vient du texte (pastilles `[[point:…]]` et ressources citées), avec
 * l'origine de chaque point ; un point archivé cité en pastille reste dans
 * l'arbre pour que l'éditeur nomme sa pastille.
 *
 * Outil 108 (David, 2026-11-30) : la liste d'automatismes du niveau de la classe
 * (points d'autres niveaux compris) et les séries du niveau ; plus de question
 * ajoutée une par une.
 */
import { describe, it, expect, vi } from 'vitest';
import { createFakeSupabase } from '#lib/server/__tests__/helpers/fake-supabase.ts';
import {
	answerProgramme,
	pointIdsOf,
	P_ADDITION,
	P_SANS_NIVEAU,
	P_FRACTION,
	P_QUATRIEME,
	P_TRIANGLE_ARCHIVE,
	P_DECIMAL
} from '#lib/server/__tests__/helpers/fake-programme.ts';
import type { PageServerData } from '../$types';

const USER_ID = '99999999-9999-4999-8999-999999999999';
const CLASS_ID = '11111111-1111-4111-8111-111111111111';
const ENTRY_ID = '22222222-2222-4222-8222-222222222222';
const DATE = '2026-10-21';

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: async () => ({ user: { id: '99999999-9999-4999-8999-999999999999' } })
}));
vi.mock('#lib/server/journal-homework.ts', () => ({
	getHomeworkForEntry: async () => [],
	prepareHomeworkForEntry: async () => ({ items: [], rejected: [] }),
	setHomeworkForEntry: async () => ({ error: null })
}));
vi.mock('#lib/server/class-sessions.ts', () => ({
	getUpcomingSessionDates: async () => ({ dates: [], hasSchedule: false })
}));
const coverageMock = vi.hoisted(() => ({
	origins: new Map<string, { kind: 'pastille' }[]>(),
	failing: false
}));
vi.mock('#lib/server/curriculum-coverage.ts', () => ({
	reconcileCoverage: async () => ({ numerosIntrouvables: [] }),
	computeEntryCoverage: async () => {
		if (coverageMock.failing) throw new Error('panne');
		return {
			origins: coverageMock.origins,
			pointsByReference: new Map<string, string[]>(),
			numerosIntrouvables: []
		};
	},
	chapterCurriculumPoints: async () => ({})
}));
vi.mock('#lib/server/journal.ts', () => ({
	createJournalEntry: async () => ({ data: { id: '22222222-2222-4222-8222-222222222222' } }),
	updateJournalEntry: async () => ({ data: null }),
	deleteJournalEntry: async () => ({ error: null })
}));

import { load, actions } from '../+page.server';

// ============================================================================
// TYPES
// ============================================================================

type LoadEvent = Parameters<typeof load>[0];
type CreateEvent = Parameters<(typeof actions)['create']>[0];

// ============================================================================
// HELPERS
// ============================================================================

interface FakeOptions {
	pointsUnreadable?: boolean;
	/** Lignes `curriculum_point_automatismes` (toutes listes confondues). */
	automatismes?: { point_id: string; grade: string }[];
	automatismesUnreadable?: boolean;
	series?: { id: string; title: string; grade: string }[];
	lessonContent?: string | null;
}

function fakeDb(grade: string | null, coveredPointIds: string[], options: FakeOptions = {}) {
	const {
		pointsUnreadable = false,
		automatismes = [],
		automatismesUnreadable = false,
		series = [],
		lessonContent = null
	} = options;
	return createFakeSupabase((table, calls) => {
		if (pointsUnreadable && table === 'curriculum_points') {
			return { data: null, error: { message: 'panne' } };
		}
		const programme = answerProgramme(table, calls);
		if (programme) return programme;
		switch (table) {
			case 'classes':
				return { data: { id: CLASS_ID, name: '5e A', grade } };
			case 'class_journal_entries':
				return {
					data: {
						id: ENTRY_ID,
						class_id: CLASS_ID,
						entry_date: DATE,
						lesson_content: lessonContent,
						is_published: false,
						created_at: '',
						updated_at: ''
					}
				};
			case 'journal_entry_points':
				return {
					data: coveredPointIds.map((point_id) => ({ point_id, source: 'manual' }))
				};
			case 'curriculum_point_automatismes': {
				if (automatismesUnreadable) return { data: null, error: { message: 'panne' } };
				const wanted = calls.find((c) => c.method === 'eq' && c.args[0] === 'grade')?.args[1];
				return { data: automatismes.filter((a) => a.grade === wanted) };
			}
			case 'series': {
				const wanted = calls.find((c) => c.method === 'eq' && c.args[0] === 'grade')?.args[1];
				const ids = calls.find((c) => c.method === 'in' && c.args[0] === 'id')?.args[1] as
					string[] | undefined;
				if (ids) return { data: series.filter((x) => ids.includes(x.id)) };
				return { data: series.filter((x) => x.grade === wanted) };
			}
			default:
				throw new Error(`Table inattendue : ${table}`);
		}
	});
}

async function loadWith(
	grade: string | null,
	coveredPointIds: string[],
	options: FakeOptions = {}
) {
	const fake = fakeDb(grade, coveredPointIds, options);
	coverageMock.origins = new Map(
		coveredPointIds.map((id) => [id, [{ kind: 'pastille' as const }]])
	);
	coverageMock.failing = false;
	const event = {
		locals: { supabase: fake.client },
		params: { classId: CLASS_ID, date: DATE }
	} as unknown as LoadEvent;
	return { result: (await load(event)) as PageServerData, fake };
}

// ============================================================================
// TESTS
// ============================================================================

describe('cahier de texte — programme travaillé (C5, B2)', () => {
	it('range les points neufs du niveau par branche > notion, sous-notion nommée', async () => {
		const { result } = await loadWith('5', []);

		expect(result.curriculumTree.map((b) => b.name)).toEqual(['Nombres']);
		const notion = result.curriculumTree[0].notions[0];
		expect(notion.name).toBe('Fractions');
		expect(notion.points.map((p) => p.id)).toEqual([P_FRACTION, P_ADDITION]);
		expect(notion.points[1].subnotionName).toBe('Addition');
	});

	it('ni point sans niveau ni point d’un autre niveau, même coché', async () => {
		const { result } = await loadWith('5', [P_SANS_NIVEAU]);
		expect(pointIdsOf(result.curriculumTree)).not.toContain(P_SANS_NIVEAU);
		expect(pointIdsOf(result.curriculumTree)).not.toContain(P_QUATRIEME);
	});

	it('un point archivé cité en pastille reste dans l’arbre, marqué archivé', async () => {
		const { result } = await loadWith('5', [], {
			lessonContent: `Cours [[point:${P_TRIANGLE_ARCHIVE}|Triangle]]`
		});
		const geometrie = result.curriculumTree.find((b) => b.name === 'Géométrie');
		expect(geometrie?.notions[0].points.map((p) => p.id)).toEqual([P_TRIANGLE_ARCHIVE]);
		expect(geometrie?.notions[0].points[0].archived_at).not.toBeNull();
	});

	it('un point archivé non coché reste masqué', async () => {
		const { result } = await loadWith('5', []);
		expect(pointIdsOf(result.curriculumTree)).not.toContain(P_TRIANGLE_ARCHIVE);
	});

	it('classe sans niveau : aucun programme', async () => {
		const { result } = await loadWith(null, []);
		expect(result.curriculumTree).toEqual([]);
	});
});

describe('cahier de texte — menus « Activités » retirés (PR 6)', () => {
	it('ne lit ni les anciennes activités, ni les listes d’exercices, de séries et de contrôles', async () => {
		const { result, fake } = await loadWith('5', [], {
			series: [{ id: 's1', title: 'Fractions', grade: '5' }]
		});
		for (const table of [
			'journal_entry_activities',
			'exercises',
			'evaluations',
			'question_templates',
			'series'
		]) {
			expect(fake.on(table)).toHaveLength(0);
		}
		for (const key of [
			'activities',
			'exerciseOptions',
			'seriesOptions',
			'seriesLabels',
			'questionLabels',
			'evaluationOptions'
		]) {
			expect(result).not.toHaveProperty(key);
		}
	});
});

describe('cahier de texte — automatismes du niveau (outil 108)', () => {
	it('range la liste du niveau par branche > notion, points d’autres niveaux compris', async () => {
		const { result } = await loadWith('4', [], {
			automatismes: [
				{ point_id: P_FRACTION, grade: '4' },
				{ point_id: P_QUATRIEME, grade: '4' },
				{ point_id: P_DECIMAL, grade: '3' }
			]
		});
		expect(pointIdsOf(result.automatismesTree).sort()).toEqual([P_FRACTION, P_QUATRIEME].sort());
		const fraction = result.automatismesTree[0].notions[0].points.find((p) => p.id === P_FRACTION);
		expect(fraction?.grade).toBe('5');
	});

	it('un point archivé de la liste reste masqué, sauf déjà coché', async () => {
		const automatismes = [
			{ point_id: P_TRIANGLE_ARCHIVE, grade: '4' },
			{ point_id: P_FRACTION, grade: '4' }
		];
		const masque = await loadWith('4', [], { automatismes });
		expect(pointIdsOf(masque.result.automatismesTree)).toEqual([P_FRACTION]);

		const coche = await loadWith('4', [], {
			automatismes,
			lessonContent: `[[point:${P_TRIANGLE_ARCHIVE}|Triangle]]`
		});
		expect(pointIdsOf(coche.result.automatismesTree)).toContain(P_TRIANGLE_ARCHIVE);
	});

	it('niveau sans liste : rien à montrer', async () => {
		const { result } = await loadWith('5', []);
		expect(result.automatismesTree).toEqual([]);
	});

	it('liste illisible : la page s’ouvre sans elle', async () => {
		const { result } = await loadWith('4', [], {
			automatismes: [{ point_id: P_FRACTION, grade: '4' }],
			automatismesUnreadable: true
		});
		expect(result.automatismesTree).toEqual([]);
		expect(result.curriculumTree.length).toBeGreaterThan(0);
	});
});

describe('cahier de texte — bilan « Programme travaillé » (PR 3)', () => {
	it('rend chaque point avec ses origines', async () => {
		const { result } = await loadWith('5', [P_FRACTION]);
		expect(result.coverage).toEqual([{ pointId: P_FRACTION, origins: [{ kind: 'pastille' }] }]);
		expect(result.coverageFailed).toBe(false);
	});

	it('calcul en échec : la page s’ouvre, le bilan se dit non à jour', async () => {
		const fake = fakeDb('5', []);
		coverageMock.failing = true;
		const event = {
			locals: { supabase: fake.client },
			params: { classId: CLASS_ID, date: DATE }
		} as unknown as LoadEvent;
		const result = (await load(event)) as PageServerData;
		expect(result.coverage).toEqual([]);
		expect(result.coverageFailed).toBe(true);
		coverageMock.failing = false;
	});
});

describe('création d’une séance — plus de case cochée (PR 3)', () => {
	it('un champ `coveredPointIds` envoyé à la main n’écrit rien', async () => {
		const fake = fakeDb('5', []);
		const formData = new FormData();
		formData.set('coveredPointIds', P_FRACTION);
		const event = {
			locals: { supabase: fake.client, user: { id: USER_ID } },
			params: { classId: CLASS_ID, date: DATE },
			request: { formData: async () => formData }
		} as unknown as CreateEvent;

		const result = (await actions.create(event)) as { success?: boolean };

		expect(result.success).toBe(true);
		const inserts = fake
			.on('journal_entry_points')
			.filter((q) => q.calls.some((c) => c.method === 'insert'));
		expect(inserts).toHaveLength(0);
	});
});

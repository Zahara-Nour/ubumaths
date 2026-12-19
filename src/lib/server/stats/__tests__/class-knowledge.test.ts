/**
 * Tests pour `src/lib/server/stats/class-knowledge.ts`.
 *
 * Couvre les 5 fonctions exposées avec un mock Supabase qui dispatche
 * sur le nom de la table. Focus sur les agrégations et les cas limites.
 */

import { describe, it, expect, vi } from 'vitest';
import {
	getClassCurriculumPointGrid,
	getClassTopCurriculumPointsToRemediate,
	getStudentRetentionCurve
} from '../class-knowledge';

type QueryResult = { data: unknown; error: unknown };
type PageRange = { from: number; to: number };
/**
 * Reçoit la page demandée par `.range()` (absente sans `.range()`). Un handler
 * qui ne lit pas la page ne rend que la première : les suivantes sont vides,
 * comme une table qui tient dans une page.
 */
type TableHandler = (range?: PageRange) => Promise<QueryResult> | QueryResult;
type MockSpec = Record<string, TableHandler>;
type InCall = { table: string; method: 'in' | 'eq'; column: string; values: unknown[] };

/**
 * Construit un mock Supabase qui invoque `tableHandlers[tableName]()` à la
 * fin de la chaîne de query builders. Toute la chaîne `.select().eq().in()
 * .gte().not().order().maybeSingle()` retourne `this` jusqu'au handler final.
 * Les appels `.in()` et `.eq()` sont relevés dans `inCalls` (ce que la requête demande).
 */
function buildMock(tableHandlers: MockSpec, inCalls: InCall[] = []) {
	const fromMock = vi.fn().mockImplementation((table: string) => {
		// `classes` (niveau de la classe) : sans niveau par défaut, ce qui garde
		// tous les points des cartes — les tests qui ne parlent pas du niveau
		// n'ont pas à le déclarer. `classification_nodes` : l'arbre de test.
		const handler =
			tableHandlers[table] ??
			(table === 'classes'
				? () => ({ data: { grade: null }, error: null })
				: table === 'classification_nodes'
					? () => ({ data: NODES, error: null })
					: undefined);
		if (!handler) {
			throw new Error(`Unexpected table in mock: ${table}`);
		}
		let pageRange: PageRange | undefined;
		// La chaîne est construite d'un trait avant le `then` : la page est connue ici.
		const terminalPromise = Promise.resolve().then(() =>
			pageRange && pageRange.from > 0 && handler.length === 0
				? { data: [], error: null }
				: handler(pageRange)
		);
		const queryBuilder = {
			range: vi.fn(),
			select: vi.fn(),
			eq: vi.fn(),
			in: vi.fn(),
			not: vi.fn(),
			is: vi.fn(),
			gte: vi.fn(),
			order: vi.fn(),
			maybeSingle: vi.fn(),
			single: vi.fn(),
			then: (onFulfilled: (value: QueryResult) => unknown) => terminalPromise.then(onFulfilled)
		};
		queryBuilder.select.mockReturnValue(queryBuilder);
		queryBuilder.eq.mockImplementation((column: string, value: unknown) => {
			inCalls.push({ table, method: 'eq', column, values: [value] });
			return queryBuilder;
		});
		queryBuilder.in.mockImplementation((column: string, values: unknown[]) => {
			inCalls.push({ table, method: 'in', column, values });
			return queryBuilder;
		});
		queryBuilder.not.mockReturnValue(queryBuilder);
		queryBuilder.is.mockReturnValue(queryBuilder);
		queryBuilder.gte.mockReturnValue(queryBuilder);
		queryBuilder.order.mockReturnValue(queryBuilder);
		queryBuilder.range.mockImplementation((from: number, to: number) => {
			pageRange = { from, to };
			return queryBuilder;
		});
		queryBuilder.maybeSingle.mockImplementation(handler);
		queryBuilder.single.mockImplementation(handler);
		return queryBuilder;
	});
	return { from: fromMock } as unknown as Parameters<typeof getClassCurriculumPointGrid>[0];
}

// =============================================================================
// Arbre de test : deux branches, trois notions, une sous-notion
// =============================================================================

function node(id: string, kind: string, name: string, parent_id: string | null, position: number) {
	return {
		id,
		kind,
		name,
		parent_id,
		position,
		archived_at: null,
		created_at: '2026-01-01T00:00:00Z',
		updated_at: '2026-01-01T00:00:00Z'
	};
}

const NODES = [
	node('b-nombres', 'branch', 'Nombres', null, 1),
	node('b-geo', 'branch', 'Géométrie', null, 2),
	node('n-fractions', 'notion', 'Fractions', 'b-nombres', 1),
	node('n-decimaux', 'notion', 'Décimaux', 'b-nombres', 2),
	node('n-triangles', 'notion', 'Triangles', 'b-geo', 1),
	node('sn-comparer', 'subnotion', 'Comparer', 'n-fractions', 1)
];

interface PointOpts {
	name?: string;
	nodeId?: string;
	grade?: string | null;
	archived?: boolean;
	order?: number;
}

/** Point posé sur un nœud, de 6e par défaut (`grade: null` : sans niveau). */
function point(id: string, opts: PointOpts = {}) {
	const nodeId = opts.nodeId ?? 'n-fractions';
	return {
		id,
		code: id,
		name: opts.name ?? `Point ${id}`,
		display_order: opts.order ?? 1,
		rubrique: null,
		archived_at: opts.archived ? '2026-10-01T00:00:00Z' : null,
		node_id: nodeId,
		grade: opts.grade === undefined ? '6' : opts.grade
	};
}

function tag(templateId: string, p: ReturnType<typeof point>) {
	return { template_id: templateId, point_id: p.id, curriculum_points: p };
}

const ALICE = [{ student_id: 's1', profiles: { id: 's1', firstname: 'Alice', lastname: 'Z' } }];

/** Une élève, des cartes travaillées, toutes en révision (acquises). */
function gridFixture(tags: ReturnType<typeof tag>[], extra: MockSpec = {}, inCalls: InCall[] = []) {
	const future = new Date(Date.now() + 7 * 86400000).toISOString();
	const templateIds = [...new Set(tags.map((t) => t.template_id))];
	return buildMock(
		{
			class_members: () => ({ data: ALICE, error: null }),
			skill_attempts: () => ({
				data: templateIds.map((t) => ({ student_id: 's1', template_id: t })),
				error: null
			}),
			question_template_points: () => ({ data: tags, error: null }),
			srs_card_stats: () => ({
				data: templateIds.map((t) => ({
					user_id: 's1',
					card_reference_id: t,
					state: 'review',
					next_review: future
				})),
				error: null
			}),
			...extra
		},
		inCalls
	);
}

// =============================================================================
// getClassCurriculumPointGrid
// =============================================================================

describe('getClassCurriculumPointGrid', () => {
	it('returns empty for class with no active members', async () => {
		const supabase = buildMock({
			class_members: () => ({ data: [], error: null })
		});
		const grid = await getClassCurriculumPointGrid(supabase, 'class-1');
		expect(grid.students).toEqual([]);
		expect(grid.points).toEqual([]);
	});

	it('returns students but no points when no skill_attempts', async () => {
		const supabase = buildMock({
			class_members: () => ({ data: ALICE, error: null }),
			skill_attempts: () => ({ data: [], error: null })
		});
		const grid = await getClassCurriculumPointGrid(supabase, 'class-1');
		expect(grid.students.length).toBe(1);
		expect(grid.points).toEqual([]);
		expect(grid.cells).toEqual({});
	});

	it('V123 : les essais au-delà de 1000 lignes comptent (lecture page par page)', async () => {
		// 1000 essais sur t1, puis l'unique essai de t2 en deuxième page.
		const tags = [tag('t1', point('cap1')), tag('t2', point('cap2', { order: 2 }))];
		const supabase = gridFixture(tags, {
			skill_attempts: (range) => {
				const from = range?.from ?? 0;
				const to = range?.to ?? 999;
				if (to - from + 1 > 1000) throw new Error('page de plus de 1000 lignes demandée');
				const all = [
					...Array.from({ length: 1000 }, () => ({ student_id: 's1', template_id: 't1' })),
					{ student_id: 's1', template_id: 't2' }
				];
				return { data: all.slice(from, to + 1), error: null };
			}
		});
		const grid = await getClassCurriculumPointGrid(supabase, 'class-1');
		expect(grid.points.map((p) => p.id).sort()).toEqual(['cap1', 'cap2']);
		expect(grid.cells['s1:cap2']).toBe('acquise_en_memoire');
	});

	it('un point neuf tagué fait une colonne, étiquetée par sa notion', async () => {
		const grid = await getClassCurriculumPointGrid(
			gridFixture([tag('t1', point('cap1', { name: 'Additionner' }))]),
			'class-1'
		);
		expect(grid.students.length).toBe(1);
		expect(grid.points).toEqual([{ id: 'cap1', name: 'Additionner', notion_name: 'Fractions' }]);
		expect(grid.cells['s1:cap1']).toBe('acquise_en_memoire');
		expect(grid.columnStats.cap1.acquise_pct).toBe(100);
		expect(grid.columnStats.cap1.remediate_pct).toBe(0);
	});

	it('point posé sur une sous-notion : étiquette = la notion parente', async () => {
		const grid = await getClassCurriculumPointGrid(
			gridFixture([tag('t1', point('cap1', { nodeId: 'sn-comparer' }))]),
			'class-1'
		);
		expect(grid.points[0].notion_name).toBe('Fractions');
	});

	it('un point sans niveau ne fait pas de colonne', async () => {
		const grid = await getClassCurriculumPointGrid(
			gridFixture([tag('t1', point('actif')), tag('t1', point('sans-niveau', { grade: null }))]),
			'class-1'
		);
		expect(grid.points.map((c) => c.id)).toEqual(['actif']);
		expect(grid.cells['s1:sans-niveau']).toBeUndefined();
	});

	it('un point archivé ne fait pas de colonne', async () => {
		const grid = await getClassCurriculumPointGrid(
			gridFixture([tag('t1', point('actif')), tag('t2', point('archive', { archived: true }))]),
			'class-1'
		);
		expect(grid.points.map((c) => c.id)).toEqual(['actif']);
	});

	it('colonnes dans l’ordre de l’arbre : branche, notion, puis ordre du BO', async () => {
		const grid = await getClassCurriculumPointGrid(
			gridFixture([
				tag('t1', point('triangle', { name: 'A', nodeId: 'n-triangles' })),
				tag('t2', point('decimal', { name: 'B', nodeId: 'n-decimaux' })),
				tag('t3', point('fraction-2', { name: 'C', nodeId: 'sn-comparer', order: 2 })),
				tag('t4', point('fraction-1', { name: 'D', nodeId: 'n-fractions', order: 1 }))
			]),
			'class-1'
		);
		expect(grid.points.map((c) => c.id)).toEqual([
			'fraction-1',
			'fraction-2',
			'decimal',
			'triangle'
		]);
	});

	it('« Tout le niveau » ajoute les points non archivés du niveau', async () => {
		const inCalls: InCall[] = [];
		const supabase = gridFixture(
			[tag('t1', point('touche'))],
			{
				classes: () => ({ data: { grade: '6' }, error: null }),
				curriculum_points: () => ({
					data: [
						point('touche'),
						point('non-touche', { nodeId: 'n-triangles' }),
						point('archive', { archived: true }),
						point('sans-niveau', { grade: null })
					],
					error: null
				})
			},
			inCalls
		);
		const grid = await getClassCurriculumPointGrid(supabase, 'class-1', { includeAllCycle: true });
		expect(grid.points.map((c) => c.id)).toEqual(['touche', 'non-touche']);
		expect(inCalls).toContainEqual({
			table: 'curriculum_points',
			method: 'eq',
			column: 'grade',
			values: ['6']
		});
		expect(grid.cells['s1:non-touche']).toBe('non_commencee');
	});

	it('aggregates badges across templates with worst-priority winning', async () => {
		const past = new Date(Date.now() - 86400000).toISOString();
		const future = new Date(Date.now() + 7 * 86400000).toISOString();
		const supabase = buildMock({
			class_members: () => ({
				data: [
					{
						student_id: 's1',
						profiles: { id: 's1', firstname: 'Bob', lastname: 'A' }
					}
				],
				error: null
			}),
			skill_attempts: () => ({
				data: [
					{ student_id: 's1', template_id: 't1' },
					{ student_id: 's1', template_id: 't2' }
				],
				error: null
			}),
			question_template_points: () => ({
				data: [tag('t1', point('cap1')), tag('t2', point('cap1'))],
				error: null
			}),
			srs_card_stats: () => ({
				data: [
					{ user_id: 's1', card_reference_id: 't1', state: 'review', next_review: future },
					{ user_id: 's1', card_reference_id: 't2', state: 'relearning', next_review: past }
				],
				error: null
			})
		});

		const grid = await getClassCurriculumPointGrid(supabase, 'class-1');
		expect(grid.cells['s1:cap1']).toBe('a_remedier');
	});

	it('sorts students by display_name (alphabetic)', async () => {
		const supabase = buildMock({
			class_members: () => ({
				data: [
					{ student_id: 's2', profiles: { id: 's2', firstname: 'Zoé', lastname: '' } },
					{ student_id: 's1', profiles: { id: 's1', firstname: 'Alice', lastname: '' } }
				],
				error: null
			}),
			skill_attempts: () => ({ data: [], error: null })
		});
		const grid = await getClassCurriculumPointGrid(supabase, 'class-1');
		expect(grid.students.map((s) => s.display_name)).toEqual(['Alice', 'Zoé']);
	});

	it('falls back to "Élève sans nom" when both first and last are null', async () => {
		const supabase = buildMock({
			class_members: () => ({
				data: [{ student_id: 's1', profiles: { id: 's1', firstname: null, lastname: null } }],
				error: null
			}),
			skill_attempts: () => ({ data: [], error: null })
		});
		const grid = await getClassCurriculumPointGrid(supabase, 'class-1');
		expect(grid.students[0].display_name).toBe('Élève sans nom');
	});

	describe('carte partagée entre deux référentiels', () => {
		/**
		 * `t-partagee` : un point T_SPE ET un point T_COMP (le cas visé).
		 * `t-seule` : un seul point, de T_COMP (non-régression : une carte d'un
		 * autre niveau retravaillée par la classe garde sa colonne).
		 */
		function fixture(classGrade: string | null) {
			const past = new Date(Date.now() - 7 * 86400000).toISOString();
			return buildMock({
				class_members: () => ({ data: ALICE, error: null }),
				classes: () => ({ data: { grade: classGrade }, error: null }),
				skill_attempts: () => ({
					data: [
						{ student_id: 's1', template_id: 't-partagee' },
						{ student_id: 's1', template_id: 't-seule' }
					],
					error: null
				}),
				question_template_points: () => ({
					data: [
						tag('t-partagee', point('p-spe', { grade: 'T_SPE' })),
						tag('t-partagee', point('p-comp', { grade: 'T_COMP' })),
						tag('t-seule', point('p-comp-seul', { grade: 'T_COMP' }))
					],
					error: null
				}),
				srs_card_stats: () => ({
					data: [
						{
							user_id: 's1',
							card_reference_id: 't-partagee',
							state: 'relearning',
							next_review: past
						}
					],
					error: null
				})
			});
		}

		it('classe de T_SPE : pas de colonne T_COMP pour la carte partagée', async () => {
			const grid = await getClassCurriculumPointGrid(fixture('T_SPE'), 'class-1');
			expect(grid.points.map((c) => c.id).sort()).toEqual(['p-comp-seul', 'p-spe']);
			expect(grid.cells['s1:p-comp']).toBeUndefined();
		});

		it('classe de T_COMP : la carte partagée ne compte que sous son point T_COMP', async () => {
			const grid = await getClassCurriculumPointGrid(fixture('T_COMP'), 'class-1');
			expect(grid.points.map((c) => c.id).sort()).toEqual(['p-comp', 'p-comp-seul']);
		});

		it('classe sans niveau : tous les points, comme avant', async () => {
			const grid = await getClassCurriculumPointGrid(fixture(null), 'class-1');
			expect(grid.points.map((c) => c.id).sort()).toEqual(['p-comp', 'p-comp-seul', 'p-spe']);
		});

		it('top à remédier : le point de l’autre programme n’y figure pas', async () => {
			const top = await getClassTopCurriculumPointsToRemediate(fixture('T_SPE'), 'class-1');
			expect(top.map((r) => r.point_id)).toEqual(['p-spe']);
		});
	});
});

// =============================================================================
// getClassTopCurriculumPointsToRemediate
// =============================================================================

describe('getClassTopCurriculumPointsToRemediate', () => {
	function remediateFixture(count: number) {
		const past = new Date(Date.now() - 86400000).toISOString();
		return buildMock({
			class_members: () => ({ data: ALICE, error: null }),
			skill_attempts: () => ({
				data: Array.from({ length: count }, (_, i) => ({ student_id: 's1', template_id: `t${i}` })),
				error: null
			}),
			question_template_points: () => ({
				data: Array.from({ length: count }, (_, i) =>
					tag(`t${i}`, point(`cap${i}`, { name: `C${i}` }))
				),
				error: null
			}),
			srs_card_stats: () => ({
				data: Array.from({ length: count }, (_, i) => ({
					user_id: 's1',
					card_reference_id: `t${i}`,
					state: 'relearning',
					next_review: past
				})),
				error: null
			})
		});
	}

	it('returns empty when no points', async () => {
		const supabase = buildMock({
			class_members: () => ({ data: [], error: null })
		});
		const rows = await getClassTopCurriculumPointsToRemediate(supabase, 'class-1');
		expect(rows).toEqual([]);
	});

	it('excludes points with 0% remediate', async () => {
		const rows = await getClassTopCurriculumPointsToRemediate(
			gridFixture([tag('t1', point('cap1'))]),
			'class-1'
		);
		expect(rows.length).toBe(0);
	});

	it('lists students concerned with their badge, and the notion', async () => {
		const rows = await getClassTopCurriculumPointsToRemediate(remediateFixture(1), 'class-1');
		expect(rows.length).toBe(1);
		expect(rows[0].remediate_pct).toBe(100);
		// V299 : la base du pourcentage, pour « 1 sur 1 »
		expect(rows[0].students_total).toBe(1);
		expect(rows[0].notion_name).toBe('Fractions');
		expect(rows[0].students_concerned[0].badge).toBe('a_remedier');
	});

	it('respects topN limit', async () => {
		const rows = await getClassTopCurriculumPointsToRemediate(remediateFixture(5), 'class-1', 3);
		expect(rows.length).toBe(3);
	});
});

// =============================================================================
// getStudentRetentionCurve
// =============================================================================

describe('getStudentRetentionCurve', () => {
	const NOMBRES_6 = { branchId: 'b-nombres', grade: '6' };

	it('returns empty when no point of the branch', async () => {
		const supabase = buildMock({
			curriculum_points: () => ({ data: [point('geo', { nodeId: 'n-triangles' })], error: null })
		});
		const points = await getStudentRetentionCurve(supabase, 'student-1', NOMBRES_6);
		expect(points).toEqual([]);
	});

	it('ne lit les modèles que des points de la branche (notions et sous-notions)', async () => {
		const inCalls: InCall[] = [];
		const supabase = buildMock(
			{
				curriculum_points: () => ({
					data: [
						point('fraction', { nodeId: 'n-fractions' }),
						point('comparer', { nodeId: 'sn-comparer' }),
						point('decimal', { nodeId: 'n-decimaux' }),
						point('geo', { nodeId: 'n-triangles' }),
						point('archive', { archived: true }),
						point('sans-niveau', { grade: null })
					],
					error: null
				}),
				question_template_points: () => ({ data: [{ template_id: 't1' }], error: null }),
				srs_card_stats: () => ({ data: [], error: null })
			},
			inCalls
		);
		await getStudentRetentionCurve(supabase, 'student-1', NOMBRES_6);
		expect(inCalls).toContainEqual({
			table: 'curriculum_points',
			method: 'eq',
			column: 'grade',
			values: ['6']
		});
		const asked = inCalls
			.filter((c) => c.table === 'question_template_points' && c.column === 'point_id')
			.flatMap((c) => c.values);
		expect(asked.sort()).toEqual(['comparer', 'decimal', 'fraction']);
	});

	it('returns 8 weeks of zeros when no review history', async () => {
		const supabase = buildMock({
			curriculum_points: () => ({ data: [point('cap1')], error: null }),
			question_template_points: () => ({ data: [{ template_id: 't1' }], error: null }),
			srs_card_stats: () => ({ data: [], error: null })
		});
		const points = await getStudentRetentionCurve(supabase, 'student-1', NOMBRES_6);
		expect(points.length).toBe(8);
		expect(points.every((p) => p.review_count === 0)).toBe(true);
		expect(points.every((p) => p.retrievability_avg === 0)).toBe(true);
	});

	it('aggregates retrievability_avg from review_history', async () => {
		const now = Date.now();
		const supabase = buildMock({
			curriculum_points: () => ({ data: [point('cap1')], error: null }),
			question_template_points: () => ({ data: [{ template_id: 't1' }], error: null }),
			srs_card_stats: () => ({
				data: [
					{
						review_history: [
							{
								date: new Date(now - 86400000).toISOString(),
								grade: 3,
								elapsedDays: 5,
								retrievability: 0.8
							},
							{
								date: new Date(now - 2 * 86400000).toISOString(),
								grade: 4,
								elapsedDays: 7,
								retrievability: 0.9
							}
						]
					}
				],
				error: null
			})
		});
		const points = await getStudentRetentionCurve(supabase, 'student-1', NOMBRES_6);
		const totalReviews = points.reduce((acc, p) => acc + p.review_count, 0);
		expect(totalReviews).toBe(2);
	});
});

/**
 * Édition d'un exercice — tags du programme sur l'arbre branche > notion > points
 * ================================================================================
 *
 * Comportements validés par David (C5, étape 3, B2, 2026-10-21) :
 *   - la base n'accepte, pour un exercice, que les points posés sur l'un de ses
 *     nœuds de rangement ou sur la notion de ce nœud (règle 1) : l'écran ne
 *     propose que ceux-là, rangés par niveau puis par branche > notion (la
 *     sous-notion est nommée à côté du point) ;
 *   - les niveaux proposés sont ceux de ces points (et des points déjà tagués),
 *     plus d'après les niveaux cochés (ADR 0058, PR 4) ;
 *   - un exercice non rangé ne peut recevoir aucun point : l'écran le dit ;
 *   - un point sans niveau n'apparaît jamais ;
 *   - un point archivé déjà tagué reste affiché pour pouvoir le retirer ; non
 *     tagué, il reste masqué (Q1).
 */
import { describe, it, expect, vi } from 'vitest';
import { createFakeSupabase } from '#lib/server/__tests__/helpers/fake-supabase.ts';
import {
	answerProgramme,
	pointIdsOf,
	P_ADDITION,
	P_SANS_NIVEAU,
	P_DECIMAL,
	P_FRACTION,
	P_QUATRIEME,
	P_TRIANGLE_ARCHIVE
} from '#lib/server/__tests__/helpers/fake-programme.ts';
import type { PageServerData } from '../$types';

const USER_ID = '99999999-9999-4999-8999-999999999999';
const EXERCISE_ID = '33333333-3333-4333-8333-333333333333';

const exercise = { grades: ['5'] as string[] };

vi.mock('#lib/server/exercises.ts', () => ({
	getExercise: async () => ({
		data: { id: EXERCISE_ID, created_by: USER_ID, grades: exercise.grades },
		error: null
	})
}));

const WORKSHEET_ID = '44444444-4444-4444-8444-444444444444';
const VERSIONS = [
	{ id: 'v1', number: 1, note: null, created_at: '', updated_at: '', worksheets: [] },
	{ id: 'v2', number: 2, note: null, created_at: '', updated_at: '', worksheets: [] }
];
/** Version que la fiche WORKSHEET_ID donne à l'exercice */
const versionOfWorksheet = { id: 'v1' as string | null };

vi.mock('#lib/server/exercise-versions.ts', () => ({
	listVersionsWithUsage: async () => VERSIONS,
	worksheetVersionIdOf: async (_s: unknown, worksheetId: string) =>
		worksheetId === WORKSHEET_ID ? versionOfWorksheet.id : null,
	fetchVersion: async (_s: unknown, exerciseId: string, versionId: string) => ({
		id: versionId,
		number: Number(versionId.slice(1)),
		exercise_id: exerciseId,
		variations: [{ label: `contenu de ${versionId}` }],
		shared: null,
		generic_functions: null
	}),
	withVersionContent: (exercise: object, version: { variations: unknown }) => ({
		...exercise,
		variations: version.variations
	})
}));

import { load } from '../+page.server';

// Thèmes (ADR 0058) : « Calcul numérique » proposé par la sous-notion Addition.
const THEME_GROUP = {
	id: 'g-calcul',
	key: 'calcul-algebre',
	name: 'Calcul et algèbre',
	position: 2
};
const THEMES = [
	{
		id: 't-calcul',
		key: 'calcul-numerique',
		name: 'Calcul numérique',
		group_id: 'g-calcul',
		position: 1,
		archived_at: null
	},
	{
		id: 't-litteral',
		key: 'calcul-litteral',
		name: 'Calcul littéral',
		group_id: 'g-calcul',
		position: 2,
		archived_at: null
	}
];
const THEME_NODES = [{ theme_id: 't-calcul', node_id: 's-addition' }];

// Sujets d'examen (ADR 0058, PR 3) : nom fabriqué par la base (`exam_paper_label`).
const EXAM_PAPERS = [
	{ id: 'p-2024', year: 2024, month: 6, centre: 'Asie', exam_paper_label: 'Bac 2024 Asie juin J1' },
	{
		id: 'p-2025-b',
		year: 2025,
		month: 6,
		centre: 'Métropole',
		exam_paper_label: 'Bac 2025 Métropole juin J1'
	},
	{
		id: 'p-2025-a',
		year: 2025,
		month: 5,
		centre: 'Amérique du Nord',
		exam_paper_label: 'Bac 2025 Amérique du Nord mai J1'
	}
];
const SOURCE_TYPES = [{ id: 'st-bac', name: 'Bac' }];

// ============================================================================
// TYPES
// ============================================================================

type LoadEvent = Parameters<typeof load>[0];

// ============================================================================
// HELPERS
// ============================================================================

/** Charge l'exercice, de ces niveaux, rangé sur ces nœuds et portant ces tags. */
async function loadWith(
	grades: string[],
	nodeIds: string[],
	taggedPointIds: string[] = [],
	search = '',
	themeIds: string[] = []
) {
	exercise.grades = grades;
	const fake = createFakeSupabase((table, calls) => {
		const programme = answerProgramme(table, calls);
		if (programme) return programme;
		if (table === 'exercise_classifications') {
			return { data: nodeIds.map((node_id) => ({ node_id })) };
		}
		if (table === 'exercise_curriculum_points') {
			return { data: taggedPointIds.map((point_id) => ({ point_id })) };
		}
		if (table === 'exercise_theme_groups') return { data: [THEME_GROUP] };
		if (table === 'exercise_themes') return { data: THEMES };
		if (table === 'exercise_theme_nodes') return { data: THEME_NODES };
		if (table === 'exercise_theme_links') {
			return { data: themeIds.map((theme_id) => ({ theme_id })) };
		}
		if (table === 'exam_papers') return { data: EXAM_PAPERS };
		if (table === 'source_types') return { data: SOURCE_TYPES };
		// Note d'un exercice hors programme : aucune
		if (table === 'exercise_off_programme_notes') return { data: null };
		throw new Error(`Table inattendue : ${table}`);
	});
	const event = {
		locals: {
			supabase: fake.client,
			safeGetSession: async () => ({ user: { id: USER_ID } })
		},
		params: { id: EXERCISE_ID },
		fetch: async () => new Response('[]'),
		url: new URL(`http://localhost/dashboard/teacher/contenu/exercices/${EXERCISE_ID}${search}`)
	} as unknown as LoadEvent;
	return (await load(event)) as PageServerData;
}

// ============================================================================
// TESTS
// ============================================================================

describe('édition d’un exercice — tags du programme (C5, B2)', () => {
	it('rangé sur une sous-notion : ses points et ceux de sa notion, par niveau', async () => {
		const result = await loadWith([], ['s-addition']);

		expect(result.exerciseUnranked).toBe(false);
		expect(result.curriculumByGrade.map((c) => c.grade)).toEqual(['5', '4']);
		const cinquieme = result.curriculumByGrade[0].tree;
		expect(cinquieme.map((b) => b.name)).toEqual(['Nombres']);
		const points = cinquieme[0].notions[0].points;
		expect(points.map((p) => p.id)).toEqual([P_FRACTION, P_ADDITION]);
		expect(points[1].subnotionName).toBe('Addition');
		expect(pointIdsOf(result.curriculumByGrade[1].tree)).toEqual([P_QUATRIEME]);
	});

	it('jamais un point hors de ses nœuds et de leur notion', async () => {
		const result = await loadWith(['5'], ['s-addition']);
		expect(pointIdsOf(result.curriculumByGrade[0].tree)).not.toContain(P_DECIMAL);
	});

	it('rangé sur une notion : seulement les points de cette notion', async () => {
		const result = await loadWith(['5'], ['n-fractions']);
		expect(pointIdsOf(result.curriculumByGrade[0].tree)).toEqual([P_FRACTION]);
	});

	it('rangé sur deux nœuds : les points des deux', async () => {
		const result = await loadWith(['5'], ['n-fractions', 'n-decimaux']);
		expect(pointIdsOf(result.curriculumByGrade[0].tree)).toEqual([P_FRACTION, P_DECIMAL]);
	});

	it('les niveaux des points de ses nœuds, pas les niveaux cochés', async () => {
		const result = await loadWith(['6'], ['n-decimaux']);
		expect(result.curriculumByGrade.map((c) => c.grade)).toEqual(['5']);
	});

	it('un tag hors de ses nœuds reste affiché, pour pouvoir le retirer', async () => {
		const result = await loadWith([], ['n-decimaux'], [P_QUATRIEME]);
		expect(result.curriculumByGrade.map((c) => c.grade)).toEqual(['5', '4']);
		expect(pointIdsOf(result.curriculumByGrade[1].tree)).toEqual([P_QUATRIEME]);
	});

	it('un point sans niveau n’apparaît jamais, même tagué', async () => {
		const result = await loadWith(['5'], ['s-addition'], [P_SANS_NIVEAU]);
		expect(pointIdsOf(result.curriculumByGrade[0].tree)).not.toContain(P_SANS_NIVEAU);
	});

	it('un point archivé déjà tagué reste affiché, marqué archivé', async () => {
		const result = await loadWith(['5'], ['n-triangles'], [P_TRIANGLE_ARCHIVE]);
		const geometrie = result.curriculumByGrade[0].tree.find((b) => b.name === 'Géométrie');
		expect(geometrie?.notions[0].points[0].id).toBe(P_TRIANGLE_ARCHIVE);
		expect(geometrie?.notions[0].points[0].archived_at).not.toBeNull();
	});

	it('un point archivé non tagué reste masqué', async () => {
		const result = await loadWith(['5'], ['n-triangles']);
		expect(result.curriculumByGrade).toEqual([]);
	});

	it('exercice non rangé : signalé, aucun point proposé', async () => {
		const result = await loadWith(['5'], []);
		expect(result.exerciseUnranked).toBe(true);
		expect(result.curriculumByGrade).toEqual([]);
	});

	it('rangé, mais aucun point à proposer : aucun arbre, pas « non rangé »', async () => {
		const result = await loadWith(['6'], ['n-triangles']);
		expect(result.exerciseUnranked).toBe(false);
		expect(result.curriculumByGrade).toEqual([]);
	});
});

describe('version ouverte (ADR 0044)', () => {
	it('sans rien demander : la plus récente, avec son contenu', async () => {
		const data = await loadWith(['5'], []);
		expect(data.editedVersionId).toBe('v2');
		expect(data.exercise.variations).toEqual([{ label: 'contenu de v2' }]);
		expect(data.versions.map((v) => v.number)).toEqual([1, 2]);
	});

	it('ouverte depuis une fiche : la version de cette fiche', async () => {
		const data = await loadWith(['5'], [], [], `?fiche=${WORKSHEET_ID}`);
		expect(data.editedVersionId).toBe('v1');
		expect(data.exercise.variations).toEqual([{ label: 'contenu de v1' }]);
	});

	it('?version= l’emporte sur la fiche', async () => {
		const data = await loadWith(['5'], [], [], `?fiche=${WORKSHEET_ID}&version=2`);
		expect(data.editedVersionId).toBe('v2');
	});
});

describe('édition d’un exercice — thèmes (ADR 0058)', () => {
	it('rend la liste des thèmes, ceux choisis et ceux que ses nœuds proposent', async () => {
		const result = await loadWith(['5'], ['s-addition'], [], '', ['t-litteral']);
		expect(result.themeGroups).toEqual([THEME_GROUP]);
		expect(result.themes.map((t) => [t.id, t.archived])).toEqual([
			['t-calcul', false],
			['t-litteral', false]
		]);
		expect(result.themeIds).toEqual(['t-litteral']);
		expect(result.themeProposals).toEqual([{ theme_id: 't-calcul', count: 1 }]);
	});

	it('non rangé : aucune proposition', async () => {
		const result = await loadWith(['5'], []);
		expect(result.themeProposals).toEqual([]);
	});
});

describe('édition d’un exercice — sujet d’examen (ADR 0058, PR 3)', () => {
	it('rend les sujets du plus récent au plus ancien, puis par nom, et les examens', async () => {
		const result = await loadWith(['5'], []);
		expect(result.examPapers.map((p) => p.label)).toEqual([
			'Bac 2025 Amérique du Nord mai J1',
			'Bac 2025 Métropole juin J1',
			'Bac 2024 Asie juin J1'
		]);
		expect(result.sourceTypes).toEqual(SOURCE_TYPES);
	});
});

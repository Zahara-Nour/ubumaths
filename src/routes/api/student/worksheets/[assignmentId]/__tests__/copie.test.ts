/**
 * GET /api/student/worksheets/[assignmentId] — la copie de l'élève (ADR 0023)
 * ==========================================================================
 *
 * La version de chaque exercice suit le niveau de guidage de l'affectation,
 * jamais un tirage ; les valeurs suivent la graine de l'affectation (et de
 * l'élève si elle est individualisée) ; `worksheet_instances` n'est plus lue.
 */

import { MOCK_GUIDANCE } from '#lib/server/worksheets/__tests__/student-assignment-view-mock.ts';
import { describe, it, expect, vi, beforeEach, beforeAll } from 'vitest';
import {
	selectedColumns,
	tableMock,
	twoLevelExercise,
	versionedLine,
	type TableMock
} from '#lib/server/worksheets/__tests__/table-mock.ts';
import {
	assignmentCopyScope,
	resolveWorksheetExerciseCopy
} from '#lib/worksheets/worksheet-copy.ts';

// ============================================================================
// MOCKS
// ============================================================================

const currentStudent = vi.hoisted(() => ({ id: '' }));

// Fiche sans déclinaison ni exclusion : toutes les lignes, numérotées par leur rang (ADR 0050)
const serverReads = vi.hoisted(() => ({ fail: false }));
vi.mock('#lib/server/serviceRoleClient.ts', async () => {
	const { serviceClientMock } = await import('#lib/server/worksheets/__tests__/table-mock.ts');
	const { createServiceRoleClient } = serviceClientMock();
	return {
		createServiceRoleClient: () => {
			if (serverReads.fail) throw new Error('client service en panne');
			return createServiceRoleClient();
		}
	};
});
vi.mock('#lib/server/worksheets/student-assignment-view.ts', async () =>
	(
		await import('#lib/server/worksheets/__tests__/student-assignment-view-mock.ts')
	).reachesEveryAssignment()
);
vi.mock('#lib/server/worksheets/track-labels.ts', async (importOriginal) =>
	(await import('#lib/server/worksheets/__tests__/track-labels-mock.ts')).allLinesInTrack(
		await importOriginal()
	)
);
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: async () => ({ user: { id: currentStudent.id } })
}));
vi.mock('#lib/server/worksheets/assignment-access.ts', () => ({
	resolveAssignmentAccess: async () => ({ canRead: true, readOnly: false })
}));
vi.mock('#lib/server/worksheets/assignment-classes.ts', () => ({
	fetchAssignmentClasses: async () => []
}));
// Correction visible par défaut ; un test la masque (cadres de réponse, audit S2)
const visibility = vi.hoisted(() => ({ visible: true }));
vi.mock('#lib/server/worksheets/correction-visibility.ts', () => ({
	getCorrectionVisibilityMap: async (_s: unknown, _a: unknown, ids: string[]) =>
		new Map(ids.map((id) => [id, visibility.visible]))
}));

// ============================================================================
// FIXTURES
// ============================================================================

const ASSIGNMENT_ID = '550e8400-e29b-41d4-a716-446655440010';
const WORKSHEET_ID = '550e8400-e29b-41d4-a716-446655440011';
const WE_ID = '550e8400-e29b-41d4-a716-446655440012';
const STUDENTS = [
	'550e8400-e29b-41d4-a716-446655440021',
	'550e8400-e29b-41d4-a716-446655440022',
	'550e8400-e29b-41d4-a716-446655440023',
	'550e8400-e29b-41d4-a716-446655440024',
	'550e8400-e29b-41d4-a716-446655440025',
	'550e8400-e29b-41d4-a716-446655440026'
];

/** Ancien contenu de la ligne d'`exercises` : périmé, il ne doit jamais atteindre l'élève */
const STALE_VARIATIONS = [
	{ label: 'guided', statement_md: 'PERIME guidé', solution_md: 'PERIME corrigé' },
	{ label: 'autonomous', statement_md: 'PERIME autonome', solution_md: 'PERIME corrigé' }
];

function assignmentRow(
	guidanceLevel: string,
	individualized: boolean,
	config: Record<string, unknown> = {},
	type = 'worksheet'
) {
	return {
		id: ASSIGNMENT_ID,
		worksheet_id: WORKSHEET_ID,
		guidance_level: guidanceLevel,
		individualized,
		instructions: null,
		available_from: '2026-10-01T08:00:00Z',
		closes_at: null,
		show_corrections: true,
		worksheets: {
			id: WORKSHEET_ID,
			title: 'Fiche',
			description: null,
			type,
			config,
			translations: null
		}
	};
}

/** Thèmes d'un exercice, tels que la jointure `EXERCISE_THEME_LINKS` les rend. */
const themeLinks = (name: string, key: string) => [
	{ theme: { name, position: 1, group: { key, position: 1 } } }
];

function supabase(
	guidanceLevel: string,
	individualized: boolean,
	exercise: ReturnType<typeof twoLevelExercise> & { theme_links?: unknown } = twoLevelExercise(),
	config: Record<string, unknown> = {},
	type = 'worksheet',
	answerFrameLines: unknown = null
): TableMock {
	// Le guidage vient de la vue de l'élève (celui de son groupe, ADR 0054)
	MOCK_GUIDANCE.level = guidanceLevel;
	return tableMock({
		worksheet_assignments: {
			data: assignmentRow(guidanceLevel, individualized, config, type),
			error: null
		},
		worksheet_exercises: {
			data: [
				// Le contenu vient de la version de la ligne ; l'exercice garde un vieux contenu
				// qui ne doit jamais sortir (ADR 0044)
				versionedLine(
					{
						id: WE_ID,
						line_id: WE_ID,
						position: 1,
						points: null,
						custom_instructions: null,
						translations: null,
						correction_visible: true,
						variation_index: null,
						section_id: null,
						is_essential: false,
						answer_frame_lines: answerFrameLines
					},
					exercise,
					{ variations: STALE_VARIATIONS, shared: null }
				)
			],
			error: null
		},
		worksheet_sections: { data: [], error: null },
		worksheet_instances: { data: null, error: null }
	});
}

interface StudentView {
	exercises: Array<{
		statement: string;
		correction: string | null;
		correction_visible?: boolean;
		answers?: string | null;
		capital_pairs?: string;
		printed_frame_lines?: { questions?: number[]; exercise?: number };
	}>;
	answer_frames?: string;
	numbering_style?: string;
	show_points?: boolean;
	calculator?: string;
}

async function fetchCopy(mock: TableMock, studentId: string): Promise<StudentView> {
	currentStudent.id = studentId;
	const { GET } = await import('../+server');
	const response = await GET({
		params: { assignmentId: ASSIGNMENT_ID },
		locals: { supabase: mock.client } as unknown as App.Locals
	} as never);
	return (await response.json()) as StudentView;
}

/** Marque du corrigé : ne doit jamais sortir quand la correction est masquée */
const SECRET = 'SOLUTIONSECRETE';

/** Exercice à deux questions : réponse courte (petit cadre), puis longue (grand) */
function framedExercise() {
	const exercise = twoLevelExercise();
	const long = 'Tripler revient à ajouter trois fois le même nombre. '.repeat(6);
	exercise.variations[0] = {
		label: 'guided',
		statement_md: '1. Calcule {{a}} fois 3.\n2. Justifie.',
		solution_md: `1. {{t}}\n2. ${SECRET} ${long}`
	};
	return exercise;
}

// ============================================================================
// TESTS
// ============================================================================

// Charge l'API avant les tests : sinon le premier paie tout son chargement et peut dépasser 5 s en CI
beforeAll(async () => {
	await import('../+server');
}, 60_000);

describe('API élève : la copie suit l’affectation', () => {
	beforeEach(() => {
		currentStudent.id = '';
		visibility.visible = true;
	});

	it('niveau guidé : TOUS les élèves reçoivent la version guidée (jamais tirée)', async () => {
		for (const studentId of STUDENTS) {
			const view = await fetchCopy(supabase('guided', true), studentId);
			expect(view.exercises[0].statement).toMatch(/^Guidé/);
		}
	});

	it('le contenu est celui de la VERSION de la ligne, jamais l’ancien contenu de l’exercice', async () => {
		const view = await fetchCopy(supabase('guided', false), STUDENTS[0]);
		expect(view.exercises[0].statement).toMatch(/^Guidé/);
		expect(JSON.stringify(view)).not.toContain('PERIME');
	});

	it('la lecture faite avec les droits de l’élève ne demande pas la version (elle porte la correction)', async () => {
		const mock = supabase('guided', false);
		await fetchCopy(mock, STUDENTS[0]);
		const reads = mock.selects.filter((s) => s.table === 'worksheet_exercises');
		// 1re lecture : l'élève ; 2e : le serveur, pour ces seules lignes
		expect(reads).toHaveLength(2);
		expect(reads[0].columns).not.toContain('exercise_versions');
		expect(reads[1].columns).toContain('exercise_versions');
	});

	it('contenu illisible : une erreur, jamais une fiche vide', async () => {
		const mock = supabase('guided', false);
		serverReads.fail = true;
		try {
			await expect(fetchCopy(mock, STUDENTS[0])).rejects.toMatchObject({ status: 500 });
		} finally {
			serverReads.fail = false;
		}
	});

	it('niveau autonome : TOUS les élèves reçoivent la version autonome', async () => {
		for (const studentId of STUDENTS) {
			const view = await fetchCopy(supabase('autonomous', true), studentId);
			expect(view.exercises[0].statement).toMatch(/^Autonome/);
		}
	});

	it('les variables sont substituées, et la copie est celle de la fonction partagée', async () => {
		const studentId = STUDENTS[2];
		const view = await fetchCopy(supabase('guided', true), studentId);
		const expected = resolveWorksheetExerciseCopy(
			{ line_id: WE_ID, variation_index: null, exercise: twoLevelExercise() },
			assignmentCopyScope(
				{
					id: ASSIGNMENT_ID,
					worksheet_id: WORKSHEET_ID,
					guidance_level: 'guided',
					individualized: true
				},
				{ studentId, locale: 'fr' }
			)
		);
		expect(view.exercises[0].statement).toBe(expected.statement);
		expect(view.exercises[0].correction).toBe(expected.solution);
		expect(view.exercises[0].statement).not.toContain('{{');
	});

	it('non individualisée : la même copie pour toute la classe', async () => {
		const statements = new Set<string>();
		for (const studentId of STUDENTS) {
			statements.add(
				(await fetchCopy(supabase('guided', false), studentId)).exercises[0].statement
			);
		}
		expect(statements.size).toBe(1);
	});

	it('la copie est recalculée : `worksheet_instances` n’est plus lue', async () => {
		const mock = supabase('guided', true);
		await fetchCopy(mock, STUDENTS[0]);
		expect(mock.tablesRead).not.toContain('worksheet_instances');
	});

	it('l’affectation est lue AVEC sa case « individualisés », SANS son niveau (celui de la vue)', async () => {
		// Sans ces colonnes, le mock les fournit quand même : seul le select le dit. Le niveau est
		// celui du groupe de l'élève, rendu par sa vue (ADR 0054), jamais celui de l'affectation
		const mock = supabase('autonomous', true);
		await fetchCopy(mock, STUDENTS[0]);
		const columns = selectedColumns(mock, 'worksheet_assignments');
		expect(columns).not.toMatch(/\bguidance_level\b/);
		expect(columns).toMatch(/\bindividualized\b/);
	});

	// Lot 6 des longueurs (Q-J) : le sens de AB, résolu depuis les thèmes de l'exercice.
	// Donnée nouvelle pour l'élève : « length » ou « product », jamais le thème lui-même.
	it('le sens de AB suit les thèmes de l’exercice, lu par le select', async () => {
		const geometry = await fetchCopy(
			supabase('guided', false, {
				...twoLevelExercise(),
				theme_links: themeLinks('Triangles', 'geometrie-avec-quoi')
			}),
			STUDENTS[0]
		);
		expect(geometry.exercises[0].capital_pairs).toBe('length');
		const matrices = supabase('guided', false, {
			...twoLevelExercise(),
			theme_links: themeLinks('Calcul matriciel', 'matrices')
		});
		expect((await fetchCopy(matrices, STUDENTS[0])).exercises[0].capital_pairs).toBe('product');
		expect(selectedColumns(matrices, 'worksheet_exercises')).toMatch(/\bexercise_theme_links\b/);
		expect(JSON.stringify((await fetchCopy(matrices, STUDENTS[0])).exercises[0])).not.toContain(
			'Calcul matriciel'
		);
	});

	// ADR 0030 : les options du type de la fiche arrivent à l'élève, qui les lit
	// par la même règle que le prof. Le schéma de réponse retire les clés qu'il
	// ne connaît pas : ce test passe par lui.
	it('les options du type de la fiche arrivent à l’élève', async () => {
		const options = await fetchCopy(
			supabase('guided', false, twoLevelExercise(), {
				show_points: true,
				calculator: 'forbidden',
				answers_on_sheet: true,
				due_date: '2026-11-12',
				show_student_name: true,
				numbering_style: 'roman'
			}),
			STUDENTS[0]
		);
		expect(options).toMatchObject({
			show_points: true,
			calculator: 'forbidden',
			answers_on_sheet: true,
			due_date: '2026-11-12',
			show_student_name: true
		});
		// Ancienne clé : plus transmise
		expect(options).not.toHaveProperty('numbering_style');

		// Options absentes : absentes de la vue
		const bare = await fetchCopy(supabase('guided', false), STUDENTS[0]);
		expect(bare.show_points).toBeUndefined();
		expect(bare.calculator).toBeUndefined();
	});

	// Lot 3 : les cadres de réponse. La taille vient du corrigé de la copie de
	// l'élève, calculée ici : l'élève dont la correction est masquée a les mêmes
	// cadres que le prof, sans recevoir le texte du corrigé (audit S1, S2).
	it('correction MASQUÉE, mode question : les tailles du vrai corrigé, sans son texte', async () => {
		visibility.visible = false;
		const view = await fetchCopy(
			supabase('guided', false, framedExercise(), { answers_on_sheet: true }, 'assessment'),
			STUDENTS[0]
		);
		const exercise = view.exercises[0];
		expect(exercise.correction_visible).toBe(false);
		expect(exercise.correction).toBeNull();
		expect(exercise.answers).toBeNull();
		// Calculées sur le corrigé (une réponse courte, une longue), pas sur `null`
		// (qui donnerait « moyen » partout) ; pas de cadre d'exercice en mode question.
		// En lignes (lot 4) : petit = 3, grand = 8
		expect(exercise.printed_frame_lines).toEqual({ questions: [3, 8] });
		expect(JSON.stringify(view)).not.toContain(SECRET);
	});

	it('correction MASQUÉE, mode exercice : la hauteur seule, d’après le vrai corrigé', async () => {
		visibility.visible = false;
		const view = await fetchCopy(
			supabase(
				'guided',
				false,
				framedExercise(),
				{ answers_on_sheet: true, answer_frames: 'exercise' },
				'exam'
			),
			STUDENTS[0]
		);
		expect(view.answer_frames).toBe('exercise');
		// 7 cm : 9 lignes (lot 4)
		expect(view.exercises[0].printed_frame_lines).toEqual({ exercise: 9 });
		expect(JSON.stringify(view)).not.toContain(SECRET);
	});

	it('énoncé sans question numérotée : la hauteur seule, d’après le corrigé', async () => {
		const view = await fetchCopy(
			supabase('guided', false, twoLevelExercise(), { answers_on_sheet: true }, 'exam'),
			STUDENTS[0]
		);
		// « Guidé : 3a » : une ligne, petit cadre, 3 lignes (`null` donnerait 6)
		expect(view.exercises[0].printed_frame_lines).toEqual({ exercise: 3 });
	});

	it('sans réponses sur le sujet (ou type sans l’option) : aucune taille transmise', async () => {
		const without = await fetchCopy(
			supabase('guided', false, twoLevelExercise(), {}, 'exam'),
			STUDENTS[0]
		);
		expect(without.exercises[0].printed_frame_lines).toBeUndefined();
		const worksheet = await fetchCopy(
			supabase('guided', false, twoLevelExercise(), { answers_on_sheet: true }),
			STUDENTS[0]
		);
		expect(worksheet.exercises[0].printed_frame_lines).toBeUndefined();
	});

	// Lot 4 : les lignes réglées par le prof (colonne lue avec la ligne
	// `worksheet_exercises`) arrivent résolues : ce que le PDF imprime, rien d'autre.
	it('lignes réglées par le prof : résolues, correction masquée, sans texte du corrigé', async () => {
		visibility.visible = false;
		const mock = supabase(
			'guided',
			false,
			framedExercise(),
			{ answers_on_sheet: true },
			'assessment',
			{ questions: [0, 12], exercise: 4 }
		);
		const view = await fetchCopy(mock, STUDENTS[0]);
		expect(selectedColumns(mock, 'worksheet_exercises')).toMatch(/\banswer_frame_lines\b/);
		const exercise = view.exercises[0];
		expect(exercise.printed_frame_lines).toEqual({ questions: [0, 12] });
		expect(exercise.correction).toBeNull();
		// La colonne brute ne part pas : seulement les lignes imprimées
		expect(exercise).not.toHaveProperty('answer_frame_lines');
		expect(JSON.stringify(view)).not.toContain(SECRET);
	});

	it('lignes réglées, une seule à null : l’estimation pour elle', async () => {
		visibility.visible = false;
		const view = await fetchCopy(
			supabase('guided', false, framedExercise(), { answers_on_sheet: true }, 'assessment', {
				questions: [null, 2]
			}),
			STUDENTS[0]
		);
		expect(view.exercises[0].printed_frame_lines).toEqual({ questions: [3, 2] });
	});

	it('nombre de questions changé : tout en auto', async () => {
		const view = await fetchCopy(
			supabase('guided', false, framedExercise(), { answers_on_sheet: true }, 'assessment', {
				questions: [1, 1, 1]
			}),
			STUDENTS[0]
		);
		expect(view.exercises[0].printed_frame_lines).toEqual({ questions: [3, 8] });
	});

	it('sans réponses sur le sujet : les lignes réglées ne partent pas', async () => {
		const view = await fetchCopy(
			supabase('guided', false, framedExercise(), {}, 'assessment', { questions: [4, 4] }),
			STUDENTS[0]
		);
		expect(view.exercises[0].printed_frame_lines).toBeUndefined();
	});
});

// Titre d'exercice en anglais (2026-11-25) : la colonne `exercises.translations`
describe('API élève : titre de l’exercice dans la langue de la fiche', () => {
	const translated = () => ({
		...twoLevelExercise(),
		translations: { en: { title: 'Proportionality' } }
	});

	it('fiche anglaise : le titre anglais, lu avec l’exercice', async () => {
		const mock = supabase('guided', false, translated(), { language: 'en' });
		const view = (await fetchCopy(mock, STUDENTS[0])) as unknown as {
			exercises: Array<{ title: string | null }>;
		};
		expect(view.exercises[0].title).toBe('Proportionality');
		expect(selectedColumns(mock, 'worksheet_exercises')).toMatch(
			/exercises\s*\([^)]*\btranslations\b/
		);
	});

	it('fiche française : le titre français, même si l’anglais existe', async () => {
		const view = (await fetchCopy(
			supabase('guided', false, translated()),
			STUDENTS[0]
		)) as unknown as {
			exercises: Array<{ title: string | null }>;
		};
		expect(view.exercises[0].title).toBe('Proportionnalité');
	});

	it('fiche anglaise sans titre anglais : le titre français', async () => {
		const view = (await fetchCopy(
			supabase('guided', false, twoLevelExercise(), { language: 'en' }),
			STUDENTS[0]
		)) as unknown as { exercises: Array<{ title: string | null }> };
		expect(view.exercises[0].title).toBe('Proportionnalité');
	});
});

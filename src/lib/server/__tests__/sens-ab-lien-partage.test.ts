/**
 * Le sens de `AB` dans le PDF d'une fiche ouverte hors distribution (M82)
 * =======================================================================
 *
 * `AB` est un produit dans un exercice de matrices ou de graphes, une longueur ailleurs. La base ne
 * rend pas les thèmes au lecteur d'un lien (cahier, cours) ni à l'élève d'un sujet d'évaluation
 * passée : le serveur les lit, et n'envoie que le sens. Le test va jusqu'au Typst de la page.
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { resolveWorksheetByShareToken } from '../journal-share-tokens';
import { resolveCourseWorksheetByShareToken } from '../course-share-tokens';
import { load } from '../../../routes/(protected)/dashboard/student/cahier-texte/fiche/[id]/+page.server';
import { buildWorksheetCopy } from '#lib/worksheets/worksheet-copy.ts';
import { generateWorksheetTypst } from '#lib/typst/generators/worksheet-generator.ts';
import { withLineCapitalPairs } from '#lib/server/worksheets/line-contents.ts';
import { tableMock, versionedLine } from '#lib/server/worksheets/__tests__/table-mock.ts';
import type { WorksheetWithRelations } from '#lib/types/worksheets.ts';

vi.mock('#lib/server/serviceRoleClient.ts', async () =>
	(await import('#lib/server/worksheets/__tests__/table-mock.ts')).serviceClientMock()
);
vi.mock('#lib/server/middleware/auth.ts', () => ({ requireRole: vi.fn() }));

// ============================================================================
// CONSTANTES
// ============================================================================

const WORKSHEET_ID = '808e2eee-162a-4493-81f6-8a945c81db3c';
const TOKEN = 'abcdefghijklmnop0123';
const LINE_ID = '5b1f3c0e-7d2a-4f7e-9a51-0c2d6b7e8f90';

const CONTENT = {
	id: '02a099dd-ff75-4a75-835b-056cd3565f8f',
	title: 'Calcul',
	shared: null,
	variations: [{ label: 'guided', statement_md: 'Calculer ~AB/2~.', solution_md: 'Fin.' }],
	generic_functions: null
};

/** `~AB/2~` en Typst, dans chaque sens */
const AS_LENGTH = '$display(frac(A B, 2))$';
const AS_PRODUCT = '$A display(frac(B, 2))$';

// ============================================================================
// FONCTIONS
// ============================================================================

function payload(correctionVisible: boolean) {
	return {
		id: WORKSHEET_ID,
		title: 'Fiche',
		description: null,
		type: 'worksheet',
		config: {},
		status: 'published',
		grades: null,
		translations: null,
		total_points: null,
		estimated_duration_minutes: null,
		style_id: null,
		template: null,
		sections: [],
		correction_visible: correctionVisible,
		exercises: [
			{
				id: LINE_ID,
				line_id: LINE_ID,
				worksheet_id: WORKSHEET_ID,
				exercise_id: CONTENT.id,
				section_id: null,
				position: 1,
				points: null,
				variation_index: null,
				translations: null,
				answer_frame_lines: null,
				exercise: CONTENT
			}
		]
	};
}

/** Client dont la RPC rend la fiche ; le client service lit la version et le thème de la ligne */
function client(themeGroup: string | null, correctionVisible: boolean) {
	const theme_links = themeGroup
		? [{ theme: { name: 'Thème', position: 1, group: { key: themeGroup, position: 1 } } }]
		: [];
	tableMock({
		worksheet_exercises: {
			data: [versionedLine({ id: LINE_ID }, { ...CONTENT, theme_links })],
			error: null
		}
	});
	return {
		rpc: vi.fn().mockResolvedValue({ data: payload(correctionVisible), error: null })
	} as never;
}

function pdf(worksheet: unknown): string {
	const fiche = worksheet as WorksheetWithRelations;
	const instance = buildWorksheetCopy(fiche, {
		assignmentId: null,
		worksheetId: fiche.id,
		level: 'guided',
		individualized: false
	});
	return generateWorksheetTypst({ worksheet: fiche, instance, config: {}, mode: 'worksheet' });
}

async function openAsStudent(supabase: never): Promise<unknown> {
	const data = await load({ params: { id: WORKSHEET_ID }, locals: { supabase } } as never);
	return (data as { worksheet: unknown }).worksheet;
}

const OPEN = [
	['lien du cahier', false, (s: never) => resolveWorksheetByShareToken(s, TOKEN, WORKSHEET_ID)],
	[
		'lien du cahier, évaluation passée',
		true,
		(s: never) => resolveWorksheetByShareToken(s, TOKEN, WORKSHEET_ID)
	],
	[
		'lien du cours',
		false,
		(s: never) => resolveCourseWorksheetByShareToken(s, TOKEN, WORKSHEET_ID)
	],
	['élève, évaluation passée', true, openAsStudent]
] as const;

// ============================================================================
// SUITE
// ============================================================================

describe.each(OPEN)('sens de AB : %s', (_, correctionVisible, open) => {
	beforeEach(() => vi.clearAllMocks());

	it.each([
		['matrices', AS_PRODUCT],
		['graphes', AS_PRODUCT],
		['analyse', AS_LENGTH],
		[null, AS_LENGTH]
	])('thème %s', async (group, expected) => {
		expect(pdf(await open(client(group, correctionVisible)))).toContain(expected);
	});

	it('le lecteur reçoit le sens, jamais les thèmes', async () => {
		const worksheet = await open(client('matrices', correctionVisible));
		const text = JSON.stringify(worksheet);
		expect(text).toContain('"capital_pairs":"product"');
		expect(text).not.toContain('theme');
	});
});

it('thèmes illisibles : les lignes repartent telles quelles, la fiche s’ouvre', async () => {
	tableMock({ worksheet_exercises: { data: null, error: { message: 'panne' } } });
	const lines = payload(true).exercises;
	expect(await withLineCapitalPairs(lines)).toEqual(lines);
});

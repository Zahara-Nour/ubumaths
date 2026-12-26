/**
 * Le PDF ouvert par un lien de partage a les cadres du prof, sans la correction
 * =============================================================================
 *
 * Décision de David (2026-10-16) : le visiteur d'un cahier de texte ou d'un
 * cours partagé imprime les mêmes cadres de réponse que le prof. Les RPC
 * `get_worksheet_by_share_token` et `get_course_worksheet_by_share_token`
 * rendent `answer_frame_lines` pour chaque exercice (migration
 * 20261016104000) ; ce test suit la valeur depuis la réponse jsonb de la RPC,
 * à travers la lecture serveur (`resolve…ByShareToken`, dont un schéma Zod
 * qui retirerait une clé non déclarée), jusqu'au Typst que compose la page
 * publique (`PdfPreview` : `buildWorksheetCopy` puis `generateWorksheetTypst`).
 *
 * La correction, elle, ne part pas au navigateur (2026-12-22) : les cadres, qui se mesurent sur
 * elle, sont résolus par le serveur et arrivent tout calculés dans `answer_frame_lines`.
 */
import { describe, expect, it, vi } from 'vitest';
import { resolveWorksheetByShareToken } from '../journal-share-tokens';
import { resolveCourseWorksheetByShareToken } from '../course-share-tokens';
import { buildWorksheetCopy } from '#lib/worksheets/worksheet-copy.ts';
import { generateWorksheetTypst } from '#lib/typst/generators/worksheet-generator.ts';
import { answerFrameLinesToCm } from '#lib/worksheets/document/answer-frame-lines.ts';
import { tableMock, versionedLine } from '#lib/server/worksheets/__tests__/table-mock.ts';
import type { ContentLocale } from '#lib/types/locale.ts';
import type { WorksheetWithRelations } from '#lib/types/worksheets.ts';

vi.mock('#lib/server/serviceRoleClient.ts', async () =>
	(await import('#lib/server/worksheets/__tests__/table-mock.ts')).serviceClientMock()
);

// ============================================================================
// CONSTANTES
// ============================================================================

const WORKSHEET_ID = '808e2eee-162a-4493-81f6-8a945c81db3c';
const TOKEN = 'abcdefghijklmnop0123';

/** Un exercice à deux questions, deux réponses courtes */
const CONTENT = {
	id: '02a099dd-ff75-4a75-835b-056cd3565f8f',
	title: 'Deux questions',
	variables: null,
	shared: null,
	variations: [
		{
			label: 'guided',
			statement_md: '1. QUESTIONUN\n2. QUESTIONDEUX',
			solution_md: `1. SECRET $3$\n2. SECRET ${'une justification bien longue '.repeat(20)}`,
			answers_md: 'SECRET 3 et 4',
			translations: {
				en: { statement_md: '1. ONE\n2. TWO', solution_md: 'SECRET', answers_md: 'SECRET' }
			}
		}
	],
	generic_functions: null
};

/** Réglages du prof : question 1 sans cadre, question 2 au plafond ; cadre unique */
const QUESTION_LINES = { questions: [0, 25] };
const EXERCISE_LINES = { exercise: 7 };

function exerciseRow(id: string, position: number, lines: unknown) {
	return {
		id,
		line_id: id,
		worksheet_id: WORKSHEET_ID,
		exercise_id: CONTENT.id,
		section_id: null,
		position,
		points: null,
		is_essential: false,
		custom_instructions: null,
		variant_mode: 'none',
		variant_config: {},
		variation_index: null,
		translations: null,
		answer_frame_lines: lines,
		exercise: CONTENT
	};
}

/** La réponse jsonb de la RPC, clé pour clé (migration 20261016104000) */
function rpcPayload(config: Record<string, unknown>) {
	return {
		id: WORKSHEET_ID,
		title: 'Évaluation partagée',
		description: null,
		type: 'assessment',
		config,
		status: 'published',
		grades: null,
		translations: null,
		total_points: null,
		estimated_duration_minutes: null,
		style_id: null,
		template: null,
		sections: [],
		exercises: [
			exerciseRow('5b1f3c0e-7d2a-4f7e-9a51-0c2d6b7e8f90', 1, QUESTION_LINES),
			exerciseRow('6c2f4d1f-8e3b-4a8f-8b62-1d3e7c8f9a01', 2, null)
		]
	};
}

const FRAME = /rect\(width: 100%, height: ([\d.]+)cm/g;

// ============================================================================
// FONCTIONS
// ============================================================================

function frames(typst: string): number[] {
	return [...typst.matchAll(FRAME)].map((m) => Number(m[1]));
}

/** Un client dont la RPC rend `payload` ; `content` : la version lue par le serveur */
function client(
	payload: ReturnType<typeof rpcPayload>,
	content: Record<string, unknown> = CONTENT
) {
	// Le contenu que lit le serveur (client service)
	tableMock({
		worksheet_exercises: {
			data: payload.exercises.map((line) => versionedLine({ id: line.id }, content)),
			error: null
		}
	});
	return { rpc: vi.fn().mockResolvedValue({ data: payload, error: null }) } as never;
}

/** Le Typst que compose `PdfPreview` pour une fiche (copie hors affectation, niveau guidé) */
function pdf(worksheet: WorksheetWithRelations, locale: ContentLocale = 'fr'): string {
	const instance = buildWorksheetCopy(worksheet, {
		assignmentId: null,
		worksheetId: worksheet.id,
		level: 'guided',
		individualized: false,
		locale
	});
	return generateWorksheetTypst({
		worksheet,
		instance,
		config: worksheet.config || {},
		mode: 'worksheet'
	});
}

const OPEN = [
	['cahier de texte', resolveWorksheetByShareToken],
	['cours partagé', resolveCourseWorksheetByShareToken]
] as const;

// ============================================================================
// SUITE
// ============================================================================

describe.each(OPEN)('PDF ouvert par le lien du %s', (_, resolve) => {
	it('la correction ne part pas, l’énoncé reste', async () => {
		const shared = await resolve(
			client(rpcPayload({ answers_on_sheet: true })),
			TOKEN,
			WORKSHEET_ID
		);
		const text = JSON.stringify(shared);
		expect(text).not.toContain('SECRET');
		expect(text).toContain('QUESTIONUN');
	});

	it('fiche en anglais : l’énoncé anglais, sans la correction', async () => {
		const payload = rpcPayload({ language: 'en', answers_on_sheet: true });
		const shared = await resolve(client(payload), TOKEN, WORKSHEET_ID);
		expect(JSON.stringify(shared)).not.toContain('SECRET');
		const visitor = pdf(shared as unknown as WorksheetWithRelations, 'en');
		expect(visitor).toContain('ONE');
		expect(visitor).toBe(pdf(payload as unknown as WorksheetWithRelations, 'en'));
	});

	it('mêmes cadres quand la base ne donne déjà plus la correction', async () => {
		const payload = rpcPayload({ answers_on_sheet: true });
		const teacher = frames(pdf(payload as unknown as WorksheetWithRelations));
		const bare = structuredClone(payload);
		for (const line of bare.exercises) {
			line.exercise.variations = [
				{ label: 'guided', statement_md: CONTENT.variations[0].statement_md }
			] as never;
		}
		const shared = await resolve(client(bare), TOKEN, WORKSHEET_ID);
		expect(frames(pdf(shared as unknown as WorksheetWithRelations))).toEqual(teacher);
	});

	it('valeurs tirées, sans contenu commun : les mêmes que pour le prof, jamais `{{a}}`', async () => {
		const payload = rpcPayload({});
		const content = {
			...CONTENT,
			variations: [
				{
					label: 'guided',
					statement_md: 'Calcule {{a}} fois 3.',
					solution_md: 'SECRET {{eval:3*{{a}}}}',
					variables: [{ name: 'a', expression: '{{2..99}}' }]
				}
			]
		};
		for (const line of payload.exercises) line.exercise = content as never;
		const shared = await resolve(client(payload, content), TOKEN, WORKSHEET_ID);
		const visitor = pdf(shared as unknown as WorksheetWithRelations);
		expect(visitor).toMatch(/Calcule \d+ fois 3/);
		expect(visitor).toBe(pdf(payload as unknown as WorksheetWithRelations));
	});

	it('L237 : les formules ne partent pas, l’énoncé arrive rempli', async () => {
		const content = {
			...CONTENT,
			variables: [{ name: 'ancien', expression: 'FORMULEANCIENNE' }],
			shared: {
				variables: [
					{ name: 'a', expression: '{{5..9}}' },
					{ name: 'FORMULE', expression: '{{eval:{{a}}*2}}' }
				]
			},
			variations: [
				{
					label: 'autonomous',
					statement_md: 'AUTREVERSION {{b}}',
					variables: [{ name: 'b', expression: '{{2..4}}' }]
				},
				{
					label: 'guided',
					statement_md: 'Côtés {{a}} et {{b}}.',
					solution_md: 'SECRET {{FORMULE}}',
					variables: [{ name: 'b', expression: '{{2..4}}' }],
					hints: [{ id: 'h', type: 'ubumark', title: 'Aide', content: 'INDICE {{a}} {{eval:a*2}}' }]
				}
			]
		};
		const payload = rpcPayload({ answers_on_sheet: true });
		// La fiche impose la seconde version à la seconde ligne
		payload.exercises[1].variation_index = 1 as never;
		for (const line of payload.exercises) line.exercise = content as never;

		const shared = await resolve(client(payload, content), TOKEN, WORKSHEET_ID);
		const text = JSON.stringify(shared);
		for (const hidden of [
			'FORMULE',
			'expression',
			'..',
			'SECRET',
			'AUTREVERSION',
			'INDICE',
			'{{a}}',
			'{{b}}'
		])
			expect(text).not.toContain(hidden);

		const visitor = pdf(shared as unknown as WorksheetWithRelations);
		expect(visitor).toMatch(/Côtés \d et \d/);
		expect(visitor).toBe(pdf(payload as unknown as WorksheetWithRelations));
	});

	it('L237 : même PDF quand la base ne donne plus les variables', async () => {
		const content = {
			...CONTENT,
			variations: [
				{
					label: 'guided',
					statement_md: 'Calcule {{a}} fois 3.',
					solution_md: 'SECRET',
					variables: [{ name: 'a', expression: '{{2..99}}' }]
				}
			]
		};
		const payload = rpcPayload({});
		for (const line of payload.exercises) line.exercise = content as never;
		const teacher = pdf(payload as unknown as WorksheetWithRelations);
		const bare = structuredClone(payload);
		for (const line of bare.exercises) {
			line.exercise = { id: CONTENT.id, title: CONTENT.title, generic_functions: null } as never;
		}
		const shared = await resolve(client(bare, content), TOKEN, WORKSHEET_ID);
		expect(pdf(shared as unknown as WorksheetWithRelations)).toBe(teacher);
	});

	it('contenu illisible : une erreur, jamais une fiche à trous', async () => {
		const supabase = client(rpcPayload({}));
		tableMock({ worksheet_exercises: { data: [], error: null } });
		await expect(resolve(supabase, TOKEN, WORKSHEET_ID)).rejects.toThrow('sans contenu lisible');
	});

	it('`answer_frame_lines` arrive résolu : réglage du prof, sinon taille du corrigé', async () => {
		const shared = await resolve(
			client(rpcPayload({ answers_on_sheet: true })),
			TOKEN,
			WORKSHEET_ID
		);
		const exercises = (shared?.exercises ?? []) as { answer_frame_lines: unknown }[];

		expect(exercises.map((exercise) => exercise.answer_frame_lines)).toEqual([
			QUESTION_LINES,
			{ questions: [3, 8] }
		]);
	});

	it('mode question : les cadres du prof (0 ligne : aucun ; 25 lignes : 20 cm ; auto sinon)', async () => {
		const payload = rpcPayload({ answers_on_sheet: true });
		const shared = await resolve(client(payload), TOKEN, WORKSHEET_ID);
		const visitor = frames(pdf(shared as unknown as WorksheetWithRelations));
		// Le prof : la même fiche, lue en base avec ses exercices
		const teacher = frames(pdf(payload as unknown as WorksheetWithRelations));

		expect(visitor).toEqual(teacher);
		// Exercice 1 : question 1 sans cadre, question 2 au plafond ; exercice 2 : auto (3 et 8 lignes)
		expect(visitor).toEqual([
			answerFrameLinesToCm(25),
			answerFrameLinesToCm(3),
			answerFrameLinesToCm(8)
		]);
	});

	it('mode exercice : le cadre unique réglé', async () => {
		const payload = rpcPayload({ answers_on_sheet: true, answer_frames: 'exercise' });
		payload.exercises[0].answer_frame_lines = EXERCISE_LINES;
		const shared = await resolve(client(payload), TOKEN, WORKSHEET_ID);
		const visitor = frames(pdf(shared as unknown as WorksheetWithRelations));

		expect(visitor).toEqual(frames(pdf(payload as unknown as WorksheetWithRelations)));
		expect(visitor[0]).toBe(answerFrameLinesToCm(7));
	});

	it('sans « réponses sur le sujet » : aucun cadre, même avec des lignes réglées', async () => {
		const shared = await resolve(client(rpcPayload({})), TOKEN, WORKSHEET_ID);
		expect(frames(pdf(shared as unknown as WorksheetWithRelations))).toEqual([]);
	});
});

describe('sujet d’évaluation passée, par le lien du cahier', () => {
	it('la base a ouvert la correction : elle part avec la fiche', async () => {
		const payload = { ...rpcPayload({ answers_on_sheet: true }), correction_visible: true };
		const shared = await resolveWorksheetByShareToken(client(payload), TOKEN, WORKSHEET_ID);
		// Transmise telle quelle, plus le sens de `AB` de chaque exercice (M82)
		expect(shared).toEqual({
			...payload,
			exercises: payload.exercises.map((line) => ({
				...line,
				exercise: { ...line.exercise, capital_pairs: 'length' }
			}))
		});
	});
});

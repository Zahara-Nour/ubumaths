/**
 * Sujets d'examen (ADR 0058, PR 3) : entrée validée, sujet en double rendu au lieu
 * d'être refusé, refus de la base traduits. Les droits de la base sont prouvés par
 * tests/integration/sujets-examen.test.ts.
 */
import { describe, it, expect } from 'vitest';
import { createFakeSupabase, type Call } from '#lib/server/__tests__/helpers/fake-supabase.ts';
import {
	createExamPaper,
	examPaperInputSchema,
	listExamPapers,
	type ExamPaperInput
} from '#lib/server/exam-papers.ts';

const BAC = '11111111-1111-4111-8111-111111111111';

const INPUT: ExamPaperInput = {
	source_type_id: BAC,
	year: 2025,
	month: 6,
	centre: 'Métropole',
	day: 1,
	variant: null
};

const ROW = {
	id: 'p1',
	year: 2025,
	month: 6,
	centre: 'Métropole',
	exam_paper_label: 'Bac 2025 Métropole juin J1'
};

describe('examPaperInputSchema', () => {
	it('accepte un sujet complet', () => {
		expect(examPaperInputSchema.safeParse(INPUT).success).toBe(true);
	});

	it('un centre vide ou blanc devient absent, un centre est rogné', () => {
		expect(examPaperInputSchema.parse({ ...INPUT, centre: '   ' }).centre).toBeNull();
		expect(examPaperInputSchema.parse({ ...INPUT, centre: ' Asie ' }).centre).toBe('Asie');
	});

	it.each([
		['mois 13', { month: 13 }],
		['jour 4', { day: 4 }],
		['année 1999', { year: 1999 }],
		['précision inconnue', { variant: 'pirate' }],
		['examen sans UUID', { source_type_id: 'bac' }],
		['centre trop long', { centre: 'x'.repeat(61) }],
		['centre avec retour à la ligne', { centre: 'Métro\npole' }],
		['centre avec renversement de sens', { centre: 'Métropole\u202e' }],
		['clé en trop', { created_by: BAC }]
	])('refuse : %s', (_name, fields) => {
		expect(examPaperInputSchema.safeParse({ ...INPUT, ...fields }).success).toBe(false);
	});
});

describe('createExamPaper', () => {
	it('crée le sujet et rend son nom', async () => {
		const fake = createFakeSupabase(() => ({ data: ROW }));
		const result = await createExamPaper(fake.client, INPUT);
		expect(result).toEqual({
			ok: true,
			existed: false,
			paper: {
				id: 'p1',
				year: 2025,
				month: 6,
				centre: 'Métropole',
				label: 'Bac 2025 Métropole juin J1'
			}
		});
	});

	it('un sujet en double rend le sujet existant, centre cherché sans casse', async () => {
		let lookup: Call[] = [];
		const fake = createFakeSupabase((_table, calls) => {
			if (calls.some((c) => c.method === 'insert')) {
				return { data: null, error: { code: '23505', message: 'duplicate key' } };
			}
			lookup = calls;
			return { data: [ROW] };
		});
		const result = await createExamPaper(fake.client, { ...INPUT, centre: 'Métro_pole%' });
		expect(result).toMatchObject({ ok: true, existed: true, paper: { id: 'p1' } });
		expect(lookup.find((c) => c.method === 'ilike')?.args).toEqual(['centre', 'Métro\\_pole\\%']);
		expect(lookup.find((c) => c.method === 'is')?.args).toEqual(['variant', null]);
	});

	it.each([
		['42501', 403],
		['23514', 400],
		['23503', 400],
		['XX000', 500]
	])('refus %s de la base → %i', async (code, status) => {
		const fake = createFakeSupabase(() => ({ data: null, error: { code, message: 'refus' } }));
		const result = await createExamPaper(fake.client, INPUT);
		expect(result).toMatchObject({ ok: false, status });
	});
});

describe('listExamPapers', () => {
	it('du plus récent au plus ancien, puis par nom', async () => {
		const fake = createFakeSupabase(() => ({
			data: [
				{
					id: 'a',
					year: 2024,
					month: 6,
					centre: 'Asie',
					exam_paper_label: 'Bac 2024 Asie juin J1'
				},
				ROW,
				{ id: 'b', year: 2025, month: 6, centre: 'Asie', exam_paper_label: 'Bac 2025 Asie juin J1' }
			]
		}));
		const papers = await listExamPapers(fake.client);
		expect(papers.map((p) => p.id)).toEqual(['b', 'p1', 'a']);
	});
});

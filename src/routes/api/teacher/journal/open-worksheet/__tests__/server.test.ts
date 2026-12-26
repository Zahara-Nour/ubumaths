/**
 * /api/teacher/journal/open-worksheet — « L'ouvrir à la classe » (ADR 0053, PR 2)
 * ===============================================================================
 *
 * Points 2 et 14 : distribue la fiche à la classe sans chapitre, rend ses
 * distributions ; échec → 500 et message, rien d'autre.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { createFakeSupabase } from '#lib/server/__tests__/helpers/fake-supabase.ts';

const mocks = vi.hoisted(() => ({
	distribute: vi.fn(),
	readDistributions: vi.fn(),
	unreleased: vi.fn()
}));

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRoles: async () => ({ user: { id: 'prof-1' } })
}));
vi.mock('#lib/server/chapters-publication.ts', () => ({
	distributeWorksheetToClass: mocks.distribute
}));
vi.mock('#lib/server/journal-homework-worksheets.ts', () => ({
	readClassDistributions: mocks.readDistributions
}));

vi.mock('#lib/server/journal-assessments.ts', () => ({
	isUnreleasedAssessmentWorksheet: mocks.unreleased,
	UNRELEASED_ASSESSMENT_REFUSAL: 'sujet pas encore passé'
}));

import { POST } from '../+server';

const CLASSE = '0c000000-0000-4000-8000-000000000001';
const FICHE = '11111111-1111-4111-8111-111111111111';
const DISTRIBUTION = { id: 'd-1', title: null, openedAt: '2026-12-12T08:00:00Z' };

async function post(body: unknown, options: { noClass?: boolean } = {}) {
	const db = createFakeSupabase((table) =>
		table === 'classes' ? { data: options.noClass ? null : { id: CLASSE } } : { data: [] }
	);
	const request = new Request('http://localhost/api/teacher/journal/open-worksheet', {
		method: 'POST',
		body: typeof body === 'string' ? body : JSON.stringify(body)
	});
	return POST({ request, locals: { supabase: db.client } } as never);
}

beforeEach(() => {
	mocks.distribute.mockReset().mockResolvedValue({ distributed: true, error: null });
	mocks.readDistributions.mockReset().mockResolvedValue(new Map([[FICHE, [DISTRIBUTION]]]));
	mocks.unreleased.mockReset().mockResolvedValue(false);
});

describe('POST open-worksheet', () => {
	it('distribue la fiche à la classe et rend ses distributions', async () => {
		const response = await post({ classId: CLASSE, worksheetId: FICHE });
		expect(response.status).toBe(200);
		expect(await response.json()).toEqual({ distributions: [DISTRIBUTION] });
		expect(mocks.distribute).toHaveBeenCalledWith(FICHE, CLASSE, 'prof-1', expect.anything());
	});

	it('sujet d’une évaluation pas encore passée : 400, rien n’est distribué (L188)', async () => {
		mocks.unreleased.mockResolvedValue(true);
		const response = await post({ classId: CLASSE, worksheetId: FICHE });
		expect(response.status).toBe(400);
		expect(await response.json()).toEqual({ error: 'sujet pas encore passé' });
		expect(mocks.distribute).not.toHaveBeenCalled();
	});

	it('sujet illisible : 500, rien n’est distribué (L188)', async () => {
		mocks.unreleased.mockRejectedValue(new Error('illisible'));
		expect((await post({ classId: CLASSE, worksheetId: FICHE })).status).toBe(500);
		expect(mocks.distribute).not.toHaveBeenCalled();
	});

	it('corps invalide : 400, rien n’est distribué', async () => {
		expect((await post('pas du json')).status).toBe(400);
		expect((await post({ classId: 'x', worksheetId: FICHE })).status).toBe(400);
		expect(mocks.distribute).not.toHaveBeenCalled();
	});

	it('classe introuvable (ou inactive) : 404', async () => {
		const response = await post({ classId: CLASSE, worksheetId: FICHE }, { noClass: true });
		expect(response.status).toBe(404);
		expect(mocks.distribute).not.toHaveBeenCalled();
	});

	it('distribution impossible : 500 et le message du point 14', async () => {
		mocks.distribute.mockResolvedValue({ distributed: false, error: new Error('panne') });
		const response = await post({ classId: CLASSE, worksheetId: FICHE });
		expect(response.status).toBe(500);
		expect(await response.json()).toEqual({
			error: 'La fiche n’a pas pu être ouverte à la classe'
		});
	});
});

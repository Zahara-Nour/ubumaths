/**
 * Action « Tout publier » de la page professeur du chapitre
 * =========================================================
 *
 * L'écriture est prouvée par `tests/integration/chapitre-publier-en-lot.test.ts` ;
 * ici : la validation de l'entrée et ce que le professeur lit au retour.
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';

const publishChapterContents = vi.fn();
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: vi.fn(async () => ({ user: { id: 'prof' } }))
}));
vi.mock('#lib/server/chapters-publication-bulk.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('#lib/server/chapters-publication-bulk.ts')>()),
	publishChapterContents
}));

const { actions } = await import('../+page.server');

// Types
type ActionEvent = Parameters<NonNullable<typeof actions.publishMany>>[0];

// Constantes
const CHAPITRE = '11111111-1111-4111-8111-111111111111';
const A = '22222222-2222-4222-8222-222222222222';
const B = '33333333-3333-4333-8333-333333333333';
const ITEMS = [
	{ contentType: 'checklist', itemId: A, label: 'Dériver' },
	{ contentType: 'worksheet', itemId: B, label: 'Sujet du contrôle' }
];

// Functions
function evenement(items: string | null, chapterId = CHAPITRE): ActionEvent {
	const body = new FormData();
	if (items !== null) body.set('items', items);
	return {
		request: new Request('http://localhost/x', { method: 'POST', body }),
		locals: { supabase: {} },
		params: { classId: 'classe', chapterId }
	} as unknown as ActionEvent;
}

beforeEach(() => {
	publishChapterContents.mockReset().mockResolvedValue({ publishedCount: 2, refused: [] });
});

describe('publishMany', () => {
	it('publie les éléments reçus dans le chapitre de l’adresse', async () => {
		const r = await actions.publishMany!(evenement(JSON.stringify(ITEMS)));

		expect(r).toMatchObject({ success: true, action: 'publishMany', publishedCount: 2 });
		expect(r).not.toHaveProperty('warning');
		expect(publishChapterContents.mock.calls[0][0]).toMatchObject({
			chapterId: CHAPITRE,
			teacherId: 'prof'
		});
	});

	it.each([
		['absent', null],
		['pas du JSON', '{'],
		['liste vide', '[]'],
		['type inconnu', JSON.stringify([{ contentType: 'profiles', itemId: A, label: 'x' }])],
		[
			'identifiant invalide',
			JSON.stringify([{ contentType: 'checklist', itemId: 'x', label: 'x' }])
		],
		['trop d’éléments', JSON.stringify(Array.from({ length: 301 }, () => ITEMS[0]))]
	])('refuse une entrée invalide (%s), sans rien publier', async (_nom, items) => {
		const r = (await actions.publishMany!(evenement(items))) as { status?: number };
		expect(r.status).toBe(400);
		expect(publishChapterContents).not.toHaveBeenCalled();
	});

	it('refus partiel : succès, avec le nom et la raison du refusé', async () => {
		publishChapterContents.mockResolvedValue({
			publishedCount: 1,
			refused: [{ contentType: 'worksheet', itemId: B, message: 'Évaluation pas encore passée.' }]
		});

		const r = (await actions.publishMany!(evenement(JSON.stringify(ITEMS)))) as {
			success?: boolean;
			warning?: string;
		};

		expect(r.success).toBe(true);
		expect(r.warning).toContain('Sujet du contrôle');
		expect(r.warning).toContain('Évaluation pas encore passée.');
	});

	it('tout refusé : un échec, pas un succès', async () => {
		publishChapterContents.mockResolvedValue({
			publishedCount: 0,
			refused: [{ contentType: 'worksheet', itemId: B, message: 'Évaluation pas encore passée.' }]
		});

		const r = (await actions.publishMany!(evenement(JSON.stringify(ITEMS)))) as {
			status?: number;
			data?: { error?: string };
		};

		expect(r.status).toBe(409);
		expect(r.data?.error).toContain('Sujet du contrôle');
	});
});

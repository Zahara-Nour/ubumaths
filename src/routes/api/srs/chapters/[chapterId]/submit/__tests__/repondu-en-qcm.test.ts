/**
 * POST /api/srs/chapters/[chapterId]/submit — question répondue en QCM (chantier `revision-qcm`)
 * =======================================================================================
 *
 * Phase 0 validée par David le 2026-12-17 (Q4) : juste en QCM → demi-réussite,
 * « Difficile » (2) pour la révision espacée ; faux → « À revoir » (1) ; la
 * trace dit « répondu en QCM » (`answered_as_choice`). Comme en série.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const applyFsrsReview = vi.hoisted(() => vi.fn());
const loadChapterDeck = vi.hoisted(() => vi.fn());

vi.mock('#lib/server/srs/fsrs-actions.ts', () => ({ applyFsrsReview }));
vi.mock('#lib/server/srs/chapter-deck.ts', () => ({ loadChapterDeck }));
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: async () => ({ user: { id: ELEVE }, profile: { role: 'student' } })
}));
vi.mock('#lib/server/middleware/consent.ts', () => ({ requireConsent: () => {} }));

import { POST } from '../+server';

const ELEVE = '11111111-1111-4111-8111-111111111111';
const CHAPITRE = '22222222-2222-4222-8222-222222222222';
const MODELE = '44444444-4444-4444-8444-444444444444';

/** Lignes envoyées à `skill_attempts` */
let traces: Record<string, unknown>[] = [];

function fauxSupabase() {
	return {
		from: () => ({
			insert: async (row: Record<string, unknown>) => {
				traces.push(row);
				return { error: null };
			}
		})
	};
}

async function reviser(corps: Record<string, unknown>) {
	const request = new Request('http://localhost/x', {
		method: 'POST',
		headers: { 'Content-Type': 'application/json' },
		body: JSON.stringify({ templateId: MODELE, ...corps })
	});
	return POST({
		request,
		params: { chapterId: CHAPITRE },
		locals: { supabase: fauxSupabase() }
	} as never);
}

describe('POST /api/srs/chapters/[chapterId]/submit — répondu en QCM', () => {
	beforeEach(() => {
		traces = [];
		loadChapterDeck.mockReset().mockResolvedValue({ templateIds: [MODELE] });
		applyFsrsReview.mockReset().mockResolvedValue({
			state: 1,
			nextReview: new Date(),
			totalReviews: 1
		});
	});

	it('juste en QCM : « Difficile » pour FSRS, trace « répondu en QCM »', async () => {
		const response = await reviser({ grade: 3, answeredAsChoice: true });
		expect(response.status).toBe(200);
		expect(applyFsrsReview.mock.calls[0][5]).toBe(2);
		expect(traces).toEqual([
			expect.objectContaining({
				grade: 2,
				success: true,
				answered_as_choice: true,
				with_help: false,
				place: 'review'
			})
		]);
	});

	it('faux en QCM : reste « À revoir »', async () => {
		await reviser({ grade: 1, answeredAsChoice: true });
		expect(applyFsrsReview.mock.calls[0][5]).toBe(1);
		expect(traces).toEqual([expect.objectContaining({ grade: 1, answered_as_choice: true })]);
	});

	it('en QCM avec indice : toujours « Difficile », les deux repères', async () => {
		await reviser({ grade: 3, answeredAsChoice: true, withHelp: true });
		expect(applyFsrsReview.mock.calls[0][5]).toBe(2);
		expect(traces).toEqual([
			expect.objectContaining({ grade: 2, answered_as_choice: true, with_help: true })
		]);
	});

	it('sans QCM : « Bien », trace « pas en QCM » (inchangé)', async () => {
		await reviser({ grade: 3 });
		expect(applyFsrsReview.mock.calls[0][5]).toBe(3);
		expect(traces).toEqual([expect.objectContaining({ grade: 3, answered_as_choice: false })]);
	});

	it('refuse un « répondu en QCM » qui n’est pas un booléen', async () => {
		const response = await reviser({ grade: 3, answeredAsChoice: 'oui' });
		expect(response.status).toBe(400);
		expect(applyFsrsReview).not.toHaveBeenCalled();
	});
});

/**
 * POST /api/srs/review/submit — question répondue en QCM (chantier `revision-qcm`)
 * =========================================================================
 *
 * Phase 0 validée par David le 2026-12-17 (Q4) : juste en QCM → demi-réussite,
 * « Difficile » (2) pour la révision espacée ; faux → « À revoir » (1) ; la
 * trace dit « répondu en QCM » (`answered_as_choice`). Comme en série.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const applyFsrsReview = vi.hoisted(() => vi.fn());
const ensureProgrammeDeckCard = vi.hoisted(() => vi.fn());

vi.mock('#lib/server/srs/fsrs-actions.ts', () => ({ applyFsrsReview }));
vi.mock('#lib/server/srs/programme-deck.ts', () => ({ ensureProgrammeDeckCard }));
// Écrit au client service : sans ce double, chaque test part sur le réseau (L283)
vi.mock('#lib/server/srs/review-session-stats.ts', () => ({ recordReviewSessionCard: vi.fn() }));
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireAuth: async () => ({ user: { id: ELEVE }, profile: { role: 'student' } })
}));
vi.mock('#lib/server/middleware/consent.ts', () => ({ requireConsent: () => {} }));

import { POST } from '../+server';

const ELEVE = '11111111-1111-4111-8111-111111111111';
const CARTE = '22222222-2222-4222-8222-222222222222';
const PAQUET = '33333333-3333-4333-8333-333333333333';
const MODELE = '44444444-4444-4444-8444-444444444444';

/** Le modèle lié à la carte, tel que la RLS le rend à l'élève (null = caché). */
/** Lignes envoyées à `skill_attempts` */
let traces: Record<string, unknown>[] = [];
/** Type de la carte révisée */
let typeCarte: 'template' | 'custom' = 'template';

let modeleLu: {
	options: unknown;
	status: string;
	question_template_points: { point_id: string }[];
} | null;

function fauxSupabase() {
	return {
		from(table: string) {
			if (table === 'srs_cards') {
				return {
					select: () => ({
						eq: () => ({
							single: async () => ({
								data: {
									id: CARTE,
									deck_id: PAQUET,
									card_type: typeCarte,
									template_id: typeCarte === 'template' ? MODELE : null,
									question_templates: modeleLu
								},
								error: null
							})
						})
					})
				};
			}
			if (table === 'srs_decks') {
				return {
					select: () => ({
						eq: () => ({
							eq: () => ({
								single: async () => ({ data: { id: PAQUET, owner_id: ELEVE }, error: null })
							})
						})
					})
				};
			}
			if (table === 'skill_attempts') {
				return {
					insert: async (row: Record<string, unknown>) => {
						traces.push(row);
						return { error: null };
					}
				};
			}
			// srs_review_sessions
			return {
				select: () => ({
					eq: () => ({
						eq: () => ({
							gte: () => ({
								order: () => ({
									limit: () => ({ maybeSingle: async () => ({ data: null, error: null }) })
								})
							})
						})
					})
				}),
				insert: async () => ({ error: null })
			};
		}
	};
}

async function reviser(corps: Record<string, unknown>) {
	const request = new Request('http://localhost/api/srs/review/submit', {
		method: 'POST',
		headers: { 'Content-Type': 'application/json' },
		body: JSON.stringify({ cardId: CARTE, deckId: PAQUET, ...corps })
	});
	return POST({ request, locals: { supabase: fauxSupabase() } } as never);
}

describe('POST /api/srs/review/submit — répondu en QCM', () => {
	beforeEach(() => {
		traces = [];
		typeCarte = 'template';
		modeleLu = { options: null, status: 'published', question_template_points: [] };
		applyFsrsReview.mockReset().mockResolvedValue({
			difficulty: 5,
			stability: 1,
			state: 1,
			nextReview: new Date(),
			totalReviews: 1
		});
		ensureProgrammeDeckCard.mockReset().mockResolvedValue(undefined);
	});

	it('corrigée par l’application (saisie, QCM) : origine « corrigé », même note', async () => {
		await reviser({ grade: 3, corrected: true });
		await reviser({ grade: 3, corrected: true, answeredAsChoice: true });
		await reviser({ grade: 1, corrected: true });
		await reviser({ grade: 3 });
		expect(traces.map((t) => [t.source, t.grade, t.place])).toEqual([
			['auto', 3, 'review'],
			['auto', 2, 'review'],
			['auto', 1, 'review'],
			['student_self', 3, 'review']
		]);
	});

	it('carte de cours (ou modèle illisible) dite « corrigée » : reste « déclaré »', async () => {
		modeleLu = {
			options: { courseCard: true },
			status: 'published',
			question_template_points: []
		} as never;
		await reviser({ grade: 3, corrected: true });
		// Modèle illisible (dépublié) : sa nature est inconnue, même réponse
		modeleLu = null;
		await reviser({ grade: 3, corrected: true });
		expect(traces.map((t) => t.source)).toEqual(['student_self', 'student_self']);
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

	it('carte personnelle : « répondu en QCM » ignoré, note gardée', async () => {
		typeCarte = 'custom';
		await reviser({ grade: 3, answeredAsChoice: true });
		expect(applyFsrsReview.mock.calls[0][5]).toBe(3);
		expect(traces).toEqual([]);
	});
});

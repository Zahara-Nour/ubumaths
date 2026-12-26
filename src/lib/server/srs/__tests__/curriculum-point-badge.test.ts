/**
 * Unit tests for curriculum-point-badge.ts
 * =================================
 *
 * Tests les 4 fonctions exportées du helper de badge FSRS agrégé.
 *
 * Couverture :
 *   - templateToBadge (pure) : règle de mapping (state, nextReview) → badge
 *     pour 5 sorties possibles + cas spéciaux (state='new', nextReview=null).
 *   - worstBadge (pure) : agrégation par priorité descendante.
 *   - aggregateBadge (pure) : composition templateToBadge + worstBadge.
 *   - computePointBadges (avec mock Supabase) : une demande `my_point_badges`.
 *
 * Source : src/lib/server/srs/curriculum-point-badge.ts (refonte chantier 2026-06-10)
 * Spec    : docs/archive/wip/srs-fsrs-spec-tdd.md §5 + docs/systeme/srs.md §5
 */

import { describe, it, expect, vi } from 'vitest';
import {
	templateToBadge,
	worstBadge,
	aggregateBadge,
	computePointBadges,
	computeStudentPointBadges,
	RPC_MAX_POINTS,
	BADGE_LABEL,
	BADGE_VISUAL,
	BADGE_PRIORITY,
	type CurriculumPointBadge
} from '../curriculum-point-badge';
import { IN_CHUNK_SIZE } from '#lib/server/utils/chunked-in.ts';

// ============================================================================
// templateToBadge — règle de mapping pour 1 template
// ============================================================================

describe('templateToBadge', () => {
	const now = Date.now();
	const pastDate = (msAgo: number) => new Date(now - msAgo).toISOString();
	const futureDate = (msAhead: number) => new Date(now + msAhead).toISOString();

	describe('state = "new" — cas spécial', () => {
		it('returns en_apprentissage when state=new and nextReview is in the past', () => {
			expect(templateToBadge('new', pastDate(1000), now)).toBe('en_apprentissage');
		});

		it('returns en_apprentissage when state=new and nextReview is in the future', () => {
			expect(templateToBadge('new', futureDate(86_400_000), now)).toBe('en_apprentissage');
		});

		it('returns en_apprentissage when state=new and nextReview is null', () => {
			expect(templateToBadge('new', null, now)).toBe('en_apprentissage');
		});

		it('returns en_apprentissage when state=new and nextReview equals now', () => {
			expect(templateToBadge('new', new Date(now).toISOString(), now)).toBe('en_apprentissage');
		});
	});

	describe('nextReview = null — cas dégradé', () => {
		it('returns en_apprentissage when state=learning and nextReview is null', () => {
			expect(templateToBadge('learning', null, now)).toBe('en_apprentissage');
		});

		it('returns en_apprentissage when state=review and nextReview is null', () => {
			expect(templateToBadge('review', null, now)).toBe('en_apprentissage');
		});

		it('returns en_apprentissage when state=relearning and nextReview is null', () => {
			expect(templateToBadge('relearning', null, now)).toBe('en_apprentissage');
		});
	});

	// « à remédier » suppose un échec : `learning` (réussie une fois) due → à renforcer
	// (chantier `fsrs`, Q6)
	describe('state = "learning" — apprentissage initial', () => {
		it('returns a_renforcer when learning + nextReview in past (never failed)', () => {
			expect(templateToBadge('learning', pastDate(86_400_000), now)).toBe('a_renforcer');
		});

		it('returns en_apprentissage when learning + nextReview in future', () => {
			expect(templateToBadge('learning', futureDate(86_400_000), now)).toBe('en_apprentissage');
		});

		it('treats nextReview exactly equal to nowMs as due (a_renforcer)', () => {
			// Convention : nextReviewMs <= nowMs → isDue=true.
			expect(templateToBadge('learning', new Date(now).toISOString(), now)).toBe('a_renforcer');
		});
	});

	describe('state = "relearning" — réapprentissage après chute', () => {
		it('returns a_remedier when relearning + nextReview in past', () => {
			expect(templateToBadge('relearning', pastDate(3600_000), now)).toBe('a_remedier');
		});

		it('returns en_apprentissage when relearning + nextReview in future', () => {
			expect(templateToBadge('relearning', futureDate(86_400_000), now)).toBe('en_apprentissage');
		});
	});

	describe('state = "review" — maintenance d une carte stable', () => {
		it('returns a_renforcer when review + nextReview in past', () => {
			expect(templateToBadge('review', pastDate(86_400_000), now)).toBe('a_renforcer');
		});

		it('returns acquise_en_memoire when review + nextReview in future', () => {
			expect(templateToBadge('review', futureDate(86_400_000 * 7), now)).toBe('acquise_en_memoire');
		});

		it('treats nextReview exactly equal to nowMs as due (a_renforcer)', () => {
			expect(templateToBadge('review', new Date(now).toISOString(), now)).toBe('a_renforcer');
		});
	});

	describe('toutes les transitions de l état dérivent isDue cohéremment', () => {
		it('applies the same isDue boundary across all non-new states', () => {
			// nextReview = now → due pour tous les states
			expect(templateToBadge('learning', new Date(now).toISOString(), now)).toBe('a_renforcer');
			expect(templateToBadge('relearning', new Date(now).toISOString(), now)).toBe('a_remedier');
			expect(templateToBadge('review', new Date(now).toISOString(), now)).toBe('a_renforcer');
			// state='new' échappe à cette règle (toujours en_apprentissage)
			expect(templateToBadge('new', new Date(now).toISOString(), now)).toBe('en_apprentissage');
		});
	});
});

// ============================================================================
// worstBadge — priorité descendante
// ============================================================================

describe('worstBadge', () => {
	it('returns non_commencee for empty array', () => {
		expect(worstBadge([])).toBe('non_commencee');
	});

	it('returns the only badge for single-element array', () => {
		expect(worstBadge(['acquise_en_memoire'])).toBe('acquise_en_memoire');
		expect(worstBadge(['a_remedier'])).toBe('a_remedier');
	});

	it('returns a_remedier when present alongside any other badge', () => {
		expect(worstBadge(['acquise_en_memoire', 'a_remedier', 'en_apprentissage'])).toBe('a_remedier');
		expect(worstBadge(['a_renforcer', 'a_remedier'])).toBe('a_remedier');
		expect(worstBadge(['non_commencee', 'a_remedier'])).toBe('a_remedier');
	});

	it('returns a_renforcer when no a_remedier but a_renforcer present', () => {
		expect(worstBadge(['acquise_en_memoire', 'a_renforcer'])).toBe('a_renforcer');
		expect(worstBadge(['en_apprentissage', 'a_renforcer'])).toBe('a_renforcer');
	});

	it('returns en_apprentissage when only en_apprentissage and acquise_en_memoire', () => {
		expect(worstBadge(['acquise_en_memoire', 'en_apprentissage'])).toBe('en_apprentissage');
	});

	it('returns acquise_en_memoire when only acquise_en_memoire and non_commencee', () => {
		expect(worstBadge(['acquise_en_memoire', 'non_commencee'])).toBe('acquise_en_memoire');
	});

	it('returns non_commencee when all elements are non_commencee', () => {
		expect(worstBadge(['non_commencee', 'non_commencee'])).toBe('non_commencee');
	});

	it('handles duplicates without altering result', () => {
		expect(worstBadge(['a_remedier', 'a_remedier', 'a_remedier'])).toBe('a_remedier');
		expect(worstBadge(['acquise_en_memoire', 'acquise_en_memoire'])).toBe('acquise_en_memoire');
	});

	it('respects priority order: a_remedier > a_renforcer > en_apprentissage > acquise_en_memoire > non_commencee', () => {
		const all: CurriculumPointBadge[] = [
			'non_commencee',
			'acquise_en_memoire',
			'en_apprentissage',
			'a_renforcer',
			'a_remedier'
		];
		expect(worstBadge(all)).toBe('a_remedier');
		expect(worstBadge(all.slice(0, 4))).toBe('a_renforcer');
		expect(worstBadge(all.slice(0, 3))).toBe('en_apprentissage');
		expect(worstBadge(all.slice(0, 2))).toBe('acquise_en_memoire');
		expect(worstBadge(all.slice(0, 1))).toBe('non_commencee');
	});
});

// ============================================================================
// aggregateBadge — composition templateToBadge + worstBadge
// ============================================================================

describe('aggregateBadge', () => {
	const now = Date.now();
	const past = new Date(now - 86_400_000).toISOString();
	const future = new Date(now + 86_400_000 * 7).toISOString();

	it('returns non_commencee for empty states array', () => {
		expect(aggregateBadge([], now)).toBe('non_commencee');
	});

	it('returns a_remedier if any state is due + relearning', () => {
		const states = [
			{ card_reference_id: 't1', state: 'review' as const, next_review: future },
			{ card_reference_id: 't2', state: 'relearning' as const, next_review: past }
		];
		expect(aggregateBadge(states, now)).toBe('a_remedier');
	});

	it('returns a_renforcer if any state is due + review (and none in remedier)', () => {
		const states = [
			{ card_reference_id: 't1', state: 'review' as const, next_review: past },
			{ card_reference_id: 't2', state: 'learning' as const, next_review: future }
		];
		expect(aggregateBadge(states, now)).toBe('a_renforcer');
	});

	it('returns en_apprentissage when mix of acquise and apprentissage', () => {
		const states = [
			{ card_reference_id: 't1', state: 'review' as const, next_review: future },
			{ card_reference_id: 't2', state: 'learning' as const, next_review: future }
		];
		expect(aggregateBadge(states, now)).toBe('en_apprentissage');
	});

	it('returns acquise_en_memoire when all templates are review + not due', () => {
		const states = [
			{ card_reference_id: 't1', state: 'review' as const, next_review: future },
			{ card_reference_id: 't2', state: 'review' as const, next_review: future }
		];
		expect(aggregateBadge(states, now)).toBe('acquise_en_memoire');
	});

	it('respects the templateToBadge state=new convention (en_apprentissage)', () => {
		const states = [
			{ card_reference_id: 't1', state: 'new' as const, next_review: past } // due AND new → en_apprentissage
		];
		expect(aggregateBadge(states, now)).toBe('en_apprentissage');
	});

	it('aggregates priority correctly when 3+ templates with different states', () => {
		const states = [
			{ card_reference_id: 't1', state: 'review' as const, next_review: future }, // acquise_en_memoire
			{ card_reference_id: 't2', state: 'learning' as const, next_review: future }, // en_apprentissage
			{ card_reference_id: 't3', state: 'review' as const, next_review: past } // a_renforcer
		];
		expect(aggregateBadge(states, now)).toBe('a_renforcer'); // priorité la plus haute
	});
});

// ============================================================================
// computePointBadges — une seule demande, `my_point_badges` (mock Supabase)
// ============================================================================

/**
 * La règle elle-même (copie SQL de `templateToBadge` + `worstBadge`) est prouvée
 * identique, avec de vrais comptes, par
 * `tests/integration/badges-en-une-demande.test.ts`. Ici : l'appel, le
 * complément « non commencée » et la lecture en échec.
 */
describe('computePointBadges', () => {
	type Row = { point_id: string; badge: string };

	function rpcMock(result: { data: Row[] | null; error: { message: string } | null }) {
		const rpc = vi.fn().mockResolvedValue(result);
		const from = vi.fn();
		const client = { rpc, from } as unknown as Parameters<typeof computePointBadges>[0];
		return { client, rpc, from };
	}

	it('liste vide : aucune demande, Map vide', async () => {
		const { client, rpc } = rpcMock({ data: [], error: null });
		const result = await computePointBadges(client, []);
		expect(result.size).toBe(0);
		expect(rpc).not.toHaveBeenCalled();
	});

	it('UNE seule demande pour toute la liste, et aucune lecture de table', async () => {
		const ids = Array.from({ length: IN_CHUNK_SIZE * 3 + 7 }, (_, i) => `p${i}`);
		const { client, rpc, from } = rpcMock({ data: [], error: null });
		await computePointBadges(client, ids);
		expect(rpc).toHaveBeenCalledTimes(1);
		expect(rpc).toHaveBeenCalledWith('my_point_badges', { p_point_ids: ids });
		expect(from).not.toHaveBeenCalled();
	});

	it('au-delà de RPC_MAX_POINTS points, des paquets sous le plafond de PostgREST', async () => {
		const ids = Array.from({ length: RPC_MAX_POINTS * 2 + 1 }, (_, i) => `p${i}`);
		const { client, rpc } = rpcMock({ data: [], error: null });
		await computePointBadges(client, ids);
		expect(rpc.mock.calls.map(([, args]) => args.p_point_ids.length)).toEqual([
			RPC_MAX_POINTS,
			RPC_MAX_POINTS,
			1
		]);
	});

	it('reprend le badge rendu, « non commencée » pour un point sans ligne', async () => {
		const { client } = rpcMock({
			data: [
				{ point_id: 'p1', badge: 'a_remedier' },
				{ point_id: 'p3', badge: 'acquise_en_memoire' }
			],
			error: null
		});
		const result = await computePointBadges(client, ['p1', 'p2', 'p3']);
		expect(Object.fromEntries(result)).toEqual({
			p1: 'a_remedier',
			p2: 'non_commencee',
			p3: 'acquise_en_memoire'
		});
	});

	it('ignore un badge inconnu (reste « non commencée »)', async () => {
		const { client } = rpcMock({ data: [{ point_id: 'p1', badge: 'bizarre' }], error: null });
		const result = await computePointBadges(client, ['p1']);
		expect(result.get('p1')).toBe('non_commencee');
	});
});

// ============================================================================
// computePointBadges — lecture en échec
// ============================================================================

/**
 * Par défaut, une lecture en échec rend `non_commencee` partout (le tableau de
 * bord reste affiché). La Chatterie demande `onError: 'throw'` : une panne y
 * effacerait toutes les siestes en silence (revue de la vue prof, 2026-10-21).
 */
describe('computePointBadges — lecture en échec', () => {
	function failingClient() {
		return {
			rpc: vi.fn().mockResolvedValue({ data: null, error: { message: 'boom' } })
		} as unknown as Parameters<typeof computePointBadges>[0];
	}

	it('non_commencee par défaut', async () => {
		const result = await computePointBadges(failingClient(), ['p1', 'p2']);
		expect(Object.fromEntries(result)).toEqual({ p1: 'non_commencee', p2: 'non_commencee' });
	});

	it("lève avec onError 'throw'", async () => {
		await expect(computePointBadges(failingClient(), ['p1'], { onError: 'throw' })).rejects.toThrow(
			/boom/
		);
	});
});

// ============================================================================
// computeStudentPointBadges (vue du prof) — ancien calcul en paquets (mock Supabase)
// ============================================================================

describe('computeStudentPointBadges', () => {
	/**
	 * Helper : crée un mock Supabase qui retourne les données fournies.
	 * Le mock chaîne `.from().select().in()` puis renvoie `{ data, error }`.
	 */
	function buildMockSupabase(
		tagMappings: Array<{ point_id: string; template_id: string }>,
		fsrsRows: Array<{ card_reference_id: string; state: string; next_review: string }>
	): Parameters<typeof computeStudentPointBadges>[0] {
		const fromMock = vi.fn().mockImplementation((table: string) => {
			if (table === 'question_template_points') {
				return {
					select: vi.fn().mockReturnThis(),
					eq: vi.fn().mockReturnThis(),
					in: vi.fn().mockResolvedValue({ data: tagMappings, error: null })
				};
			}
			if (table === 'srs_card_stats') {
				return {
					select: vi.fn().mockReturnThis(),
					eq: vi.fn().mockReturnThis(),
					in: vi.fn().mockResolvedValue({ data: fsrsRows, error: null })
				};
			}
			throw new Error(`Unexpected table in mock: ${table}`);
		});
		return { from: fromMock } as unknown as Parameters<typeof computeStudentPointBadges>[0];
	}

	it('returns empty Map when pointIds is empty', async () => {
		const supabase = buildMockSupabase([], []);
		const result = await computeStudentPointBadges(supabase, 'student-uuid', []);
		expect(result.size).toBe(0);
	});

	it('returns non_commencee for skills with no template tagged', async () => {
		const supabase = buildMockSupabase([], []); // pas de mappings → pas de templates
		const result = await computeStudentPointBadges(supabase, 'student-uuid', [
			'skill-1',
			'skill-2'
		]);
		expect(result.get('skill-1')).toBe('non_commencee');
		expect(result.get('skill-2')).toBe('non_commencee');
	});

	it('returns non_commencee for skills tagged on templates without FSRS state', async () => {
		const supabase = buildMockSupabase(
			[{ point_id: 'skill-1', template_id: 'tpl-1' }], // skill tagué
			[] // mais aucun FSRS row
		);
		const result = await computeStudentPointBadges(supabase, 'student-uuid', ['skill-1']);
		expect(result.get('skill-1')).toBe('non_commencee');
	});

	it('aggregates badges across multiple templates per skill', async () => {
		const now = Date.now();
		const past = new Date(now - 86_400_000).toISOString();
		const future = new Date(now + 86_400_000 * 7).toISOString();
		const supabase = buildMockSupabase(
			[
				{ point_id: 'skill-A', template_id: 'tpl-1' },
				{ point_id: 'skill-A', template_id: 'tpl-2' }
			],
			[
				{ card_reference_id: 'tpl-1', state: 'review', next_review: future }, // acquise_en_memoire
				{ card_reference_id: 'tpl-2', state: 'relearning', next_review: past } // a_remedier
			]
		);
		const result = await computeStudentPointBadges(supabase, 'student-uuid', ['skill-A']);
		// Priorité descendante : a_remedier l emporte
		expect(result.get('skill-A')).toBe('a_remedier');
	});

	it('handles multiple skills independently', async () => {
		const future = new Date(Date.now() + 86_400_000 * 7).toISOString();
		const supabase = buildMockSupabase(
			[
				{ point_id: 'skill-A', template_id: 'tpl-1' },
				{ point_id: 'skill-B', template_id: 'tpl-2' }
			],
			[
				{ card_reference_id: 'tpl-1', state: 'review', next_review: future }, // skill-A : acquise
				{ card_reference_id: 'tpl-2', state: 'learning', next_review: future } // skill-B : apprentissage
			]
		);
		const result = await computeStudentPointBadges(supabase, 'student-uuid', [
			'skill-A',
			'skill-B'
		]);
		expect(result.get('skill-A')).toBe('acquise_en_memoire');
		expect(result.get('skill-B')).toBe('en_apprentissage');
	});

	it('returns non_commencee for all pointIds when tag lookup fails', async () => {
		const supabase = {
			from: vi.fn().mockReturnValue({
				select: vi.fn().mockReturnThis(),
				eq: vi.fn().mockReturnThis(),
				in: vi.fn().mockResolvedValue({ data: null, error: { message: 'DB connection lost' } })
			})
		} as unknown as Parameters<typeof computeStudentPointBadges>[0];
		const result = await computeStudentPointBadges(supabase, 'student-uuid', [
			'skill-1',
			'skill-2'
		]);
		expect(result.get('skill-1')).toBe('non_commencee');
		expect(result.get('skill-2')).toBe('non_commencee');
	});

	it('returns non_commencee for all pointIds when FSRS lookup fails', async () => {
		const fromMock = vi.fn().mockImplementation((table: string) => {
			if (table === 'question_template_points') {
				return {
					select: vi.fn().mockReturnThis(),
					eq: vi.fn().mockReturnThis(),
					in: vi.fn().mockResolvedValue({
						data: [{ point_id: 'skill-1', template_id: 'tpl-1' }],
						error: null
					})
				};
			}
			if (table === 'srs_card_stats') {
				return {
					select: vi.fn().mockReturnThis(),
					eq: vi.fn().mockReturnThis(),
					in: vi.fn().mockResolvedValue({ data: null, error: { message: 'timeout' } })
				};
			}
			throw new Error(`Unexpected table: ${table}`);
		});
		const supabase = { from: fromMock } as unknown as Parameters<
			typeof computeStudentPointBadges
		>[0];
		const result = await computeStudentPointBadges(supabase, 'student-uuid', ['skill-1']);
		expect(result.get('skill-1')).toBe('non_commencee');
	});

	it('deduplicates template_ids across skills (1 fsrs lookup per template)', async () => {
		// Si 2 skills partagent le même template, l agrégation doit utiliser 1 SELECT FSRS.
		const past = new Date(Date.now() - 86_400_000).toISOString();
		let fsrsLookupTemplateIds: string[] = [];
		const fromMock = vi.fn().mockImplementation((table: string) => {
			if (table === 'question_template_points') {
				return {
					select: vi.fn().mockReturnThis(),
					eq: vi.fn().mockReturnThis(),
					in: vi.fn().mockResolvedValue({
						data: [
							{ point_id: 'skill-A', template_id: 'tpl-shared' },
							{ point_id: 'skill-B', template_id: 'tpl-shared' }
						],
						error: null
					})
				};
			}
			if (table === 'srs_card_stats') {
				return {
					select: vi.fn().mockReturnThis(),
					eq: vi.fn().mockReturnThis(),
					in: vi.fn().mockImplementation((_col: string, ids: string[]) => {
						fsrsLookupTemplateIds = ids;
						return Promise.resolve({
							data: [{ card_reference_id: 'tpl-shared', state: 'review', next_review: past }],
							error: null
						});
					})
				};
			}
			throw new Error(`Unexpected table: ${table}`);
		});
		const supabase = { from: fromMock } as unknown as Parameters<
			typeof computeStudentPointBadges
		>[0];
		const result = await computeStudentPointBadges(supabase, 'student-uuid', [
			'skill-A',
			'skill-B'
		]);

		// 1 seul template id passé au SELECT FSRS (déduplication)
		expect(fsrsLookupTemplateIds).toHaveLength(1);
		expect(fsrsLookupTemplateIds[0]).toBe('tpl-shared');

		// Les 2 skills reçoivent le badge (review + due) = a_renforcer
		expect(result.get('skill-A')).toBe('a_renforcer');
		expect(result.get('skill-B')).toBe('a_renforcer');
	});
});

// ============================================================================
// Constants exportées — sanity check
// ============================================================================

describe('BADGE_LABEL + BADGE_VISUAL', () => {
	it('BADGE_LABEL has all 5 CurriculumPointBadge keys', () => {
		const keys: CurriculumPointBadge[] = [
			'a_remedier',
			'a_renforcer',
			'acquise_en_memoire',
			'en_apprentissage',
			'non_commencee'
		];
		for (const key of keys) {
			expect(BADGE_LABEL[key]).toBeDefined();
			expect(typeof BADGE_LABEL[key]).toBe('string');
			expect(BADGE_LABEL[key].length).toBeGreaterThan(0);
		}
	});

	it('BADGE_VISUAL has all 5 CurriculumPointBadge keys with emoji', () => {
		const keys: CurriculumPointBadge[] = [
			'a_remedier',
			'a_renforcer',
			'acquise_en_memoire',
			'en_apprentissage',
			'non_commencee'
		];
		for (const key of keys) {
			expect(BADGE_VISUAL[key]).toBeDefined();
			expect(typeof BADGE_VISUAL[key]).toBe('string');
		}
	});

	it('uses distinctive labels for each badge', () => {
		const labels = new Set(Object.values(BADGE_LABEL));
		expect(labels.size).toBe(5);
	});

	it('uses distinctive visuals for each badge', () => {
		const visuals = new Set(Object.values(BADGE_VISUAL));
		expect(visuals.size).toBe(5);
	});
});

// ============================================================================
// BADGE_PRIORITY — exporté (chantier 2026-06-10 minor #3.4)
// ============================================================================

describe('BADGE_PRIORITY (exporté)', () => {
	it('contient les 5 badges avec des valeurs numériques distinctes', () => {
		const keys: CurriculumPointBadge[] = [
			'a_remedier',
			'a_renforcer',
			'acquise_en_memoire',
			'en_apprentissage',
			'non_commencee'
		];
		for (const key of keys) {
			expect(BADGE_PRIORITY[key]).toBeDefined();
			expect(typeof BADGE_PRIORITY[key]).toBe('number');
		}
		const values = new Set(Object.values(BADGE_PRIORITY));
		expect(values.size).toBe(5);
	});

	it('respecte l ordre descendant : a_remedier > a_renforcer > en_apprentissage > acquise_en_memoire > non_commencee', () => {
		expect(BADGE_PRIORITY.a_remedier).toBeGreaterThan(BADGE_PRIORITY.a_renforcer);
		expect(BADGE_PRIORITY.a_renforcer).toBeGreaterThan(BADGE_PRIORITY.en_apprentissage);
		expect(BADGE_PRIORITY.en_apprentissage).toBeGreaterThan(BADGE_PRIORITY.acquise_en_memoire);
		expect(BADGE_PRIORITY.acquise_en_memoire).toBeGreaterThan(BADGE_PRIORITY.non_commencee);
	});

	it('peut servir de comparateur Array.sort()', () => {
		const arr: CurriculumPointBadge[] = [
			'acquise_en_memoire',
			'a_remedier',
			'non_commencee',
			'en_apprentissage',
			'a_renforcer'
		];
		arr.sort((a, b) => BADGE_PRIORITY[b] - BADGE_PRIORITY[a]);
		expect(arr).toEqual([
			'a_remedier',
			'a_renforcer',
			'en_apprentissage',
			'acquise_en_memoire',
			'non_commencee'
		]);
	});
});

// ============================================================================
// computeStudentPointBadges — découpage des listes `.in()`
// ============================================================================

/**
 * ⚠️ Pourquoi ce découpage existe
 *
 * `.in('point_id', pointIds)` envoie TOUTE la liste dans l'URL. Mesuré en
 * production le 2026-09-15 : la 2ᵈᵉ compte 185 points actifs, soit ≈ 6 845
 * octets d'URL, contre une limite usuelle de 8 Ko pour une ligne de requête
 * HTTP. Le référentiel étant en cours d'extension, un niveau un peu plus fourni
 * ne rendrait pas la page lente : il la casserait en 414 URI Too Long.
 *
 * Depuis la fusion « Ma progression », cette fonction tourne sur le tableau de
 * bord — la première page après connexion, pour les 81 élèves.
 */
describe('computeStudentPointBadges — listes découpées en lots', () => {
	/** Mock qui ENREGISTRE la taille de chaque `.in()`, pour pouvoir l'asserter. */
	function buildRecordingMock(
		tagMappings: Array<{ point_id: string; template_id: string }>,
		fsrsRows: Array<{ card_reference_id: string; state: string; next_review: string }>
	) {
		const pointBatches: string[][] = [];
		const templateBatches: string[][] = [];

		const from = vi.fn().mockImplementation((table: string) => {
			if (table === 'question_template_points') {
				return {
					select: vi.fn().mockReturnThis(),
					eq: vi.fn().mockReturnThis(),
					in: vi.fn().mockImplementation((_col: string, ids: string[]) => {
						pointBatches.push(ids);
						// Ne rendre que les lignes du lot demandé : c'est ce que ferait la
						// base, et c'est ce qui fait échouer un découpage qui perd des
						// résultats en route.
						const subset = tagMappings.filter((m) => ids.includes(m.point_id));
						return Promise.resolve({ data: subset, error: null });
					})
				};
			}
			if (table === 'srs_card_stats') {
				return {
					select: vi.fn().mockReturnThis(),
					eq: vi.fn().mockReturnThis(),
					in: vi.fn().mockImplementation((_col: string, ids: string[]) => {
						templateBatches.push(ids);
						const subset = fsrsRows.filter((r) => ids.includes(r.card_reference_id));
						return Promise.resolve({ data: subset, error: null });
					})
				};
			}
			throw new Error(`Table inattendue dans le mock : ${table}`);
		});

		return {
			supabase: { from } as unknown as Parameters<typeof computeStudentPointBadges>[0],
			pointBatches,
			templateBatches
		};
	}

	it('IN1 — aucun lot ne dépasse IN_CHUNK_SIZE', async () => {
		const pointIds = Array.from({ length: 250 }, (_, i) => `point-${i}`);
		const { supabase, pointBatches } = buildRecordingMock([], []);

		await computeStudentPointBadges(supabase, 'student-uuid', pointIds);

		expect(pointBatches.length).toBeGreaterThan(1);
		for (const batch of pointBatches) {
			expect(batch.length).toBeLessThanOrEqual(IN_CHUNK_SIZE);
		}
		// Rien ne doit être perdu ni demandé deux fois.
		expect(pointBatches.flat().sort()).toEqual([...pointIds].sort());
	});

	it('IN2 — un point tagué dans le DERNIER lot reçoit quand même son badge', async () => {
		// Le piège d'un découpage bâclé : seul le premier lot est exploité.
		const pointIds = Array.from({ length: 250 }, (_, i) => `point-${i}`);
		const past = new Date(Date.now() - 86_400_000).toISOString();
		const { supabase } = buildRecordingMock(
			[{ point_id: 'point-249', template_id: 'tpl-z' }],
			[{ card_reference_id: 'tpl-z', state: 'relearning', next_review: past }]
		);

		const result = await computeStudentPointBadges(supabase, 'student-uuid', pointIds);

		expect(result.size).toBe(250);
		expect(result.get('point-249')).toBe('a_remedier');
		expect(result.get('point-0')).toBe('non_commencee');
	});

	it('IN3 — la liste des templates est découpée elle aussi', async () => {
		// Un point peut être tagué sur de nombreux templates : la seconde requête a
		// exactement le même défaut d'URL que la première.
		const pointIds = ['point-unique'];
		const tagMappings = Array.from({ length: 250 }, (_, i) => ({
			point_id: 'point-unique',
			template_id: `tpl-${i}`
		}));
		const { supabase, templateBatches } = buildRecordingMock(tagMappings, []);

		await computeStudentPointBadges(supabase, 'student-uuid', pointIds);

		expect(templateBatches.length).toBeGreaterThan(1);
		for (const batch of templateBatches) {
			expect(batch.length).toBeLessThanOrEqual(IN_CHUNK_SIZE);
		}
	});

	it('IN4 — une seule requête tant que la liste tient dans un lot', async () => {
		const { supabase, pointBatches } = buildRecordingMock([], []);
		await computeStudentPointBadges(supabase, 'student-uuid', ['a', 'b', 'c']);
		expect(pointBatches).toHaveLength(1);
	});
});

// ============================================================================
// computeStudentPointBadges — lecture en échec
// ============================================================================

/**
 * Par défaut, une lecture en échec rend `non_commencee` partout (le tableau de
 * bord reste affiché). La Chatterie demande `onError: 'throw'` : une panne y
 * effacerait toutes les siestes en silence (revue de la vue prof, 2026-10-21).
 */
describe('computeStudentPointBadges — lecture en échec', () => {
	function failingMock(failing: 'question_template_points' | 'srs_card_stats') {
		const from = vi.fn().mockImplementation((table: string) => {
			const error = table === failing ? { message: 'boom' } : null;
			const data =
				table === 'question_template_points' && !error
					? [{ point_id: 'p1', template_id: 't1' }]
					: null;
			return {
				select: vi.fn().mockReturnThis(),
				eq: vi.fn().mockReturnThis(),
				in: vi.fn().mockResolvedValue({ data, error })
			};
		});
		return { from } as unknown as Parameters<typeof computeStudentPointBadges>[0];
	}

	for (const table of ['question_template_points', 'srs_card_stats'] as const) {
		it(`${table} en échec : non_commencee par défaut`, async () => {
			const result = await computeStudentPointBadges(failingMock(table), 'eleve', ['p1']);
			expect(result.get('p1')).toBe('non_commencee');
		});

		it(`${table} en échec : lève avec onError 'throw'`, async () => {
			await expect(
				computeStudentPointBadges(failingMock(table), 'eleve', ['p1'], { onError: 'throw' })
			).rejects.toThrow(/boom/);
		});
	}
});

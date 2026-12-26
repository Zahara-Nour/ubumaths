/**
 * Unit tests for programme-deck.ts
 * =================================
 *
 * Tests les 2 fonctions exportées du helper Programme deck avec mock Supabase.
 *
 * Pattern de mock : chaque méthode chaînable (`from`, `select`, `eq`, `limit`,
 * `insert`) retourne `this`. Les méthodes terminales (`maybeSingle`, `single`)
 * sont configurées par test via `mockResolvedValueOnce` pour simuler des
 * scénarios séquentiels (lookup → INSERT → lookup race).
 *
 * Couverture :
 *   - ensureProgrammeDeck : lookup hit / création par le client SERVICE / retry 23505 / non-23505 / error
 *   - ensureProgrammeDeckCard : carte posée par la fonction en base, appelée par
 *     le client SERVICE (jamais celui de l'élève) / carte déjà là = rien / erreur
 *     propagée / fonction muette = erreur
 *
 * Note : `isTemplateTaggedFamilyA` a été supprimé en 2026-06-10 (refactor
 * code-quality #2.3) — le tagging est désormais récupéré inline dans
 * `/api/srs/review/submit` via la nested query du card SELECT.
 *
 * Source : src/lib/server/srs/programme-deck.ts (refonte chantier 2026-06-10)
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';

// Client service simulé :
//   - `rpc('srs_ensure_programme_card', …)` (pose de la carte) rend le prochain
//     résultat de la file `results` (vrai = posée, faux = déjà là) ;
//   - `from('srs_decks').insert(...).select('id').single()` (création du paquet
//     Programme) rend le prochain résultat de la file `deckResults`.
const service = vi.hoisted(() => {
	const results: Array<{ data: unknown; error: unknown }> = [];
	const deckResults: Array<{ data: unknown; error: unknown }> = [];
	const rpc = vi.fn(async () => results.shift() ?? { data: true, error: null });
	const deckSingle = vi.fn(async () => deckResults.shift() ?? { data: null, error: null });
	const deckSelect = vi.fn(() => ({ single: deckSingle }));
	const deckInsert = vi.fn(() => ({ select: deckSelect }));
	// Le client service n'écrit plus dans `srs_cards` par l'API : seul `srs_decks` est servi.
	const from = vi.fn((table: string) => {
		if (table !== 'srs_decks') throw new Error(`table inattendue : ${table}`);
		return { insert: deckInsert };
	});
	return { results, deckResults, rpc, deckInsert, from };
});

vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: () => ({ from: service.from, rpc: service.rpc })
}));

import { ensureProgrammeDeck, ensureProgrammeDeckCard } from '../programme-deck';

// ============================================================================
// Mock Supabase fluent builder
// ============================================================================

interface MockState {
	/** Queue of responses for `.maybeSingle()` calls (in order). */
	maybeSingleResults: Array<{ data: unknown; error: unknown }>;
	/** Réponses de la création du paquet par le client SERVICE (dans l'ordre). */
	deckInsertResults: Array<{ data: unknown; error: unknown }>;
}

function buildMockSupabase(state: Partial<MockState> = {}) {
	const ms = [...(state.maybeSingleResults ?? [])];
	service.deckResults.length = 0;
	service.deckResults.push(...(state.deckInsertResults ?? []));

	const chain = {
		select: vi.fn().mockReturnThis(),
		eq: vi.fn().mockReturnThis(),
		limit: vi.fn().mockReturnThis(),
		in: vi.fn().mockReturnThis(),
		maybeSingle: vi.fn().mockImplementation(async () => {
			return ms.shift() ?? { data: null, error: null };
		}),
		// Le client de l'élève n'écrit JAMAIS : paquet et carte passent par le
		// client service simulé plus haut. Espionné pour le prouver.
		insert: vi.fn()
	};

	const supabase = {
		from: vi.fn().mockReturnValue(chain)
	};

	return { supabase: supabase as unknown as Parameters<typeof ensureProgrammeDeck>[0], chain };
}

// ============================================================================
// ensureProgrammeDeck
// ============================================================================

describe('ensureProgrammeDeck', () => {
	beforeEach(() => {
		vi.clearAllMocks();
	});

	it('returns existing deck id when one already exists', async () => {
		const { supabase } = buildMockSupabase({
			maybeSingleResults: [{ data: { id: 'deck-existing' }, error: null }]
		});

		const result = await ensureProgrammeDeck(supabase, 'student-uuid');

		expect(result).toBe('deck-existing');
	});

	it('creates a new deck when none exists (lookup miss + insert success)', async () => {
		const { supabase, chain } = buildMockSupabase({
			maybeSingleResults: [{ data: null, error: null }], // lookup miss
			deckInsertResults: [{ data: { id: 'deck-new' }, error: null }] // insert success
		});

		const result = await ensureProgrammeDeck(supabase, 'student-uuid');

		expect(result).toBe('deck-new');
		// Créé par le client SERVICE, pour le userId reçu de la session…
		expect(service.from).toHaveBeenCalledWith('srs_decks');
		// … jamais par le client de l'élève
		expect(chain.insert).not.toHaveBeenCalled();
		expect(service.deckInsert).toHaveBeenCalledWith(
			expect.objectContaining({
				owner_id: 'student-uuid',
				name: 'Programme',
				deck_type: 'personal',
				is_assigned: false,
				is_auto_managed: true
			})
		);
	});

	it('retries on 23505 (race) and returns the deck created by other thread', async () => {
		const { supabase } = buildMockSupabase({
			maybeSingleResults: [
				{ data: null, error: null }, // 1er lookup : miss
				{ data: { id: 'deck-race-winner' }, error: null } // refresh après 23505
			],
			deckInsertResults: [{ data: null, error: { code: '23505', message: 'unique_violation' } }]
		});

		const result = await ensureProgrammeDeck(supabase, 'student-uuid');

		expect(result).toBe('deck-race-winner');
	});

	it('throws on non-23505 insert errors', async () => {
		const { supabase } = buildMockSupabase({
			maybeSingleResults: [{ data: null, error: null }],
			deckInsertResults: [{ data: null, error: { code: '42501', message: 'permission denied' } }]
		});

		await expect(ensureProgrammeDeck(supabase, 'student-uuid')).rejects.toMatchObject({
			code: '42501'
		});
	});

	it('throws original 23505 when refresh returns no row (index inconsistant)', async () => {
		const { supabase } = buildMockSupabase({
			maybeSingleResults: [
				{ data: null, error: null }, // 1er lookup : miss
				{ data: null, error: null } // refresh après 23505 : toujours rien
			],
			deckInsertResults: [{ data: null, error: { code: '23505', message: 'unique_violation' } }]
		});

		await expect(ensureProgrammeDeck(supabase, 'student-uuid')).rejects.toMatchObject({
			code: '23505'
		});
	});

	it('throws on refresh error after 23505 (DB issue during retry)', async () => {
		const { supabase } = buildMockSupabase({
			maybeSingleResults: [
				{ data: null, error: null }, // 1er lookup : miss
				{ data: null, error: { code: '08006', message: 'connection failure' } } // refresh fail
			],
			deckInsertResults: [{ data: null, error: { code: '23505', message: 'unique_violation' } }]
		});

		await expect(ensureProgrammeDeck(supabase, 'student-uuid')).rejects.toMatchObject({
			code: '08006'
		});
	});

	it('throws when initial lookup itself fails', async () => {
		const { supabase } = buildMockSupabase({
			maybeSingleResults: [{ data: null, error: { code: '08006', message: 'connection failure' } }]
		});

		await expect(ensureProgrammeDeck(supabase, 'student-uuid')).rejects.toMatchObject({
			code: '08006'
		});
	});

	it('filters lookup by owner_id and is_auto_managed=true', async () => {
		const { supabase, chain } = buildMockSupabase({
			maybeSingleResults: [{ data: { id: 'deck-1' }, error: null }]
		});

		await ensureProgrammeDeck(supabase, 'student-xyz');

		// Vérifie que les .eq() ont été appelés correctement
		expect(chain.eq).toHaveBeenCalledWith('owner_id', 'student-xyz');
		expect(chain.eq).toHaveBeenCalledWith('is_auto_managed', true);
	});
});

// ============================================================================
// ensureProgrammeDeckCard
// ============================================================================

const CARTE = { p_deck_id: 'deck-uuid', p_template_id: 'template-uuid' };

describe('ensureProgrammeDeckCard', () => {
	beforeEach(() => {
		vi.clearAllMocks();
		service.results.length = 0;
	});

	it('écrit la carte avec le client SERVICE, jamais avec celui de l’élève', async () => {
		const { supabase, chain } = buildMockSupabase({
			maybeSingleResults: [{ data: { id: 'deck-uuid' }, error: null }]
		});
		service.results.push({ data: true, error: null });

		await expect(
			ensureProgrammeDeckCard(supabase, 'student-uuid', 'template-uuid')
		).resolves.toBeUndefined();

		expect(service.rpc).toHaveBeenCalledTimes(1);
		expect(service.rpc).toHaveBeenCalledWith('srs_ensure_programme_card', CARTE);
		// Le client de l'élève ne touche jamais `srs_cards`
		expect(supabase.from).not.toHaveBeenCalledWith('srs_cards');
		expect(chain.insert).not.toHaveBeenCalled();
	});

	it('cherche le paquet du userId reçu (propriétaire = élève de la session)', async () => {
		const { supabase, chain } = buildMockSupabase({
			maybeSingleResults: [{ data: { id: 'deck-uuid' }, error: null }]
		});

		await ensureProgrammeDeckCard(supabase, 'student-uuid', 'template-uuid');

		expect(supabase.from).toHaveBeenCalledWith('srs_decks');
		expect(chain.eq).toHaveBeenCalledWith('owner_id', 'student-uuid');
		expect(chain.eq).toHaveBeenCalledWith('is_auto_managed', true);
	});

	it('carte déjà présente (la fonction rend faux) : rien à faire, aucune erreur', async () => {
		const { supabase } = buildMockSupabase({
			maybeSingleResults: [{ data: { id: 'deck-uuid' }, error: null }]
		});
		service.results.push({ data: false, error: null });

		await expect(
			ensureProgrammeDeckCard(supabase, 'student-uuid', 'template-uuid')
		).resolves.toBeUndefined();
	});

	it('propage l’erreur de la fonction en base', async () => {
		const { supabase } = buildMockSupabase({
			maybeSingleResults: [{ data: { id: 'deck-uuid' }, error: null }]
		});
		service.results.push({ data: null, error: { code: '42501', message: 'permission denied' } });

		await expect(
			ensureProgrammeDeckCard(supabase, 'student-uuid', 'template-uuid')
		).rejects.toMatchObject({ code: '42501' });
	});

	it('échoue quand la fonction ne rend ni vrai ni faux (écriture non prouvée)', async () => {
		const { supabase } = buildMockSupabase({
			maybeSingleResults: [{ data: { id: 'deck-uuid' }, error: null }]
		});
		service.results.push({ data: null, error: null });

		await expect(
			ensureProgrammeDeckCard(supabase, 'student-uuid', 'template-uuid')
		).rejects.toThrow(/rien rendu/);
	});

	it('propagates errors from ensureProgrammeDeck (deck lookup fails) sans rien écrire', async () => {
		const { supabase } = buildMockSupabase({
			maybeSingleResults: [{ data: null, error: { code: '08006', message: 'connection failure' } }]
		});

		await expect(
			ensureProgrammeDeckCard(supabase, 'student-uuid', 'template-uuid')
		).rejects.toMatchObject({ code: '08006' });
		expect(service.rpc).not.toHaveBeenCalled();
	});

	it('enchaîne paquet puis carte (paquet créé → carte posée dedans)', async () => {
		const { supabase, chain } = buildMockSupabase({
			maybeSingleResults: [{ data: null, error: null }], // deck lookup miss
			deckInsertResults: [{ data: { id: 'deck-fresh' }, error: null }] // deck created
		});

		await ensureProgrammeDeckCard(supabase, 'student-uuid', 'template-uuid');

		// Le paquet est créé par le client SERVICE (jamais celui de l'élève)…
		expect(chain.insert).not.toHaveBeenCalled();
		expect(service.deckInsert).toHaveBeenCalledTimes(1);
		expect(service.deckInsert).toHaveBeenCalledWith(
			expect.objectContaining({ owner_id: 'student-uuid', is_auto_managed: true })
		);
		// … la carte par le client service, dans le paquet créé
		expect(service.rpc).toHaveBeenCalledWith('srs_ensure_programme_card', {
			...CARTE,
			p_deck_id: 'deck-fresh'
		});
	});
});

// ============================================================================
// Sanity / regression
// ============================================================================

describe('Regression : sequence of calls preserves idempotence', () => {
	beforeEach(() => {
		vi.clearAllMocks();
		service.results.length = 0;
	});

	it('2 sequential ensureProgrammeDeckCard calls on same template → le 2e ne pose rien, sans erreur', async () => {
		const { supabase } = buildMockSupabase({
			maybeSingleResults: [
				{ data: null, error: null }, // 1er deck lookup miss
				{ data: { id: 'deck-1' }, error: null } // 2e deck lookup hit
			],
			deckInsertResults: [{ data: { id: 'deck-1' }, error: null }] // 1er deck créé
		});
		service.results.push({ data: true, error: null }, { data: false, error: null });

		await expect(
			ensureProgrammeDeckCard(supabase, 'student-uuid', 'template-uuid')
		).resolves.toBeUndefined();
		await expect(
			ensureProgrammeDeckCard(supabase, 'student-uuid', 'template-uuid')
		).resolves.toBeUndefined();
		expect(service.rpc).toHaveBeenCalledTimes(2);
	});
});

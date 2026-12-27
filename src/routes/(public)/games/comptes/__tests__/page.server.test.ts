/**
 * Page des Comptes de Mère Ubu : ce qui part au navigateur (T63)
 *
 * Sans consentement parental valide, ni classement ni Compte du jour ne sont lus : les prénoms
 * de l'école ne quittent pas le serveur, l'écran n'a rien à cacher.
 */
import { describe, expect, it, vi } from 'vitest';
import { load } from '../+page.server.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

const ELEVE = '00000000-0000-4000-8000-0000000000e1';
const CLASSEMENT = [{ rank: 1, firstname: 'Élève fictif', wins: 3, is_me: false }];

const SANS_CONSENTEMENT = {
	role: 'student',
	consent_required: true,
	consent_granted_at: null,
	consent_grace_period_ends: null
};

// ============================================================================
// FONCTIONS
// ============================================================================

async function charger(profile: Record<string, unknown> | null) {
	const maybeSingle = vi.fn(async () => ({ data: { played_on: '2026-12-19' }, error: null }));
	const filtre = { eq: vi.fn(() => filtre), maybeSingle };
	const from = vi.fn(() => ({ select: () => filtre }));
	const rpc = vi.fn(async () => ({ data: CLASSEMENT, error: null }));
	const locals = { user: profile ? { id: ELEVE } : null, profile, supabase: { from, rpc } };
	const data = await load({ locals } as unknown as Parameters<typeof load>[0]);
	return { data, from, rpc };
}

// ============================================================================
// TESTS
// ============================================================================

describe('Comptes de Mère Ubu : chargement de la page', () => {
	it.each<[string, Record<string, unknown> | null]>([
		['élève sans consentement', SANS_CONSENTEMENT],
		[
			'élève au délai de grâce dépassé',
			{ ...SANS_CONSENTEMENT, consent_grace_period_ends: '2020-01-01T00:00:00Z' }
		],
		['visiteur', null],
		['prof', { ...SANS_CONSENTEMENT, role: 'teacher' }]
	])('%s : rien n’est lu, rien n’est envoyé', async (_nom, profile) => {
		const { data, from, rpc } = await charger(profile);
		expect(data).toMatchObject({ compteDuJourReussi: false, classement: [] });
		expect(from).not.toHaveBeenCalled();
		expect(rpc).not.toHaveBeenCalled();
	});

	it.each([
		['consentement donné', { ...SANS_CONSENTEMENT, consent_granted_at: '2026-09-01T00:00:00Z' }],
		['consentement non requis', { ...SANS_CONSENTEMENT, consent_required: false }],
		[
			'délai de grâce en cours',
			{ ...SANS_CONSENTEMENT, consent_grace_period_ends: '2999-01-01T00:00:00Z' }
		]
	])('élève, %s : classement et Compte du jour', async (_nom, profile) => {
		const { data } = await charger(profile);
		expect(data).toMatchObject({ compteDuJourReussi: true, classement: CLASSEMENT });
	});
});

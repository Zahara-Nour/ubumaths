/**
 * L161 — révocation du lien du cahier : zéro ligne mise à jour ne prouve rien,
 * seul compte qu'aucun lien ne reste actif à la relecture (lien recréé
 * entre-temps, lecture en échec). Le refus d'un non-prof est gardé par la
 * route : sous l'unique policy de la table, il ne lirait rien non plus.
 */

import { describe, it, expect } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { revokeShareToken } from '../journal-share-tokens';

const CLASSE = '0f8b0b3e-0000-4000-8000-0000000000c1';

/** Client factice : l'`update` ne renvoie rien ; la relecture rend `restants`. */
function clientFactice(restants: { id: string }[]) {
	const relecture = {
		eq: () => relecture,
		limit: async () => ({ data: restants, error: null })
	};
	// Une promesse qui sait aussi chaîner `.eq()` : `await update().eq().eq()`.
	const miseAJour: Promise<{ error: null }> & { eq: () => unknown } = Object.assign(
		Promise.resolve({ error: null }),
		{ eq: () => miseAJour }
	);
	return {
		from: () => ({
			update: () => miseAJour,
			select: () => relecture
		})
	} as unknown as SupabaseClient<Database>;
}

describe('revokeShareToken (L161)', () => {
	it('réussit quand plus aucun lien n’est actif', async () => {
		expect(await revokeShareToken(clientFactice([]), CLASSE)).toEqual({ error: null });
	});

	it('échoue quand un lien reste actif après la mise à jour', async () => {
		const resultat = await revokeShareToken(clientFactice([{ id: 'jeton' }]), CLASSE);
		expect(resultat.error).toBe('Impossible de révoquer le lien');
	});
});

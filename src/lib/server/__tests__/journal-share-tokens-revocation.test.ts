/**
 * L161 — révocation du lien du cahier : un refus RLS (zéro ligne, sans erreur)
 * ne doit pas passer pour une révocation réussie.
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
	const miseAJour = {
		eq: () => miseAJour,
		then: (resolve: (v: { error: null }) => unknown) => resolve({ error: null })
	};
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

	it('échoue quand un lien reste actif après la mise à jour (refus RLS muet)', async () => {
		const resultat = await revokeShareToken(clientFactice([{ id: 'jeton' }]), CLASSE);
		expect(resultat.error).toBe('Impossible de révoquer le lien');
	});
});

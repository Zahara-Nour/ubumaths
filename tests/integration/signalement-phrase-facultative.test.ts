/**
 * Signaler un problème : la phrase est facultative (base locale requise)
 * =====================================================================
 *
 * Chantier `un-souci` (phase 0 validée par David le 2026-12-23) : un élève envoie un
 * signalement sans rien écrire, ou en trois mots. L'accès ne change pas : un camarade ne
 * lit pas ce signalement.
 *
 * @vitest-environment node
 */
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

let auteurId: string;
let auteur: SupabaseClient<Database>;
let camarade: SupabaseClient<Database>;

beforeAll(async () => {
	await cleanupAllTestData();
	const a = await TestData.profile().withRole('student').create();
	const b = await TestData.profile().withRole('student').create();
	auteurId = a.id;
	auteur = await createAuthenticatedClient(a.email);
	camarade = await createAuthenticatedClient(b.email);
});

afterAll(async () => {
	await cleanupAllTestData();
});

function envoyer(description: string) {
	return auteur
		.from('bug_reports')
		.insert({
			user_id: auteurId,
			category: 'bug',
			title: 'Ça ne marche pas : Révisions',
			description
		})
		.select('id, description')
		.single();
}

describe('signalement : phrase facultative', () => {
	it.each(['', 'bug', 'ça marche pas'])('« %s » est accepté', async (phrase) => {
		const { data, error } = await envoyer(phrase);
		expect(error).toBeNull();
		expect(data?.description).toBe(phrase);
	});

	it('plus de 5 000 caractères : toujours refusé', async () => {
		const { error } = await envoyer('a'.repeat(5001));
		expect(error?.code).toBe('23514');
	});

	it('un camarade ne lit pas le signalement', async () => {
		const { data: cree } = await envoyer('');
		expect(cree).not.toBeNull();
		const { data, error } = await camarade.from('bug_reports').select('id').eq('id', cree!.id);
		expect(error).toBeNull();
		expect(data).toEqual([]);
	});
});

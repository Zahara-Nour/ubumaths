/**
 * Affectations des exercices Blocs : schéma d'une affectation, statut d'un élève.
 * (Les accès et les routes : tests/integration/blocs-affectations-*.test.ts.)
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import { describe, expect, it } from 'vitest';

import {
	affectationSchema,
	enregistrerEssai,
	ESSAIS_PLAFOND_CACHE,
	statutEleve
} from '#lib/server/blockly-exercise-assignments.ts';
import type { VerdictExercice } from '#lib/shared/blockly/exercices/verification.ts';
import type { Database } from '#lib/types/database.ts';

const CLASSE = '11111111-1111-4111-8111-111111111111';
const ELEVE = '22222222-2222-4222-8222-222222222222';

describe('affectationSchema', () => {
	it('une classe, ou un élève, avec date limite et essais facultatifs', () => {
		expect(affectationSchema.safeParse({ classId: CLASSE }).success).toBe(true);
		expect(
			affectationSchema.safeParse({
				studentId: ELEVE,
				dueDate: '2026-12-20T18:00:00+01:00',
				maxAttempts: 5
			}).success
		).toBe(true);
		expect(
			affectationSchema.safeParse({ classId: CLASSE, dueDate: null, maxAttempts: null }).success
		).toBe(true);
	});

	it('pas de date limite pour une classe : l’échéance est celle du cahier (mon-travail Q21)', () => {
		const avecDate = affectationSchema.safeParse({
			classId: CLASSE,
			dueDate: '2026-12-20T18:00:00+01:00'
		});
		expect(avecDate.error?.issues[0]?.message).toBe(
			'Pas de date limite pour une classe : l’échéance se donne dans le cahier de texte.'
		);
	});

	it('ni les deux, ni aucun, chacun avec son message', () => {
		const lesDeux = affectationSchema.safeParse({ classId: CLASSE, studentId: ELEVE });
		expect(lesDeux.error?.issues[0]?.message).toBe('Choisis une classe ou un élève, pas les deux.');
		const aucun = affectationSchema.safeParse({});
		expect(aucun.error?.issues[0]?.message).toBe('Choisis une classe ou un élève.');
	});

	it('essais entre 1 et 100, date au format ISO, aucune clé inconnue', () => {
		expect(affectationSchema.safeParse({ classId: CLASSE, maxAttempts: 0 }).success).toBe(false);
		expect(affectationSchema.safeParse({ classId: CLASSE, maxAttempts: 101 }).success).toBe(false);
		expect(affectationSchema.safeParse({ classId: CLASSE, maxAttempts: 2.5 }).success).toBe(false);
		expect(affectationSchema.safeParse({ classId: CLASSE, dueDate: 'demain' }).success).toBe(false);
		expect(affectationSchema.safeParse({ classId: CLASSE, assignedBy: ELEVE }).success).toBe(false);
		expect(affectationSchema.safeParse({ classId: 'pas-un-uuid' }).success).toBe(false);
	});
});

describe('statutEleve', () => {
	it('pas commencé sans essai, pas encore après des essais ratés', () => {
		expect(statutEleve(undefined)).toBe('pas_commence');
		expect(statutEleve({ essais: 0, reussi: false })).toBe('pas_commence');
		expect(statutEleve({ essais: 2, reussi: false })).toBe('pas_encore');
	});

	it('réussi pour de bon : un essai réussi suffit, même suivi d’un raté', () => {
		expect(statutEleve({ essais: 3, reussi: true })).toBe('reussi');
	});
});

// ============================================================================
// enregistrerEssai, sur un faux client : le comptage rend `dejaFaits`, l'insertion `erreur`
// ============================================================================

function fauxClient(dejaFaits: number, erreur: { code: string } | null = null) {
	const inseres: unknown[] = [];
	// `compterEssais` : select(…).eq(affectation).eq(élève), puis await.
	const comptage = {
		eq: () => ({ eq: () => Promise.resolve({ count: dejaFaits, error: null }) })
	};
	const client = {
		from: () => ({
			select: () => comptage,
			insert: (ligne: unknown) => {
				inseres.push(ligne);
				return Promise.resolve({ error: erreur });
			}
		})
	};
	return { client: client as unknown as SupabaseClient<Database>, inseres };
}

const VERDICT = { reussi: true } as unknown as VerdictExercice;

function entree(maxAttempts: number | null) {
	return {
		exerciceId: CLASSE,
		exerciceModifieLe: '2026-12-09T10:00:00Z',
		affectation: { id: ELEVE, due_date: null, max_attempts: maxAttempts },
		eleveId: ELEVE,
		programme: {},
		verdict: VERDICT
	};
}

describe('enregistrerEssai', () => {
	it('essais épuisés (fixés par le prof) : rien d’écrit', async () => {
		const { client, inseres } = fauxClient(2);
		expect(await enregistrerEssai(client, entree(2))).toEqual({
			ok: false,
			raison: 'epuise',
			max: 2
		});
		expect(inseres).toHaveLength(0);
	});

	it('sans nombre fixé : plafond caché de 200', async () => {
		expect(ESSAIS_PLAFOND_CACHE).toBe(200);
		const { client, inseres } = fauxClient(200);
		expect(await enregistrerEssai(client, entree(null))).toEqual({
			ok: false,
			raison: 'epuise',
			max: 200
		});
		expect(inseres).toHaveLength(0);
		const avant = fauxClient(199);
		expect(await enregistrerEssai(avant.client, entree(null))).toMatchObject({
			ok: true,
			essai: { numero: 200, max: null }
		});
	});

	it('contrainte CHECK refusée (23514) : `trop_gros`, pas une panne', async () => {
		const { client } = fauxClient(0, { code: '23514' });
		expect(await enregistrerEssai(client, entree(null))).toEqual({
			ok: false,
			raison: 'trop_gros'
		});
	});
});

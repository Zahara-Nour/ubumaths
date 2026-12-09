/**
 * Affectations des exercices Blocs : schéma d'une affectation, statut d'un élève.
 * (Les accès et les routes : tests/integration/blocs-affectations-*.test.ts.)
 */
import { describe, expect, it } from 'vitest';

import { affectationSchema, statutEleve } from '#lib/server/blockly-exercise-assignments.ts';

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

	it('ni les deux, ni aucun', () => {
		expect(affectationSchema.safeParse({ classId: CLASSE, studentId: ELEVE }).success).toBe(false);
		expect(affectationSchema.safeParse({}).success).toBe(false);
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
		expect(statutEleve([])).toBe('pas_commence');
		expect(statutEleve([{ reussi: false }, { reussi: false }])).toBe('pas_encore');
	});

	it('réussi pour de bon : un essai réussi suffit, même suivi d’un raté', () => {
		expect(statutEleve([{ reussi: false }, { reussi: true }, { reussi: false }])).toBe('reussi');
	});
});

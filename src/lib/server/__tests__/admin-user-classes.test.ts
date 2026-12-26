/**
 * Classes d'un élève vues depuis l'admin : les inscriptions archivées n'en sont plus.
 *
 * @module server/__tests__/admin-user-classes
 */

import { describe, it, expect } from 'vitest';
import { activeClassIds } from '#lib/server/admin-user-classes.ts';

const CLASSE_QUITTEE = '550e8400-e29b-41d4-a716-446655440020';
const CLASSE_ACTUELLE = '550e8400-e29b-41d4-a716-446655440021';

describe('activeClassIds', () => {
	it('écarte la classe quittée (inscription archivée), garde la classe actuelle', () => {
		expect(
			activeClassIds([
				{ class_id: CLASSE_QUITTEE, status: 'archived' },
				{ class_id: CLASSE_ACTUELLE, status: 'active' }
			])
		).toEqual([CLASSE_ACTUELLE]);
	});

	it('aucune inscription (absente ou vide) → aucune classe', () => {
		expect(activeClassIds(null)).toEqual([]);
		expect(activeClassIds(undefined)).toEqual([]);
		expect(activeClassIds([])).toEqual([]);
	});
});

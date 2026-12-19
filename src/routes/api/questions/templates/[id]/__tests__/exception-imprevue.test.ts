/**
 * POST et PUT des modèles : une exception imprévue rend une erreur HTTP (écart L167)
 * ==================================================================================
 *
 * Avant : `{ success: false, errors: ['Internal server error'] }` en HTTP 200, qu'un
 * client lisant `response.ok` prenait pour une réussite. Le corps ne change pas :
 * l'éditeur lit `errors` quel que soit le code.
 */
import { describe, it, expect } from 'vitest';
import { callPost, callPut, fakeDb, FIXTURE } from './fake-templates-db';

function createBody() {
	const { status: _status, ...template } = structuredClone(FIXTURE);
	return { ...template, status: 'draft' };
}

describe('exception imprévue : HTTP 500, même corps', () => {
	it('POST', async () => {
		const db = fakeDb();
		db.crash = true;
		const response = await callPost(db, createBody());

		expect(response.status).toBe(500);
		expect(await response.json()).toEqual({ success: false, errors: ['Internal server error'] });
	});

	it('PUT', async () => {
		const db = fakeDb();
		db.crash = true;
		const response = await callPut(db, { title: 'Le double' });

		expect(response.status).toBe(500);
		expect(await response.json()).toEqual({ success: false, errors: ['Internal server error'] });
	});
});

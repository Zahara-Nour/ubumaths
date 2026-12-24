/**
 * Notes acceptées en révision : « Pas réussi » (1) et « Réussi » (3), les deux seuls boutons.
 * « Difficile » (2) est posée par le serveur (`helpedGrade`), « Facile » (4) n'existe plus.
 */

import { describe, expect, it } from 'vitest';
import { chapterReviewSubmitSchema, submitReviewSchema } from '#lib/server/validation/srs.ts';

const ID = '5f0f8a52-6f0e-4c39-9d5e-3f0f5f3c1a11';

describe.each([
	['paquet', submitReviewSchema, { cardId: ID, deckId: ID }],
	['chapitre', chapterReviewSubmitSchema, { templateId: ID }]
])('note envoyée en révision (%s)', (_label, schema, base) => {
	it.each([1, 3])('accepte %i', (grade) => {
		expect(schema.safeParse({ ...base, grade }).success).toBe(true);
	});

	it.each([0, 2, 4, 5, 1.5, '3'])('refuse %s', (grade) => {
		expect(schema.safeParse({ ...base, grade }).success).toBe(false);
	});
});

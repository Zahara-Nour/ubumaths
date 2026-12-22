/**
 * Liste blanche des réponses d'élève — garde du découpage du corpus
 * (voir `student-answer-safety-corpus.ts`). Un morceau sans fichier, ou un fichier qui
 * contrôle le morceau d'un autre, laisserait une part du corpus sans vérification, CI verte.
 *
 * @module questions/__tests__/student-answer-safety.corpus.test
 */

import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { describe, it, expect } from 'vitest';
import { PARTS } from './student-answer-safety-corpus.ts';

describe('liste blanche : découpage du corpus', () => {
	it('chacun des PARTS morceaux a son fichier de test, et aucun autre', () => {
		const files = readdirSync(import.meta.dirname)
			.filter((name) => /^student-answer-safety\.corpus-part\d+\.test\.ts$/.test(name))
			.sort();
		const expected = Array.from(
			{ length: PARTS },
			(_, i) => `student-answer-safety.corpus-part${i + 1}.test.ts`
		).sort();
		expect(files).toEqual(expected);
	});

	it('chaque fichier contrôle le morceau de son numéro (ni doublon, ni trou)', () => {
		for (let part = 1; part <= PARTS; part++) {
			const name = `student-answer-safety.corpus-part${part}.test.ts`;
			const source = readFileSync(join(import.meta.dirname, name), 'utf-8');
			const calls = [...source.matchAll(/describeSafetyCorpusPart\((\d+),/g)].map((m) =>
				Number(m[1])
			);
			expect(calls, name).toEqual([part]);
		}
	});
});

/**
 * Garde de complexité — corpus du dépôt : taille et morceaux
 * ==========================================================
 *
 * Le contrôle des réponses lui-même est découpé en `PARTS` morceaux
 * (`answer-complexity-corpus-part<N>.test.ts`, corps commun dans
 * `answer-complexity-corpus.ts`). Ce fichier garde le corpus (assez de modèles
 * dans `scripts/questions` et `data/relecture`) et l'ensemble des morceaux :
 * un morceau oublié laisserait un modèle sur `PARTS` sans contrôle.
 *
 * @module questions/__tests__/answer-complexity-corpus.test
 */

import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { describe, it, expect } from 'vitest';
import { loadCorpus, MINIMUM_TEMPLATES, PARTS } from './answer-complexity-corpus.ts';

describe('garde de complexité — corpus du dépôt', () => {
	it(`contient au moins ${MINIMUM_TEMPLATES} modèles`, () => {
		expect(loadCorpus('scripts/questions').length).toBeGreaterThanOrEqual(MINIMUM_TEMPLATES);
	});

	it(`chacun des ${PARTS} morceaux a son fichier de test, et aucun autre`, () => {
		const parts = readdirSync(import.meta.dirname)
			.filter((name) => /^answer-complexity-corpus-part\d+\.test\.ts$/.test(name))
			.sort();
		expect(parts).toEqual(
			Array.from(
				{ length: PARTS },
				(_, i) => `answer-complexity-corpus-part${i + 1}.test.ts`
			).sort()
		);
	});

	it('chaque fichier contrôle le morceau de son numéro (ni doublon, ni trou)', () => {
		for (let part = 1; part <= PARTS; part++) {
			const source = readFileSync(
				join(import.meta.dirname, `answer-complexity-corpus-part${part}.test.ts`),
				'utf-8'
			);
			const calls = [...source.matchAll(/describeCorpusPart\((\d+),/g)].map((m) => Number(m[1]));
			expect(calls, `answer-complexity-corpus-part${part}.test.ts`).toEqual([part]);
		}
	});
});

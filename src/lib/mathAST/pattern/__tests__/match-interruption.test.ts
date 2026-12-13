/**
 * Interruption coopérative de l'énumération des combinaisons (`combinations()`
 * de `match.ts`) : un contrôle d'interruption actif fait abandonner la
 * recherche d'affectation des termes d'une somme ou des facteurs d'un produit.
 *
 * Repris de l'ancien test « Phase 2 » de `simplify/__tests__/abort.test.ts`
 * (module retiré) : c'était le seul à passer par cette sortie anticipée.
 */

import { describe, it, expect } from 'vitest';
import { matches } from '../match';
import { P } from '../builder';
import { add, multiply, number, variable } from '../../factory';
import { withActiveAbortChecker } from '../../common/abort';

describe('match — interruption de combinations()', () => {
	it('une somme filtrée sans contrôle actif est reconnue', () => {
		const pattern = P.sum(P.num(1), P.__('reste'));
		expect(matches(pattern, add(add(variable('a'), number('1')), variable('b')))).toBe(true);
	});

	it('un contrôle déjà déclenché abandonne la recherche dans une somme', () => {
		const pattern = P.sum(P.num(1), P.__('reste'));
		const found = withActiveAbortChecker(
			() => true,
			() => matches(pattern, add(add(variable('a'), number('1')), variable('b')))
		);
		expect(found).toBe(false);
	});

	it('un contrôle déjà déclenché abandonne la recherche dans un produit', () => {
		const pattern = P.prod(P.num(2), P.__('reste'));
		expect(
			matches(pattern, multiply(multiply(variable('a'), number('2'), 'dot'), variable('b'), 'dot'))
		).toBe(true);
		const found = withActiveAbortChecker(
			() => true,
			() =>
				matches(
					pattern,
					multiply(multiply(variable('a'), number('2'), 'dot'), variable('b'), 'dot')
				)
		);
		expect(found).toBe(false);
	});
});

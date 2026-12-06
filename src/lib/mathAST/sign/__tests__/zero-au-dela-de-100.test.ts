/**
 * Signe : un zéro au-delà de 100 (V162, chantier `registre-reference`,
 * 2026-12-01).
 *
 * Mesuré avant le correctif : sur un intervalle infini, les points d'essai
 * étaient tirés jusqu'à ±100, quelle que soit la borne finie. Sur ]100 ; +∞[
 * il n'en restait aucun : le signe de x − 100 y était « inconnu », `x > 100`
 * était refusée (« Je ne sais pas encore résoudre cette inéquation ») et
 * `1/n < 0,01` perdait ]100 ; +∞[. `x > 99` répondait.
 */

import { describe, it, expect } from 'vitest';
import { analyzeSign } from '../analyze';
import { getSamplePoints } from '../helpers/sampling';
import { solveInequality } from '../../solve/inequality';
import { formatInterval } from '../../domain/format';
import { parseCustom } from '../../parser/custom';
import { numericNode } from '../../common/numeric';
import type { Interval } from '../../domain/types';
import type { RelationNode } from '../../types';

function signs(custom: string): string[] {
	return analyzeSign(parseCustom(custom), { variable: 'x' }).signedIntervals.map((si) => si.sign);
}

function solved(custom: string): string {
	const node = parseCustom(custom);
	if (node.type !== 'relation') throw new Error(`Relation attendue, reçu ${node.type}`);
	const result = solveInequality(node as RelationNode, { variable: 'x' });
	return `${result.status} ${formatInterval(result.solution)}`;
}

const above = (bound: number): Interval => ({
	kind: 'interval',
	lower: { value: numericNode(String(bound)), type: 'open' },
	upper: { value: { type: 'infinity', sign: 'positive' }, type: 'open' }
});

const below = (bound: number): Interval => ({
	kind: 'interval',
	lower: { value: { type: 'infinity', sign: 'negative' }, type: 'open' },
	upper: { value: numericNode(String(bound)), type: 'open' }
});

describe('les points d’essai d’un intervalle infini partent de sa borne finie', () => {
	it.each([[100], [150], [1000], [123456]])(']%d ; +∞[ : des points, tous au-delà', (bound) => {
		const points = getSamplePoints(above(bound), 5);
		expect(points).toHaveLength(5);
		expect(points.every((point) => point > bound)).toBe(true);
	});

	it.each([[-100], [-150], [-1000]])(']-∞ ; %d[ : des points, tous en deçà', (bound) => {
		const points = getSamplePoints(below(bound), 5);
		expect(points).toHaveLength(5);
		expect(points.every((point) => point < bound)).toBe(true);
	});

	it('une borne finie sous 100 : les points d’avant, jusqu’à 100', () => {
		const points = getSamplePoints(above(0), 5);
		expect(points.every((point) => point > 0 && point < 100)).toBe(true);
		expect(points[4]).toBeGreaterThan(80);
	});
});

describe('le signe de part et d’autre d’un zéro au-delà de 100', () => {
	it.each([
		['x - 100', ['negative', 'zero', 'positive']],
		['x - 1000', ['negative', 'zero', 'positive']],
		['x + 250', ['negative', 'zero', 'positive']],
		['200 - 2x', ['positive', 'zero', 'negative']],
		['x^2 - 10000', ['positive', 'zero', 'negative', 'zero', 'positive']]
	])('%s', (custom, expected) => {
		expect(signs(custom)).toEqual(expected);
	});
});

describe('les inéquations dont le seuil dépasse 100', () => {
	it.each([
		['x > 100', 'complete ]100 ; +∞['],
		['x >= 100', 'complete [100 ; +∞['],
		['x < 100', 'complete ]-∞ ; 100['],
		['2x > 200', 'complete ]100 ; +∞['],
		['x < -100', 'complete ]-∞ ; -100['],
		['x^2 > 10000', 'complete ]-∞ ; -100[ ∪ ]100 ; +∞['],
		['1/x < 1/100', 'complete ]-∞ ; 0[ ∪ ]100 ; +∞['],
		['1/x > 1/100', 'complete ]0 ; 100['],
		['1/x < 1/1000', 'complete ]-∞ ; 0[ ∪ ]1000 ; +∞[']
	])('%s', (custom, expected) => {
		expect(solved(custom)).toBe(expected);
	});

	it('x > 99 : inchangée', () => {
		expect(solved('x > 99')).toBe('complete ]99 ; +∞[');
	});
});

describe('revue : une valeur minuscule au-delà de 100 n’est pas un signe nul', () => {
	// Au-delà de la borne lointaine, le signe d'un produit se lit facteur par
	// facteur (règle affine, eˣ > 0, puissance d'un positif) : plus « inconnu »,
	// la réponse (V164, 2026-12-06). Avant, il restait inconnu (#3552)
	it.each([
		['(x-100)*exp(-x)', ['negative', 'zero', 'positive']],
		['exp(-x)*(x-500)', ['negative', 'zero', 'positive']],
		['(x+150)*exp(x)', ['negative', 'zero', 'positive']],
		['(x-120)/(x^2+1)^5', ['negative', 'zero', 'positive']]
	])('%s', (custom, expected) => {
		expect(signs(custom)).toEqual(expected);
	});

	it.each([['(x-100)*exp(-x) > 0'], ['exp(-x) < exp(-150)']])(
		'%s : pas de « aucune solution »',
		(custom) => {
			const answer = solved(custom);
			expect(answer).not.toBe('complete ∅');
			expect(answer.startsWith('no-solution')).toBe(false);
		}
	);
});

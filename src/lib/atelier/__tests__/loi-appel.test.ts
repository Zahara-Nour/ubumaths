/**
 * Outil 118 (David, 2026-12-07) : dans l'Atelier, `binomiale(10 ; 0,5 ; 3)` donne
 * P(X = 3) et `binomialecumul(10 ; 0,5 ; 3)` P(X ⩽ 3), sans déclarer X ; de même
 * `géométrique(0,2 ; 3)`, `géométriquecumul(0,2 ; 3)`. Un nombre comme un autre,
 * qui se met dans un calcul (Q118-4).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type LineSession } from '#lib/conduite/line.ts';

function session(): LineSession {
	return { atelier: new Atelier(), engine: new WebReplEngine() };
}

/** La réponse de la ligne (refus compris) */
function answer(line: string, on: LineSession = session()): string {
	const result = runInput(on, line);
	if (result.kind === 'refus') return `REFUS ${result.message}`;
	return 'output' in result ? String(result.output) : result.kind;
}

describe('binomiale(n ; p ; k) dans l’Atelier', () => {
	it.each([
		['binomiale(10 ; 0,5 ; 3)', '0,117\u202f187\u202f5'],
		['binomialecumul(10 ; 0,5 ; 3)', '0,171\u202f875'],
		['géométrique(0,2 ; 3)', '0,128'],
		['geometriquecumul(0,2 ; 3)', '0,488'],
		['1 - binomialecumul(10 ; 0,5 ; 3)', '0,828\u202f125']
	])('%s → %s', (line, expected) => {
		expect(answer(line)).toContain(expected);
	});

	it('une loi X déjà posée reste la sienne', () => {
		const on = session();
		answer('X ~ B(20 ; 0,1)', on);
		answer('binomiale(10 ; 0,5 ; 3)', on);
		expect(answer('P(X = 0)', on)).toBe(answer('P(X = 0)', withLaw()));
	});

	it('une valeur minuscule, écrite m × 10^e, se relit (revue)', () => {
		expect(answer('binomiale(1000 ; 0,5 ; 3)')).toBe(answer('1,55077615695824*10^(-293)'));
	});

	it('k manquant : les deux écritures (Q118-3)', () => {
		expect(answer('binomiale(10 ; 0,5)')).toBe(
			'REFUS Il manque k : binomiale(10 ; 0,5 ; 3) donne P(X = 3). Pour poser la loi : X ~ B(10 ; 0,5).'
		);
	});

	it('X ~ binomiale(10 ; 0,5) reste une loi déclarée (outil 117)', () => {
		expect(answer('X ~ binomiale(10 ; 0,5)')).toContain('X suit B(10 ; 0,5)');
	});
});

function withLaw(): LineSession {
	const on = session();
	answer('X ~ B(20 ; 0,1)', on);
	return on;
}

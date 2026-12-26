/** `d en m` convertit une grandeur définie, comme `5 km en m` (écart V328). */

import { describe, it, expect } from 'vitest';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcResult } from '../line';

function last(...inputs: string[]): CalcResult {
	const session = { atelier: new Atelier(), engine: new WebReplEngine() };
	return inputs.map((input) => runInput(session, input))[inputs.length - 1];
}

const latexOf = (result: CalcResult) => ('latex' in result ? result.latex : undefined);

describe('conversion d’une grandeur nommée', () => {
	it.each([
		['d = 5 km', 'd en m', '5 km en m'],
		['v = 36 km/h', 'v en m/s', '36 km/h en m/s'],
		['d = 5 km', '2d en m', '10 km en m']
	])('%s puis %s', (definition, line, same) => {
		expect(latexOf(last(definition, line))).toBe(latexOf(last(same)));
		expect(latexOf(last(same))).toBeTruthy();
	});

	it.each([
		['a = 3', 'a en m'],
		['b = 3', 'a en m']
	])('%s puis %s : un refus qui cite la lettre', (definition, line) => {
		const result = last(definition, line);
		expect(result.kind).toBe('refus');
		expect('message' in result && result.message).toContain("« a » n'est pas une grandeur");
	});

	it('sans unité derrière « en » : rien ne change', () => {
		expect(last('2 en').kind).not.toBe('refus');
	});
});

/**
 * Le contexte de calcul passe la porte (registre-reference, étape C, PR C1 ;
 * ADR 0048) : le registre reçoit la ligne ET ce que l'appelant sait de ses
 * objets, il calcule, il ne retient rien d'un appel à l'autre.
 */

import { describe, it, expect } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import type { CalculationContext } from '../../core/calculation-context';
import { parse } from '../../core/pipeline';
import type { MathNode } from '../../../types';

function ast(text: string): MathNode {
	const read = parse(text).ast;
	if (read === undefined) throw new Error(`illisible : ${text}`);
	return read;
}

/** a = 3, f(x) = 2x + 1 : ce qu'une mémoire des objets donnerait. */
function context(): CalculationContext {
	return {
		values: new Map([['a', ast('3')]]),
		functions: { f: { parameters: ['x'], expression: ast('2x+1') } }
	};
}

describe('la porte reçoit le contexte de calcul', () => {
	it('lit une valeur et une fonction du contexte', () => {
		const engine = new WebReplEngine();
		expect(engine.execute('a + 1', context()).output).toBe('4');
		expect(engine.execute('f(2)', context()).output).toBe('5');
		expect(engine.executeTyped('f(0,5)', context()).output).toBe('2');
	});

	it('sans contexte, ne connaît pas ces noms', () => {
		const engine = new WebReplEngine();
		engine.execute('a + 1', context());
		expect(engine.execute('a + 1').output).not.toBe('4');
	});
});

describe('le registre ne retient rien (C1-N3)', () => {
	it('une valeur posée par une ligne ne se lit pas à la suivante', () => {
		const engine = new WebReplEngine();
		engine.execute('b := 5', context());
		expect(engine.execute('b + 1', context()).output).not.toBe('6');
		expect([...engine.getState().bindings.keys()]).toEqual([]);
	});

	it('une fonction définie par une ligne ne se lit pas à la suivante', () => {
		const engine = new WebReplEngine();
		engine.execute('.def g(x) = x^2', context());
		engine.execute('h(x) = x+1', context());
		expect(engine.getFunctions().map((f) => f.name)).toEqual([]);
		expect(engine.getState().recurrences.size).toBe(0);
	});

	it('le contexte donné n’est pas modifié', () => {
		const engine = new WebReplEngine();
		const given = context();
		engine.execute('a := 10', given);
		engine.execute('.def f(x) = 0', given);
		engine.execute('c := 1', given);
		expect([...given.values.keys()]).toEqual(['a']);
		expect(Object.keys(given.functions)).toEqual(['f']);
		expect(engine.execute('f(2) + a', given).output).toBe('8');
	});

	it('deux appels avec le même contexte donnent la même réponse', () => {
		const engine = new WebReplEngine();
		const given = context();
		const first = engine.execute('.diff f', given).output;
		expect(engine.execute('.diff f', given).output).toBe(first);
	});

	it('une ligne qui lève une erreur ne laisse pas le contexte dans le registre', () => {
		const engine = new WebReplEngine();
		engine.execute('f(', context());
		expect(engine.execute('a + 1').output).not.toBe('4');
	});
});

describe('ce qui reste au registre jusqu’à C9', () => {
	it('le mode exact / décimal tient d’un appel à l’autre (C1-N4)', () => {
		const engine = new WebReplEngine();
		engine.execute('.decimal', context());
		expect(engine.getState().mode).toBe('decimal');
		expect(engine.execute('1/3', context()).output.startsWith('≈')).toBe(true);
	});

	it('sans contexte, le sac d’avant sert encore', () => {
		const engine = new WebReplEngine();
		engine.execute('a := 2');
		expect(engine.execute('a + 1').output).toBe('3');
	});
});

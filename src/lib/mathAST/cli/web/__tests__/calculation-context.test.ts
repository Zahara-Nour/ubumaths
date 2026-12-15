/**
 * Le contexte de calcul passe la porte (registre-reference, étape C, PR C1 ;
 * ADR 0048) : le registre reçoit la ligne ET ce que l'appelant sait de ses
 * objets, il calcule, il ne retient rien d'un appel à l'autre.
 */

import { describe, it, expect, vi } from 'vitest';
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
		functions: { f: { parameters: ['x'], expression: ast('2x+1') } },
		names: new Map([
			['a', 'value'],
			['f', 'function']
		])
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
		engine.execute('b = 5', context());
		expect(engine.execute('b + 1', context()).output).not.toBe('6');
	});

	it('une fonction définie par une ligne ne se lit pas à la suivante', () => {
		const engine = new WebReplEngine();
		engine.execute('h(x) = x+1', context());
		engine.execute('u(n+1) = 2u(n) avec u(0) = 1', context());
		expect(engine.execute('h(2)', context()).output).not.toBe('3');
		expect(engine.execute('u(3)', context()).output).not.toBe('8');
	});

	it('le contexte donné n’est pas modifié', () => {
		const engine = new WebReplEngine();
		const given = context();
		const f = given.functions.f;
		engine.execute('a = 10', given);
		engine.execute('f(x) = 0', given);
		engine.execute('c = 1', given);
		expect([...given.values.keys()]).toEqual(['a']);
		expect(Object.keys(given.functions)).toEqual(['f']);
		expect(given.functions.f).toBe(f);
		expect(engine.execute('f(2) + a', given).output).toBe('8');
	});

	it('une ligne qui LÈVE ne laisse pas le contexte dans le registre', () => {
		const engine = new WebReplEngine();
		const failing = vi
			.spyOn(
				engine as unknown as { executeUnderHypotheses: (input: string) => unknown },
				'executeUnderHypotheses'
			)
			.mockImplementation(() => {
				throw new Error('panne');
			});
		expect(() => engine.execute('a + 1', context())).toThrow('panne');
		failing.mockRestore();
		// L'appel suivant, sans contexte, ne voit rien de celui qui a levé
		expect(engine.execute('a + 1').output).not.toBe('4');
		expect(engine.execute('f(2)').output).not.toBe('5');
	});
});

describe('le mode exact / décimal vient du contexte (PR C9a)', () => {
	it('le registre le dit, l’appelant le range, l’appel suivant le lit dans le contexte', () => {
		const engine = new WebReplEngine();
		expect(engine.execute('.decimal', context()).mode).toBe('decimal');
		expect(engine.execute('1/3', context()).output.startsWith('≈')).toBe(false);
		expect(engine.execute('1/3', { ...context(), mode: 'decimal' }).output.startsWith('≈')).toBe(
			true
		);
	});
});

describe('sans contexte, le contexte vide (PR C9b)', () => {
	it('a := 2 est refusée, rien n’est rangé', () => {
		const engine = new WebReplEngine();
		expect(engine.execute('a := 2').output).toBe('Pour définir « a », écris a = 2.');
		expect(engine.execute('a + 1').output).not.toBe('3');
	});
});

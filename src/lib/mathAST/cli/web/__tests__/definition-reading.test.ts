/**
 * La porte du registre, appelée avec un contexte de calcul, LIT une ligne qui
 * définit et ne range rien (registre-reference, PR C2 ; ADR 0048). Sans
 * contexte, le sac d'avant sert encore (corpus, `/dev/saisie-naturelle`) jusqu'à C9.
 */

import { describe, it, expect } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import { parse } from '../../core/pipeline';
import type { CalculationContext } from '../../core/calculation-context';
import type { MathNode } from '../../../types';

function ast(text: string): MathNode {
	const read = parse(text).ast;
	if (read === undefined) throw new Error(`illisible : ${text}`);
	return read;
}

/** a = 2, f(x) = x^2 : ce qu'une mémoire des objets donnerait. */
function context(): CalculationContext {
	return {
		values: new Map([['a', ast('2')]]),
		functions: { f: { parameters: ['x'], expression: ast('x^2') } },
		names: new Map([
			['a', 'value'],
			['f', 'function']
		])
	};
}

describe('avec un contexte : la ligne est lue, rien n’est rangé', () => {
	it('« ceci définit g »', () => {
		const engine = new WebReplEngine();
		const result = engine.executeTyped('g(t) = t^2 + 1', context());
		expect(result).toMatchObject({
			success: true,
			output: 'g(t) = t^2 + 1',
			definition: { name: 'g', parameter: 't', body: 't^2 + 1' }
		});
		// La ligne suivante, avec le même contexte, ne connaît pas g
		expect(engine.executeTyped('g(2)', context()).output).toContain('Fonction inconnue : g');
	});

	it('a = 3 se lit « définit a », et le contexte donné garde a = 2', () => {
		const engine = new WebReplEngine();
		const given = context();
		expect(engine.executeTyped('a = 3', given).definition).toEqual({ name: 'a', body: '3' });
		expect(engine.executeTyped('a + 1', given).output).toBe('3');
	});

	it('le membre de droite est rendu tel que tapé : la virgule décimale reste', () => {
		const engine = new WebReplEngine();
		expect(engine.executeTyped('b = 1,5', context()).definition).toEqual({
			name: 'b',
			body: '1,5'
		});
		expect(engine.executeTyped('g(x) = 2,5x', context()).definition?.body).toBe('2,5x');
	});

	it('u_n = 2n+1 : l’écriture du cours', () => {
		expect(new WebReplEngine().executeTyped('u_n = 2n+1', context()).definition).toEqual({
			name: 'u',
			parameter: 'n',
			body: '2n+1'
		});
	});

	it('f(a) = 4 et a == 2 sont des questions', () => {
		const engine = new WebReplEngine();
		expect(engine.executeTyped('f(a) = 4', context())).toMatchObject({ output: 'true' });
		expect(engine.executeTyped('a == 2', context())).toMatchObject({ output: 'true' });
		expect(engine.executeTyped('a == 3', context())).toMatchObject({ output: 'false' });
		expect(engine.executeTyped('a == 2', context()).definition).toBeUndefined();
	});

	it('f(x, y) = x+y est refusée d’une phrase', () => {
		const result = new WebReplEngine().executeTyped('f(x, y) = x+y', context());
		expect(result.success).toBe(false);
		expect(result.output).toBe('Les fonctions de plusieurs variables ne sont pas encore lues ici.');
	});
});

describe('sans contexte : le contexte vide (PR C9b)', () => {
	it('f(x) = 2x+3 et a = 2 sont lues, rien n’est rangé', () => {
		const engine = new WebReplEngine();
		expect(engine.executeTyped('f(x) = 2x+3').definition).toEqual({
			name: 'f',
			parameter: 'x',
			body: '2x+3'
		});
		expect(engine.executeTyped('f(2)').output).not.toBe('7');
		expect(engine.executeTyped('a = 2').definition).toEqual({ name: 'a', body: '2' });
	});
});

/**
 * La famille « suites » au registre (chantier `registre-reference`, phase 0
 * du 2026-11-30, validée par David le 2026-12-01) : `u(n+1) = …` définit une
 * récurrence au registre comme dans l'Atelier, son premier terme s'écrit
 * (`avec u(0) = 3`, ou `u(0) = 3` tapé ensuite — la calculatrice n'a pas de
 * carte), `u_5` répond le terme, `u_n` se lit `u(n)` dans les commandes, et
 * l'écriture du cours `u_n = …` définit, au registre ET dans l'Atelier.
 */

import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '../atelier.svelte';
import { runInput, type CalcResult } from '../calcul';
import { resolveCommand } from '../commands';
import { isSequence } from '../types';

// =============================================================================
// Décor
// =============================================================================

interface Read {
	readonly refus?: string;
	readonly reponse?: string;
}

/** La réponse du registre à la ligne, après les lignes de mise en place. */
function registre(line: string, setup: readonly string[] = []): Read {
	const engine = new WebReplEngine();
	for (const s of setup) {
		const defined = engine.executeTyped(resolveCommand(s));
		if (!defined.success) throw new Error(`mise en place refusée : ${s} — ${defined.output}`);
	}
	const result = engine.executeTyped(resolveCommand(line));
	if (!result.success) return { refus: result.error?.message ?? result.output };
	return result.answer === undefined ? {} : { reponse: result.answer };
}

interface AtelierRead {
	readonly atelier: Atelier;
	readonly result: CalcResult;
}

/** La ligne dans l'Atelier, après les lignes de mise en place. */
function atelier(line: string, setup: readonly string[] = []): AtelierRead {
	const session = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const s of setup) runInput(session, s);
	return { atelier: session.atelier, result: runInput(session, line) };
}

function latexOf(read: AtelierRead): string | undefined {
	const { result } = read;
	if (result.kind !== 'calcul' && result.kind !== 'commande') {
		throw new Error(`ligne ${result.kind} : ${JSON.stringify(result).slice(0, 200)}`);
	}
	return result.latex;
}

function sequenceOf(read: AtelierRead, name = 'u') {
	const object = read.atelier.get(name);
	if (!object || !isSequence(object)) throw new Error(`${name} n'est pas une suite`);
	return object;
}

const EXPLICIT = ['u(n) = 2n+1'];
const DOUBLING = ['u(n+1) = 2u(n)', 'u(0) = 3'];

// =============================================================================
// Le registre
// =============================================================================

describe('`u(n+1) = …` définit une récurrence au registre (N1)', () => {
	it('la ligne est acceptée et répond la relation', () => {
		const read = registre('u(n+1) = 0,5u(n)+3');
		expect(read.refus).toBeUndefined();
		expect(read.reponse).toContain('u\\left( n + 1 \\right) =');
	});

	it.each([
		['u(5)', '5{,}8125'],
		['u_5', '5{,}8125'],
		['u(0)', '0']
	])('sans premier terme écrit, u₀ = 0 : %s → %s', (line, expected) => {
		expect(registre(line, ['u(n+1) = 0,5u(n)+3'])).toEqual({ reponse: expected });
	});

	it('`u(n+1) = u(n)+n` lit aussi le rang', () => {
		expect(registre('u(4)', ['u(n+1) = u(n)+n'])).toEqual({ reponse: '6' });
	});

	it('retaper `u(n) = 2n+1` remet la suite en explicite', () => {
		expect(registre('u(3)', ['u(n+1) = 2u(n)', 'u(n) = 2n+1'])).toEqual({ reponse: '7' });
	});
});

describe('le premier terme d’une récurrence (question 1)', () => {
	it('`avec u(0) = 3` sur la même ligne', () => {
		expect(registre('u(3)', ['u(n+1) = 2u(n)+1 avec u(0) = 3'])).toEqual({ reponse: '31' });
	});

	it('`u(0) = 3` tapé ensuite pose le premier terme', () => {
		const read = registre('u(0) = 3', ['u(n+1) = 2u(n)']);
		expect(read.refus).toBeUndefined();
		expect(read.reponse).not.toBe('\\text{faux}');
		expect(registre('u(3)', DOUBLING)).toEqual({ reponse: '24' });
	});

	it('`u_0 = 3` aussi', () => {
		expect(registre('u_3', ['u(n+1) = 2u(n)', 'u_0 = 3'])).toEqual({ reponse: '24' });
	});

	it('`u(1) = 5` fait commencer la suite au rang 1', () => {
		const setup = ['u(n+1) = 2u(n)', 'u(1) = 5'];
		expect(registre('u(3)', setup)).toEqual({ reponse: '20' });
		expect(registre('u(0)', setup).refus).toBe("u(0) n'existe pas : la suite commence au rang 1.");
	});

	it.each([
		['u(3) = 24', '\\text{vrai}'],
		['u(3) = 25', '\\text{faux}']
	])('un autre rang reste un test : %s → %s', (line, expected) => {
		expect(registre(line, DOUBLING)).toEqual({ reponse: expected });
	});

	it('`u(0) = 3` sur une suite explicite reste un test', () => {
		expect(registre('u(0) = 3', EXPLICIT)).toEqual({ reponse: '\\text{faux}' });
		expect(registre('u(5) = 11', EXPLICIT)).toEqual({ reponse: '\\text{vrai}' });
	});
});

describe('l’écriture du cours `u_n = …` définit (question 2)', () => {
	it('`u_n = 2n+1` définit une suite explicite', () => {
		expect(registre('u_n = 2n+1').refus).toBeUndefined();
		expect(registre('u(5)', ['u_n = 2n+1'])).toEqual({ reponse: '11' });
	});

	it('`u_{n+1} = 2u_n avec u_0 = 3` définit une récurrence', () => {
		expect(registre('u_3', ['u_{n+1} = 2u_n avec u_0 = 3'])).toEqual({ reponse: '24' });
	});

	it('`u_5 = 11` reste un test : seul `u_n = …` définit', () => {
		expect(registre('u_5 = 11', EXPLICIT)).toEqual({ reponse: '\\text{vrai}' });
	});
});

describe('les termes (N2, L1)', () => {
	it.each([
		['u_5', '11'],
		['u_{12}', '25'],
		['u_3 + 1', '8'],
		['2u_3', '14']
	])('%s → %s', (line, expected) => {
		expect(registre(line, EXPLICIT)).toEqual({ reponse: expected });
	});

	it('un rang non entier est refusé, comme dans l’Atelier', () => {
		expect(registre('u(2,5)', EXPLICIT).refus).toBe(
			'Le rang de u doit être un entier positif : u(5), pas u(2,5).'
		);
	});

	it('une fonction de x garde ses valeurs non entières', () => {
		expect(registre('f(2,5)', ['f(x) = 2x+1'])).toEqual({ reponse: '6' });
	});

	it('un rang trop lointain d’une récurrence dit la limite (E2)', () => {
		expect(registre('u(100000)', DOUBLING).refus).toBe(
			'u(100000) : le calcul est limité aux 1000 premiers termes.'
		);
	});
});

describe('`u_n` se lit `u(n)` dans les commandes (N3)', () => {
	it.each([
		['.simplifier u_{n+1}-u_n', '2'],
		['.simplifier u(n+1)-u(n)', '2'],
		['.résoudre u_n = 11', 'S = \\left\\{ 5 \\right\\}'],
		['.limite u_n en +∞', '+\\infty']
	])('%s → %s', (line, expected) => {
		expect(registre(line, EXPLICIT)).toEqual({ reponse: expected });
	});

	it('`.limite u` sans point : la limite en +∞ (question 5)', () => {
		expect(registre('.limite u', ['u(n) = (2n+1)/(n+3)'])).toEqual({ reponse: '2' });
		expect(registre('.limite u_n', ['u(n) = (2n+1)/(n+3)'])).toEqual({ reponse: '2' });
	});

	it('`.limite f` sans point reste refusée pour une fonction', () => {
		expect(registre('.limite f', ['f(x) = 1/x']).refus).toContain('Il manque le point');
	});
});

describe('une récurrence dans une commande est refusée (E1)', () => {
	it.each([
		['.résoudre u(n) = 5'],
		['.variations u'],
		['.limite u en +∞'],
		['.dériver u'],
		['.simplifier u_{n+1}-u_n']
	])('%s', (line) => {
		expect(registre(line, DOUBLING).refus).toBe(
			"« u » est une suite récurrente : les commandes ne s'en servent pas. Ses termes se calculent un par un, comme u(5)."
		);
	});
});

describe('ce que le registre ne sait pas définir (E2)', () => {
	it.each([['u(n+2) = u(n+1)+u(n)'], ['u_{n+2} = u_{n+1}+u_n'], ['u(n) = u(n-1)+2']])(
		'%s : refus qui montre la forme lue',
		(line) => {
			const read = registre(line);
			expect(read.reponse).toBeUndefined();
			expect(read.refus).toContain('u(n+1) =');
		}
	);

	it('une relation incomplète ne définit rien', () => {
		expect(registre('u(n+1) = 2u(n)+').refus).toBeDefined();
	});
});

// =============================================================================
// L'Atelier
// =============================================================================

describe('dans l’Atelier, l’écriture du cours définit aussi (question 2)', () => {
	it('`u_n = 2n+1` crée une suite explicite', () => {
		const read = atelier('u_n = 2n+1');
		expect(read.result.kind).toBe('definition');
		expect(sequenceOf(read)).toMatchObject({ mode: 'explicit', status: 'ok' });
		expect(latexOf(atelier('u(5)', ['u_n = 2n+1']))).toBe('11');
	});

	it('`u_{n+1} = 0,5u_n+3` crée une récurrence', () => {
		const read = atelier('u_{n+1} = 0,5u_n+3');
		expect(read.result.kind).toBe('definition');
		expect(sequenceOf(read)).toMatchObject({ mode: 'recurrence', status: 'ok' });
	});

	it('`u_0 = 3` sans suite u reste une valeur', () => {
		expect(atelier('u_0 = 3').atelier.get('u_0')?.kind).toBe('value');
	});
});

describe('dans l’Atelier, le premier terme s’écrit aussi (question 1)', () => {
	it.each([['u(0) = 3'], ['u_0 = 3']])('`%s` après la récurrence', (line) => {
		const read = atelier(line, ['u(n+1) = 2u(n)']);
		expect(read.result.kind).toBe('definition');
		expect(sequenceOf(read)).toMatchObject({ firstIndex: 0, firstTerm: '3' });
	});

	it('`avec u(0) = 3` sur la même ligne', () => {
		const read = atelier('u(n+1) = 2u(n)+1 avec u(0) = 3');
		expect(sequenceOf(read)).toMatchObject({ mode: 'recurrence', firstIndex: 0, firstTerm: '3' });
		expect(latexOf(atelier('u(3)', ['u(n+1) = 2u(n)+1 avec u(0) = 3']))).toBe('31');
	});

	it('`u(1) = 5` fait commencer la suite au rang 1', () => {
		const read = atelier('u(1) = 5', ['u(n+1) = 2u(n)']);
		expect(sequenceOf(read)).toMatchObject({ firstIndex: 1, firstTerm: '5' });
	});

	it('un autre rang reste un test', () => {
		expect(latexOf(atelier('u(3) = 24', DOUBLING))).toBe('\\text{vrai}');
	});

	it('`u(0) = 3` sur une suite explicite reste un test', () => {
		expect(latexOf(atelier('u(0) = 3', EXPLICIT))).toBe('\\text{faux}');
	});
});

describe('dans l’Atelier, les commandes lisent `u_n` (N3, question 5)', () => {
	it('`.simplifier u_{n+1}-u_n` → 2', () => {
		expect(latexOf(atelier('.simplifier u_{n+1}-u_n', EXPLICIT))).toBe('2');
	});

	it('`.limite u` sans point : la limite en +∞', () => {
		expect(latexOf(atelier('.limite u', ['u(n) = (2n+1)/(n+3)']))).toContain('= 2');
	});

	it('`.limite f` sans point reste refusée pour une fonction', () => {
		const { result } = atelier('.limite f', ['f(x) = 1/x']);
		expect(result.kind).toBe('refus');
	});
});

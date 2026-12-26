/**
 * PR C10b-1 du chantier `registre-reference` : la méthode approchée de
 * `.résoudre … dans I`, le refus qui demande un intervalle, et les POINTS
 * rangés (abscisse et ordonnée) que la vue Graphe lit.
 *
 * Toutes les lignes passent par la porte (`executeTyped`), avec le contexte de
 * calcul d'un Atelier : c'est ce que voit l'élève, et ce que la vue Graphe
 * reçoit (Q-C10b-1 (a) : elle tape la même ligne).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import type { ReplExecutionResult } from '#lib/mathAST/cli/web/types.ts';
import { toLatex } from '#lib/mathAST/latex-generator.ts';
import { calculationContextOf } from '../engine';
import { runInput } from '#lib/conduite/line.ts';

function run(line: string): ReplExecutionResult {
	const atelier = new Atelier();
	atelier.create({ kind: 'function', name: 'f', definition: 'x^2-4x+1' });
	atelier.create({ kind: 'function', name: 'g', definition: '2x+1' });
	return new WebReplEngine().executeTyped(line, calculationContextOf(atelier.memory));
}

/** Les points, en couples de nombres, pour comparer à 4 décimales. */
function coordinates(result: ReplExecutionResult): [number, number][] {
	return (result.points ?? []).map((p) => [p.x.value, p.y.value]);
}

function expectClose(actual: [number, number][], expected: [number, number][]): void {
	expect(actual).toHaveLength(expected.length);
	actual.forEach(([x, y], i) => {
		expect(x).toBeCloseTo(expected[i][0], 4);
		expect(y).toBeCloseTo(expected[i][1], 4);
	});
}

describe('C10b-1 — méthode approchée de .résoudre … dans I', () => {
	it('e^x = x+2 dans [-10;10] : S ≈ {-1,8414 ; 1,1462}', () => {
		const result = run('.solve e^x = x+2 dans [-10;10]');
		expect(result.error?.message).toBeUndefined();
		expect(result.answer).toBe('S \\approx \\left\\{ -1{,}8414 \\,;\\, 1{,}1462 \\right\\}');
		expect(result.output).toBe('S ≈ {-1,8414 ; 1,1462}');
	});

	it('cos(x) = x dans [-10;10] : S ≈ {0,7391}', () => {
		const result = run('.solve cos(x) = x dans [-10;10]');
		expect(result.answer).toBe('S \\approx \\left\\{ 0{,}7391 \\right\\}');
	});

	it('x^5-x+1 = 0 dans ]-2;2[ : S ≈ {-1,1673}', () => {
		const result = run('.solve x^5-x+1=0 dans ]-2;2[');
		expect(result.answer).toBe('S \\approx \\left\\{ -1{,}1673 \\right\\}');
	});

	it('une borne ouverte écarte la solution qui y tombe, une borne fermée la garde', () => {
		// e^x + x = 1 : solution 0, que le solveur exact ne trouve pas
		const open = run('.solve e^x+x=1 dans ]0;1[');
		expect(open.success).toBe(false);
		expect(open.error?.message).toBe('Je n’ai trouvé aucune solution dans cet intervalle.');
		const closed = run('.solve e^x+x=1 dans [0;1]');
		expect(closed.error?.message).toBeUndefined();
		expectClose(coordinates(closed), [[0, 1]]);
	});

	it('rien trouvé : un refus honnête, pas « Pas de solution »', () => {
		const result = run('.solve x^5+x+1=0 dans [0;2\\pi]');
		expect(result).toMatchObject({
			success: false,
			error: {
				code: 'EQUATION_UNSOLVED',
				message: 'Je n’ai trouvé aucune solution dans cet intervalle.'
			}
		});
	});

	it('une famille périodique trop nombreuse : le refus d’avant, pas un balayage partiel', () => {
		const result = run('.solve sin(x)=0 dans [0;1000000]');
		expect(result.points).toBeUndefined();
		expect(result.error).toEqual({
			code: 'EQUATION_UNSOLVED',
			message: 'Je ne sais pas encore résoudre cette équation.'
		});
	});

	it('un intervalle non borné : le refus d’avant, inchangé', () => {
		const result = run('.solve e^x = x+2 dans [0;+\\infty[');
		expect(result.error).toEqual({
			code: 'EQUATION_UNSOLVED',
			message: 'Je ne sais pas encore résoudre cette équation.'
		});
	});
});

describe('C10b-1 — sans intervalle, le refus dit d’en donner un (Q-C10b-2 (a))', () => {
	it('e^x = x+2 : le code EQUATION_UNSOLVED, la ligne à taper', () => {
		const result = run('.solve e^x = x+2');
		expect(result.success).toBe(false);
		expect(result.error).toEqual({
			code: 'EQUATION_UNSOLVED',
			message:
				'Je ne sais pas la résoudre exactement : donne un intervalle pour des valeurs approchées, comme .résoudre e^x = x+2 dans [-10 ; 10].'
		});
	});

	it.each(['.solve e^x = x+2', '.solve e^t = t+2 ; t'])(
		'%s : la ligne citée se tape telle quelle dans l’Atelier, et répond',
		(line) => {
			const message = run(line).error?.message ?? '';
			const suggested = /comme (\.résoudre .*)\.$/.exec(message)?.[1];
			expect(suggested).toBeDefined();
			const outcome = runInput(
				{ atelier: new Atelier(), engine: new WebReplEngine() },
				suggested ?? ''
			);
			expect(outcome).toMatchObject({
				kind: 'commande',
				latex: 'S \\approx \\left\\{ -1{,}8414 \\,;\\, 1{,}1462 \\right\\}'
			});
		}
	);

	it('les décimaux de la ligne citée s’écrivent à la française', () => {
		const result = run('.solve e^x = x+0,5');
		expect(result.error?.message).toContain('comme .résoudre e^x = x+0,5 dans [-10 ; 10].');
	});
});

describe('C10b-1 — points rangés', () => {
	it('f(x) = g(x) : (0 ; 1) et (6 ; 13), exacts', () => {
		const result = run('.solve f(x)=g(x)');
		expect(result.points?.map((p) => p.id)).toEqual(['point1', 'point2']);
		expect(result.points?.map((p) => [p.x.text, p.y.text])).toEqual([
			['0', '1'],
			['6', '13']
		]);
		expect(result.points?.every((p) => p.x.exact && p.y.exact)).toBe(true);
		const [first] = result.points ?? [];
		expect(first.x.node && toLatex(first.x.node)).toBe('0');
		expect(first.y.node && toLatex(first.y.node)).toBe('1');
	});

	it('f(x) = 3 : (2 − √6 ; 3) et (2 + √6 ; 3)', () => {
		const result = run('.solve f(x)=3');
		expect(result.points?.map((p) => [p.x.latex, p.y.latex])).toEqual([
			['2 - \\sqrt{6}', '3'],
			['2 + \\sqrt{6}', '3']
		]);
		expectClose(coordinates(result), [
			[2 - Math.sqrt(6), 3],
			[2 + Math.sqrt(6), 3]
		]);
	});

	it('zéros de f : ordonnée 0', () => {
		const result = run('.solve f(x)=0');
		expect(result.points?.map((p) => p.y.text)).toEqual(['0', '0']);
		expectClose(coordinates(result), [
			[2 - Math.sqrt(3), 0],
			[2 + Math.sqrt(3), 0]
		]);
	});

	it('x^2 = 2, sans fonction : (−√2 ; 2) et (√2 ; 2)', () => {
		const result = run('.solve x^2=2');
		expect(result.points?.map((p) => [p.x.text, p.y.text])).toEqual([
			['-sqrt(2)', '2'],
			['sqrt(2)', '2']
		]);
	});

	it('e^x = x+2 dans [-10;10] : points approchés, ordonnée e^x', () => {
		const result = run('.solve e^x = x+2 dans [-10;10]');
		expect(result.points?.every((p) => !p.x.exact && !p.y.exact && p.x.node === undefined)).toBe(
			true
		);
		expect(result.points?.map((p) => [p.x.text, p.x.latex])).toEqual([
			['-1,8414', '-1{,}8414'],
			['1,1462', '1{,}1462']
		]);
		expectClose(coordinates(result), [
			[-1.84140566, Math.exp(-1.84140566)],
			[1.14619322, Math.exp(1.14619322)]
		]);
	});

	it('sin(x) = 0 dans ]-10;10[ : 7 points exacts, de −3π à 3π', () => {
		const result = run('.solve sin(x)=0 dans ]-10;10[');
		expect(result.points).toHaveLength(7);
		expect(result.points?.every((p) => p.x.exact && p.y.exact)).toBe(true);
		expectClose(
			coordinates(result),
			[-3, -2, -1, 0, 1, 2, 3].map((k) => [k * Math.PI, 0])
		);
	});

	it('sin(x) = 1/2 dans [-10;10] : 7 points, ordonnée 1/2 exacte', () => {
		const result = run('.solve sin(x)=1/2 dans [-10;10]');
		const sixth = Math.PI / 6;
		expectClose(
			coordinates(result),
			[
				5 * sixth - 4 * Math.PI,
				sixth - 2 * Math.PI,
				5 * sixth - 2 * Math.PI,
				sixth,
				5 * sixth,
				sixth + 2 * Math.PI,
				5 * sixth + 2 * Math.PI
			].map((x) => [x, 0.5])
		);
		expect(result.points?.every((p) => p.y.text === '1/2')).toBe(true);
	});

	it('pas de points pour une inéquation ni pour une famille sans intervalle', () => {
		expect(run('.solve x^2 < 2').points).toBeUndefined();
		expect(run('.solve sin(x)=0').points).toBeUndefined();
	});
});

describe('C10b-1, revue — le balayage complète l’exact sur un intervalle borné', () => {
	it('sin(x^2) = 0 dans [0.5;3.2] : √π, √(2π), √(3π), en S ≈', () => {
		const result = run('.solve sin(x^2)=0 dans [0.5;3.2]');
		expect(result.answer?.startsWith('S \\approx')).toBe(true);
		expectClose(
			coordinates(result),
			[1, 2, 3].map((k) => [Math.sqrt(k * Math.PI), 0])
		);
		// Le solveur ne rend plus √π seule, comme si elle était la seule (V198) :
		// le balayage trouve les trois, approchées
		expect(result.points?.every((p) => !p.x.exact)).toBe(true);
	});

	it('cos(1/x) = 0 dans [0.1;1] : 2/(5π), 2/(3π), 2/π', () => {
		const result = run('.solve cos(1/x)=0 dans [0.1;1]');
		expectClose(
			coordinates(result),
			[5, 3, 1].map((k) => [2 / (k * Math.PI), 0])
		);
	});

	it('(x-1)(e^x-x-2) = 0 dans [-3;3] : la solution 1 reste exacte au milieu des approchées', () => {
		const result = run('.solve (x-1)(e^x-x-2)=0 dans [-3;3]');
		expect(result.answer?.startsWith('S \\approx')).toBe(true);
		expectClose(coordinates(result), [
			[-1.84140566, 0],
			[1, 0],
			[1.14619322, 0]
		]);
		const one = result.points?.[1];
		expect(one?.x.exact).toBe(true);
		expect(one?.x.node && toLatex(one.x.node)).toBe('1');
	});

	it('une solution exacte complète reste écrite S = (sin(x) = 0 dans ]-10;10[)', () => {
		expect(run('.solve sin(x)=0 dans ]-10;10[').answer?.startsWith('S = ')).toBe(true);
	});
});

describe('C10b-1, revue — un saut n’est pas une solution', () => {
	it('floor(x) = 0.5 dans [0;3] : aucune solution trouvée', () => {
		expect(run('.solve floor(x)=0,5 dans [0;3]').error?.message).toBe(
			'Je n’ai trouvé aucune solution dans cet intervalle.'
		);
	});

	it('x - floor(x) - 0.5 = 0 dans [0;3] : 0,5 ; 1,5 ; 2,5 seulement', () => {
		expectClose(coordinates(run('.solve x-floor(x)-0,5=0 dans [0;3]')), [
			[0.5, 0],
			[1.5, 0],
			[2.5, 0]
		]);
	});
});

describe('C10b-1, revue — une lettre libre avec « dans » : le refus du paramètre', () => {
	it('a e^x = x+2 dans [-3;3] : le même message que sans intervalle', () => {
		const without = run('.solve a e^x = x+2').error?.message;
		expect(without).toContain('La solution dépend de a');
		expect(run('.solve a e^x = x+2 dans [-3;3]').error).toEqual({
			code: 'EQUATION_UNSOLVED',
			message: without
		});
	});
});

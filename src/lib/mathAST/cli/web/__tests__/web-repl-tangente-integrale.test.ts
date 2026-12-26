/**
 * PR C10b-3 du chantier `registre-reference` : la tangente et l'intégrale au
 * registre, la référence que la vue Graphe interroge en tapant la même ligne
 * qu'un élève (Q-C10b-1 (a)).
 *
 * - `.tangent f en a` (`.tangente`) : y = f'(a)(x − a) + f(a) réduite, EXACTE ;
 *   point de contact et pente rangés (`points[0]`, `points[0].slope`) ;
 *   dérivée non calculable → pentes à gauche et à droite mesurées
 *   (Q-C10b3-1 (a)) ; tangente verticale dite, sans pente (Q-C10b3-2 (a)).
 * - `.integrate f de a à b` : bornes numériques sans primitive connue → la
 *   valeur approchée de `integrateDefinite` (Q-C10b3-3 (a)) ; la valeur rangée
 *   dans `integral` (N3-2).
 * - R2 : le repli « dérivée non calculable » se reconnaît à sa classe d'erreur.
 *
 * Décisions de David du 2026-12-04 (« je valide », les trois (a)).
 */

import { describe, it, expect } from 'vitest';
import { consoleSession } from './console-session';
import type { ReplExecutionResult } from '../types';
import { parse } from '../../core/pipeline';
import { computeVariations } from '../../../variations/compute';
import { DerivativeFailureError, VariationError } from '../../../variations/types';
import { compile } from '../../../eval/compile';

// =============================================================================
// Outils
// =============================================================================

/** Les lignes enchaînées sur la mémoire des objets (PR C9b) ; la réponse de la dernière. */
function run(...lines: string[]): ReplExecutionResult {
	return consoleSession(...lines.slice(0, -1)).run(lines[lines.length - 1]);
}

/** Le refus d'une ligne : son message. */
function refusal(...lines: string[]): string | undefined {
	const result = run(...lines);
	expect(result.success).toBe(false);
	return result.error?.message;
}

/** Simpson composée à 200 000 pas : l'oracle des intégrales sans primitive. */
function simpson(fn: (x: number) => number, a: number, b: number, n = 200_000): number {
	const h = (b - a) / n;
	let sum = fn(a) + fn(b);
	for (let i = 1; i < n; i++) sum += (i % 2 === 1 ? 4 : 2) * fn(a + i * h);
	return (sum * h) / 3;
}

// =============================================================================
// R2 — la dérivée non calculable, une classe d'erreur à part
// =============================================================================

describe('R2 — DerivativeFailureError', () => {
	it('√|x| : computeVariations lève une DerivativeFailureError, même message', () => {
		const node = parse('sqrt(abs(x))').ast;
		expect(node).toBeDefined();
		if (node === undefined) return;
		let caught: unknown = null;
		try {
			computeVariations(node, { variable: 'x' });
		} catch (error) {
			caught = error;
		}
		expect(caught).toBeInstanceOf(DerivativeFailureError);
		expect(caught).toBeInstanceOf(VariationError);
		expect(caught instanceof Error && caught.message).toBe('Cannot compute derivative');
	});

	it('.variations sqrt(abs(x)) dans ]-10 ; 10[ : toujours le repli approché', () => {
		const result = run('.variations sqrt(abs(x)) dans ]-10 ; 10[');
		expect(result.success).toBe(true);
		expect(result.approached).toBe(true);
		expect(result.points?.map((p) => p.x.value)).toEqual([0]);
	});
});

// =============================================================================
// .tangent — exacte
// =============================================================================

describe('.tangent f en a — tangente exacte', () => {
	it('f définie : y = -2x, point (1 ; -2), pente -2 exacte', () => {
		const result = run('f(x) = x^2-4x+1', '.tangent f en 1');
		expect(result.success).toBe(true);
		expect(result.answer).toBe('y = -2 x');
		expect(result.approached).toBeUndefined();
		expect(result.verticalTangent).toBeUndefined();
		expect(result.points).toHaveLength(1);
		const [point] = result.points ?? [];
		expect(point.id).toBe('point1');
		expect(point.x).toMatchObject({ value: 1, exact: true, latex: '1' });
		expect(point.y).toMatchObject({ value: -2, exact: true, latex: '-2' });
		expect(point.slope).toMatchObject({ value: -2, exact: true, latex: '-2' });
	});

	it('l’expression tapée : la même réponse', () => {
		const result = run('.tangent x^2-4x+1 en 1');
		expect(result.success).toBe(true);
		expect(result.answer).toBe('y = -2 x');
	});

	it('.tangente (nom français) 3x² en 1 : y = 6x - 3', () => {
		const result = run('.tangente 3x^2 en 1');
		expect(result.success).toBe(true);
		expect(result.answer).toBe('y = 6 x - 3');
		expect(result.points?.[0].slope?.value).toBe(6);
	});

	it('point fractionnaire exact : 3x² en 1/3 → y = 2x - 1/3', () => {
		const result = run('.tangent 3x^2 en 1/3');
		expect(result.success).toBe(true);
		expect(result.answer).toBe('y = 2 x - \\dfrac{1}{3}');
		expect(result.points?.[0].x).toMatchObject({ exact: true, latex: '\\dfrac{1}{3}' });
		expect(result.points?.[0].y).toMatchObject({ exact: true, latex: '\\dfrac{1}{3}' });
	});

	it('1/x en 2 : y = -x/4 + 1, la forme réduite m x + p (pas 1 - x/4)', () => {
		expect(run('.tangent 1/x en 2').answer).toBe('y = -\\dfrac{x}{4} + 1');
	});

	it('sin(x²) en 2 : pente EXACTE 4cos(4), jamais un flottant', () => {
		const result = run('.tangent sin(x^2) en 2');
		expect(result.success).toBe(true);
		expect(result.answer).toContain('\\cos\\left( 4 \\right)');
		expect(result.answer).not.toContain('\\approx');
		const slope = result.points?.[0].slope;
		expect(slope?.exact).toBe(true);
		expect(slope?.latex).toBe('4 \\cos\\left( 4 \\right)');
		expect(slope?.value).toBeCloseTo(4 * Math.cos(4), 12);
		expect(result.points?.[0].y.value).toBeCloseTo(Math.sin(4), 12);
	});
});

describe('.tangent — refus', () => {
	it('1/x en 0 : f non définie', () => {
		expect(refusal('.tangent 1/x en 0')).toBe(
			'Pas de tangente en 0 : la fonction n’est pas définie en 0.'
		);
	});

	it('ln(x) en -1 : f non définie', () => {
		expect(refusal('.tangent ln(x) en -1')).toBe(
			'Pas de tangente en -1 : la fonction n’est pas définie en -1.'
		);
	});

	it('sans « en a » : la forme attendue', () => {
		expect(refusal('.tangent x^2')).toBe('Écris le point : .tangente x^2 en 1');
	});

	it('|x − 2| en 2 : un angle, les deux pentes dites', () => {
		expect(refusal('.tangent abs(x-2) en 2')).toBe(
			'Pas de tangente en 2 : la courbe fait un angle (pente -1 à gauche, 1 à droite).'
		);
	});

	it('partie entière en 1 : f discontinue', () => {
		expect(refusal('.tangent floor(x) en 1')).toBe(
			'Pas de tangente en 1 : la fonction n’est pas continue en 1.'
		);
	});
});

// V208 (David, 2026-12-07) : |u| et ⌊u⌋ hors de leurs points anguleux ou de
// saut ont une tangente EXACTE (leur formule près de a) ; le repli approché se
// montre sur max, que le moteur ne dérive pas
describe('.tangent — repli approché (dérivée non calculable)', () => {
	it('max(x − 2, 0) en 3 : y ≈ x - 2, réponse approchée', () => {
		const result = run('.tangent max(x-2, 0) en 3');
		expect(result.success).toBe(true);
		expect(result.approached).toBe(true);
		expect(result.answer).toBe('y \\approx x - 2');
		const [point] = result.points ?? [];
		expect(point.x).toMatchObject({ value: 3, exact: true });
		expect(point.y).toMatchObject({ value: 1, exact: true });
		expect(point.slope?.exact).toBe(false);
		expect(point.slope?.value).toBeCloseTo(1, 6);
	});

	it('3max(x − 2, 0) en 3 : y ≈ 3x - 6 (coefficient ≠ 1)', () => {
		const result = run('.tangent 3max(x-2, 0) en 3');
		expect(result.success).toBe(true);
		expect(result.answer).toBe('y \\approx 3 x - 6');
	});
});

describe('.tangent — |u| et ⌊u⌋ hors du point anguleux : exacte (V208)', () => {
	it('|x − 2| en 3 : y = x - 2, pente exacte', () => {
		const result = run('.tangent abs(x-2) en 3');
		expect(result.success).toBe(true);
		expect(result.approached).toBeUndefined();
		expect(result.answer).toBe('y = x - 2');
		expect(result.points?.[0].slope).toMatchObject({ value: 1, exact: true });
	});

	it('3|x − 2| en 1 : y = -3x + 6 (coefficient ≠ 1, u < 0)', () => {
		expect(run('.tangent 3abs(x-2) en 1').answer).toBe('y = -3 x + 6');
	});

	it('x|x| en 0 : les deux côtés ont la pente 0, y = 0 exacte (revue V204)', () => {
		const result = run('.tangente x abs(x) en 0');
		expect(result.approached).toBeUndefined();
		expect(result.answer).toBe('y = 0');
	});

	it('partie entière en 0,5 : y = 0, exacte', () => {
		const result = run('.tangent floor(x) en 0.5');
		expect(result.approached).toBeUndefined();
		expect(result.answer).toBe('y = 0');
	});
});

describe('.tangent — tangente verticale', () => {
	it.each(['sqrt(x)', 'x^(1/3)'])('%s en 0 : x = 0, sans pente', (f) => {
		const result = run(`.tangent ${f} en 0`);
		expect(result.success).toBe(true);
		expect(result.verticalTangent).toBe(true);
		expect(result.answer).toBe('x = 0');
		expect(result.output).toBe('Tangente verticale en 0 : x = 0');
		const [point] = result.points ?? [];
		expect(point.x).toMatchObject({ value: 0, exact: true });
		expect(point.y).toMatchObject({ value: 0, exact: true });
		expect(point.slope).toBeUndefined();
	});
});

// =============================================================================
// .integrate — une seule réponse avec le dessin
// =============================================================================

describe('.integrate f de a à b — approchée sans primitive connue', () => {
	it.each([
		['e^(-x^2)', 0, 1, '0.7468', (x: number) => Math.exp(-x * x)],
		['sin(x^2)', 0, 3, '0.7736', (x: number) => Math.sin(x * x)],
		['x^x', 0.5, 2, '2.4613', (x: number) => Math.pow(x, x)]
	])('%s de %s à %s : ≈ %s', (f, a, b, shown, fn) => {
		const result = run(`.integrate ${f} de ${a} à ${b}`);
		expect(result.success).toBe(true);
		expect(result.answer).toBe(`\\approx ${shown}`);
		expect(result.integral?.exact).toBe(false);
		expect(result.integral?.latex).toBe(shown);
		// Le Simpson adaptatif du moteur n'est sûr qu'à ~10⁻⁴ (sin(x²) sur [0 ; 3] :
		// 0,77362 pour 0,77356) : l'arrondi montré, à 4 décimales, est juste
		expect(result.integral?.value).toBeCloseTo(simpson(fn, a, b), 3);
	});

	it('sans « de … à » (ancienne écriture) : approchée aussi', () => {
		expect(run('.integrate e^(-x^2) 0 1').answer).toBe('\\approx 0.7468');
	});

	it('bornes littérales : refus inchangé', () => {
		expect(refusal('.integrate e^(-x^2) de 0 à a')).toBe(
			"Impossible d'intégrer cette expression avec les techniques disponibles"
		);
	});
});

describe('.integrate — exacte, valeur rangée', () => {
	it.each([
		['x^2-1', '0', '1', '-\\dfrac{2}{3}', -2 / 3],
		['e^x-2x', '0', '1', '\\exponentialE - 2', Math.E - 2],
		['abs(x-2)', '0', '5', '\\dfrac{13}{2}', 13 / 2]
	])('%s de %s à %s = %s', (f, a, b, latex, value) => {
		const result = run(`.integrate ${f} de ${a} à ${b}`);
		expect(result.success).toBe(true);
		expect(result.answer).toBe(latex);
		expect(result.integral).toMatchObject({ exact: true, latex });
		expect(result.integral?.value).toBeCloseTo(value, 12);
	});
});

describe('.integrate — le refus du pôle, mot pour mot', () => {
	it.each([
		[
			'(2x+1)/(x-1) de 0 à 2',
			"L'intégrale diverge ou n'est pas définie sur [0 ; 2] : la primitive n'y est pas définie (x ≈ 1)"
		],
		[
			'1/x de -1 à 1',
			"L'intégrale diverge ou n'est pas définie sur [-1 ; 1] : la primitive n'y est pas définie (x ≈ 0)"
		]
	])('%s', (line, message) => {
		expect(refusal(`.integrate ${line}`)).toBe(message);
	});
});

// =============================================================================
// .tangent — revue Opus de la PR (points 1 à 5 et 7)
// =============================================================================

/** La droite rangée (`result.ast`) évaluée en x. */
function lineAt(result: ReplExecutionResult, x: number): number {
	expect(result.ast).toBeDefined();
	if (result.ast === undefined) return Number.NaN;
	return compile(result.ast)({ x });
}

/** Aucune double négation écrite, ni dans le texte ni dans le LaTeX. */
function expectNoDoubleMinus(result: ReplExecutionResult): void {
	for (const written of [result.output, result.answer ?? '']) {
		expect(written).not.toContain('-(-');
		expect(written).not.toContain('+-');
		expect(written).not.toContain('--');
		expect(written).not.toContain('-\\left( -');
		expect(written).not.toContain('+ -');
		expect(written).not.toContain('- -');
	}
}

describe('.tangent — l’ordonnée à l’origine sans double négation (revue, point 1)', () => {
	it('ln(x) en 2 : y = x/2 + ln(2) - 1', () => {
		const result = run('.tangente ln(x) en 2');
		expect(result.success).toBe(true);
		expect(result.answer).toBe('y = \\dfrac{x}{2} + \\ln\\left( 2 \\right) - 1');
		expect(result.output).toBe('Tangente en 2 : y = x/2+ln(2)-1');
	});

	it.each([
		['ln(x)', '2', 2, Math.log, (x: number) => 1 / x],
		['ln(x)', '0.5', 0.5, Math.log, (x: number) => 1 / x],
		['cos(x)', '3', 3, Math.cos, (x: number) => -Math.sin(x)],
		['sin(x)', '5', 5, Math.sin, Math.cos]
	])('%s en %s : forme lisible, équation juste', (f, typed, a, fn, derivative) => {
		const result = run(`.tangente ${f} en ${typed}`);
		expect(result.success).toBe(true);
		expect(result.approached).toBeUndefined();
		expectNoDoubleMinus(result);
		for (const x of [a, a + 1.5, -2]) {
			expect(lineAt(result, x)).toBeCloseTo(fn(a) + derivative(a) * (x - a), 10);
		}
	});
});

describe('.tangent — la dérivée exacte finie répond, même près d’un bord (revue, point 2)', () => {
	it.each([
		['sqrt(x)', '0.0000001', 1e-7, Math.sqrt, (x: number) => 1 / (2 * Math.sqrt(x))],
		[
			'sqrt(x-3)',
			'3.0000001',
			3.0000001,
			(x: number) => Math.sqrt(x - 3),
			(x: number) => 1 / (2 * Math.sqrt(x - 3))
		],
		[
			'sqrt(1-x^2)',
			'0.9999999',
			0.9999999,
			(x: number) => Math.sqrt(1 - x * x),
			(x: number) => -x / Math.sqrt(1 - x * x)
		]
	])('%s en %s : droite exacte, pas verticale', (f, typed, a, fn, derivative) => {
		const result = run(`.tangente ${f} en ${typed}`);
		expect(result.success).toBe(true);
		expect(result.verticalTangent).toBeUndefined();
		expect(result.approached).toBeUndefined();
		expect(result.answer?.startsWith('y = ')).toBe(true);
		const slope = result.points?.[0].slope;
		expect(slope?.exact).toBe(true);
		expect((slope?.value ?? 0) / derivative(a)).toBeCloseTo(1, 6);
		expect(lineAt(result, a)).toBeCloseTo(fn(a), 6);
	});

	it.each([
		['cbrt(x)', '0', 'x = 0'],
		['x^(2/3)', '0', 'x = 0'],
		['sqrt(1-x^2)', '1', 'x = 1'],
		['sqrt(x)', '0', 'x = 0']
	])('%s en %s : toujours verticale (%s)', (f, typed, answer) => {
		const result = run(`.tangente ${f} en ${typed}`);
		expect(result.verticalTangent).toBe(true);
		expect(result.answer).toBe(answer);
	});

	it('sqrt(x^2) en 0 : toujours un angle', () => {
		expect(refusal('.tangente sqrt(x^2) en 0')).toBe(
			'Pas de tangente en 0 : la courbe fait un angle (pente -1 à gauche, 1 à droite).'
		);
	});

	it.each([['max(x, 0)', '1', 'y \\approx x']])(
		'%s en %s : toujours approchée (%s)',
		(f, typed, answer) => {
			const result = run(`.tangente ${f} en ${typed}`);
			expect(result.approached).toBe(true);
			expect(result.answer).toBe(answer);
		}
	);

	it('max(sin(1000x), 0) en 1 : approchée, pente 1000cos(1000) (sin(1000) > 0)', () => {
		const result = run('.tangente max(sin(1000x), 0) en 1');
		expect(result.approached).toBe(true);
		const expected = 1000 * Math.cos(1000) * Math.sign(Math.sin(1000));
		expect((result.points?.[0].slope?.value ?? 0) / expected).toBeCloseTo(1, 4);
	});
});

describe('.tangent — pas de mesure relatif à a (revue, point 3)', () => {
	it.each(['100000000', '0.0000001'])('max(x, 0) en %s : y ≈ x', (typed) => {
		const result = run(`.tangente max(x, 0) en ${typed}`);
		expect(result.success).toBe(true);
		expect(result.answer).toBe('y \\approx x');
	});
});

describe('.tangent — une lettre libre (revue, point 4)', () => {
	it('a x² en 1 : le refus du paramètre, comme .integrate', () => {
		const result = run('.tangente a x^2 en 1');
		expect(result.success).toBe(false);
		expect(result.error?.code).toBe('PARAMETER_DEPENDS');
		expect(result.error?.message).toBe(
			"Le résultat dépend de a : donne-lui une valeur (a = 2) pour l'étudier."
		);
	});

	it('a posé (a = 3) : la tangente se calcule, y = 6x - 3', () => {
		expect(run('a = 3', '.tangente a x^2 en 1').answer).toBe('y = 6 x - 3');
	});
});

describe('.tangent — pas de fausse discontinuité (revue, point 5)', () => {
	it('x^(1/20) en 0 : refus honnête, jamais « pas continue »', () => {
		expect(refusal('.tangente x^(1/20) en 0')).toBe(
			'Je ne sais pas calculer la pente de la tangente en 0.'
		);
	});
});

describe('.tangent — la droite approchée tracée passe par le point (revue, point 7)', () => {
	it('max(x − 2, 0) en 3 : la droite rangée vaut f(3) en 3', () => {
		const result = run('.tangente max(x-2, 0) en 3');
		expect(Math.abs(lineAt(result, 3) - 1)).toBeLessThan(1e-9);
	});

	it('max(sin x, 0) en 1 : texte arrondi, droite tracée pleine', () => {
		const result = run('.tangente max(sin(x), 0) en 1');
		expect(result.approached).toBe(true);
		expect(result.answer).toBe('y \\approx 0.5403 x + 0.3012');
		expect(Math.abs(lineAt(result, 1) - Math.sin(1))).toBeLessThan(1e-9);
		expect(Math.abs(lineAt(result, 2) - Math.sin(1) - Math.cos(1))).toBeLessThan(1e-6);
	});

	it('0,00001|x − 2| en 3 : une pente minuscule n’est pas tracée nulle', () => {
		const result = run('.tangente 0.00001abs(x-2) en 3');
		expect(Math.abs(lineAt(result, 4) - 2e-5)).toBeLessThan(1e-10);
	});
});

// =============================================================================
// V207 — un point exact écrit avec π, e, √2, ln 2 (validé par David, 2026-12-04)
// =============================================================================

describe('.tangent — point exact (V207)', () => {
	it('sin(x) en π/4 : y = √2/2 x + √2/2 − √2π/8, exacte', () => {
		const result = run('.tangente sin(x) en \\pi/4');
		expect(result.success).toBe(true);
		expect(result.approached).toBeUndefined();
		expect(result.answer).not.toContain('\\approx');
		expect(result.answer).toContain('\\pi');
		expect(result.answer).toContain('\\sqrt');
		const [point] = result.points ?? [];
		expect(point.x).toMatchObject({ exact: true, latex: '\\dfrac{\\pi}{4}' });
		expect(point.x.value).toBeCloseTo(Math.PI / 4, 12);
		expect(point.slope).toMatchObject({ exact: true });
		expect(point.slope?.value).toBeCloseTo(Math.SQRT2 / 2, 12);
		expectNoDoubleMinus(result);
		for (const x of [0, 1, -2]) {
			expect(lineAt(result, x)).toBeCloseTo(
				Math.SQRT2 / 2 + (Math.SQRT2 / 2) * (x - Math.PI / 4),
				10
			);
		}
	});

	it.each([
		['sin(x)', 'π/4', Math.PI / 4, Math.sin, Math.cos],
		['cos(x)', '\\pi/3', Math.PI / 3, Math.cos, (x: number) => -Math.sin(x)],
		['sin(x)', '2\\pi/3', (2 * Math.PI) / 3, Math.sin, Math.cos],
		['cos(x)', '-π/6', -Math.PI / 6, Math.cos, (x: number) => -Math.sin(x)],
		['tan(x)', '\\pi/4', Math.PI / 4, Math.tan, (x: number) => 1 / Math.cos(x) ** 2],
		['ln(x)', 'e', Math.E, Math.log, (x: number) => 1 / x],
		['x^2', 'sqrt(2)', Math.SQRT2, (x: number) => x * x, (x: number) => 2 * x],
		['exp(x)', 'ln(2)', Math.LN2, Math.exp, Math.exp],
		['x^3', '-sqrt(3)/3', -Math.sqrt(3) / 3, (x: number) => x ** 3, (x: number) => 3 * x * x]
	])('%s en %s : exacte, équation juste', (f, typed, a, fn, derivative) => {
		const result = run(`.tangente ${f} en ${typed}`);
		expect(result.success).toBe(true);
		expect(result.approached).toBeUndefined();
		expect(result.answer).not.toContain('\\approx');
		expect(result.points?.[0].x.exact).toBe(true);
		expect(result.points?.[0].x.value).toBeCloseTo(a, 12);
		expectNoDoubleMinus(result);
		for (const x of [a, a + 1.5, -2]) {
			expect(lineAt(result, x)).toBeCloseTo(fn(a) + derivative(a) * (x - a), 10);
		}
	});

	it('cos(x) en π/2 : y = -x + π/2', () => {
		const result = run('.tangente cos(x) en π/2');
		expect(result.success).toBe(true);
		expect(result.answer).toBe('y = -x + \\dfrac{\\pi}{2}');
	});

	it('ln(x) en -e : f non définie, le point tel que tapé', () => {
		expect(refusal('.tangente ln(x) en -e')).toBe(
			'Pas de tangente en -e : la fonction n’est pas définie en -e.'
		);
	});

	it('pi en lettres : le refus habituel (décision du 2026-10-06)', () => {
		expect(refusal('.tangente sin(x) en pi/4')).toBe('Écris π avec \\pi ou le symbole π.');
	});

	it('le refus dit π, pas \\pi', () => {
		expect(refusal('.tangente ln(x) en -\\pi')).toBe(
			'Pas de tangente en -π : la fonction n’est pas définie en -π.'
		);
	});

	it('un point qui contient la variable : refus', () => {
		expect(refusal('.tangente x^2 en x')).toMatch(/^Le point ne doit pas contenir x/);
	});

	it('un point illisible : refus', () => {
		expect(refusal('.tangente x^2 en \\pi/')).toMatch(/illisible/);
	});

	// Revue de V207, points 3 à 6
	it('un point en degrés : refus (jamais cos(45°)x + …)', () => {
		expect(refusal('.tangente sin(x) en 45°')).toBe(
			'Le point est un nombre, sans unité : en π/4, pas en 45°.'
		);
	});

	it('un point infini : refus de syntaxe, pas « dépend de ∞ »', () => {
		expect(refusal('.tangente x^2 en ∞')).toBe('Le point est un nombre réel, pas « ∞ ».');
		expect(refusal('.tangente x^2 en \\infty')).toBe('Le point est un nombre réel, pas « ∞ ».');
	});

	it('un point qui n’est pas un nombre réel (1/0, 10^400) : refus clair', () => {
		expect(refusal('.tangente x^2 en 1/0')).toBe('Le point « 1/0 » n’est pas un nombre réel.');
		expect(refusal('.tangente x^2 en 10^{400}')).toBe(
			'Le point « 10^{400} » n’est pas un nombre réel.'
		);
	});

	it('un point qui appelle une fonction de la session : développé', () => {
		const result = run('f(x) = x^3', '.tangente x^2 en f(2)');
		expect(result.success).toBe(true);
		expect(result.answer).toBe('y = 16 x - 64');
	});

	it('.taylor : le point reste un nombre (π refusé, inchangé)', () => {
		expect(refusal('.taylor sin(x) ordre 3 en \\pi/4')).toMatch(/π n’est pas pris en charge/);
	});
});

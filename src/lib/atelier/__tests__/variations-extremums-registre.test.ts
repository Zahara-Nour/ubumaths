/**
 * PR C10b-2 du chantier `registre-reference` : les extremums de `.variations f
 * dans I` au registre — points rangés (min / max, local / global), balayage qui
 * remplace une étude incomplète par des extremums APPROCHÉS, repli approché quand
 * la dérivée ne se calcule pas (`|x − 2|`) ou que f'(x) = 0 n'est pas résolue
 * (`cos(x²) + x`), refus qui demande un intervalle sans `dans`.
 *
 * Réponses de David du 2026-12-04 (« je te suis », Q-C10b2-1 à 3 (a)).
 *
 * Toutes les lignes passent par la porte (`executeTyped`), avec le contexte de
 * calcul d'un Atelier : c'est ce que voit l'élève, et ce que la vue Graphe
 * reçoit (Q-C10b-1 (a) : elle tape la même ligne).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import type { ReplExecutionResult } from '#lib/mathAST/cli/web/types.ts';
import { calculationContextOf } from '../engine';
import { runInput } from '#lib/conduite/line.ts';

// =============================================================================
// Outils
// =============================================================================

function run(line: string): ReplExecutionResult {
	const atelier = new Atelier();
	atelier.create({ kind: 'function', name: 'f', definition: 'x^2-4x+1' });
	return new WebReplEngine().executeTyped(line, calculationContextOf(atelier.memory));
}

/** Les points : abscisse, ordonnée, nature, exactitude de l'abscisse. */
function described(result: ReplExecutionResult) {
	return (result.points ?? []).map((p) => ({
		x: p.x.value,
		y: p.y.value,
		extremum: p.extremum,
		exact: p.x.exact
	}));
}

/**
 * Les extremums locaux STRICTS de `fn` sur ]a ; b[, par un balayage très fin
 * (indépendant du code testé) : l'oracle des cas sans étude exacte.
 */
function bruteExtrema(
	fn: (x: number) => number,
	a: number,
	b: number,
	samples = 400_000
): { x: number; kind: 'min' | 'max' }[] {
	const found: { x: number; kind: 'min' | 'max' }[] = [];
	const step = (b - a) / samples;
	for (let i = 2; i < samples - 1; i++) {
		const [l, m, r] = [fn(a + (i - 1) * step), fn(a + i * step), fn(a + (i + 1) * step)];
		if (m < l && m < r) found.push({ x: a + i * step, kind: 'min' });
		if (m > l && m > r) found.push({ x: a + i * step, kind: 'max' });
	}
	return found;
}

// =============================================================================
// Étude exacte : points rangés
// =============================================================================

describe('C10b-2 — étude exacte : les extremums rangés en points', () => {
	it('x² − 4x + 1 dans ]-10 ; 10[ : minimum global f(2) = −3, exact', () => {
		const result = run('.variations x^2-4x+1 dans ]-10;10[');
		expect(result.success).toBe(true);
		expect(result.approached).toBeUndefined();
		expect(described(result)).toEqual([{ x: 2, y: -3, extremum: 'global_minimum', exact: true }]);
		const [point] = result.points ?? [];
		expect(point.id).toBe('point1');
		expect(point.y.exact).toBe(true);
		expect(point.y.latex).toBe('-3');
	});

	it('f cité par son nom : la même réponse', () => {
		expect(described(run('.variations f dans ]-10;10['))).toEqual([
			{ x: 2, y: -3, extremum: 'global_minimum', exact: true }
		]);
	});

	it('x³ − 3x dans ]-3 ; 3[ : maximum local en −1, minimum local en 1', () => {
		expect(described(run('.variations x^3-3x dans ]-3;3['))).toEqual([
			{ x: -1, y: 2, extremum: 'local_maximum', exact: true },
			{ x: 1, y: -2, extremum: 'local_minimum', exact: true }
		]);
	});

	it('x³ − 3x dans [-3 ; 3] : les bornes fermées comptent (globaux)', () => {
		expect(described(run('.variations x^3-3x dans [-3;3]'))).toEqual([
			{ x: -3, y: -18, extremum: 'global_minimum', exact: true },
			{ x: -1, y: 2, extremum: 'local_maximum', exact: true },
			{ x: 1, y: -2, extremum: 'local_minimum', exact: true },
			{ x: 3, y: 18, extremum: 'global_maximum', exact: true }
		]);
	});

	it('sin(x) dans ]-10 ; 10[ : six extremums exacts, le balayage n’ajoute rien', () => {
		const result = run('.variations sin(x) dans ]-10;10[');
		expect(result.approached).toBeUndefined();
		const points = described(result);
		expect(points).toHaveLength(6);
		expect(points.every((p) => p.exact)).toBe(true);
		expect(points[0].x).toBeCloseTo((-5 * Math.PI) / 2, 10);
	});

	it('1/x dans ]-10 ; 10[ : aucun extremum, pas de faux au pôle', () => {
		const result = run('.variations 1/x dans ]-10;10[');
		expect(result.success).toBe(true);
		expect(result.approached).toBeUndefined();
		expect(result.points).toBeUndefined();
		expect(result.output).toContain('Extrema : aucun');
	});

	it('x e^(−x) dans ]-10 ; 10[ : maximum en 1, le balayage n’ajoute rien', () => {
		const result = run('.variations x*e^(-x) dans ]-10;10[');
		expect(result.approached).toBeUndefined();
		expect(described(result)).toHaveLength(1);
	});

	it('x⁴ − 2x² + x : extremums seulement approchés, abscisses à 4 décimales', () => {
		const result = run('.variations x^4-2x^2+x dans ]-3;3[');
		expect(result.approached).toBeUndefined();
		const points = result.points ?? [];
		expect(points.map((p) => p.x.text)).toEqual(['-1,1072', '0,2696', '0,8376']);
		expect(points.every((p) => !p.x.exact && !p.y.exact)).toBe(true);
	});

	it('1 + x − x⁵ : ordonnée réduite (plus de ∜(1/5)⁵)', () => {
		const result = run('.variations 1+x-x^5 dans ]-10;10[');
		const maximum = (result.points ?? [])[1];
		expect(maximum.extremum).toBe('local_maximum');
		expect(maximum.y.exact).toBe(true);
		expect(maximum.y.latex).toBe('\\dfrac{4 \\sqrt[4]{125}}{25} + 1');
		expect(result.output).not.toContain(')^5');
	});

	it('sans intervalle : les points de l’étude sur ℝ', () => {
		expect(described(run('.variations x^3-3x'))).toEqual([
			{ x: -1, y: 2, extremum: 'local_maximum', exact: true },
			{ x: 1, y: -2, extremum: 'local_minimum', exact: true }
		]);
	});
});

// =============================================================================
// Q-C10b2-1 (a) : le balayage remplace un tableau faux
// =============================================================================

describe('C10b-2 — Q-C10b2-1 (a) : un extremum manqué par l’étude → réponse approchée', () => {
	it('sin(x²) dans ]-3 ; 3[ : sept extremums approchés, pas de tableau', () => {
		const result = run('.variations sin(x^2) dans ]-3;3[');
		expect(result.success).toBe(true);
		expect(result.approached).toBe(true);
		const points = described(result);
		const expected = bruteExtrema((x) => Math.sin(x * x), -3, 3);
		expect(points.map((p) => p.extremum)).toEqual(
			expected.map((e) => (e.kind === 'min' ? 'local_minimum' : 'local_maximum'))
		);
		points.forEach((p, i) => expect(p.x).toBeCloseTo(expected[i].x, 3));
		// f′ = 2x cos(x²) = 0 n'est pas résolue (V198 : le solveur ne rend plus
		// les seuls zéros de x² = π/2 comme s'ils étaient tous) : tout est approché
		expect(points.every((p) => !p.exact)).toBe(true);
		expect(result.output).toMatch(
			/^Je ne sais pas résoudre f'\(x\) = 0 ; extremums approchés : maximum local : f\(-2,8025\) ≈ 1 ; /
		);
		expect(result.output).toContain('minimum local : f(-2,1708) ≈ -1');
		expect(result.output).toContain('minimum local : f(0) ≈ 0');
		expect(result.answer).toContain('\\approx');

		const shown = runInput(
			{ atelier: new Atelier(), engine: new WebReplEngine() },
			'.variations sin(x^2) dans ]-3;3['
		);
		expect(shown.kind).toBe('commande');
		if (shown.kind !== 'commande') return;
		expect(shown.table).toBeUndefined();
		expect(shown.latex).toBe(result.answer);
	});

	it('sin(x²) dans ]-10 ; 10[ : les 65 extremums (la vue Graphe en marquait 63)', () => {
		const result = run('.variations sin(x^2) dans ]-10;10[');
		expect(result.points).toHaveLength(bruteExtrema((x) => Math.sin(x * x), -10, 10).length);
		expect(result.points).toHaveLength(65);
	});
});

// =============================================================================
// Q-C10b2-2 (a) et Q-C10b2-3 (a) : le repli approché
// =============================================================================

describe('C10b-2 — Q-C10b2-2 (a) : dérivée non calculable', () => {
	// |x − 2| s'étudie exactement depuis V194 (a) (2026-12-25) : voir
	// `variations-lot-registre.test.ts`. √|x| (pente infinie en 0) reste approchée.
	it('sqrt(abs(x)) dans ]-10 ; 10[ : minimum local f(0) ≈ 0', () => {
		const result = run('.variations sqrt(abs(x)) dans ]-10;10[');
		expect(result.approached).toBe(true);
		expect(result.output).toBe(
			'Je ne sais pas étudier le signe de la dérivée ; extremums approchés : minimum local : f(0) ≈ 0'
		);
		expect(described(result)).toEqual([{ x: 0, y: 0, extremum: 'local_minimum', exact: false }]);
	});

	it('V194 : l’Atelier répond au lieu de « Je n’ai pas su lire »', () => {
		const shown = runInput(
			{ atelier: new Atelier(), engine: new WebReplEngine() },
			'.variations abs(x-2) dans ]-10;10['
		);
		expect(shown.kind).toBe('commande');
	});

	it('sans intervalle : refus qui demande un intervalle', () => {
		const result = run('.variations sqrt(abs(x))');
		expect(result.success).toBe(false);
		expect(result.error?.message).toBe(
			'Je ne sais pas étudier le signe de la dérivée : donne un intervalle pour des extremums approchés, comme .variations sqrt(abs(x)) dans ]-10 ; 10[.'
		);
		const shown = runInput(
			{ atelier: new Atelier(), engine: new WebReplEngine() },
			'.variations sqrt(abs(x))'
		);
		expect(shown.kind).toBe('refus');
		if (shown.kind === 'refus') expect(shown.message).toContain('donne un intervalle');
	});

	it('floor(x) dans ]-3 ; 3[ : aucun extremum strict, refus honnête (pas les sauts)', () => {
		const result = run('.variations floor(x) dans ]-3;3[');
		expect(result.success).toBe(false);
		expect(result.error?.message).toBe(
			'Je ne sais pas étudier le signe de la dérivée, et je n’ai trouvé aucun extremum dans cet intervalle.'
		);
	});

	it('x − floor(x) dans ]0,5 ; 2,5[ : minimums aux sauts non dits (refus honnête, f discontinue)', () => {
		const result = run('.variations x-floor(x) dans ]0.5;2.5[');
		expect(result.success).toBe(false);
		expect(result.points).toBeUndefined();
	});
});

describe('C10b-2 — Q-C10b2-3 (a) : f’(x) = 0 non résolue', () => {
	it('cos(x²) + x dans ]-3 ; 3[ : les extremums approchés', () => {
		const result = run('.variations cos(x^2)+x dans ]-3;3[');
		expect(result.approached).toBe(true);
		expect(result.output).toMatch(/^Je ne sais pas résoudre f'\(x\) = 0 ; extremums approchés : /);
		const expected = bruteExtrema((x) => Math.cos(x * x) + x, -3, 3);
		const points = described(result);
		expect(points.map((p) => p.extremum)).toEqual(
			expected.map((e) => (e.kind === 'min' ? 'local_minimum' : 'local_maximum'))
		);
		points.forEach((p, i) => expect(p.x).toBeCloseTo(expected[i].x, 3));
	});

	it('sans intervalle : la réponse d’avant (dérivée, limites), plus la phrase qui demande un intervalle', () => {
		const result = run('.variations cos(x^2)+x');
		expect(result.success).toBe(true);
		expect(result.output).toContain("f'(x) = 0 n'a pas pu être résolue");
		expect(result.output).toContain('lim (x → +∞) f(x) = +∞');
		expect(result.output).toContain(
			'Pour des extremums approchés, donne un intervalle, comme .variations cos(x^2)+x dans ]-10 ; 10[.'
		);
	});
});

// =============================================================================
// Garde de coût : la vue Graphe pose sa question à chaque fenêtre
// =============================================================================

describe('C10b-2 — trop d’extremums pour l’étude exacte', () => {
	it('1/cos(x) dans ]-580 ; 600[ : les 375 extremums kπ approchés, sans l’étude (6 s)', () => {
		const started = performance.now();
		const result = run('.variations 1/cos(x) dans ]-580;600[');
		const elapsed = performance.now() - started;
		expect(result.approached).toBe(true);
		expect(result.output).toMatch(
			/^Trop d’extremums pour une étude exacte ; extremums approchés : /
		);
		// kπ pour k de −184 à 190
		expect(result.points).toHaveLength(375);
		// Sans la garde : 6 s ; marge large pour une CI chargée
		expect(elapsed).toBeLessThan(3000);
	});
});

// =============================================================================
// Revue de C10b-2 : bornes fermées, abscisses nulles, pointes, bruit
// =============================================================================

describe('C10b-2 — revue : la réponse approchée', () => {
	it('sqrt(abs(x-1)) dans [0 ; 5] : les bornes fermées sont des maximums locaux', () => {
		const result = run('.variations sqrt(abs(x-1)) dans [0;5]');
		expect(result.approached).toBe(true);
		expect(described(result)).toEqual([
			{ x: 0, y: 1, extremum: 'local_maximum', exact: false },
			{ x: expect.closeTo(1, 6), y: expect.closeTo(0, 3), extremum: 'local_minimum', exact: false },
			{ x: 5, y: 2, extremum: 'local_maximum', exact: false }
		]);
	});

	it('sqrt(abs(x-1)) dans ]0 ; 5[ : aucune borne', () => {
		const result = run('.variations sqrt(abs(x-1)) dans ]0;5[');
		expect(described(result).map((p) => p.extremum)).toEqual(['local_minimum']);
	});

	it('sin(x^2) dans [-3 ; 3] : f(±3) = sin 9, minimums locaux, en plus des sept de ]-3 ; 3[', () => {
		const open = run('.variations sin(x^2) dans ]-3;3[');
		const closed = run('.variations sin(x^2) dans [-3;3]');
		expect(closed.approached).toBe(true);
		const points = described(closed);
		expect(points).toHaveLength(described(open).length + 2);
		expect(points[0]).toMatchObject({ x: -3, extremum: 'local_minimum' });
		expect(points[0].y).toBeCloseTo(Math.sin(9), 10);
		expect(points.at(-1)).toMatchObject({ x: 3, extremum: 'local_minimum' });
	});

	it.each([
		['abs(x)+sqrt(1-x^2)', 'minimum local : f(0) ≈ 1'],
		['sqrt(abs(x))', 'minimum local : f(0) ≈ 0']
	])('%s : abscisse 0 écrite 0, jamais en notation scientifique', (expression, expected) => {
		const result = run(`.variations ${expression} dans ]-0.9;0.9[`);
		expect(result.output).toContain(expected);
		expect(result.output).not.toContain('10⁻');
	});

	it('abs(x)^0.2 dans ]-1 ; 1[ : la pointe raide en 0 est un minimum', () => {
		const result = run('.variations abs(x)^0.2 dans ]-1;1[');
		expect(result.output).toContain('minimum local : f(0) ≈ 0');
	});

	it.each([
		['abs(x-1)*exp(x) dans ]-5;40[', ['local_maximum', 'global_minimum'], [0, 1]],
		['abs(x-1)+exp(x) dans ]-5;40[', ['global_minimum'], [0]],
		['abs(x-2)+1/(x-0.3) dans ]-10;10[', ['local_minimum'], [2]]
	] as const)(
		'%s : une très grande valeur ailleurs (exponentielle, pôle) n’aveugle pas le balayage',
		(line, natures, abscissas) => {
			const points = described(run(`.variations ${line}`));
			expect(points.map((p) => p.extremum)).toEqual(natures);
			points.forEach((p, i) => expect(p.x).toBeCloseTo(abscissas[i], 6));
		}
	);

	it.each(['sin(x^2)+exp(x) dans ]-3;40[', 'sin(x^2)+1/(x-0.3) dans ]-3;3['])(
		'%s : des extremums, pas « aucun extremum »',
		(line) => {
			const result = run(`.variations ${line}`);
			expect(result.approached).toBe(true);
			expect((result.points ?? []).length).toBeGreaterThan(3);
		}
	);

	it.each(['sin(100x) dans ]0;1000[', 'sin(x) dans ]-100000;100000[', 'sin(1/x) dans ]0.01;1['])(
		'%s : le pas du balayage dépasse les oscillations → refus, pas une liste partielle',
		(line) => {
			const result = run(`.variations ${line}`);
			expect(result.points).toBeUndefined();
			expect(result.error?.message).toBe(
				'Trop d’extremums pour les lister dans cet intervalle : choisis un intervalle plus petit.'
			);
		}
	);

	it('abs(x) dans ]-10⁶ ; 10⁶[ et abs(sin(x)) : ni abscisse ni ordonnée en notation scientifique', () => {
		expect(run('.variations sqrt(abs(x)) dans ]-1000000;1000000[').output).toContain(
			'minimum local : f(0) ≈ 0'
		);
		const sine = run('.variations abs(sin(x)) dans ]-10;10[');
		// `lim (x → 10⁻)` est une limite à gauche, pas une notation scientifique
		expect(sine.output).not.toMatch(/×\s*10⁻/);
		expect(sine.output).not.toContain('10^');
	});

	it('floor(x) dans ]-3 ; 3[ : ses sauts ne sont toujours pas des extremums', () => {
		const result = run('.variations floor(x) dans ]-3;3[');
		expect(result.points ?? []).toHaveLength(0);
	});
});

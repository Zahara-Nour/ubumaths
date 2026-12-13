/**
 * Des étapes là où `.simplifier` retombait sur le moteur de calcul sans rien
 * expliquer (chantier fusion-moteurs, ADR 0007 : « ce qu'on ne sait pas
 * expliquer, on ne le fait pas » ; validé par David). Avant : zéro étape du
 * moteur pédagogique, `simplifiedKeepingDomain` rendait `null`. Entrées PARSÉES.
 *
 * 1. `(2(n+1)+1) − (2n+1)` (`.simplifier u_{n+1} − u_n`, u(n) = 2n + 1) : une
 *    parenthèse dont un terme contient une somme ne se rédigeait pas.
 * 2. `1/(n+1) − 1/n` : rien ne réduisait au même dénominateur.
 * 3. `(x²)^{1/2}` : `pow-of-pow` s'en garde (|x|, pas x), rien d'autre ne le disait.
 * 4. `(arctan(x) − 2)/(arctan(x) − 2)` : 1 sans condition (L3, David
 *    2026-10-26), arctan(x) ne vaut jamais 2.
 */
import { describe, it, expect } from 'vitest';
import { parseLatex } from '../../parser';
import { toLatex } from '../../latex-generator';
import { createStepFactory, generatePedagogicalSimplifySteps } from '../pipeline';
import { cancelNonVanishingQuotients } from '../nonzero-quotient';
import { simplifiedKeepingDomain } from '../keep-domain';
import { simplifyWithCondition } from '../under-condition';

function engine(latex: string, sameDenominator = false) {
	return generatePedagogicalSimplifySteps(parseLatex(latex), {
		intent: 'auto',
		schoolLevel: 'lycee',
		sameDenominator
	});
}

/** Le moteur comme `.simplifier` l'appelle : avec le même dénominateur. */
function fractions(latex: string) {
	return engine(latex, true);
}

/** La réponse de `.simplifier` (domaine gardé), et les règles de ses étapes. */
function kept(latex: string): { answer: string; rules: string[] } | null {
	const simplified = simplifiedKeepingDomain(parseLatex(latex));
	if (simplified === null) return null;
	return {
		answer: toLatex(simplified.answer),
		rules: simplified.domain.kept.steps.map((step) => step.rule)
	};
}

describe('1 — une parenthèse dont un terme contient une somme se rédige', () => {
	it.each([
		['(2(n+1)+1)-(2n+1)', '2'],
		['(3(x+2)-1)-(3x+1)', '4'],
		['(2n+1)-(2(n-1)+1)', '2'],
		['(5(x-1)+3)-(5x-2)', '0']
	])('%s → %s, avec étapes', (input, answer) => {
		const result = kept(input);
		expect(result?.answer).toBe(answer);
		expect(result?.rules).toContain('expand-distribute-factor');
	});

	it('on enlève d’abord les parenthèses, puis on distribue, puis on réduit', () => {
		expect(engine('(2(n+1)+1)-(2n+1)').steps.map((step) => step.rule)).toEqual([
			'expand-remove-parentheses',
			'expand-distribute-factor',
			'expand-reduce'
		]);
	});

	it('la même somme dans un produit ou une puissance ne se rédige toujours pas', () => {
		expect(engine('(3(x+2)-1)^2').steps).toEqual([]);
	});
});

describe('2 — une somme de fractions au même dénominateur', () => {
	it.each([
		['\\frac{1}{n+1}-\\frac{1}{n}', '-\\dfrac{1}{n \\left( n + 1 \\right)}'],
		['\\frac{1}{x}-\\frac{1}{x+2}', '\\dfrac{2}{x \\left( x + 2 \\right)}'],
		['\\frac{2}{x+1}-\\frac{1}{x}', '\\dfrac{x - 1}{x \\left( x + 1 \\right)}'],
		['\\frac{x}{x+1}-1', '-\\dfrac{1}{x + 1}']
	])('%s → %s, avec étapes', (input, answer) => {
		const result = kept(input);
		expect(result?.answer).toBe(answer);
		expect(result?.rules).toContain('same-denominator-merge');
	});

	it('1/(n+1) − 1/n : même dénominateur, une fraction, le numérateur réduit', () => {
		const { steps } = fractions('\\frac{1}{n+1}-\\frac{1}{n}');
		expect(steps.map((step) => step.rule)).toEqual([
			'same-denominator',
			'same-denominator-merge',
			'same-denominator-numerator'
		]);
		expect(toLatex(steps[0].globalAfter ?? steps[0].after)).toBe(
			'\\dfrac{n}{n \\left( n + 1 \\right)} - \\dfrac{n + 1}{n \\left( n + 1 \\right)}'
		);
		expect(toLatex(steps[1].globalAfter ?? steps[1].after)).toBe(
			'\\dfrac{n - \\left( n + 1 \\right)}{n \\left( n + 1 \\right)}'
		);
	});

	it('x²/y + 1/(xy) : le produit du numérateur s’écrit avec ×, jamais x²x', () => {
		const [first] = fractions('\\frac{x^2}{y}+\\frac{1}{x y}').steps.filter(
			(step) => step.rule === 'same-denominator'
		);
		expect(toLatex(first.globalAfter ?? first.after)).toBe(
			'\\dfrac{x^2 \\times x}{x y} + \\dfrac{1}{x y}'
		);
	});

	// Strictement plus court seulement (David, 2026-12-13) : à coût égal, rien
	it.each(['1+\\frac{1}{x}', 'x^2+\\frac{1}{x}'])(
		'%s : coût égal ou plus long, reste écrit',
		(input) => {
			const rules = fractions(input).steps.map((step) => step.rule);
			expect(rules).not.toContain('same-denominator');
			expect(rules).not.toContain('same-denominator-merge');
		}
	);

	it('1/x² + 1/x : strictement plus court, réduit', () => {
		expect(kept('\\frac{1}{x^2}+\\frac{1}{x}')?.rules).toContain('same-denominator-merge');
	});

	it('plus long réuni : x + 1/x reste', () => {
		expect(kept('x+\\frac{1}{x}')).toBeNull();
	});

	it('1/x − 1/x : 0 changerait le domaine, aucune étape d’ici', () => {
		const rules = fractions('\\frac{1}{x}-\\frac{1}{x}').steps.map((step) => step.rule);
		expect(rules).not.toContain('same-denominator-merge');
	});

	// Dérivées, primitives, variations, corrections : l'écriture de classe reste
	// (oracle des dérivées, lit-60 : `−2a/x³ − b/x²`)
	it('sans l’option, la somme de fractions reste en somme', () => {
		const rules = engine('-\\frac{2}{x^3}-\\frac{1}{x^2}').steps.map((step) => step.rule);
		expect(rules).not.toContain('same-denominator');
		expect(fractions('-\\frac{2}{x^3}-\\frac{1}{x^2}').steps.map((step) => step.rule)).toContain(
			'same-denominator-merge'
		);
	});
});

describe('3 — (x²)^{1/2} = |x|, en le disant', () => {
	it.each([
		['(x^2)^{1/2}', '\\left| x \\right|'],
		['((x+1)^2)^{1/2}', '\\left| x + 1 \\right|']
	])('%s → %s', (input, answer) => {
		const result = kept(input);
		expect(result?.answer).toBe(answer);
		expect(result?.rules).toEqual(['half-power-of-square']);
	});

	it.each(['(x^4)^{1/4}', '(x^2)^{3/2}'])('%s : toujours rien à dire', (input) => {
		expect(engine(input).steps).toEqual([]);
	});

	it('(x²)³ et (e^{2x})^{1/2} : la puissance de puissance, comme avant', () => {
		expect(engine('(x^2)^3').steps.map((step) => step.rule)).toEqual(['pow-of-pow']);
		expect(engine('(e^{2x})^{1/2}').steps.map((step) => step.rule)).toEqual(['pow-of-pow']);
	});
});

describe('4 — A/A vaut 1 quand A ne s’annule jamais', () => {
	it('(arctan(x) − 2)/(arctan(x) − 2) → 1, l’étape dit pourquoi', () => {
		const result = kept('\\frac{\\arctan(x)-2}{\\arctan(x)-2}');
		expect(result?.answer).toBe('1');
		expect(result?.rules).toEqual(['quotient-nonzero-self']);
		const [step] = engine('\\frac{\\arctan(x)-2}{\\arctan(x)-2}').steps;
		expect(step.description).toContain('ne s');
		expect(step.description).toContain('2 > \\frac{\\pi}{2}');
	});

	// Le quotient est jugé seul : le 1/x d'à côté ne garantit pas x ≠ 0 au quotient (revue Opus)
	it.each(['\\frac{x}{x}+\\frac{1}{x}', '\\frac{x^2}{x^2}+\\frac{1}{x}'])(
		'%s : aucune étape « ne s’annule jamais »',
		(input) => {
			const steps = engine(input).steps;
			expect(steps.map((step) => step.rule)).not.toContain('quotient-nonzero-self');
			expect(steps.some((step) => step.description.includes('annule jamais'))).toBe(false);
		}
	);

	// Appelé directement : dans le pipeline, `tidy` a déjà écrit `arctan(x) − 2`
	it('arctan(x) + (−2) : la valeur atteinte s’écrit 2, sans double signe', () => {
		const input = parseLatex('\\frac{\\arctan(x)+(-2)}{\\arctan(x)+(-2)}');
		const { steps } = cancelNonVanishingQuotients(input, createStepFactory());
		expect(steps[0]?.description).toContain('$2 > \\frac{\\pi}{2}$');
		expect(steps[0]?.description).not.toContain('-\\left');
	});

	it.each(['\\frac{\\arctan(x)-1}{\\arctan(x)-1}', '\\frac{x}{x}'])(
		'%s : le dénominateur peut s’annuler, l’expression reste, 1 sous condition',
		(input) => {
			const { shown, under } = simplifyWithCondition(parseLatex(input));
			expect(toLatex(shown)).toBe(toLatex(parseLatex(input)));
			expect(under?.answer).toBe('1');
		}
	);
});

/**
 * Les étapes de `.simplifier` pour un calcul de nombres (outil 122, phase 0
 * validée par David le 2026-12-13, `docs/wip/outil-122-progress.md` § 2).
 * Avant : zéro étape du moteur pédagogique, le repli (`without-steps.ts`)
 * montrait le nombre sans rien expliquer (ADR 0007 : « ce qu'on ne sait pas
 * expliquer, on ne le fait pas »). La réponse ne change pas : les étapes
 * arrivent au nombre du repli. Entrées PARSÉES.
 *
 * D. quotient de complexes · B. racine chassée d'un dénominateur ·
 * A. valeurs remarquables des réciproques · C. factorielles, binomiaux.
 */
import { describe, it, expect } from 'vitest';
import { parseLatex } from '../../parser';
import { toLatex } from '../../latex-generator';
import { generatePedagogicalSimplifySteps } from '../pipeline';
import { simplifiedKeepingDomain } from '../keep-domain';
import { simplifyWithCondition } from '../under-condition';
import { numberCalculationRemark } from '../number-calculation';

function engine(latex: string) {
	return generatePedagogicalSimplifySteps(parseLatex(latex), {
		intent: 'auto',
		schoolLevel: 'lycee',
		sameDenominator: true
	});
}

function rules(latex: string): string[] {
	return engine(latex).steps.map((step) => step.rule);
}

/** Les images successives des étapes, en LaTeX. */
function images(latex: string): string[] {
	return engine(latex).steps.map((step) => toLatex(step.globalAfter ?? step.after));
}

function descriptions(latex: string): string[] {
	return engine(latex).steps.map((step) => step.description);
}

/** La réponse de `.simplifier` (registre) : avec ou sans étape. */
function shown(latex: string): string {
	return toLatex(simplifyWithCondition(parseLatex(latex)).shown);
}

/** La réponse portée par les étapes ; `null` : aucune étape (repli). */
function kept(latex: string): string | null {
	const simplified = simplifiedKeepingDomain(parseLatex(latex));
	return simplified === null ? null : toLatex(simplified.answer);
}

describe('D — quotient de complexes : on multiplie par le conjugué', () => {
	it('(3 + i)/(2 − i) : conjugué, numérateur développé, dénominateur a² + b², 1 + i', () => {
		expect(rules('\\frac{3+i}{2-i}')).toEqual([
			'complex-conjugate',
			'expand-distribute',
			'expand-compute',
			'expand-reduce',
			'complex-conjugate-denominator',
			'complex-divide'
		]);
		const [conjugate, , , reduced, denominator, last] = images('\\frac{3+i}{2-i}');
		expect(conjugate).toBe(
			'\\dfrac{\\left( 3 + \\imaginaryI \\right) \\left( 2 + \\imaginaryI \\right)}{\\left( 2 - \\imaginaryI \\right) \\left( 2 + \\imaginaryI \\right)}'
		);
		expect(reduced).toBe(
			'\\dfrac{5 + 5 \\imaginaryI}{\\left( 2 - \\imaginaryI \\right) \\left( 2 + \\imaginaryI \\right)}'
		);
		expect(denominator).toBe('\\dfrac{5 + 5 \\imaginaryI}{5}');
		expect(last).toBe('1 + \\imaginaryI');
		const [first, , , , square] = descriptions('\\frac{3+i}{2-i}');
		expect(first).toContain('conjugué');
		expect(first).toContain('2 + \\imaginaryI');
		expect(square).toContain('a^2 + b^2');
		expect(kept('\\frac{3+i}{2-i}')).toBe('1 + \\imaginaryI');
	});

	it('1/i : par −i, −i', () => {
		const steps = engine('\\frac{1}{i}').steps;
		expect(steps[0]?.rule).toBe('complex-conjugate');
		expect(steps[0]?.description).toContain('-\\imaginaryI');
		expect(kept('\\frac{1}{i}')).toBe('-\\imaginaryI');
	});

	it('(1 + i)/(1 − 2i) : (−1 + 3i)/5, puis −1/5 + 3/5 i', () => {
		expect(images('\\frac{1+i}{1-2i}')).toContain('\\dfrac{-1 + 3 \\imaginaryI}{5}');
		expect(kept('\\frac{1+i}{1-2i}')).toBe('-\\dfrac{1}{5} + \\dfrac{3}{5} \\imaginaryI');
	});

	it('dénominateur nul : aucune étape du conjugué', () => {
		expect(rules('\\frac{1}{i-i}')).not.toContain('complex-conjugate');
	});
});

describe('B — racine chassée d’un dénominateur : la quantité conjuguée', () => {
	it('1/(√2 − 1) : conjugué, (a − b)(a + b) = a² − b², 1 + √2', () => {
		expect(rules('\\frac{1}{\\sqrt{2}-1}')).toEqual([
			'rationalize-conjugate',
			'rationalize-difference-squares',
			'rationalize-finish'
		]);
		expect(images('\\frac{1}{\\sqrt{2}-1}')).toEqual([
			'\\dfrac{\\sqrt{2} + 1}{\\left( \\sqrt{2} - 1 \\right) \\left( \\sqrt{2} + 1 \\right)}',
			'\\dfrac{\\sqrt{2} + 1}{2 - 1}',
			'1 + \\sqrt{2}'
		]);
		const [first, second] = descriptions('\\frac{1}{\\sqrt{2}-1}');
		expect(first).toContain('quantité conjuguée');
		expect(first).toContain('\\sqrt{2} + 1');
		expect(second).toContain('a^2 - b^2');
		expect(kept('\\frac{1}{\\sqrt{2}-1}')).toBe('1 + \\sqrt{2}');
	});

	it('2/(√3 + 1) : 2(√3 − 1)/2, puis √3 − 1', () => {
		expect(images('\\frac{2}{\\sqrt{3}+1}')).toContain(
			'\\dfrac{2 \\left( \\sqrt{3} - 1 \\right)}{2}'
		);
		expect(kept('\\frac{2}{\\sqrt{3}+1}')).toBe('\\sqrt{3} - 1');
	});

	it('1/(√3 − √2) : √2 + √3, la réponse du repli', () => {
		expect(rules('\\frac{1}{\\sqrt{3}-\\sqrt{2}}')[0]).toBe('rationalize-conjugate');
		expect(kept('\\frac{1}{\\sqrt{3}-\\sqrt{2}}')).toBe('\\sqrt{2} + \\sqrt{3}');
	});

	it('1/∛2 : hors outil, reste écrit', () => {
		expect(rules('\\frac{1}{\\sqrt[3]{2}}')).toEqual([]);
		expect(shown('\\frac{1}{\\sqrt[3]{2}}')).toBe('\\dfrac{1}{\\sqrt[3]{2}}');
	});
});

describe('A — valeurs remarquables des réciproques', () => {
	it('arctan(1) : « tan(π/4) = 1, donc arctan(1) = π/4 »', () => {
		expect(rules('\\arctan(1)')).toEqual(['inverse-trig-remarkable-value']);
		const [title] = descriptions('\\arctan(1)');
		expect(title).toContain('Valeur remarquable');
		expect(title).toContain('\\tan\\left( \\dfrac{\\pi}{4} \\right) = 1');
		expect(title).toContain('donc');
		expect(kept('\\arctan(1)')).toBe('\\dfrac{\\pi}{4}');
	});

	it('arccos(−1/2) = 2π/3 : arccos est dans [0 ; π]', () => {
		expect(kept('\\arccos(-\\frac{1}{2})')).toBe('\\dfrac{2 \\pi}{3}');
		expect(descriptions('\\arccos(-\\frac{1}{2})')[0]).toContain('[0 ; \\pi]');
	});

	it.each([
		['\\arcsin(\\frac{1}{2})', '\\dfrac{\\pi}{6}'],
		['\\arcsin(\\frac{\\sqrt{2}}{2})', '\\dfrac{\\pi}{4}'],
		['\\arcsin(-\\frac{1}{2})', '-\\dfrac{\\pi}{6}'],
		['\\arccos(1)', '0'],
		['\\arccos(0)', '\\dfrac{\\pi}{2}'],
		['\\arctan(\\sqrt{3})', '\\dfrac{\\pi}{3}'],
		['\\arctan(\\frac{\\sqrt{3}}{3})', '\\dfrac{\\pi}{6}'],
		['\\arctan(-\\sqrt{3})', '-\\dfrac{\\pi}{3}']
	])('%s → %s, une étape', (input, answer) => {
		expect(rules(input)).toEqual(['inverse-trig-remarkable-value']);
		expect(kept(input)).toBe(answer);
	});

	it.each([
		['\\arctan(2)', '\\arctan\\left( 2 \\right)'],
		['\\arcsin(2)', '\\arcsin\\left( 2 \\right)']
	])('%s : pas de valeur remarquable, reste écrit', (input, written) => {
		expect(rules(input)).toEqual([]);
		expect(shown(input)).toBe(written);
	});

	it('arcsin(2) : la remarque dit pourquoi', () => {
		expect(numberCalculationRemark(parseLatex('\\arcsin(2)'))).toBe(
			'$\\arcsin\\left( 2 \\right)$ n’existe pas : $2$ n’est pas entre $-1$ et $1$.'
		);
		expect(numberCalculationRemark(parseLatex('\\arctan(2)'))).toBeNull();
	});
});

describe('C — factorielles et coefficients binomiaux', () => {
	it('10!/6! : 10! = 10 × 9 × 8 × 7 × 6!, on simplifie par 6!, 5040', () => {
		expect(rules('\\frac{10!}{6!}')).toEqual([
			'factorial-expand',
			'factorial-cancel',
			'factorial-compute'
		]);
		expect(images('\\frac{10!}{6!}')).toEqual([
			'\\dfrac{10 \\times 9 \\times 8 \\times 7 \\times 6!}{6!}',
			'10 \\times 9 \\times 8 \\times 7',
			'5040'
		]);
		const [first, second] = descriptions('\\frac{10!}{6!}');
		expect(first).toContain('10! = 10 \\times 9 \\times 8 \\times 7 \\times 6!');
		expect(second).toContain('6!');
		expect(kept('\\frac{10!}{6!}')).toBe('5040');
	});

	it('5! : 5 × 4 × 3 × 2 × 1, 120', () => {
		expect(images('5!')).toEqual(['5 \\times 4 \\times 3 \\times 2 \\times 1', '120']);
		expect(kept('5!')).toBe('120');
	});

	it('binom(10, 2) : (10 × 9)/(2 × 1), 45', () => {
		expect(rules('\\binom{10}{2}')).toEqual(['binomial-formula', 'factorial-compute']);
		expect(images('\\binom{10}{2}')).toEqual(['\\dfrac{10 \\times 9}{2 \\times 1}', '45']);
		expect(kept('\\binom{10}{2}')).toBe('45');
	});

	it('0! = 1, par convention', () => {
		expect(rules('0!')).toEqual(['factorial-zero']);
		expect(descriptions('0!')[0]).toContain('convention');
		expect(kept('0!')).toBe('1');
	});

	it('12! : au-delà de 10!, une étape « on calcule »', () => {
		expect(rules('12!')).toEqual(['factorial-compute']);
		expect(kept('12!')).toBe('479001600');
	});

	it('20! reste écrit', () => {
		expect(rules('20!')).toEqual([]);
		expect(shown('20!')).toBe('20!');
	});

	it('(1,5)! : aucune étape, la remarque dit pourquoi', () => {
		expect(rules('(1{,}5)!')).toEqual([]);
		expect(numberCalculationRemark(parseLatex('(1{,}5)!'))).toBe(
			'La factorielle ne s’applique qu’à un entier positif.'
		);
		expect(numberCalculationRemark(parseLatex('5!'))).toBeNull();
	});

	it('binom(2, 5) → 0, comme avant (repli)', () => {
		expect(shown('\\binom{2}{5}')).toBe('0');
	});
});

describe('hors calcul de nombres : rien ne change', () => {
	it.each(['\\frac{1}{\\sqrt{x}-1}', '\\frac{x}{2-i}', '\\arctan(x)', 'n!'])(
		'%s : aucune étape de ces familles',
		(input) => {
			const families = [
				'complex-conjugate',
				'rationalize-conjugate',
				'inverse-trig-remarkable-value',
				'factorial-expand',
				'factorial-compute',
				'binomial-formula'
			];
			expect(rules(input).filter((rule) => families.includes(rule))).toEqual([]);
		}
	);
});

// Revue de l'outil 122 (2026-12-13)
describe('revue — grandes factorielles : rien n’est calculé au-delà du plafond', () => {
	it.each([
		['\\frac{300000!}{299995!}', '\\dfrac{300000!}{299995!}'],
		['100000!', '100000!']
	])('%s : en moins de 250 ms, réponse inchangée', (input, answer) => {
		const start = performance.now();
		const result = shown(input);
		expect(performance.now() - start).toBeLessThan(250);
		expect(result).toBe(answer);
		expect(rules(input)).toEqual([]);
	});
});

describe('revue — une valeur entière calculée en flottant n’est pas une erreur', () => {
	it.each([
		'\\left(\\log_{5}(125)\\right)!',
		'\\arcsin(\\frac{\\log_5(125)}{3})',
		'(\\sqrt3\\times\\sqrt3)!',
		'(e^{\\ln 3})!'
	])('%s : aucune remarque', (input) => {
		expect(numberCalculationRemark(parseLatex(input))).toBeNull();
	});
});

describe('revue — rédaction', () => {
	it('arccos(√6 × √6 / 6) : l’argument n’est pas écrit comme dans la table, pas de rédaction', () => {
		const input = '\\arccos(\\frac{\\sqrt6\\times\\sqrt6}{6})';
		expect(rules(input)).not.toContain('inverse-trig-remarkable-value');
		expect(descriptions(input).some((text) => text.includes('= \\dfrac{\\sqrt{6}'))).toBe(false);
	});

	it('(1 + √2)/(1 − √2) : le développement du numérateur est montré', () => {
		const input = '\\frac{1+\\sqrt{2}}{1-\\sqrt{2}}';
		const steps = rules(input);
		expect(steps[0]).toBe('rationalize-conjugate');
		expect(steps.some((rule) => rule.startsWith('expand-'))).toBe(true);
		expect(kept(input)).toBe(shown(input));
	});
});

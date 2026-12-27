/**
 * Un développement avec `i` : les termes sans i d'abord, puis par degré dans chaque
 * groupe (D64, décision de David, 2026-12-26 ; même règle que V34 dans `tidy`).
 */

import { describe, expect, it } from 'vitest';
import { toLatex } from '../../latex-generator';
import { parseLatex } from '../../parser';
import { explainExpansion } from '../expand-explained';
import { rewrite } from '../pipeline';
import { tidy } from '../../tidy';

const written = (latex: string) => toLatex(parseLatex(latex));

const CASES: readonly (readonly [string, string])[] = [
	['(x+iy)^2', 'x^2-y^2+2ixy'],
	['(x-iy)^2', 'x^2-y^2-2ixy'],
	['i(x+iy)', '-y+ix'],
	['(a+ib)(c+id)', 'ac-bd+iad+ibc'],
	['(x+i)^2', 'x^2-1+2ix'],
	['(\\sqrt{x}+i)^2', 'x-1+2i\\sqrt{x}'],
	['(x+y)^2', 'x^2+2xy+y^2'],
	['(x+iy)(x-iy)', 'x^2+y^2']
];

/** `i` dans une fraction : i² y est calculé comme ailleurs (V411). */
const FRACTION_CASES: readonly (readonly [string, string])[] = [
	['(\\frac{1}{2}+\\frac{\\sqrt{3}}{2}i)^2', '-\\dfrac{1}{2}+\\dfrac{\\sqrt{3}}{2}i'],
	['(\\frac{\\sqrt{2}}{2}+\\frac{\\sqrt{2}}{2}i)^2', 'i'],
	['(x+\\frac{i}{2})^2', 'x^2-\\dfrac{1}{4}+ix'],
	['(x-\\frac{1}{2}i)^2', 'x^2-\\dfrac{1}{4}-ix'],
	['(x+\\frac{i}{2})(x-\\frac{i}{2})', 'x^2+\\dfrac{1}{4}'],
	['(x-\\frac{i}{2})(x+i)', 'x^2+\\dfrac{1}{2}+\\dfrac{1}{2}ix'],
	['(x+\\frac{iy}{2})^2', 'x^2-\\dfrac{1}{4}y^2+ixy'],
	['(x+\\frac{i}{2})^3', 'x^3-\\dfrac{3}{4}x+\\dfrac{3}{2}ix^2-\\dfrac{1}{8}i'],
	['(\\frac{i}{2})^3', '-\\dfrac{1}{8}i'],
	['(ix)^3', '-ix^3'],
	[
		'(\\frac{\\sqrt{6}}{2}+\\frac{\\sqrt{2}}{2}i)(\\frac{\\sqrt{2}}{2}+\\frac{\\sqrt{6}}{2}i)',
		'2i'
	],
	['(x+\\frac{i}{y})^2', 'x^2-\\dfrac{1}{y^2}+\\dfrac{2ix}{y}']
];

/** Racines, exponentielles et i² calculés dans une fraction (V426, V427). */
const COMPUTED_IN_FRACTION: readonly (readonly [string, string])[] = [
	['(\\frac{\\sqrt{6}+\\sqrt{2}}{4})^2', '\\dfrac{1}{2}+\\dfrac{\\sqrt{3}}{4}'],
	['(\\frac{\\sqrt{6}-\\sqrt{2}}{4})^2', '\\dfrac{1}{2}-\\dfrac{\\sqrt{3}}{4}'],
	['(\\frac{e^{ix}+e^{-ix}}{2})^2', '\\dfrac{1}{4}e^{2ix}+\\dfrac{1}{4}e^{-2ix}+\\dfrac{1}{2}'],
	['(\\frac{e^{ix}-e^{-ix}}{2i})^2', '-\\dfrac{1}{4}e^{2ix}-\\dfrac{1}{4}e^{-2ix}+\\dfrac{1}{2}'],
	['(\\frac{e^{x}+e^{-x}}{2})^2', '\\dfrac{1}{4}e^{2x}+\\dfrac{1}{4}e^{-2x}+\\dfrac{1}{2}']
];

/** Les règles de la rédaction de `.développer`. */
function rulesOf(latex: string): string[] {
	const explained = explainExpansion(parseLatex(latex), { schoolLevel: 'lycee' });
	if (explained.kind !== 'expanded' || explained.steps === null) throw new Error('sans étapes');
	return explained.steps.raw.steps.map((step) => step.rule);
}

const developed = (latex: string) =>
	toLatex(rewrite(parseLatex(latex), { toward: 'expanded', schoolLevel: 'lycee' }).result);
const cleanest = (latex: string) =>
	toLatex(rewrite(parseLatex(latex), { toward: 'cleanest', schoolLevel: 'lycee' }).result);

describe('développer avec i', () => {
	it.each(['i(1+x)', '1+i(1+x)', 'i(b+a)'])(
		'%s : aucun terme ne passe devant i, la phrase ne le dit pas',
		(source) => {
			expect(rulesOf(source)).not.toContain('expand-order-without-i');
		}
	);

	it('i aussi dans l’exposant : l’ordre du module, comme tidy', () => {
		const result = developed('i(e^{ix}+i)');

		expect(result).toBe(toLatex(tidy(parseLatex(result))));
	});

	it.each(['i(x+iy)', 'i(e^x+i)', 'i(\\ln(x)+i)'])(
		'%s : .simplifier et .développer s’accordent, et relancer ne change rien',
		(source) => {
			const once = cleanest(source);

			expect(once).toBe(developed(source));
			expect(cleanest(once)).toBe(once);
		}
	);

	it.each(CASES)('%s → %s', (source, expected) => {
		const { result } = rewrite(parseLatex(source), { toward: 'expanded', schoolLevel: 'lycee' });

		expect(toLatex(result)).toBe(written(expected));
	});

	it.each(FRACTION_CASES)('%s → %s : i² calculé dans une fraction', (source, expected) => {
		const explained = explainExpansion(parseLatex(source), { schoolLevel: 'lycee' });
		if (explained.kind !== 'expanded') throw new Error('non développé');

		expect(developed(source)).toBe(written(expected));
		expect(toLatex(explained.answer)).toBe(written(expected));
	});

	it.each(COMPUTED_IN_FRACTION)('%s → %s : calculé dans une fraction', (source, expected) => {
		const explained = explainExpansion(parseLatex(source), { schoolLevel: 'lycee' });
		if (explained.kind !== 'expanded') throw new Error('non développé');

		expect(developed(source)).toBe(written(expected));
		expect(toLatex(explained.answer)).toBe(written(expected));
	});

	it('(√6/4 + √2/4)² : la dernière étape finit sur la réponse (V426)', () => {
		const explained = explainExpansion(
			parseLatex('(\\frac{\\sqrt{6}}{4}+\\frac{\\sqrt{2}}{4})^2'),
			{ schoolLevel: 'lycee' }
		);
		if (explained.kind !== 'expanded' || explained.steps === null) throw new Error('sans étapes');

		const last = explained.steps.raw.steps.at(-1)?.globalAfter;
		if (last === undefined) throw new Error('sans dernière image');
		expect(toLatex(last)).toBe(toLatex(explained.answer));
		expect(toLatex(explained.answer)).toBe(written('\\dfrac{1}{2}+\\dfrac{\\sqrt{3}}{4}'));
	});

	it('(e^{iπ/12})³ : les termes en i se regroupent encore (revue de V426)', () => {
		const source = '(\\frac{\\sqrt{6}+\\sqrt{2}}{4}+\\frac{\\sqrt{6}-\\sqrt{2}}{4}i)^3';

		expect(developed(source)).toBe(written('\\dfrac{\\sqrt{2}}{2}+\\dfrac{\\sqrt{2}}{2}i'));
	});

	it('racine cinquième de l’unité : la partie réelle reste réduite (revue de V411)', () => {
		const result = developed('(\\frac{\\sqrt{5}-1}{4}+\\frac{\\sqrt{10+2\\sqrt{5}}}{4}i)^2');

		expect(result).toMatch(/^-\\dfrac\{1\}\{4\} - \\dfrac\{\\sqrt\{5\}\}\{4\}/);
		expect(result).not.toContain('\\imaginaryI^');
	});

	it('la rédaction finit sur la même écriture, sans parler de puissances de x', () => {
		const explained = explainExpansion(parseLatex('(x+iy)^2'), { schoolLevel: 'lycee' });
		if (explained.kind !== 'expanded' || explained.steps === null) throw new Error('sans étapes');
		const rules = explained.steps.raw.steps.map((step) => step.rule);

		expect(toLatex(explained.answer)).toBe(written('x^2-y^2+2ixy'));
		expect(rules).not.toContain('expand-order');
		expect(rules).not.toContain('expand-order-alphabetical');
	});
});

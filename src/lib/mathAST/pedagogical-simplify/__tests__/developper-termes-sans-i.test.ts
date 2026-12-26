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

	it('la rédaction finit sur la même écriture, sans parler de puissances de x', () => {
		const explained = explainExpansion(parseLatex('(x+iy)^2'), { schoolLevel: 'lycee' });
		if (explained.kind !== 'expanded' || explained.steps === null) throw new Error('sans étapes');
		const rules = explained.steps.raw.steps.map((step) => step.rule);

		expect(toLatex(explained.answer)).toBe(written('x^2-y^2+2ixy'));
		expect(rules).not.toContain('expand-order');
		expect(rules).not.toContain('expand-order-alphabetical');
	});
});

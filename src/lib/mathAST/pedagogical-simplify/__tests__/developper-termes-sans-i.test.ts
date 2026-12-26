/**
 * Un développement avec `i` : les termes sans i d'abord, puis par degré dans chaque
 * groupe (D64, décision de David, 2026-12-26 ; même règle que V34 dans `tidy`).
 */

import { describe, expect, it } from 'vitest';
import { toLatex } from '../../latex-generator';
import { parseLatex } from '../../parser';
import { explainExpansion } from '../expand-explained';
import { rewrite } from '../pipeline';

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

describe('développer avec i', () => {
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

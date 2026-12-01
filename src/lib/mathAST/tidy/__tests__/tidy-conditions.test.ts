/**
 * La variante `{ result, conditions }` de `tidy` (chantier tidy-conditions,
 * David 2026-10-26 ; décision S3 de simplify-carte, 2026-10-22).
 *
 * `tidy` garde le domaine : `x/x` et `ln(x) − ln(x)` restent écrits.
 * `tidyWithConditions` fait ces simplifications et dit à quelle condition
 * elles valent : `x/x → 1`, pour x ≠ 0 ; `ln(x) − ln(x) → 0`, pour x > 0.
 * Une condition qu'on ne sait pas écrire simplement (`tan`, `arcsin`) : la
 * simplification n'a pas lieu, plutôt qu'une condition fausse.
 */

import { describe, it, expect } from 'vitest';
import {
	tidy,
	tidyWithConditions,
	describeConditions,
	domainChange,
	domainChanges,
	domainLoss,
	plainConditions
} from '../index';
import { parseCustom } from '../../parser/custom';
import { toCustom } from '../../custom-generator';
import { areEquivalent } from '../../equivalence';
import type { TypeContext } from '../../numtype';
import type { TidyOptions } from '../step-recorder';

function run(input: string, options?: TidyOptions) {
	const { result, conditions } = tidyWithConditions(parseCustom(input), options);
	return {
		result: toCustom(result),
		conditions: describeConditions(conditions).map((c) => c.text)
	};
}

const written = (s: string) => toCustom(parseCustom(s));

const nonZero: TypeContext = { assumptions: new Map([['x', { sign: 'nonzero' as const }]]) };

describe('la simplification que tidy refuse, avec sa condition', () => {
	it.each([
		['x/x', '1', ['x ≠ 0']],
		['x^2/x', 'x', ['x ≠ 0']],
		['(2x)/(4x)', '1/2', ['x ≠ 0']],
		['(x+1)/(x+1)', '1', ['x ≠ −1']],
		['(x-2)/(x-2)', '1', ['x ≠ 2']],
		['(2x+1)/(2x+1)', '1', ['x ≠ −1/2']],
		['(x+1)^2/(x+1)', 'x+1', ['x ≠ −1']],
		// signes-06 (2026-11-02) : la somme réduite rejoint la base de l'autre côté
		['(2x+2)/(4(x+1))', '1/2', ['x ≠ −1']],
		['(0.5x+0.5)/(x+1)', '1/2', ['x ≠ −1']],
		['x*(1/x)', '1', ['x ≠ 0']],
		['y/y', '1', ['y ≠ 0']],
		['(x^2-1)/(x^2-1)', '1', ['x^2−1 ≠ 0']],
		['ln(x)-ln(x)', '0', ['x > 0']],
		['1/x-1/x', '0', ['x ≠ 0']],
		['1/(x-1)-1/(x-1)', '0', ['x ≠ 1']],
		['sqrt(x)-sqrt(x)', '0', ['x ≥ 0']],
		['x^(1/2)-x^(1/2)', '0', ['x ≥ 0']],
		['sqrt(x)/sqrt(x)', '1', ['x > 0']],
		['sin(1/x)-sin(1/x)', '0', ['x ≠ 0']],
		['x^x-x^x', '0', ['x > 0']],
		['ln(x)+3-ln(x)', '3', ['x > 0']]
	])('%s → %s, pour %j', (input, result, conditions) => {
		const got = run(input);
		expect(got.result).toBe(written(result));
		expect(got.conditions).toEqual(conditions);
	});

	it('la valeur est gardée, là où l’entrée est définie', () => {
		for (const input of ['x/x', '(x+1)^2/(x+1)', 'ln(x)-ln(x)', 'sqrt(x)/sqrt(x)']) {
			const { result } = tidyWithConditions(parseCustom(input));
			expect(areEquivalent(result, parseCustom(input))).toBe(true);
		}
	});
});

describe('les conditions se disent une fois, la plus forte', () => {
	it('deux fois la même : une seule', () => {
		expect(run('x/x+1/x-1/x')).toEqual({ result: '1', conditions: ['x ≠ 0'] });
	});

	it('x > 0 contient x ≠ 0', () => {
		expect(run('ln(x)-ln(x)+x/x')).toEqual({ result: '1', conditions: ['x > 0'] });
	});

	it('x ≥ 0 et x ≠ 0 donnent x > 0', () => {
		expect(run('sqrt(x)-sqrt(x)+x/x')).toEqual({ result: '1', conditions: ['x > 0'] });
	});

	it('deux variables : une condition chacune, dans l’ordre de lecture', () => {
		expect(run('x/x+y/y')).toEqual({ result: '2', conditions: ['x ≠ 0', 'y ≠ 0'] });
	});
});

describe('rien à lever : le résultat de tidy, sans condition', () => {
	it.each(['x+1', 'x/x^2', 'e^x/e^x', '(x^2+1)/(x^2+1)', 'x-x', '2/6+1/4', '(x+1)^2', 'x^0'])(
		'%s',
		(input) => {
			const { result, conditions } = tidyWithConditions(parseCustom(input));
			expect(toCustom(result)).toBe(toCustom(tidy(parseCustom(input))));
			expect(conditions).toEqual([]);
		}
	);

	it('une hypothèse déclarée n’est pas redite', () => {
		expect(run('x/x', { typeCtx: nonZero })).toEqual({ result: '1', conditions: [] });
	});

	it('un domaine acquis n’est pas redit (dérivée de x ln x)', () => {
		expect(run('x*(1/x)', { domain: [parseCustom('x*ln(x)')] })).toEqual({
			result: '1',
			conditions: []
		});
	});

	it('idempotente : le résultat ne demande plus rien', () => {
		for (const input of ['x/x', 'ln(x)-ln(x)', '(x+1)^2/(x+1)']) {
			const once = tidyWithConditions(parseCustom(input)).result;
			const twice = tidyWithConditions(once);
			expect(toCustom(twice.result)).toBe(toCustom(once));
			expect(twice.conditions).toEqual([]);
		}
	});
});

describe('tan, arcsin : leur domaine s’écrit (§ 5, L3)', () => {
	it.each([
		['tan(x)-tan(x)', '0', 'cos(x) ≠ 0'],
		['arcsin(x)-arcsin(x)', '0', '−1 ≤ x ≤ 1'],
		['tan(x)/tan(x)', '1', 'cos(x) ≠ 0 et tan(x) ≠ 0']
	])('%s → %s, pour %s', (input, answer, condition) => {
		const { result, conditions } = tidyWithConditions(parseCustom(input));
		expect(toCustom(result)).toBe(answer);
		expect(
			describeConditions(conditions)
				.map((c) => c.text)
				.join(' et ')
		).toBe(condition);
	});
});

describe('une condition qu’on ne sait pas écrire : pas de simplification', () => {
	// `cot` s'écrit depuis L64 (sin(x) ≠ 0) : `sec` reste sans condition écrivable
	it.each(['sec(x)-sec(x)', 'sec(x)/sec(x)'])('%s reste comme tidy', (input) => {
		const { result, conditions } = tidyWithConditions(parseCustom(input));
		expect(toCustom(result)).toBe(toCustom(tidy(parseCustom(input))));
		expect(conditions).toEqual([]);
	});
});

describe('l’écriture LaTeX', () => {
	it.each([
		['x/x', ['x \\neq 0']],
		['(2x+1)/(2x+1)', ['x \\neq -\\dfrac{1}{2}']],
		['ln(x)-ln(x)', ['x > 0']],
		['sqrt(x)-sqrt(x)', ['x \\geq 0']]
	])('%s → %j', (input, latex) => {
		const { conditions } = tidyWithConditions(parseCustom(input));
		expect(describeConditions(conditions).map((c) => c.latex.replace(/\s/g, ''))).toEqual(
			latex.map((l) => l.replace(/\s/g, ''))
		);
	});
});

describe('ce que le résultat garde n’est pas redit', () => {
	it('x/x + ln(x) → ln(x) + 1 : x > 0 reste dit par ln(x), aucune condition', () => {
		expect(run('x/x+ln(x)')).toEqual({ result: written('ln(x)+1'), conditions: [] });
	});
});

describe('domainLoss : ce qu’une réécriture a perdu du domaine', () => {
	const loss = (before: string, after: string) => {
		const lost = domainLoss(parseCustom(before), parseCustom(after));
		return lost === null ? null : describeConditions(lost).map((c) => c.text);
	};

	it.each([
		['(x^2-1)/(x+1)', 'x-1', ['x ≠ −1']],
		['sqrt(x)^2', 'x', ['x ≥ 0']],
		['e^(ln(x))', 'x', ['x > 0']],
		['ln(x)-ln(x)', '0', ['x > 0']],
		['1/(1/x)', 'x', ['x ≠ 0']],
		['x/x+ln(x)', 'ln(x)+1', []],
		['x^2/x', 'x^2/x', []],
		['ln(e^x)', 'x', []],
		['sqrt(x^2)', 'abs(x)', []],
		['(x+1)/(x+1)+y/y', '2', ['x ≠ −1', 'y ≠ 0']],
		['tan(x)+2x+3x', 'tan(x)+5x', []]
	])('%s → %s perd %j', (before, after, expected) => {
		expect(loss(before, after)).toEqual(expected);
	});

	it('une condition qui ne s’écrit pas : null', () => {
		expect(loss('sec(x)/sec(x)', '1')).toBeNull();
	});
});

describe('revue du 2026-10-26 : l’ordre d’écriture ne fait ni perdre ni inventer de condition', () => {
	it.each([
		['(x+1)/(1+x)', '1', ['x ≠ −1']],
		['(x+3)^2/(3+x)', 'x+3', ['x ≠ −3']]
	])('%s → %s, pour %j', (input, result, conditions) => {
		const got = run(input);
		expect(got.result).toBe(written(result));
		expect(got.conditions).toEqual(conditions);
	});

	it.each([
		['1/(1+x)', '1/(x+1)'],
		['ln(1+x)', 'ln(x+1)'],
		['2/(2x+2)', '1/(x+1)']
	])('domainLoss(%s, %s) = []', (before, after) => {
		expect(domainLoss(parseCustom(before), parseCustom(after))).toEqual([]);
	});
});

/**
 * `domainChange` compare les ENSEMBLES quand l'expression n'a qu'une lettre
 * (§ 4.2, recos validées par David le 2026-10-26) : deux écritures du même
 * ensemble ne changent rien (`ln(x³)` et `3 ln x` : ]0 ; +∞[) ; un domaine
 * rétréci dit sa condition, chaque condition impliquée par les autres retirée
 * (`ln(x²) → 2 ln x` : « x > 0 », pas « x² > 0 et x > 0 »).
 */
describe('domainChange par ensembles (§ 4.2)', () => {
	const change = (before: string, after: string) => {
		const found = domainChange(parseCustom(before), parseCustom(after));
		return found === null ? null : describeConditions(found).map((c) => c.text);
	};

	it.each([
		['ln(x^3)', '3ln(x)'],
		['ln(x^2)+ln(x)', '3ln(x)'],
		['sqrt(x^3)', 'x sqrt(x)'],
		['x/x+ln(x)', '1+ln(x)']
	])('%s → %s : même ensemble, rien à dire', (before, after) => {
		expect(change(before, after)).toEqual([]);
	});

	it.each([
		['ln(x^2)', '2ln(x)', ['x > 0']],
		['ln(x(x+1))', 'ln(x)+ln(x+1)', ['x > 0']],
		['ln(x/(x+1))', 'ln(x)-ln(x+1)', ['x > 0']],
		['ln(x^2)+1/(x-1)', '2ln(x)+1/(x-1)', ['x > 0']]
	])('%s → %s : le domaine rétrécit, « %s »', (before, after, conditions) => {
		expect(change(before, after)).toEqual(conditions);
	});

	it.each([
		['x/x', '1', ['x ≠ 0']],
		['sqrt(x)sqrt(x+1)', 'sqrt(x(x+1))', ['x ≥ 0']]
	])('%s → %s : le domaine s’élargit, la perte seule', (before, after, conditions) => {
		expect(change(before, after)).toEqual(conditions);
	});

	// § 5, L5 : chaque condition d'après porte sur une lettre, celles d'avant
	// s'en déduisent par les signes des facteurs (`xy > 0` ⇐ `x > 0 et y > 0`)
	it.each([
		['ln(x y)', 'ln(x)+ln(y)', ['x > 0', 'y > 0']],
		['ln(x/y)', 'ln(x)-ln(y)', ['x > 0', 'y > 0']],
		['sqrt(x y)', 'sqrt(x)sqrt(y)', ['x ≥ 0', 'y ≥ 0']],
		['ln(x^2 y)', '2ln(x)+ln(y)', ['x > 0', 'y > 0']],
		['ln(x y)+1/(y-1)', 'ln(x)+ln(y)+1/(y-1)', ['x > 0', 'y > 0']],
		// L62 : une condition affine sur deux lettres (x + y > 0), sans lettre commune
		// avec les autres, garde un point ; `(x+y)z > 0` s'en déduit par les signes
		['ln((x+y)z)', 'ln(x+y)+ln(z)', ['x+y > 0', 'z > 0']]
	])('plusieurs lettres, %s → %s : « %s »', (before, after, conditions) => {
		expect(change(before, after)).toEqual(conditions);
	});

	it.each([
		// une condition d'après sur deux lettres qui n'est pas affine : on ne voit
		// pas s'il reste un point
		['ln((x^2+y^2)z)', 'ln(x^2+y^2)+ln(z)'],
		// deux conditions d'après qui partagent une lettre : idem
		['ln((x+y)x)', 'ln(x+y)+ln(x)'],
		// `x > 0 et −y > 0` ne donne pas `xy > 0` : jamais une condition fausse
		['ln(x y)', 'ln(x)+ln(-y)'],
		// x > 0 et −x > 0 : plus aucun point
		['ln(x y)+ln(-x)', 'ln(x)+ln(y)+ln(-x)'],
		// revue Opus : y ≥ 0 ne garantit pas y ≠ 0 (seule garde du quotient)
		['sqrt(x/y)', 'sqrt(x)sqrt(y)']
	])('plusieurs lettres, %s → %s : null', (before, after) => {
		expect(change(before, after)).toBeNull();
	});

	it('plusieurs lettres, domaine élargi : la perte, sans élagage', () => {
		expect(change('x/x+y/y', '2')).toEqual(['x ≠ 0', 'y ≠ 0']);
	});

	// V81, L65 : les conditions se lisent lettre par lettre, `xy > 0` déduit des
	// autres (`y > 0` et `xy > 0` disent `x > 0`) ; la condition est le domaine
	// de l'écriture d'avant, pour les lettres que la perte touche
	it.each([
		['ln(x)+ln(y)-ln(x y)', '0', ['x > 0', 'y > 0']],
		['ln(x y)-ln(y)', 'ln(x)', ['x > 0', 'y > 0']],
		['ln(x)+y/y', 'ln(x)+1', ['y ≠ 0']]
	])('plusieurs lettres, domaine élargi, %s → %s : « %s »', (before, after, conditions) => {
		expect(change(before, after)).toEqual(conditions);
	});

	it.each([
		['ln(x y)-ln(y)', 'ln(x)+ln(y)-ln(y)'],
		['ln(x)+ln(y)-ln(x y)', 'ln(x)+ln(y)-(ln(x)+ln(y))']
	])('plusieurs lettres, même domaine lu lettre par lettre, %s → %s : rien', (before, after) => {
		expect(change(before, after)).toEqual([]);
	});

	// Revue Opus : `ln(x²) + ln(−x)` n'est défini que pour x < 0
	it.each([
		['ln(x^2)+ln(-x)', 'ln(-x)+2ln(x)'],
		['ln(x^2)*sqrt(-x)', '2ln(x)sqrt(-x)'],
		['ln(x^2)-2ln(-x)', '2ln(x)-2ln(-x)']
	])('%s → %s : plus aucun point commun, null', (before, after) => {
		expect(change(before, after)).toBeNull();
	});

	it('une condition qui ne s’écrit pas (sec) : on ne sait pas, null', () => {
		expect(change('sec(x)/sec(x)', '1')).toBeNull();
	});

	it('narrows : vrai quand le domaine rétrécit, faux quand il s’élargit', () => {
		expect(domainChanges(parseCustom('ln(x^2)'), parseCustom('2ln(x)'))?.narrows).toBe(true);
		expect(domainChanges(parseCustom('x/x'), parseCustom('1'))?.narrows).toBe(false);
	});
});

describe('conditions écrites au plus simple (revue du § 4.2)', () => {
	it.each([
		['ln(x^2)-ln(x^2)', '0', ['x ≠ 0']],
		['ln(x^3)-ln(x^3)', '0', ['x > 0']],
		['sqrt(x^4)/sqrt(x^4)', '1', ['x ≠ 0']]
	])('%s → %s : « %s »', (before, after, conditions) => {
		const found = domainChange(parseCustom(before), parseCustom(after));
		expect(found === null ? null : describeConditions(found).map((c) => c.text)).toEqual(
			conditions
		);
	});

	const plain = (conditions: string[], answer: string) =>
		describeConditions(
			plainConditions(
				conditions.map((c) => ({ expression: parseCustom(c), relation: 'nonzero' as const })),
				parseCustom(answer)
			)
		).map((c) => c.text);

	it('ln(x) ≠ 0, la réponse dit x > 0 : « x ≠ 1 »', () => {
		expect(plain(['ln(x)'], 'ln(x)')).toEqual(['x ≠ 1']);
	});

	it('ln(x) ≠ 0, la réponse ne dit rien : « x > 0 et x ≠ 1 »', () => {
		expect(plain(['ln(x)'], '1')).toEqual(['x > 0', 'x ≠ 1']);
	});

	it('cos(x) ≠ 0 : famille périodique, gardée telle quelle', () => {
		expect(plain(['cos(x)'], '1')).toEqual(['cos(x) ≠ 0']);
	});
});

describe('conditions écrites au plus simple, 2ᵉ revue', () => {
	it('x² − 1 ≠ 0 : « x ≠ −1 et x ≠ 1 »', () => {
		const written = plainConditions(
			[{ expression: parseCustom('x^2-1'), relation: 'nonzero' }],
			parseCustom('1')
		);
		expect(describeConditions(written).map((c) => c.text)).toEqual(['x ≠ −1', 'x ≠ 1']);
	});

	it('4x² − 1 ≠ 0 : « x ≠ −1/2 et x ≠ 1/2 »', () => {
		const written = plainConditions(
			[{ expression: parseCustom('4x^2-1'), relation: 'nonzero' }],
			parseCustom('1')
		);
		expect(describeConditions(written).map((c) => c.text)).toEqual(['x ≠ −1/2', 'x ≠ 1/2']);
	});

	it('ln(x⁻²) − ln(x⁻²) → 0 : « x ≠ 0 »', () => {
		const found = domainChange(parseCustom('ln(x^(-2))-ln(x^(-2))'), parseCustom('0'));
		expect(found === null ? null : describeConditions(found).map((c) => c.text)).toEqual(['x ≠ 0']);
	});
});

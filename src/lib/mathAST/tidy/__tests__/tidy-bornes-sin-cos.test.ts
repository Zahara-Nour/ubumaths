/**
 * Une condition toujours vraie ne se dit pas (chantier `registre-reference`,
 * David, 2026-11-29) : sin et cos restent entre −1 et 1, donc `sin(x) + 2` est
 * strictement positif et `cos(x) − 3` ne s'annule pas. `tidy` simplifie alors
 * sans condition, comme il le fait déjà pour `x² + 1`. Une borne touchée
 * (`sin(x) + 1` vaut 0) ou un paramètre (`a·sin(x) + 2`) : la condition reste.
 */

import { describe, it, expect } from 'vitest';
import { tidy, tidyWithConditions, describeConditions } from '../index';
import { parseCustom } from '../../parser/custom';
import { toCustom } from '../../custom-generator';

function run(input: string) {
	const { result, conditions } = tidyWithConditions(parseCustom(input));
	return {
		result: toCustom(result),
		conditions: describeConditions(conditions).map((c) => c.text)
	};
}

const written = (s: string) => toCustom(parseCustom(s));
const tidied = (s: string) => toCustom(tidy(parseCustom(s)));

describe('sin et cos bornés : la condition toujours vraie est tue', () => {
	it.each([
		// strictement positif
		['ln(sin(x)+2)-ln(sin(x)+2)', '0'],
		['ln(2-cos(x))-ln(2-cos(x))', '0'],
		['ln(3+sin(x)*cos(x))-ln(3+sin(x)*cos(x))', '0'],
		['ln(2-cos(x)^2)-ln(2-cos(x)^2)', '0'],
		['ln(sin(a*x)+2)-ln(sin(a*x)+2)', '0'],
		['ln(sin(x)+1.5)-ln(sin(x)+1.5)', '0'],
		// ne s'annule pas (signe strict, positif ou négatif)
		['(sin(x)+2)/(sin(x)+2)', '1'],
		['(cos(x)-3)/(cos(x)-3)', '1'],
		['1/(sin(x)-2)-1/(sin(x)-2)', '0'],
		// positif ou nul : la borne peut être touchée
		['sqrt(1+cos(x))-sqrt(1+cos(x))', '0'],
		['sqrt(1-sin(x))-sqrt(1-sin(x))', '0']
	])('%s → %s, sans condition, et tidy le fait seul', (input, result) => {
		const got = run(input);
		expect(got.result).toBe(written(result));
		expect(got.conditions).toEqual([]);
		expect(tidied(input)).toBe(written(result));
	});

	it.each([
		// la borne est touchée : sin(x) + 1 vaut 0
		['ln(sin(x)+1)-ln(sin(x)+1)', '0', ['sin(x)+1 > 0']],
		['(sin(x)+1)/(sin(x)+1)', '1', ['sin(x)+1 ≠ 0']],
		['(cos(x)-1)/(cos(x)-1)', '1', ['cos(x)−1 ≠ 0']],
		// le signe change
		['(2sin(x)+1)/(2sin(x)+1)', '1', ['2sin(x)+1 ≠ 0']],
		['sqrt(sin(x))-sqrt(sin(x))', '0', ['sin(x) ≥ 0']],
		// la puissance impaire garde le signe : sin(x)³ + 1 vaut 0
		['ln(sin(x)^3+1)-ln(sin(x)^3+1)', '0', ['sin(x)^3+1 > 0']]
	])('%s → %s, la condition reste : %j', (input, result, conditions) => {
		const got = run(input);
		expect(got.result).toBe(written(result));
		expect(got.conditions).toEqual(conditions);
		// `tidy` seul garde l'écriture
		expect(tidied(input)).not.toBe(written(result));
	});

	it('un paramètre : la condition reste dite', () => {
		expect(run('ln(a*sin(x)+2)-ln(a*sin(x)+2)').conditions).toHaveLength(1);
		expect(run('ln(sin(x)+a)-ln(sin(x)+a)').conditions).toHaveLength(1);
	});

	it('une borne à 10⁻²⁰ de 0 n’est pas arrondie (revue : calcul exact, pas en flottants)', () => {
		for (const base of [
			'sin(x)+1-10^(-20)',
			'10^20*sin(x)+10^20-1',
			'sin(x)+0.99999999999999999999'
		]) {
			expect(run(`sqrt(${base})-sqrt(${base})`).conditions).toHaveLength(1);
		}
		// 0,1 + 0,2 + 0,7 vaut 1 exactement : la borne est 0, la racine est définie partout
		expect(run('sqrt(sin(x)+0.1+0.2+0.7)-sqrt(sin(x)+0.1+0.2+0.7)').conditions).toEqual([]);
		expect(run('ln(sin(x)+0.1+0.2+0.7)-ln(sin(x)+0.1+0.2+0.7)').conditions).toHaveLength(1);
	});

	it('une constante qui n’est pas un rationnel ne prouve rien (prudence)', () => {
		expect(run('ln(sin(x)+pi)-ln(sin(x)+pi)').conditions).toHaveLength(1);
	});

	it('sin² et |sin| se lisent', () => {
		expect(run('ln(2-abs(sin(x)))-ln(2-abs(sin(x)))').conditions).toEqual([]);
		expect(run('sqrt(1-sin(x)^2)-sqrt(1-sin(x)^2)').conditions).toEqual([]);
		expect(run('(sin(x)^2+1)/(sin(x)^2+1)')).toEqual({ result: '1', conditions: [] });
	});

	it('tan et les fonctions non bornées ne prouvent rien', () => {
		expect(run('ln(tan(x)+2)-ln(tan(x)+2)').conditions).toContain('tan(x)+2 > 0');
		expect(run('ln(x*sin(x)+2)-ln(x*sin(x)+2)').conditions).toHaveLength(1);
	});
});

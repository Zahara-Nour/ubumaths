/**
 * V222 : la parité de cos et sin est MONTRÉE avant l'IPP cyclique (décision
 * de David du 2026-12-06).
 *
 * `∫ eˣ cos(−2x) dx` enchaînait sur v′ = cos(2x) sans dire que
 * cos(−2x) = cos(2x) ; `∫ eˣ sin(−2x) dx` s'ouvrait sur « On sort le signe − »
 * alors qu'aucun moins n'était tapé devant. Désormais une première étape
 * réécrit la saisie (« cos est paire », « sin est impaire »), puis la suite
 * déroule comme si l'élève avait tapé la forme réécrite : pour le sinus,
 * « On sort le signe − » vient après, quand le moins est écrit.
 */

import { describe, expect, it } from 'vitest';
import { parseLatex } from '../../parser';
import { toLatex } from '../../latex-generator';
import type { RenderedStep } from '../../common/step-renderer-base';
import { generatePedagogicalIntegrationSteps, PedagogicalIntegrationRenderer } from '..';

// =============================================================================
// Décor
// =============================================================================

function run(latex: string, level: 'lycee' | 'superieur' = 'lycee') {
	const result = generatePedagogicalIntegrationSteps(parseLatex(latex), { level });
	const rendered = new PedagogicalIntegrationRenderer().renderAll(result.steps, {
		schoolLevel: level,
		verbosity: 'detailed'
	});
	return { result, rendered };
}

function flatten(steps: readonly RenderedStep[]): RenderedStep[] {
	return steps.flatMap((step) => [step, ...flatten(step.subSteps ?? [])]);
}

/** Règles des étapes, dans l'ordre, sous-étapes comprises */
function rules(latex: string): string[] {
	return flatten(run(latex).rendered).map((s) => s.rule);
}

// =============================================================================
// Tests
// =============================================================================

describe('V222 : parité montrée avant l’IPP cyclique', () => {
	it('∫ eˣ cos(−2x) dx : « cos est paire », puis l’IPP sur eˣ cos(2x)', () => {
		const { result, rendered } = run('e^x\\cos(-2x)');
		const parity = result.steps.find((s) => s.rule === 'apply-trig-parity');
		expect(parity && toLatex(parity.after)).toBe('\\exponentialE^x \\cos\\left( 2 x \\right)');
		const title = rendered.find((s) => s.rule === 'apply-trig-parity')?.title;
		expect(title).toBe(
			'La fonction cosinus est paire : $\\cos\\left( -2 x \\right) = \\cos\\left( 2 x \\right)$'
		);
		const order = rules('e^x\\cos(-2x)');
		expect(order.indexOf('apply-trig-parity')).toBeLessThan(order.indexOf('identify-parts'));
		expect(order).not.toContain('extract-constant');
	});

	it('∫ eˣ sin(−2x) dx : « sin est impaire », puis « On sort le signe − », puis l’IPP', () => {
		const { result, rendered } = run('e^x\\sin(-2x)');
		const parity = result.steps.find((s) => s.rule === 'apply-trig-parity');
		expect(parity && toLatex(parity.after)).toBe('-\\exponentialE^x \\sin\\left( 2 x \\right)');
		const title = rendered.find((s) => s.rule === 'apply-trig-parity')?.title;
		expect(title).toBe(
			'La fonction sinus est impaire : $\\sin\\left( -2 x \\right) = -\\sin\\left( 2 x \\right)$'
		);
		const order = rules('e^x\\sin(-2x)');
		const parityAt = order.indexOf('apply-trig-parity');
		const signAt = order.indexOf('extract-constant');
		expect(parityAt).toBe(1);
		expect(signAt).toBeGreaterThan(parityAt);
		expect(order.indexOf('identify-parts')).toBeGreaterThan(signAt);
		// « On sort le signe − » part de la forme réécrite, où le moins est écrit
		const sign = flatten(rendered).find((s) => s.rule === 'extract-constant');
		expect(sign?.title).toBe('On sort le signe $-$');
	});

	it('la ligne écrit l’intégrale réécrite, le moins entre parenthèses', () => {
		const line = run('e^x\\sin(-2x)').rendered.find((s) => s.rule === 'apply-trig-parity');
		expect(line?.expressionLatex).toContain(
			'& = \\int \\left( -\\exponentialE^x \\sin\\left( 2 x \\right) \\right)\\,dx'
		);
	});

	// Intégrale définie : on cherche d'abord une primitive, sans bornes, comme
	// les étapes de l'IPP qui suivent
	it('intégrale définie : l’étape de parité est là, dans la recherche de primitive', () => {
		const result = generatePedagogicalIntegrationSteps(parseLatex('e^x\\cos(-2x)'), {
			level: 'lycee',
			definite: { lower: parseLatex('0'), upper: parseLatex('1') }
		});
		const line = flatten(
			new PedagogicalIntegrationRenderer().renderAll(result.steps, {
				schoolLevel: 'lycee',
				verbosity: 'detailed'
			})
		).find((s) => s.rule === 'apply-trig-parity');
		expect(line?.expressionLatex).toContain(
			'& = \\int \\exponentialE^x \\cos\\left( 2 x \\right)\\,dx'
		);
	});

	it('pente fractionnaire écrite comme tapée : sin(−x/2) = −sin(x/2), jamais ½x', () => {
		const title = run('e^{-x}\\sin(-\\frac{x}{2})').rendered.find(
			(s) => s.rule === 'apply-trig-parity'
		)?.title;
		expect(title).toContain('-\\sin\\left( \\dfrac{x}{2} \\right)');
	});

	it('primitives inchangées', () => {
		expect(toLatex(run('e^x\\cos(-2x)').result.antiderivative)).toBe(
			'\\dfrac{1}{5} \\left( 2 \\sin\\left( 2 x \\right) + \\cos\\left( 2 x \\right) \\right) \\exponentialE^x'
		);
		expect(toLatex(run('e^x\\sin(-2x)').result.antiderivative)).toBe(
			'-\\dfrac{1}{5} \\left( \\sin\\left( 2 x \\right) - 2 \\cos\\left( 2 x \\right) \\right) \\exponentialE^x'
		);
	});

	it('témoins : ni eˣ cos(2x) ni −eˣ sin x n’ont d’étape de parité', () => {
		expect(rules('e^x\\cos(2x)')).not.toContain('apply-trig-parity');
		expect(rules('-e^x\\sin x')).not.toContain('apply-trig-parity');
	});
});

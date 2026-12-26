/**
 * `.intégrer`, `.taylor` (et `.dériver` en degrés) : l'Atelier montre la réponse
 * du registre (chantier `registre-reference`, D1, R5).
 *
 * Par ligne : les deux outils répondent ou refusent ensemble ; la ligne
 * affichée par l'Atelier est la réponse du registre (`answer`), aux espaces
 * près ; un refus « Le résultat dépend de a » est le même message des deux
 * côtés (N1 — David, 2026-11-29).
 * Lignes : les `.intégrer` et `.taylor` des tests de l'Atelier, relevées le
 * 2026-11-29, et les lignes de la phase 0 (degrés, décimaux, paramètre).
 */

import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { resolveCommand } from '../commands';
import { Atelier } from '../atelier.svelte';
import { runInput } from '#lib/conduite/line.ts';
import { displayUnitsInLatex } from '#lib/mathAST/units/display.ts';
import { degreeSignWritten } from '#lib/mathAST/cli/core/degrees.ts';
import type { RenderedStep } from '#lib/mathAST/common/step-renderer-base.ts';

const LINES: readonly string[] = [
	'.intégrer cos(60°)*x',
	'.intégrer x*sin(30°) de 0 à 2',
	'.intégrer cos(20°)*x',
	'.dériver cos(20°)*x',
	'.dériver cos(60°)*x',
	'.intégrer cos(x) de 0 à 90°',
	'.intégrer cos(x°)',
	'.dériver sin(x°)',
	'.intégrer 0,5x',
	'.intégrer 0.5x',
	'.intégrer e^(a x) de 0 à 1',
	'.taylor cos(60°)*x 2',
	'.taylor cos(20°)*e^x 2',
	'.intégrer x*e^x',
	'.intégrer x^2 de 0 à 1',
	'.intégrer 2·x',
	'.intégrer (1/2)x',
	'.intégrer t^2 pour t',
	'.intégrer a x',
	'.intégrer x de 0 à 0,5',
	'.intégrer sin(x°) de 0 à 90',
	'.intégrer cos(x) de 0° à 180°',
	'.intégrer sin(20°) de 0 à 1',
	'.taylor sin(x°) 2',
	'.taylor 0,5x^2 2',
	'.dériver cos(x°)^2',
	'.intégrer (2x+1)^3',
	'.intégrer (2x+2)/(x^2+2x+3)',
	'.intégrer (a x + 1)^2 de 0 à 1',
	'.intégrer (x-1)^a de 0 à 2',
	'.intégrer (x-a)^(-1) de 0 à 1',
	'.intégrer (x-a)^{1/2} de 1 à 2',
	'.intégrer )(',
	'.intégrer -(x+1)^3',
	'.intégrer -0,6x+1,2',
	'.intégrer -\\cos x',
	'.intégrer -\\frac{1}{x+1}',
	'.intégrer -e^x',
	'.intégrer -e^x de 0 à 1',
	'.intégrer -e^{-x}',
	'.intégrer 0,2x+1 de 0 à 2',
	'.intégrer 0,2x^3-0,6x',
	'.intégrer 0,3x^2',
	'.intégrer 0,5a x de 0 à 1',
	'.intégrer 0,5e^x de 0 à 1',
	'.intégrer 0,5x de 0 à 1',
	'.intégrer 0,5x de 0 à 2',
	'.intégrer 0,5x de 0 à π',
	'.intégrer 0,5x^2 de 0 à 1',
	'.intégrer 0,5x^2-1,5x',
	'.intégrer 0,6x+1,2',
	'.intégrer 0.5x de 0 à 1',
	'.intégrer 1 de a a b',
	'.intégrer 1.5x',
	'.intégrer 1/(a x)',
	'.intégrer 1/(a x) de -1 à 1',
	'.intégrer 1/(a x) de 1 à 2',
	'.intégrer 1/(a^2-x^2) de 0 à 1',
	'.intégrer 1/(x+a^2) de 1 à 2',
	'.intégrer 1/(x-a) de 0 à 1',
	'.intégrer 1/(x^2+a^2)',
	'.intégrer 1/(x^2+a^2) de -1 à 1',
	'.intégrer 1/(x^2+a^2) de 1 à 2',
	'.intégrer 1/(x^2+a^2+1)',
	'.intégrer 1/(x^2+a^2+1) de 0 à 1',
	'.intégrer 1/(x^2-2)',
	'.intégrer 1/(x^2-a) de 0 à 1',
	'.intégrer 1/\\sin(x-a) de 1 à 2',
	'.intégrer 1/t de -1 à 1',
	'.intégrer 1/x -1 1',
	'.intégrer 1/x 1 2',
	'.intégrer 1/x de -1 à 1',
	'.intégrer 1/x de -1 à 1/2',
	'.intégrer 1/x de 1 à 2',
	'.intégrer 1/x de 1 à a',
	'.intégrer 1/x de a à 2',
	'.intégrer 1/x^2 de 1 à a',
	'.intégrer 2(x-a)^(-2) de 0 à 1',
	'.intégrer 2\\sin(x-a) de 0 à 1',
	'.intégrer 2e^{2x}',
	'.intégrer 2x 0 3',
	'.intégrer 2xe^{x^2}',
	'.intégrer 3 2 x',
	'.intégrer 3(x+1)^2',
	'.intégrer 3/(a x) de 1 à 2',
	'.intégrer 3\\ln(a x) de 1 à 2',
	'.intégrer 3e^x',
	'.intégrer 3t^2 pour t',
	'.intégrer 3x^2',
	'.intégrer 3x^2 de 0 a a',
	'.intégrer 3x^2+2x',
	'.intégrer 3x^2/(x^3-2) de 1 à 2',
	'.intégrer 3x^a de 1 à 2',
	'.intégrer 5\\cos(x)',
	'.intégrer A de 0 à 1',
	'.intégrer EXPR de A à B',
	'.intégrer \\arcsin(x-a) de 0 à 1',
	'.intégrer \\cos(3x+1)',
	'.intégrer \\cos(a x)',
	'.intégrer \\cos(a x) de 0 à 1',
	'.intégrer \\dfrac{x}{\\ln(a)} de 0 à 1',
	'.intégrer \\dfrac{x}{\\sqrt{1-a}} de 0 à 1',
	'.intégrer \\dfrac{x}{\\sqrt{a}} de 0 à 1',
	'.intégrer \\frac1x de -0.5 à 1',
	'.intégrer \\frac1x de -1 à 1',
	'.intégrer \\frac1x de 0 à 1',
	'.intégrer \\frac1x de 1 à -1',
	'.intégrer \\frac1x de 1 à 2',
	'.intégrer \\frac3x',
	'.intégrer \\frac{-1}{x}',
	'.intégrer \\frac{-2}{x}',
	'.intégrer \\frac{1}{(2x-1)(x+1)}',
	'.intégrer \\frac{1}{2x+1}',
	'.intégrer \\frac{1}{4x^2-1}',
	'.intégrer \\frac{1}{x(x-1)} de 2 à 3',
	'.intégrer \\frac{1}{x-2} de 1 à 3',
	'.intégrer \\frac{1}{x^2-1}',
	'.intégrer \\frac{1}{x^2}',
	'.intégrer \\frac{2x}{x^2+1}',
	'.intégrer \\frac{3}{2x^2+x-1}',
	'.intégrer \\frac{x}{x^2+1}',
	'.intégrer \\ln(1-a) x de 0 à 1',
	'.intégrer \\ln(a x) de 1 à 2',
	'.intégrer \\ln(a) x',
	'.intégrer \\ln(a) x de 0 à 1',
	'.intégrer \\ln(a+2) x de 0 à 1',
	'.intégrer \\ln(a-1) x de 0 à 1',
	'.intégrer \\ln(a^2) x de 0 à 1',
	'.intégrer \\ln(a^2+1) x de 0 à 1',
	'.intégrer \\ln(x)',
	'.intégrer \\ln(x) de 0 à 1',
	'.intégrer \\ln(x) de 1 à e',
	'.intégrer \\ln(x+a^2) de 1 à 2',
	'.intégrer \\ln(x-a) de 1 à 2',
	'.intégrer \\log(a) x de 0 à 1',
	'.intégrer \\log(x-a) de 1 à 2',
	'.intégrer \\log_2(a) x de 0 à 1',
	'.intégrer \\sin(2x)',
	'.intégrer \\sqrt[3]{a} x de 0 à 1',
	'.intégrer \\sqrt[4]{a} x de 0 à 1',
	'.intégrer \\sqrt{3+a} x de 0 à 1',
	'.intégrer \\sqrt{3-a} x de 0 à 1',
	'.intégrer \\sqrt{a x} de 0 à 1',
	'.intégrer \\sqrt{a+3} x de 0 à 1',
	'.intégrer \\sqrt{a-1} x de 0 à 1',
	'.intégrer \\sqrt{a^2+1} x de 0 à 1',
	'.intégrer \\sqrt{a^3-a} x de 0 à 1',
	'.intégrer \\sqrt{a} x',
	'.intégrer \\sqrt{a} x de 0 à 1',
	'.intégrer \\sqrt{a}\\ln(a) x de 0 à 1',
	'.intégrer \\sqrt{x+a}',
	'.intégrer \\sqrt{x-a} de 1 à 2',
	'.intégrer \\tan x de 0 à 2',
	'.intégrer \\tan(x-a) de 0 à 1',
	'.intégrer a e^{x} de 0 à 1',
	'.intégrer a t pour t',
	'.intégrer a x 0 2',
	'.intégrer a x^2 + b de 0 à 2',
	'.intégrer a*t^2 de 0 à 1 pour t',
	'.intégrer a*t^2 pour t de 0 à 1',
	'.intégrer a/x de 1 à 2',
	'.intégrer de',
	'.intégrer e^(x^2)',
	'.intégrer e^x de 0 à a',
	'.intégrer e^x\\sin(x)',
	'.intégrer e^{(a-1)x}',
	'.intégrer e^{(a^2+1)x}',
	'.intégrer e^{-x}',
	'.intégrer e^{2a x}',
	'.intégrer e^{2x}',
	'.intégrer e^{2x} de 0 à 1',
	'.intégrer e^{\\sqrt{a} x}',
	'.intégrer e^{\\sqrt{a} x} de 0 à 1',
	'.intégrer e^{a x}',
	'.intégrer e^{a x} de 0 à 1',
	'.intégrer exp(2x)',
	'.intégrer ln x',
	'.intégrer ln x de 1 à 2',
	'.intégrer p de 0 à 2',
	'.intégrer q de 0 à 2',
	'.intégrer sqrt(x) de 0 à 1/4',
	'.intégrer t',
	'.intégrer t^2 0 1',
	'.intégrer t^2 ; t 0 1',
	'.intégrer t^2 de 0 à a pour t',
	'.intégrer tan(x) 0 1',
	'.intégrer tan(x) 0 3',
	'.intégrer tan(x) de 0 à \\pi',
	'.intégrer x 3 a',
	'.intégrer x a b',
	'.intégrer x de 0 1',
	'.intégrer x de 0 à 0.5',
	'.intégrer x de 0 à 1',
	'.intégrer x de 1 à b',
	'.intégrer x de 3 a a',
	'.intégrer x de 3 à a',
	'.intégrer x+1/2',
	'.intégrer x/(x^2+a^2) de 1 à 2',
	'.intégrer x\\ln(x)',
	'.intégrer x^(1/3) de -8 a 1',
	'.intégrer x^2',
	'.intégrer x^2 + 3 a',
	'.intégrer x^2 0 1',
	'.intégrer x^2 0 a',
	'.intégrer x^2 de 0 a a',
	'.intégrer x^2 de 0 à a',
	'.intégrer x^2 y',
	'.intégrer x^2 y ; y',
	'.intégrer x^2+0,5',
	'.intégrer x^2/3',
	'.intégrer x^2e^x',
	'.intégrer x^3+1',
	'.intégrer x^a',
	'.intégrer x^a de 0 à 1',
	'.intégrer x^a de 1 à 2',
	'.intégrer x^{a-1}',
	'.intégrer x_1 de 0 à 1',
	'.intégrer xe^x',
	'.intégrer xe^x de 0 à 1',
	'.intégrer xe^{2x}',
	'.intégrer xe^{x^2}',
	'.intégrer |x-a|^(-1) de 0 à 1',
	'.taylor 2 x 3',
	'.taylor 2 x ordre 3',
	'.taylor 3a x^2 2',
	'.taylor 3e^x 2',
	'.taylor a x^2 1',
	'.taylor a x^2 2',
	'.taylor a*x^2 2',
	'.taylor cos(x) 1',
	'.taylor cos(x) 4',
	'.taylor e^(-x) 2',
	'.taylor e^(0.5x) ordre 2',
	'.taylor e^t 2 ; t',
	'.taylor e^t ; t 2',
	'.taylor e^t ordre 2 pour t',
	'.taylor e^t pour t ordre 2',
	'.taylor e^x 0',
	'.taylor e^x 19',
	'.taylor e^x 20',
	'.taylor e^x 3',
	'.taylor e^x 3 0',
	'.taylor e^x 3 1',
	'.taylor e^x 4',
	'.taylor e^x en 1 ordre 3',
	'.taylor e^x ordre 3 en 0,5',
	'.taylor e^x ordre 3 en 1',
	'.taylor e^x ordre 3 en \\pi',
	'.taylor e^{2x} 2',
	'.taylor exp(t) 4',
	'.taylor exp(t) 4 ; t',
	'.taylor exp(x) 3',
	'.taylor ln x ordre 3',
	'.taylor ln(x) 2 1',
	'.taylor sin(a x) 2',
	'.taylor sin(x) 5',
	'.taylor sin(x) 5 0',
	'.taylor sin(x) ordre',
	'.taylor sin(x) ordre 3 en 0,5',
	'.taylor sin(x) ordre 5',
	'.taylor sin(x) ordre 5 en 0'
];

/** La réponse du registre telle que l'Atelier l'écrit (unités lisibles, degré en exposant). */
function asShown(answer: string): string {
	return degreeSignWritten(displayUnitsInLatex(answer));
}

// V341 : l'Atelier groupe les chiffres, le registre non
const ungrouped = (s: string): string => s.replace(/(?<=\d)(?:\\,|\u202f)(?=\d)/g, '');

function flat(latex: string | undefined): string {
	return (latex ?? '').replace(/\s+/g, '');
}

/** Toutes les étapes, sous-étapes comprises. */
function allSteps(steps: readonly RenderedStep[] | undefined): RenderedStep[] {
	return (steps ?? []).flatMap((step) => [step, ...allSteps(step.subSteps)]);
}

/** Ce que l'élève lit d'une étape : titre, LaTeX, explication. */
function stepTexts(step: RenderedStep): string[] {
	return [step.title, step.expressionLatex ?? '', step.explanation ?? ''];
}

/**
 * Une réponse qui garde un angle en degrés (`cos(20°)`) : ses étapes et leur
 * résumé l'écrivent aussi, de bout en bout — jamais `π` à sa place (`cos(π/9)`).
 */
function expectStepsInDegrees(shown: ReturnType<typeof runInput>): void {
	if (shown.kind !== 'commande' || !(shown.latex ?? '').includes('^{\\circ}')) return;
	const steps = [...allSteps(shown.steps), ...allSteps(shown.summary)];
	for (const text of steps.flatMap(stepTexts)) expect(text).not.toContain('\\pi');
}

describe('.intégrer, .taylor : l’Atelier montre la réponse du registre', () => {
	it.each(LINES)('%s', (typed) => {
		// La ligne est tapée par un humain : le registre la reçoit par sa porte (ADR 0046)
		const registre = new WebReplEngine().executeTyped(resolveCommand(typed));
		const shown = runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, typed);
		const answered = registre.success && registre.answer !== undefined;
		if (shown.kind !== 'commande') {
			expect(answered, 'le registre répond, l’Atelier refuse').toBe(false);
			if (shown.kind === 'refus' && shown.message.startsWith('Le résultat dépend de')) {
				expect(registre.error?.message).toBe(shown.message);
			}
			return;
		}
		expect(answered, 'l’Atelier répond, le registre non').toBe(true);
		expect(ungrouped(flat(shown.latex))).toBe(flat(asShown(registre.answer ?? '')));
		expectStepsInDegrees(shown);
	});
});

describe('un angle gardé en degrés : les étapes l’écrivent comme la réponse', () => {
	it.each([
		['.dériver cos(20°)*x', '\\cos\\left(20{}^{\\circ}\\right)'],
		['.intégrer cos(20°)*x', '\\cos\\left(20{}^{\\circ}\\right)x^2'],
		['.intégrer sin(20°) de 0 à 1', '\\sin\\left(20{}^{\\circ}\\right)']
	])('%s', (typed, lastWritten) => {
		const shown = runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, typed);
		if (shown.kind !== 'commande') throw new Error(`attendu une réponse : ${shown.kind}`);
		const steps = allSteps(shown.steps);
		expect(steps.length).toBeGreaterThan(0);
		expectStepsInDegrees(shown);
		// La dernière étape conclut sur l'angle tapé, comme la réponse
		const last = shown.steps?.at(-1);
		expect(flat(last?.expressionLatex)).toContain(lastWritten);
	});
});

// =============================================================================
// Valeurs attendues, écrites en dur (revue de la PR) : la garde ci-dessus compare
// l'Atelier au registre, celle-ci compare les deux à la réponse voulue
// =============================================================================

/** Un refus attendu : son message. */
interface Refusal {
	readonly refus: string;
}

const DEPENDS_ON_A = "Le résultat dépend de a : donne-lui une valeur (a = 2) pour l'étudier.";

/** Ligne tapée → réponse affichée (LaTeX de l'écran, espaces ignorés) ou refus. */
const EXPECTED: readonly (readonly [string, string | Refusal])[] = [
	// Les 8 comportements du corpus (integrer-11 à 17, taylor-07)
	['.intégrer 0,5x de 0 à 1', '0{,}25'],
	['.intégrer e^(a x) de 0 à 1', '\\dfrac{\\exponentialE^a - 1}{a} \\quad (a \\neq 0)'],
	['.intégrer 1/x de 1 à a', { refus: DEPENDS_ON_A }],
	['.intégrer cos(60°)*x', '\\dfrac{1}{4} x^2 + C'],
	['.intégrer cos(20°)*x', '\\dfrac{1}{2} x^2 \\cos\\left( 20{}^{\\circ} \\right) + C'],
	['.intégrer cos(x) de 0 à 90°', '1'],
	['.intégrer cos(x°)', '\\dfrac{180 \\sin\\left( \\dfrac{1}{180} \\pi x \\right)}{\\pi} + C'],
	['.taylor cos(60°)*x 2', '\\dfrac{1}{2} x'],
	// Variable comptée en degrés ET borne en degrés : refus (revue de la PR)
	[
		'.intégrer sin(x°) de 0 à 90°',
		{ refus: 'x est déjà compté en degrés : écris la borne sans °, de 0 à 90.' }
	],
	[
		'.intégrer cos(x°) de 0 à 90°',
		{ refus: 'x est déjà compté en degrés : écris la borne sans °, de 0 à 90.' }
	],
	[
		'.intégrer cos(t°) de 0 à 90° pour t',
		{ refus: 't est déjà compté en degrés : écris la borne sans °, de 0 à 90.' }
	],
	// … ses deux voisines répondent
	['.intégrer sin(x°) de 0 à 90', '\\dfrac{180}{\\pi}'],
	['.intégrer cos(x) de 0 à 90°', '1']
];

/** La réponse du registre (par sa porte) ou de l'Atelier, réduite à ce qui se compare. */
function outcome(result: { latex?: string } | Refusal): string {
	return 'refus' in result ? `refus : ${result.refus}` : flat(result.latex);
}

function expectedOutcome(expected: string | Refusal): string {
	return typeof expected === 'string' ? flat(expected) : `refus : ${expected.refus}`;
}

describe('valeurs attendues : registre et Atelier', () => {
	it.each(EXPECTED)('%s', (typed, expected) => {
		const registre = new WebReplEngine().executeTyped(resolveCommand(typed));
		const fromRegistre: { latex?: string } | Refusal = registre.success
			? { latex: asShown(registre.answer ?? '') }
			: { refus: registre.error?.message ?? '' };
		expect(outcome(fromRegistre), 'registre').toBe(expectedOutcome(expected));

		const shown = runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, typed);
		const fromAtelier: { latex?: string } | Refusal =
			shown.kind === 'commande'
				? { latex: shown.latex }
				: { refus: shown.kind === 'refus' ? shown.message : shown.kind };
		expect(outcome(fromAtelier), 'Atelier').toBe(expectedOutcome(expected));
	});
});

describe('valeurs attendues : Atelier rempli', () => {
	it.each([
		[['f(x) = a x^2'], '.intégrer f de 0 à 1', '\\dfrac{a}{3}'],
		[['a = 2'], '.intégrer 1/x de 1 à a', '\\ln\\left( 2 \\right)'],
		[['f(x) = 1/x'], '.intégrer f de 1 à a', { refus: DEPENDS_ON_A }]
	] as const)('%s puis %s', (definitions, typed, expected) => {
		const session = { atelier: new Atelier(), engine: new WebReplEngine() };
		for (const definition of definitions) runInput(session, definition);
		const shown = runInput(session, typed);
		const got: { latex?: string } | Refusal =
			shown.kind === 'commande'
				? { latex: shown.latex }
				: { refus: shown.kind === 'refus' ? shown.message : shown.kind };
		expect(outcome(got)).toBe(expectedOutcome(expected));
	});
});

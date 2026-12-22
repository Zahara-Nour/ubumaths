/**
 * Retrait de `simplify()` (chantier `fusion-moteurs`, § 3.13 à 3.15) :
 * `.simplifier` ne passe plus par le moteur de calcul. Ce que l'Atelier montre
 * ne change pas — la réponse de la ligne et le bouton « Simplifier pour … »
 * (libellé et réponse) sont figés ici, relevés avant le retrait — ; les
 * étapes peuvent s'ajouter, c'est le but : les boutons que seul le moteur de
 * calcul fabriquait (sans étapes) sortent maintenant du moteur pédagogique,
 * avec leurs étapes (ADR 0007).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';

// =============================================================================
// Types
// =============================================================================

interface ButtonCase {
	readonly typed: string;
	readonly latex: string;
	readonly button: { readonly label: string; readonly latex: string } | null;
}

interface NumberCase {
	readonly typed: string;
	readonly latex: string;
	/** Des étapes aujourd'hui : il en faut encore. */
	readonly withSteps: boolean;
}

// =============================================================================
// Constantes
// =============================================================================

/** 53 cas de lycée « simplifier sous condition » (§ 3.15), relevés le 2026-12-13. */
const BUTTON_CASES: readonly ButtonCase[] = [
	{
		typed: '(x^2-4)/(x-2)',
		latex: '\\dfrac{x^2 - 4}{x - 2}',
		button: { label: 'Simplifier pour x ≠ 2', latex: 'x + 2\\text{,}\\quad\\text{pour }x \\neq 2' }
	},
	{
		typed: '(x^2-9)/(x+3)',
		latex: '\\dfrac{x^2 - 9}{x + 3}',
		button: {
			label: 'Simplifier pour x ≠ −3',
			latex: 'x - 3\\text{,}\\quad\\text{pour }x \\neq -3'
		}
	},
	{
		typed: '(x^2-2)/(x-sqrt(2))',
		latex: '\\dfrac{x^2 - 2}{x - \\sqrt{2}}',
		button: {
			label: 'Simplifier pour x ≠ √2',
			latex: 'x + \\sqrt{2}\\text{,}\\quad\\text{pour }x \\neq \\sqrt{2}'
		}
	},
	{
		typed: '(x^2-3)/(x+sqrt(3))',
		latex: '\\dfrac{x^2 - 3}{x + \\sqrt{3}}',
		button: {
			label: 'Simplifier pour x ≠ −√3',
			latex: 'x - \\sqrt{3}\\text{,}\\quad\\text{pour }x \\neq -\\sqrt{3}'
		}
	},
	{
		typed: '(x^2-5)/(x-sqrt(5))',
		latex: '\\dfrac{x^2 - 5}{x - \\sqrt{5}}',
		button: {
			label: 'Simplifier pour x ≠ √5',
			latex: 'x + \\sqrt{5}\\text{,}\\quad\\text{pour }x \\neq \\sqrt{5}'
		}
	},
	{
		typed: '(4x^2-1)/(2x+1)',
		latex: '\\dfrac{4 x^2 - 1}{2 x + 1}',
		button: {
			label: 'Simplifier pour x ≠ −1/2',
			latex: '2 x - 1\\text{,}\\quad\\text{pour }x \\neq -\\dfrac{1}{2}'
		}
	},
	{
		typed: '(x^2-2x+1)/(x-1)',
		latex: '\\dfrac{x^2 - 2 x + 1}{x - 1}',
		button: { label: 'Simplifier pour x ≠ 1', latex: 'x - 1\\text{,}\\quad\\text{pour }x \\neq 1' }
	},
	{
		typed: '(x^3-1)/(x-1)',
		latex: '\\dfrac{x^3 - 1}{x - 1}',
		button: {
			label: 'Simplifier pour x ≠ 1',
			latex: 'x^2 + x + 1\\text{,}\\quad\\text{pour }x \\neq 1'
		}
	},
	{
		typed: '(x^3-8)/(x-2)',
		latex: '\\dfrac{x^3 - 8}{x - 2}',
		button: {
			label: 'Simplifier pour x ≠ 2',
			latex: 'x^2 + 2 x + 4\\text{,}\\quad\\text{pour }x \\neq 2'
		}
	},
	{
		typed: '(x^2+x)/x',
		latex: '\\dfrac{x^2 + x}{x}',
		button: { label: 'Simplifier pour x ≠ 0', latex: 'x + 1\\text{,}\\quad\\text{pour }x \\neq 0' }
	},
	{
		typed: '(x^2+3x+2)/(x+1)',
		latex: '\\dfrac{x^2 + 3 x + 2}{x + 1}',
		button: {
			label: 'Simplifier pour x ≠ −1',
			latex: 'x + 2\\text{,}\\quad\\text{pour }x \\neq -1'
		}
	},
	{
		typed: '(x^2-1)/(x^2+x)',
		latex: '\\dfrac{x^2 - 1}{x^2 + x}',
		button: {
			label: 'Simplifier pour x ≠ −1 et x ≠ 0',
			latex: '\\dfrac{x - 1}{x}\\text{,}\\quad\\text{pour }x \\neq -1\\text{ et }x \\neq 0'
		}
	},
	{
		typed: '(2x-6)/(x^2-9)',
		latex: '\\dfrac{2 x - 6}{x^2 - 9}',
		button: {
			label: 'Simplifier pour x ≠ −3 et x ≠ 3',
			latex: '\\dfrac{2}{x + 3}\\text{,}\\quad\\text{pour }x \\neq -3\\text{ et }x \\neq 3'
		}
	},
	{
		typed: '(x^2-x-6)/(x-3)',
		latex: '\\dfrac{x^2 - x - 6}{x - 3}',
		button: { label: 'Simplifier pour x ≠ 3', latex: 'x + 2\\text{,}\\quad\\text{pour }x \\neq 3' }
	},
	{
		typed: '(x^4-1)/(x^2-1)',
		latex: '\\dfrac{x^4 - 1}{x^2 - 1}',
		button: {
			label: 'Simplifier pour x ≠ −1 et x ≠ 1',
			latex: 'x^2 + 1\\text{,}\\quad\\text{pour }x \\neq -1\\text{ et }x \\neq 1'
		}
	},
	{
		typed: '(x^2-1)/(1-x)',
		latex: '\\dfrac{x^2 - 1}{1 - x}',
		button: { label: 'Simplifier pour x ≠ 1', latex: '-x - 1\\text{,}\\quad\\text{pour }x \\neq 1' }
	},
	{
		typed: 'x/sqrt(x)',
		latex: '\\dfrac{x}{\\sqrt{x}}',
		button: { label: 'Simplifier pour x > 0', latex: '\\sqrt{x}\\text{,}\\quad\\text{pour }x > 0' }
	},
	{
		typed: 'x^2/sqrt(x)',
		latex: '\\dfrac{x^2}{\\sqrt{x}}',
		button: {
			label: 'Simplifier pour x > 0',
			latex: 'x \\sqrt{x}\\text{,}\\quad\\text{pour }x > 0'
		}
	},
	{ typed: 'sqrt(x)/x', latex: '\\dfrac{\\sqrt{x}}{x}', button: null },
	{ typed: '(x-1)/(sqrt(x)-1)', latex: '\\dfrac{x - 1}{\\sqrt{x} - 1}', button: null },
	{ typed: '(x-4)/(sqrt(x)-2)', latex: '\\dfrac{x - 4}{\\sqrt{x} - 2}', button: null },
	{ typed: '(sqrt(x)-1)/(x-1)', latex: '\\dfrac{\\sqrt{x} - 1}{x - 1}', button: null },
	{ typed: 'sqrt(x^2)', latex: '\\left| x \\right|', button: null },
	{
		typed: 'sqrt(x)^2',
		latex: '\\sqrt{x}^2',
		button: { label: 'Simplifier pour x ≥ 0', latex: 'x\\text{,}\\quad\\text{pour }x \\geq 0' }
	},
	{
		typed: 'sqrt(x)*sqrt(x)',
		latex: '\\sqrt{x}^2',
		button: { label: 'Simplifier pour x ≥ 0', latex: 'x\\text{,}\\quad\\text{pour }x \\geq 0' }
	},
	// Gagné : la ligne finit sur x/√x, dont le moteur pédagogique sait maintenant
	// le bouton (avant : aucun, le moteur de calcul n'était appelé que sans étape)
	{
		typed: 'x*sqrt(1/x)',
		latex: '\\dfrac{x}{\\sqrt{x}}',
		button: { label: 'Simplifier pour x > 0', latex: '\\sqrt{x}\\text{,}\\quad\\text{pour }x > 0' }
	},
	{ typed: 'sqrt(4x^2)', latex: '\\sqrt{4 x^2}', button: null },
	{ typed: '(sqrt(x+1)-1)/x', latex: '\\dfrac{\\sqrt{x + 1} - 1}{x}', button: null },
	{
		typed: 'ln(x^2)',
		latex: '\\ln\\left( x^2 \\right)',
		button: {
			label: 'Simplifier pour x > 0',
			latex: '2 \\ln\\left( x \\right)\\text{,}\\quad\\text{pour }x > 0'
		}
	},
	{
		typed: 'ln(xy)',
		latex: '\\ln\\left( x y \\right)',
		button: {
			label: 'Simplifier pour x > 0 et y > 0',
			latex:
				'\\ln\\left( x \\right) + \\ln\\left( y \\right)\\text{,}\\quad\\text{pour }x > 0\\text{ et }y > 0'
		}
	},
	{
		typed: 'ln(x/y)',
		latex: '\\ln\\left( \\dfrac{x}{y} \\right)',
		button: {
			label: 'Simplifier pour x > 0 et y > 0',
			latex:
				'\\ln\\left( x \\right) - \\ln\\left( y \\right)\\text{,}\\quad\\text{pour }x > 0\\text{ et }y > 0'
		}
	},
	{ typed: 'ln(e^x)', latex: 'x', button: null },
	{
		typed: 'e^(ln(x))',
		latex: '\\exponentialE^{\\ln\\left( x \\right)}',
		button: { label: 'Simplifier pour x > 0', latex: 'x\\text{,}\\quad\\text{pour }x > 0' }
	},
	{
		typed: 'ln(x)-ln(x)',
		latex: '\\ln\\left( x \\right) - \\ln\\left( x \\right)',
		button: { label: 'Simplifier pour x > 0', latex: '0\\text{,}\\quad\\text{pour }x > 0' }
	},
	{
		typed: '2ln(x)-ln(x^2)',
		latex: '2 \\ln\\left( x \\right) - 2 \\ln\\left( x \\right)',
		button: { label: 'Simplifier pour x > 0', latex: '0\\text{,}\\quad\\text{pour }x > 0' }
	},
	{ typed: 'ln(sqrt(x))', latex: '\\ln\\left( \\sqrt{x} \\right)', button: null },
	{
		typed: 'exp(2ln(x))',
		latex: '\\exp\\left( 2 \\ln\\left( x \\right) \\right)',
		button: { label: 'Simplifier pour x > 0', latex: 'x^2\\text{,}\\quad\\text{pour }x > 0' }
	},
	{
		typed: 'ln(x^3)/ln(x)',
		latex: '\\dfrac{3 \\ln\\left( x \\right)}{\\ln\\left( x \\right)}',
		button: {
			label: 'Simplifier pour x > 0 et x ≠ 1',
			latex: '3\\text{,}\\quad\\text{pour }x > 0\\text{ et }x \\neq 1'
		}
	},
	{ typed: 'abs(x)/x', latex: '\\dfrac{\\left| x \\right|}{x}', button: null },
	{ typed: 'abs(x-1)/(x-1)', latex: '\\dfrac{\\left| x - 1 \\right|}{x - 1}', button: null },
	{
		typed: 'x/x',
		latex: '\\dfrac{x}{x}',
		button: { label: 'Simplifier pour x ≠ 0', latex: '1\\text{,}\\quad\\text{pour }x \\neq 0' }
	},
	{
		typed: '(x-1)/(x-1)',
		latex: '\\dfrac{x - 1}{x - 1}',
		button: { label: 'Simplifier pour x ≠ 1', latex: '1\\text{,}\\quad\\text{pour }x \\neq 1' }
	},
	{
		typed: 'cos(x)/cos(x)',
		latex: '\\dfrac{\\cos\\left( x \\right)}{\\cos\\left( x \\right)}',
		button: {
			label: 'Simplifier pour cos(x) ≠ 0',
			latex: '1\\text{,}\\quad\\text{pour }\\cos\\left( x \\right) \\neq 0'
		}
	},
	{
		typed: 'sin(x)/tan(x)',
		latex: '\\dfrac{\\sin\\left( x \\right)}{\\tan\\left( x \\right)}',
		button: null
	},
	{
		typed: 'tan(x)*cos(x)',
		latex: '\\cos\\left( x \\right) \\tan\\left( x \\right)',
		button: null
	},
	{
		typed: '(x+1)^2/(x+1)',
		latex: '\\dfrac{\\left( x + 1 \\right)^2}{x + 1}',
		button: {
			label: 'Simplifier pour x ≠ −1',
			latex: 'x + 1\\text{,}\\quad\\text{pour }x \\neq -1'
		}
	},
	{
		typed: '((x+1)/(x-1))/((x+1)/(x+2))',
		latex: '\\dfrac{\\dfrac{x + 1}{x - 1}}{\\dfrac{x + 1}{x + 2}}',
		button: {
			label: 'Simplifier pour {x+1}/{x+2} ≠ 0',
			latex: '\\dfrac{x + 2}{x - 1}\\text{,}\\quad\\text{pour }\\dfrac{x + 1}{x + 2} \\neq 0'
		}
	},
	{
		typed: '1/(1/x)',
		latex: '\\dfrac{1}{\\dfrac{1}{x}}',
		button: { label: 'Simplifier pour x ≠ 0', latex: 'x\\text{,}\\quad\\text{pour }x \\neq 0' }
	},
	{
		typed: '(1/x)/(1/x^2)',
		latex: '\\dfrac{x^2}{x}',
		button: { label: 'Simplifier pour x ≠ 0', latex: 'x\\text{,}\\quad\\text{pour }x \\neq 0' }
	},
	{ typed: 'x^0', latex: '1', button: null },
	{
		typed: '0/x',
		latex: '\\dfrac{0}{x}',
		button: { label: 'Simplifier pour x ≠ 0', latex: '0\\text{,}\\quad\\text{pour }x \\neq 0' }
	},
	{
		typed: '(e^x-1)/(e^(2x)-1)',
		latex: '\\dfrac{\\exponentialE^x - 1}{\\exponentialE^{2 x} - 1}',
		button: null
	},
	{
		typed: '(e^(2x)-1)/(e^x+1)',
		latex: '\\dfrac{\\exponentialE^{2 x} - 1}{\\exponentialE^x + 1}',
		button: null
	},
	// Revue Opus du retrait (relevé sur main) : facteur opposé irrationnel, facteurs proportionnels
	{
		typed: '(x^2-2)/(sqrt(2)-x)',
		latex: '\\dfrac{x^2 - 2}{\\sqrt{2} - x}',
		button: {
			label: 'Simplifier pour x ≠ √2',
			latex: '-x - \\sqrt{2}\\text{,}\\quad\\text{pour }x \\neq \\sqrt{2}'
		}
	},
	{ typed: '(x^2-2)/(sqrt(2)-x) avec x≠sqrt(2)', latex: '-x - \\sqrt{2}', button: null },
	{
		typed: '(4x^2-2)/(2x-sqrt(2))',
		latex: '\\dfrac{4 x^2 - 2}{2 x - \\sqrt{2}}',
		button: {
			label: 'Simplifier pour x ≠ √2/2',
			latex: '2 x + \\sqrt{2}\\text{,}\\quad\\text{pour }x \\neq \\dfrac{\\sqrt{2}}{2}'
		}
	},
	{ typed: '(4x^2-2)/(2x-sqrt(2)) avec x≠sqrt(2)/2', latex: '2 x + \\sqrt{2}', button: null }
];

/** Calculs de nombres : la valeur montrée, relevée le 2026-12-13. */
const NUMBER_CASES: readonly NumberCase[] = [
	{ typed: 'e^2/2-1/2', latex: '\\dfrac{\\exponentialE^2}{2} - \\dfrac{1}{2}', withSteps: false },
	{ typed: '1-1/e', latex: '1 - \\dfrac{1}{\\exponentialE}', withSteps: false },
	{ typed: 'arctan(1)', latex: '\\dfrac{\\pi}{4}', withSteps: true },
	{ typed: 'arccos(-1/2)', latex: '\\dfrac{2 \\pi}{3}', withSteps: true },
	{ typed: 'arccos(0)', latex: '\\dfrac{\\pi}{2}', withSteps: true },
	{ typed: 'arctan(sqrt(3))', latex: '\\dfrac{\\pi}{3}', withSteps: true },
	{ typed: 'arctan(-sqrt(3))', latex: '-\\dfrac{\\pi}{3}', withSteps: true },
	{ typed: 'arcsin(sqrt(2)/2)', latex: '\\dfrac{\\pi}{4}', withSteps: true },
	{ typed: 'arctan(2)', latex: '\\arctan\\left( 2 \\right)', withSteps: false },
	{ typed: 'arcsin(2)', latex: '\\arcsin\\left( 2 \\right)', withSteps: false },
	{ typed: '(1+i)/(1-2i)', latex: '-\\dfrac{1}{5} + \\dfrac{3}{5} \\imaginaryI', withSteps: true },
	{ typed: '(3+i)/(2-i)', latex: '1 + \\imaginaryI', withSteps: true },
	{ typed: '(2+3i)/(1+i)', latex: '\\dfrac{5}{2} + \\dfrac{1}{2} \\imaginaryI', withSteps: true },
	{ typed: '1/i', latex: '-\\imaginaryI', withSteps: true },
	{ typed: '(1+i)^2', latex: '2 \\imaginaryI', withSteps: true },
	{ typed: '20!', latex: '20!', withSteps: false },
	{ typed: '19!', latex: '19!', withSteps: false },
	{ typed: '16!', latex: '16!', withSteps: false },
	{ typed: '15!', latex: '1\\,307\\,674\\,368\\,000', withSteps: true },
	{ typed: '10!', latex: '3\\,628\\,800', withSteps: true },
	{ typed: '5!+3!', latex: '126', withSteps: true },
	{ typed: '0!', latex: '1', withSteps: true },
	{ typed: '10!/6!', latex: '5040', withSteps: true },
	{ typed: '1/(sqrt(2)-1)', latex: '1 + \\sqrt{2}', withSteps: true },
	{ typed: '1/(sqrt(3)-1)', latex: '\\dfrac{1}{\\sqrt{3} - 1}', withSteps: false },
	{ typed: '2/(sqrt(3)+1)', latex: '\\sqrt{3} - 1', withSteps: true },
	{ typed: '3/(1+2sqrt(5))', latex: '\\dfrac{3}{1 + 2 \\sqrt{5}}', withSteps: false },
	{ typed: '19/(1+2sqrt(5))', latex: '2 \\sqrt{5} - 1', withSteps: true },
	{ typed: '(1+sqrt(2))/(1-sqrt(2))', latex: '-3 - 2 \\sqrt{2}', withSteps: true },
	{ typed: '1/(sqrt(3)-sqrt(2))', latex: '\\sqrt{2} + \\sqrt{3}', withSteps: true },
	{ typed: '7/(3-sqrt(2))', latex: '3 + \\sqrt{2}', withSteps: true },
	{ typed: '5/(3-sqrt(2))', latex: '\\dfrac{5}{3 - \\sqrt{2}}', withSteps: false },
	{ typed: 'sqrt(2)/(sqrt(3)-1)', latex: '\\dfrac{\\sqrt{2}}{\\sqrt{3} - 1}', withSteps: false },
	{ typed: '1/sqrt(2)', latex: '\\dfrac{\\sqrt{2}}{2}', withSteps: true },
	{ typed: '2^10', latex: '1024', withSteps: true },
	{ typed: '3ln(4)', latex: '3 \\ln\\left( 4 \\right)', withSteps: false },
	{ typed: 'exp(0)', latex: '1', withSteps: false },
	{ typed: 'ln(e^2)', latex: '2', withSteps: true },
	{ typed: '1/2+1/3', latex: '\\dfrac{5}{6}', withSteps: true },
	{ typed: '0.5+0.25', latex: '0{,}75', withSteps: true },
	{ typed: '100%', latex: '100\\,\\%', withSteps: false },
	{ typed: 'sqrt(8)', latex: '2 \\sqrt{2}', withSteps: true },
	{ typed: '2sqrt(3)+sqrt(12)', latex: '4 \\sqrt{3}', withSteps: true },
	{ typed: 'e^2*e^3', latex: '\\exponentialE^5', withSteps: true },
	{ typed: '(1/2)^3', latex: '\\dfrac{1}{8}', withSteps: true },
	{ typed: '10^(-2)', latex: '\\dfrac{1}{100}', withSteps: true },
	{ typed: '-3^2', latex: '-9', withSteps: true },
	{ typed: '(-3)^2', latex: '9', withSteps: true },
	{ typed: '2^(1/2)', latex: '\\sqrt{2}', withSteps: true },
	{ typed: '(e-1)/e', latex: '\\dfrac{\\exponentialE - 1}{\\exponentialE}', withSteps: false },
	{ typed: 'e+e', latex: '2 \\exponentialE', withSteps: true },
	{ typed: '1/(1+1/e)', latex: '\\dfrac{\\exponentialE}{1 + \\exponentialE}', withSteps: false },
	{ typed: 'binom(10;2)', latex: '45', withSteps: true },
	{ typed: 'binom(30;10)', latex: '30\\,045\\,015', withSteps: true },
	{ typed: 'binom(40;20)', latex: '137\\,846\\,528\\,820', withSteps: false },
	{ typed: 'cos(π/3)', latex: '\\dfrac{1}{2}', withSteps: true },
	{ typed: 'π/2+π/3', latex: '\\dfrac{5 \\pi}{6}', withSteps: true },
	{ typed: '0,5π', latex: '0{,}5 \\pi', withSteps: false },
	// Racine chassée seulement si la réponse est plus courte (règle écrite, § 3.15)
	{ typed: '1/(2-sqrt(2))', latex: '1 + \\dfrac{\\sqrt{2}}{2}', withSteps: true },
	{ typed: '4/(2+sqrt(2))', latex: '\\dfrac{4}{2 + \\sqrt{2}}', withSteps: false },
	{ typed: '6/(sqrt(5)-sqrt(2))', latex: '\\dfrac{6}{\\sqrt{5} - \\sqrt{2}}', withSteps: false },
	{
		typed: '(3+sqrt(5))/(3-sqrt(5))',
		latex: '\\dfrac{3 + \\sqrt{5}}{3 - \\sqrt{5}}',
		withSteps: false
	},
	{ typed: '(1+sqrt(2))^2', latex: '\\left( 1 + \\sqrt{2} \\right)^2', withSteps: false },
	{ typed: '2^50', latex: '1\\,125\\,899\\,906\\,842\\,624', withSteps: true },
	{ typed: '100!/98!', latex: '9900', withSteps: true },
	// Revue Opus du retrait (relevé sur main) : les puissances de i
	{ typed: 'i^3', latex: '-\\imaginaryI', withSteps: false },
	{ typed: 'i^(3)', latex: '-\\imaginaryI', withSteps: false },
	{ typed: '2i^3', latex: '-2 \\imaginaryI', withSteps: false },
	{ typed: 'i^2023', latex: '-\\imaginaryI', withSteps: false },
	{ typed: 'i^2', latex: '-1', withSteps: false },
	{ typed: 'i^4', latex: '1', withSteps: false }
];

// =============================================================================
// Fonctions
// =============================================================================

function simplified(typed: string) {
	const outcome = runInput(
		{ atelier: new Atelier(), engine: new WebReplEngine() },
		`.simplifier ${typed}`
	);
	if (outcome.kind !== 'commande') throw new Error(`${typed} : ${outcome.kind}`);
	return outcome;
}

// =============================================================================
// Tests
// =============================================================================

describe('.simplifier sans le moteur de calcul : la ligne et le bouton ne changent pas', () => {
	it.each(BUTTON_CASES)('$typed', ({ typed, latex, button }) => {
		const outcome = simplified(typed);
		expect(outcome.latex).toBe(latex);
		const alternative = outcome.alternative;
		expect(
			alternative === undefined ? null : { label: alternative.label, latex: alternative.latex }
		).toEqual(button);
	});
});

describe('.simplifier sans le moteur de calcul : un calcul de nombres garde sa valeur', () => {
	it.each(NUMBER_CASES)('$typed', ({ typed, latex, withSteps }) => {
		const outcome = simplified(typed);
		expect(outcome.latex).toBe(latex);
		if (withSteps) expect(outcome.steps?.length ?? 0).toBeGreaterThan(0);
	});
});

describe('les boutons du moteur de calcul ont maintenant leurs étapes', () => {
	/** Les règles des étapes du bouton. */
	const buttonRules = (typed: string) =>
		(simplified(typed).alternative?.steps ?? []).map((step) => step.rule);

	it('racine irrationnelle : on factorise le numérateur, puis on simplifie', () => {
		for (const typed of ['(x^2-2)/(x-sqrt(2))', '(x^2-3)/(x+sqrt(3))', '(x^2-5)/(x-sqrt(5))']) {
			expect(buttonRules(typed), typed).toEqual(['fraction-factorise', 'fraction-cancel']);
		}
	});

	it('la condition du facteur irrationnel s’écrit comme les autres : x ≠ √2', () => {
		const steps = simplified('(x^2-2)/(x-sqrt(2))').alternative?.steps ?? [];
		expect(steps[1]?.title).toBe('On simplifie par le facteur commun, pour x ≠ √2');
	});

	it('facteur opposé : 1 − x = −(x − 1), puis on simplifie', () => {
		expect(buttonRules('(x^2-1)/(1-x)')).toEqual([
			'fraction-factorise',
			'fraction-cancel',
			'fraction-develop'
		]);
		const outcome = simplified('(x-1)(x+1)/(1-x)');
		expect(outcome.alternative?.latex).toBe('-x - 1\\text{,}\\quad\\text{pour }x \\neq 1');
		expect(outcome.alternative?.steps?.length ?? 0).toBeGreaterThan(0);
	});

	it('racine au dénominateur : x = (√x)², puis on simplifie par √x', () => {
		for (const typed of ['x/sqrt(x)', 'x^2/sqrt(x)']) {
			expect(buttonRules(typed), typed).toEqual(['sqrt-write-as-square', 'sqrt-cancel']);
		}
	});

	it('le carré de la racine est écrit entre parenthèses', () => {
		const steps = simplified('x/sqrt(x)').alternative?.steps ?? [];
		expect(steps[0]?.expressionLatex).toContain('\\left( \\sqrt{x} \\right)^2');
		expect(steps[1]?.title).toBe('On simplifie par $\\sqrt{x}$, pour x > 0');
	});

	it('une condition toujours vraie ne se dit pas : √(x² + 1) ne s’annule jamais', () => {
		const outcome = simplified('(x^2+1)/sqrt(x^2+1)');
		const titles = (outcome.steps ?? []).map((step) => step.title);
		expect(titles.some((title) => title.includes('pour'))).toBe(false);
		expect(titles).toContain('On simplifie par $\\sqrt{x^2 + 1}$');
	});

	it('exp(2 ln x) = x², pour x > 0', () => {
		expect(buttonRules('exp(2ln(x))')).toEqual(['exp-n-ln-inverse']);
	});
});

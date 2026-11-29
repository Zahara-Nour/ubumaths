/**
 * V7 — la LETTRE e tapée par l'élève est la constante d'Euler.
 *
 * Avant : `\ln(e^{x})` rendait `x \ln(e)` (e lue comme une variable),
 * `e^{\ln x}` restait tel quel en factoriser, et personne ne réduisait `\ln(e)`.
 * Les entrées sont PARSÉES (jamais fabriquées) : c'est la lecture de la lettre
 * qui est en cause.
 */
import { describe, it, expect } from 'vitest';
import { parseLatex } from '../../parser';
import { toLatex } from '../../latex-generator';
import { simplify } from '../../index';
import { generatePedagogicalSimplifySteps } from '../pipeline';

const CASES: Array<[string, string]> = [
	['\\ln(e^{x})', 'x'],
	['\\ln(e^{3x})', '3 x'],
	['e^{\\ln x}', 'x'],
	['\\ln(e)', '1'],
	['2\\ln(e)', '2'],
	['\\ln(e^2)', '2']
];

// `developper` n'applique aucune identité (chantier normalize-usages, Q3) : à part
const INTENTS = ['auto', 'reduire', 'factoriser'] as const;

describe('ln / exp avec la lettre e (constante d’Euler)', () => {
	for (const intent of INTENTS) {
		describe(`intention ${intent}`, () => {
			it.each(CASES)('%s → %s', (input, expected) => {
				const r = generatePedagogicalSimplifySteps(parseLatex(input), {
					intent,
					schoolLevel: 'lycee'
				});
				expect(toLatex(r.result)).toBe(expected);
			});
		});
	}

	describe('intention developper : rien à développer, la lettre lue comme e', () => {
		it.each(CASES)('%s reste', (input) => {
			const node = parseLatex(input);
			const r = generatePedagogicalSimplifySteps(node, {
				intent: 'developper',
				schoolLevel: 'lycee'
			});
			expect(r.result).toBe(node);
			expect(toLatex(r.result)).toContain('\\exponentialE');
		});
	});

	describe('simplify()', () => {
		it.each(CASES)('%s → %s', (input, expected) => {
			expect(toLatex(simplify(parseLatex(input)).result)).toBe(expected);
		});
	});
});

// Décision de David (2026-10-10) : `factoriser` calcule un produit de deux
// nombres (aucune de ses règles ne décompose un entier, rien n'est défait).
describe('factoriser calcule nombre × nombre', () => {
	it.each([
		['2\\times 3', '6'],
		['3\\ln(e^{2})', '6']
	])('%s → %s', (input, expected) => {
		const r = generatePedagogicalSimplifySteps(parseLatex(input), {
			intent: 'factoriser',
			schoolLevel: 'lycee'
		});
		expect(toLatex(r.result)).toBe(expected);
	});
});

// L63 (David, 2026-11-29) : `e^{ln a} = a` se lit avant ce qu'il y a dedans.
// Le passage remontant récrivait d'abord `ln(x²)` en `2 ln x`, qui ne vaut que
// pour x > 0 : le bouton « pour x ≠ 0 » n'avait plus d'étape à montrer
describe('une réciproque se lit avant son intérieur', () => {
	it.each([
		['e^{\\ln(x^2)}', 'x^2'],
		['e^{\\ln(3x^2)}', '3 x^2']
	])('%s → %s en une étape exp-ln', (input, expected) => {
		const r = generatePedagogicalSimplifySteps(parseLatex(input), {
			intent: 'auto',
			schoolLevel: 'lycee'
		});
		expect(toLatex(r.result)).toBe(expected);
		expect(r.steps.map((step) => step.rule)).toEqual(['exp-ln']);
	});
});

// Revue Opus du 2026-11-29 : deux règles d'une même passe partageaient l'image
// du passage (`ln-product` puis `ln-pow` partaient de la même expression)
describe('chaque étape d’une passe a son image', () => {
	it.each(['\\ln(xy^3)-\\ln(y^3)', '\\ln(2x)-\\ln(2x)'])('%s', (input) => {
		const r = generatePedagogicalSimplifySteps(parseLatex(input), {
			intent: 'auto',
			schoolLevel: 'lycee'
		});
		const before = r.steps.map((step) => toLatex(step.globalBefore ?? step.before));
		const after = r.steps.map((step) => toLatex(step.globalAfter ?? step.after));
		expect(new Set(before).size).toBe(before.length);
		expect(new Set(after).size).toBe(after.length);
	});
});

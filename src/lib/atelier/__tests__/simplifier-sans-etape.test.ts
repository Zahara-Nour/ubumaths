/**
 * `.simplifier` sans étape du moteur pédagogique (chantier `fusion-moteurs`,
 * décisions de David du 2026-12-13, ADR 0007) : l'expression reste écrite, sauf
 * un calcul de nombres (sans lettre) dont le résultat est un nombre exact. Avant, le moteur de
 * calcul répondait sans rien expliquer (`7y(9−2y)` → `63y − 14y²`).
 * Entrées : relevé du repli sur les tests et les modèles (journal § 3.1).
 */

import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '../atelier.svelte';
import { runInput } from '#lib/conduite/line.ts';

/** La réponse du registre. */
function registreAnswer(expression: string): string | undefined {
	return new WebReplEngine().execute(`.simplify ${expression}`).answer;
}

/** La ligne affichée par l'Atelier. */
function atelierLine(expression: string): string | undefined {
	const result = runInput(
		{ atelier: new Atelier(), engine: new WebReplEngine() },
		`.simplifier ${expression}`
	);
	return result.kind === 'commande' ? result.latex : undefined;
}

describe('.simplifier sans étape : l’expression reste écrite', () => {
	it.each([
		// Développer, même dénominateur : le rôle de `.développer`
		['7y(9-2y)', '7 y \\left( 9 - 2 y \\right)'],
		['1-\\frac{1}{e}', '1 - \\dfrac{1}{\\exponentialE}'],
		// Un décimal tapé reste décimal (l'Atelier l'écrit avec la virgule)
		['0{,}25n+45', '0.25 n + 45', '0{,}25 n + 45'],
		// Racine chassée du dénominateur
		['\\frac{1}{\\sqrt{x}}', '\\dfrac{1}{\\sqrt{x}}'],
		// Sans lettre, mais le résultat garde une fonction (famille E)
		['3\\ln(4)', '3 \\ln\\left( 4 \\right)'],
		// Un nombre exact réécrit sans raccourcir (famille C)
		['5^{1/3}', '5^{\\dfrac{1}{3}}'],
		// Un décimal tapé reste décimal : pas de fraction (David, 2026-12-13)
		['0{,}5\\times\\pi', '0.5 \\pi', '0{,}5 \\pi'],
		// Le pourcentage ne se perd plus (`100 %` donnait `1`)
		['100\\%', '100\\,\\%'],
		['\\frac{200}{7}\\%', '\\left( \\dfrac{200}{7} \\right)\\,\\%'],
		// Divers
		['|5-x|', '\\left| 5 - x \\right|']
		// `(arctan x − 2)/(arctan x − 2)` → 1 a son étape (L3, `nonzero-quotient.ts`)
	])('%s → %s', (expression, latex, atelier = latex) => {
		expect(registreAnswer(expression)).toBe(latex);
		expect(atelierLine(expression)).toBe(atelier);
	});
});

describe('.simplifier sans étape : un calcul de nombres montre le nombre', () => {
	it.each([
		['\\frac{10!}{6!}', '5040'],
		['\\binom{10}{2}', '45'],
		['\\frac{3+i}{2-i}', '1 + \\imaginaryI'],
		['2^{1/3}-\\sqrt[3]{2}', '0'],
		// Un nombre exact avec racines et π (David, 2026-12-13 : relecture de la PR)
		['\\frac{1}{\\sqrt2-1}', '1 + \\sqrt{2}'],
		['\\arctan(1)', '\\dfrac{\\pi}{4}'],
		['\\arcsin(1/2)', '\\dfrac{\\pi}{6}'],
		// Un calcul de décimaux rend un décimal
		['0{,}5+0{,}25', '0.75', '0{,}75']
	])('%s → %s', (expression, latex, atelier = latex) => {
		expect(registreAnswer(expression)).toBe(latex);
		expect(atelierLine(expression)).toBe(atelier);
	});
});

/** La ligne de l'Atelier entière : réponse, étapes, note. */
function atelierResult(expression: string) {
	const result = runInput(
		{ atelier: new Atelier(), engine: new WebReplEngine() },
		`.simplifier ${expression}`
	);
	return result.kind === 'commande' ? result : undefined;
}

// Outil 122 (phase 0 validée par David le 2026-12-13) : le même nombre, avec ses étapes
describe('.simplifier : un calcul de nombres a ses étapes', () => {
	it.each([
		['\\frac{10!}{6!}', '5040'],
		['5!', '120'],
		['\\binom{10}{2}', '45'],
		['\\frac{3+i}{2-i}', '1 + \\imaginaryI'],
		['\\frac{1}{i}', '-\\imaginaryI'],
		['\\frac{1}{\\sqrt2-1}', '1 + \\sqrt{2}'],
		['\\arctan(1)', '\\dfrac{\\pi}{4}'],
		['\\arcsin(1/2)', '\\dfrac{\\pi}{6}'],
		['\\arccos(-1/2)', '\\dfrac{2 \\pi}{3}']
	])('%s → %s, avec étapes', (expression, latex) => {
		expect(registreAnswer(expression)).toBe(latex);
		const line = atelierResult(expression);
		expect(line?.latex).toBe(latex);
		expect(line?.steps?.length ?? 0).toBeGreaterThan(0);
	});

	// L'écriture que tape l'élève à la console (revue : `binom(10;2)` rendait 45 sans étapes)
	it.each([
		['(3+i)/(2-i)', '1 + \\imaginaryI'],
		['1/(sqrt(2)-1)', '1 + \\sqrt{2}'],
		['arctan(1)', '\\dfrac{\\pi}{4}'],
		['10!/6!', '5040'],
		['binom(10;2)', '45'],
		['5!', '120']
	])('tapé %s → %s, avec étapes', (expression, latex) => {
		const line = atelierResult(expression);
		expect(line?.latex).toBe(latex);
		expect(line?.steps?.length ?? 0).toBeGreaterThan(0);
	});

	// Une valeur entière calculée en flottant n'est pas une erreur de l'élève (revue)
	it.each([
		'\\left(\\log_{5}(125)\\right)!',
		'\\arcsin(\\frac{\\log_5(125)}{3})',
		'(\\sqrt3\\times\\sqrt3)!',
		'(e^{\\ln 3})!'
	])('%s : aucune note d’erreur', (expression) => {
		expect(atelierResult(expression)?.note).toBeUndefined();
	});

	// Avant : `tidy` écrivait `2/(1 + √3)` et la ligne s'arrêtait là
	it('2/(√3 + 1) → √3 − 1, avec étapes', () => {
		expect(registreAnswer('\\frac{2}{\\sqrt3+1}')).toBe('\\sqrt{3} - 1');
		expect(atelierResult('\\frac{2}{\\sqrt3+1}')?.latex).toBe('\\sqrt{3} - 1');
	});

	it.each([
		['\\arcsin(2)', '\\arcsin\\left( 2 \\right)', 'n’existe pas'],
		['(1,5)!', '1{,}5!', 'entier positif']
	])('%s reste écrit, la note dit pourquoi', (expression, latex, note) => {
		const line = atelierResult(expression);
		expect(line?.latex).toBe(latex);
		expect(line?.note).toContain(note);
	});

	it.each([
		['\\arctan(2)', '\\arctan\\left( 2 \\right)'],
		['20!', '20!']
	])('%s reste écrit, sans note', (expression, latex) => {
		const line = atelierResult(expression);
		expect(line?.latex).toBe(latex);
		expect(line?.note).toBeUndefined();
	});
});

describe('.simplifier : ce qui ne change pas', () => {
	it('une étape montrée : (eˣ)² → e^{2x} (Q29, gardé)', () => {
		expect(registreAnswer('(e^x)^2')).toBe('\\exponentialE^{2 x}');
	});

	it('le domaine changerait : l’expression reste, le bouton propose 0', () => {
		const result = runInput(
			{ atelier: new Atelier(), engine: new WebReplEngine() },
			'.simplifier ln(x)-ln(x)'
		);
		expect(result.kind === 'commande' ? result.latex : undefined).toBe(
			'\\ln\\left( x \\right) - \\ln\\left( x \\right)'
		);
		expect(result.kind === 'commande' ? result.alternative : undefined).toBeDefined();
	});
});

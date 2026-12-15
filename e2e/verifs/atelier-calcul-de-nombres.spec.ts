import { expect, test } from '@playwright/test';
import { calc, hasSteps, normalizeLatex, openAtelier, steps } from './helpers/atelier';

/**
 * `.simplifier` d'un calcul de nombres : les étapes (outil n° 122, phase 0
 * validée par David le 2026-12-13, `docs/wip/outil-122-progress.md` § 2).
 * Avant : le nombre était montré sans « Comment ? ».
 */

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

/** Les étapes contiennent ce texte (formules `$…$` comprises, espaces ignorés) */
function expectStepsContaining(text: string, expected: string): void {
	expect(normalizeLatex(text)).toContain(normalizeLatex(expected));
}

test('quotient de complexes : par le conjugué du dénominateur', async ({ page }) => {
	const answer = await calc(page, '.simplifier (3+i)/(2-i)');
	expect(answer.text).toContain('1');
	expect(await hasSteps(answer)).toBe(true);
	expectStepsContaining(await steps(answer), 'conjugué');
});

test('racine au dénominateur : par la quantité conjuguée', async ({ page }) => {
	const answer = await calc(page, '.simplifier 1/(sqrt(2)-1)');
	expect(await hasSteps(answer)).toBe(true);
	expectStepsContaining(await steps(answer), 'conjuguée');
});

test('arctan(1) : valeur remarquable', async ({ page }) => {
	const answer = await calc(page, '.simplifier arctan(1)');
	expect(await hasSteps(answer)).toBe(true);
	expectStepsContaining(await steps(answer), 'Valeur remarquable');
});

test('10!/6! : on simplifie par 6!', async ({ page }) => {
	const answer = await calc(page, '.simplifier 10!/6!');
	expect(answer.text).toContain('5040');
	expect(await hasSteps(answer)).toBe(true);
	expectStepsContaining(await steps(answer), 'On simplifie par');
});

test('binom(10;2) tapé à la console : les étapes aussi', async ({ page }) => {
	const answer = await calc(page, '.simplifier binom(10;2)');
	expect(answer.text).toContain('45');
	expect(await hasSteps(answer)).toBe(true);
	expectStepsContaining(await steps(answer), '10 \\times 9');
});

test('arcsin(2) : reste écrit, avec la note', async ({ page }) => {
	const answer = await calc(page, '.simplifier arcsin(2)');
	await expect(answer.line.locator('.note')).toContainText('n’existe pas');
});

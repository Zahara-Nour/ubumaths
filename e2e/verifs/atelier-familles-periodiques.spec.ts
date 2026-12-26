import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * Domaine à plusieurs familles périodiques et points isolés (chantier
 * `familles-periodiques`, ADR 0047)
 * ====================================================================
 *
 * `.domaine` répond, au lieu de refuser, quand les valeurs interdites font
 * plusieurs familles ou une famille et un point ; `.résoudre` écrit un point
 * isolé à côté d'une famille (V143) et garde une famille privée de ses pôles
 * (V144). On lit la réponse AFFICHÉE.
 */

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

const SET = (members: string) =>
	`D = \\mathbb{R}\\setminus\\left\\{${members},\\ k\\in\\mathbb{Z}\\right\\}`;

const CASES: readonly (readonly [string, string])[] = [
	[
		'.domaine 1/(sin(x)cos(2x))',
		SET('-\\frac{\\pi}{4}+k\\pi \\,;\\, k\\pi \\,;\\, \\frac{\\pi}{4}+k\\pi')
	],
	['.domaine 1/((x-1)cos(x))', SET('1 \\,;\\, \\frac{\\pi}{2}+k\\pi')],
	['.domaine tan(x)+1/(x-3)', SET('3 \\,;\\, \\frac{\\pi}{2}+k\\pi')],
	['.domaine tan(1-x)', SET('1-\\frac{\\pi}{2}+k\\pi')],
	// La valeur sans π de la famille est la base (ADR 0047, amendement)
	['.domaine tan(x+1)+cot(x+1)', SET('-1+\\frac{k\\pi}{2}')],
	[
		'.domaine 1/(sin(x+3)cos(2x+6))',
		SET('-3-\\frac{\\pi}{4}+k\\pi \\,;\\, -3+k\\pi \\,;\\, \\frac{\\pi}{4}-3+k\\pi')
	]
];

const SOLUTIONS = (members: string) =>
	`S = \\left\\{ ${members} ,\\; k \\in \\mathbb{Z} \\right\\}`;

const SOLVE_CASES: readonly (readonly [string, string])[] = [
	// V143 : un point isolé à côté d'une famille
	['.résoudre (x-1)cos(x)=0', SOLUTIONS('1 \\,;\\, \\dfrac{\\pi}{2} + k\\pi')],
	// V144 : une famille moins les valeurs interdites
	['.résoudre sin(2x)/sin(x)=0', SOLUTIONS('\\dfrac{\\pi}{2} + k\\pi')],
	// La valeur sans π de la famille est la base
	['.résoudre sin(x+2)=0', SOLUTIONS('-2 + k\\pi')],
	[
		'.résoudre sin(x+3)cos(2x+6)=0',
		SOLUTIONS(
			'-3 - \\dfrac{\\pi}{4} + k\\pi \\,;\\, -3 + k\\pi \\,;\\, \\dfrac{\\pi}{4} - 3 + k\\pi'
		)
	]
];

test('.domaine : plusieurs familles, un point isolé à côté d’une famille', async ({ page }) => {
	for (const [index, [input, expected]] of CASES.entries()) {
		const answer = await calc(page, input);
		expect(answer.refused, input).toBe(false);
		expect(answer.latex, input).toBe(expected);
		await answer.line.screenshot({ path: test.info().outputPath(`domaine-${index}.png`) });
	}
});

test('.résoudre : point isolé, famille moins ses pôles, base sans π', async ({ page }) => {
	for (const [index, [input, expected]] of SOLVE_CASES.entries()) {
		const answer = await calc(page, input);
		expect(answer.refused, input).toBe(false);
		expect(answer.latex, input).toBe(expected);
		await answer.line.screenshot({ path: test.info().outputPath(`resoudre-${index}.png`) });
	}
});

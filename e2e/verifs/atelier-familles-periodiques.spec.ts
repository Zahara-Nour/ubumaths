import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * Domaine à plusieurs familles périodiques et points isolés (chantier
 * `familles-periodiques`, ADR 0047)
 * ====================================================================
 *
 * `.domaine` répond, au lieu de refuser, quand les valeurs interdites font
 * plusieurs familles ou une famille et un point. On lit la réponse AFFICHÉE.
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
	['.domaine tan(x+1)+cot(x+1)', SET('\\frac{\\pi}{2}-1+\\frac{k\\pi}{2}')]
];

test('.domaine : plusieurs familles, un point isolé à côté d’une famille', async ({ page }) => {
	for (const [index, [input, expected]] of CASES.entries()) {
		const answer = await calc(page, input);
		expect(answer.refused, input).toBe(false);
		expect(answer.latex, input).toBe(expected);
		await answer.line.screenshot({ path: test.info().outputPath(`domaine-${index}.png`) });
	}
});

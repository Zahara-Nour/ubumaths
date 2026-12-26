import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * Lot d'écarts `console-saisie-milliers` (V353, 2026-12-22) : un nombre tapé
 * avec des espaces de milliers se lit comme un seul nombre.
 */

test('V353 : nombres groupés dans la console', async ({ page }) => {
	await openAtelier(page);
	for (const [typed, expected] of [
		['123 450 + 1', '123\\,451'],
		['0,123 456 + 1', '1{,}123\\,456'],
		['1 000 000/4', '250\\,000'],
		['.résoudre x + 1 000 = 2 500', '1500']
	]) {
		const line = await calc(page, typed);
		expect(line.refused, typed).toBe(false);
		expect(line.latex ?? '', typed).toContain(expected);
	}
	await page.screenshot({ path: test.info().outputPath('milliers.png'), fullPage: false });
	expect((await calc(page, '12 34')).text).toContain('écrit après un facteur');
});

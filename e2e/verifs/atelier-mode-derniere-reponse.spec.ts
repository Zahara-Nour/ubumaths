import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * Le mode exact / décimal et la dernière réponse, tenus par la mémoire des objets
 * (chantier `registre-reference`, étape C, PR C9a, phase 0 validée par David le
 * 2026-12-05) : dans l'Atelier, rien ne change à l'écran — le mode tient d'une
 * ligne à l'autre, `.convertir` reprend la dernière
 * grandeur, une conversion refusée ne la perd pas.
 */

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

test('mode et dernière réponse (C9a)', async ({ page }) => {
	expect((await calc(page, '.mode décimal')).text).toContain('Mode décimal');
	expect((await calc(page, '1/3')).text).toContain('0,3333');
	// `.mode` seul : le champ propose `.mode exact`, Entrée la choisit (tests unitaires)
	expect((await calc(page, 'sqrt(2)')).text).toContain('1,4142');
	expect((await calc(page, '.mode exact')).text).toContain('Mode exact');
	expect((await calc(page, '2/3')).text).not.toContain('0,6667');

	// Une commande tapée SEULE (`.hash`, `.latex`, `.mode`) : le champ propose une
	// complétion et Entrée la choisit — la dernière expression est vérifiée par les tests
	// unitaires (`dernier-etat-cache.test.ts`)
	await calc(page, '5 km');
	expect((await calc(page, '3 en m')).refused).toBe(true);
	expect((await calc(page, '.convertir m')).text).toContain('5000');
	await page.screenshot({ path: test.info().outputPath('mode-derniere-c9a.png'), fullPage: true });
});

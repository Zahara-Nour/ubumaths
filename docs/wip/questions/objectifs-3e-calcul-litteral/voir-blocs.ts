/** Photographie l'énoncé et l'espace de blocs des modèles O21 (base locale, serveur 5176) : tsx voir-blocs.ts <copies avec ids locaux> <sortie> */
import { readFileSync } from 'node:fs';
import { chromium } from '@playwright/test';
import { login } from '../../../../scripts/voir/navigateur';
const [local, sortie] = process.argv.slice(2);
const o = 'http://localhost:5176';
const nav = await chromium.launch();
const ctx = await nav.newContext({ viewport: { width: 390, height: 1800 } });
const p0 = await ctx.newPage();
await login(p0, o, 'admin');
await Promise.all(
	['O21a-produit', 'O21b-deux-tirelires'].map(async (f) => {
		const page = await ctx.newPage();
		page.on('pageerror', (e) => console.log(f, 'ERREUR', e.message));
		const id = JSON.parse(readFileSync(`${local}/variables/${f}.json`, 'utf8')).id;
		await page.goto(`${o}/dashboard/admin/questions/${id}/preview`);
		await page.waitForTimeout(6000);
		await page.screenshot({ path: `${sortie}/${f}-page.png`, fullPage: true });
		console.log(f, (await page.getByRole('tab').allInnerTexts()).join(' | '));
		console.log(
			await page.evaluate(() =>
				[...document.querySelectorAll('[class*=blockly]')]
					.slice(0, 4)
					.map((e) => String((e as HTMLElement).className))
					.join(' ; ')
			)
		);
	})
);
await nav.close();

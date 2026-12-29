/**
 * Mesure, au format iPhone, si la correction d'un modèle dépasse l'écran (formule coupée à droite),
 * sur 8 tirages par modèle d'un dossier (ids LOCAUX).
 *   pnpm tsx docs/wip/questions/objectifs-tspe-grands-nombres/largeur.ts <port> <dossier>
 */
import { readdirSync, readFileSync } from 'node:fs';
import { devices, webkit } from 'playwright';
import {
	assertLocalBase,
	keepOnServer,
	launchBrowser,
	login,
	waitUntilLoaded
} from '../../../../scripts/voir/navigateur';
import { listDevServers, worktreeRoot } from '../../../../scripts/voir/serveurs';

const [port, dossier] = process.argv.slice(2);
const origin = `http://localhost:${port}`;
assertLocalBase(worktreeRoot(), listDevServers(), Number(port), 'refusé');
const browser = await launchBrowser(webkit, 'webkit');
const { defaultBrowserType: _, ...phone } = devices['iPhone 15'];
const context = await browser.newContext(phone);
await keepOnServer(context, origin);
const page = await context.newPage();
await login(page, origin, 'admin');
let mesures = 0;
let larges = 0;
for (const f of readdirSync(dossier).filter((n) => n.endsWith('.json'))) {
	const { id } = JSON.parse(readFileSync(`${dossier}/${f}`, 'utf8')) as { id: string };
	await page.goto(`${origin}/dashboard/admin/questions/${id}/preview`);
	await waitUntilLoaded(page);
	await page.getByRole('tab', { name: 'En classe' }).click();
	await page.getByRole('button', { name: 'Voir le verso' }).evaluate((b: HTMLElement) => b.click());
	let pire = 0;
	for (let graine = 1; graine <= 8; graine++) {
		await page.locator('#seed').fill(String(graine));
		const reponse = page.waitForResponse((r) => r.url().includes('/api/questions/generate/'));
		await page
			.getByRole('button', { name: 'Générer', exact: true })
			.evaluate((b: HTMLElement) => b.click());
		await reponse;
		await page.waitForTimeout(120);
		// La page peut remonter l'aperçu au recto à chaque tirage
		const verso = page.getByRole('button', { name: 'Voir le verso' });
		if (await verso.count()) await verso.evaluate((b: HTMLElement) => b.click());
		const detail = page.getByRole('button', { name: 'Correction', exact: true }).first();
		await detail.waitFor({ timeout: 5000 });
		await detail.evaluate((b: HTMLElement) => b.click());
		await page.locator('.correction-steps').first().waitFor({ state: 'attached', timeout: 5000 });
		await page.waitForTimeout(80);
		pire = Math.max(
			pire,
			await page.evaluate<number>(
				`Math.max(...[...document.querySelectorAll('.correction-steps')].map((e) => e.scrollWidth - e.clientWidth))`
			)
		);
		mesures++;
	}
	if (pire > 0) {
		larges++;
		console.log(`⚠️ ${f.split('-')[0]} : dépasse de ${pire} px`);
	}
}
console.log(`${dossier.split('/').pop()} : ${mesures} mesures, ${larges} modèle(s) trop larges`);
await browser.close();

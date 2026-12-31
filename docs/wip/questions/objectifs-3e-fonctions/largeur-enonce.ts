/**
 * Mesure, au format iPhone, si un TABLEAU d'énoncé est rogné à droite (8 tirages par modèle d'un dossier, ids LOCAUX).
 * `largeur.ts` ne mesure que les corrections.
 *   pnpm tsx docs/wip/questions/objectifs-3e-fonctions/largeur-enonce.ts <port> <dossier>
 */
import { readdirSync, readFileSync } from 'node:fs';
import { devices, webkit, type Page } from 'playwright';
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
const context = await browser.newContext({ ...phone, viewport: { width: 393, height: 1800 } });
await keepOnServer(context, origin);
const premiere = await context.newPage();
await login(premiere, origin, 'admin');
const fichiers = readdirSync(dossier).filter((n) => n.endsWith('.json'));

async function mesurer(page: Page): Promise<void> {
	for (let f = fichiers.shift(); f; f = fichiers.shift()) {
		const m = JSON.parse(readFileSync(`${dossier}/${f}`, 'utf8')) as { id: string };
		if (!JSON.stringify(m).includes('---|')) continue;
		await page.goto(`${origin}/dashboard/admin/questions/${m.id}/preview`);
		await waitUntilLoaded(page);
		await page.getByRole('tab', { name: 'Contrôle blanc' }).click();
		const mesures: number[] = [];
		for (let graine = 1; graine <= 8; graine++) {
			await page.locator('#seed').fill(String(graine));
			const reponse = page.waitForResponse((r) => r.url().includes('/api/questions/generate/'));
			await page.getByRole('button', { name: 'Générer', exact: true }).click();
			await reponse;
			await page.waitForTimeout(500);
			// La table dépasse-t-elle un de ses conteneurs ?
			mesures.push(
				await page.evaluate<number>(`(() => {
				const t = [...document.querySelectorAll('[role="tabpanel"] table')].filter((e) => e.offsetParent);
				if (!t.length) return -1;
				return Math.max(...t.map((e) => { let pire = 0; for (let p = e; p && p.getAttribute('role') !== 'tabpanel'; p = p.parentElement) pire = Math.max(pire, p.scrollWidth - p.clientWidth); return pire; }));
			})()`)
			);
		}
		if (mesures.includes(-1)) throw new Error(`${f} : tableau jamais affiché`);
		const pire = Math.max(...mesures);
		console.log(`${pire > 1 ? '⚠️' : '✓'} ${f} : ${pire} px (${mesures.length} tirages)`);
	}
}
// Trois pages à la fois : le lot de sept modèles tient en une minute
await Promise.all([mesurer(premiere), ...[1, 2].map(async () => mesurer(await context.newPage()))]);
await browser.close();

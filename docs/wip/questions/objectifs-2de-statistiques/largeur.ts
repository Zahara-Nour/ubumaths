/**
 * Mesure, au format iPhone, si la correction d'un modèle dépasse l'écran (formule coupée à droite),
 * hors tableaux de signes (ils défilent, leurs dernières colonnes ne sont pas dessinées), sur 8 tirages par modèle d'un dossier (ids LOCAUX).
 *   pnpm tsx docs/wip/questions/objectifs-2de-statistiques/largeur.ts <port> <dossier>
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
const context = await browser.newContext({
	...phone,
	// Écran haut : une formule n'est dessinée qu'une fois visible ; sinon on mesure du texte sans formule
	viewport: { width: 393, height: 2600 },
	deviceScaleFactor: 1
});
await keepOnServer(context, origin);
const page = await context.newPage();
await login(page, origin, 'admin');
const MESURE = `(() => {
	const v = [...document.querySelectorAll('.correction-steps')].filter((e) => e.clientWidth > 0);
	return {
		visibles: v.length,
		vides: v.flatMap((e) => [...e.querySelectorAll('math-span')]).filter((m) => !m.closest('table, [class*="vt-"]') && m.getBoundingClientRect().width === 0).length,
		etat: v.map((e) => e.scrollWidth + 'x' + e.scrollHeight + ':' + e.innerHTML.length).join(),
		trop: Math.max(0, ...v.map((e) => e.scrollWidth - e.clientWidth))
	};
})()`;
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
		// La tuile est basse et coupe la correction : on l'agrandit, sinon ses formules ne sont pas dessinées
		await page.evaluate(
			`for (const e of document.querySelectorAll('[role="tabpanel"] [style*="12rem"]')) e.setAttribute('style', e.getAttribute('style').replaceAll('12rem', '640px'))`
		);
		// Attendre un affichage stable : mesurée trop tôt (formules pas dessinées), une correction
		// trop large passait pour bonne. Rien d'affiché = erreur, jamais « 0 px ».
		let avant = '';
		let lu = { visibles: 0, vides: 0, etat: '', trop: 0 };
		for (let essai = 0; essai < 40; essai++) {
			await page.waitForTimeout(100);
			lu = await page.evaluate<typeof lu>(MESURE);
			if (lu.visibles > 0 && lu.vides === 0 && lu.etat === avant) break;
			avant = lu.etat;
		}
		if (lu.visibles === 0 || lu.vides > 0)
			throw new Error(`${f}, graine ${graine} : correction ou formules jamais affichées`);
		pire = Math.max(pire, lu.trop);
		mesures++;
	}
	if (pire > 0) {
		larges++;
		console.log(`⚠️ ${f.split('-')[0]} : dépasse de ${pire} px`);
	}
}
console.log(`${dossier.split('/').pop()} : ${mesures} mesures, ${larges} modèle(s) trop larges`);
await browser.close();

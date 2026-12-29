/**
 * Photographie chaque variation des modèles d'un dossier (fichiers avec leur id LOCAL) au format
 * iPhone, dans l'aperçu admin du serveur de dev : la question, puis la correction (« En classe »).
 *   pnpm tsx docs/wip/questions/objectifs-1spe-trigonometrie/ecran.ts <port> <dossier> <sortie>
 */
import { mkdirSync, readdirSync, readFileSync } from 'node:fs';
import { devices, webkit } from 'playwright';
import {
	assertLocalBase,
	keepOnServer,
	launchBrowser,
	login,
	waitUntilLoaded
} from '../../../../scripts/voir/navigateur';
import { listDevServers, worktreeRoot } from '../../../../scripts/voir/serveurs';

const [port, dossier, sortie, filtre = ''] = process.argv.slice(2);
const origin = `http://localhost:${port}`;
assertLocalBase(worktreeRoot(), listDevServers(), Number(port), 'refusé');
mkdirSync(sortie, { recursive: true });
const browser = await launchBrowser(webkit, 'webkit');
const { defaultBrowserType: _, ...phone } = devices['iPhone 15'];
const context = await browser.newContext({
	...phone,
	viewport: { width: 393, height: 2600 },
	deviceScaleFactor: 1
});
await keepOnServer(context, origin);
const page = await context.newPage();
await login(page, origin, 'admin');
const erreurs: string[] = [];
page.on('pageerror', (e) => erreurs.push(e.message));
for (const f of readdirSync(dossier).filter((n) => n.endsWith('.json') && n.includes(filtre))) {
	const m = JSON.parse(readFileSync(`${dossier}/${f}`, 'utf8')) as {
		id: string;
		variations: unknown[];
	};
	const nom = f.split('-')[0];
	await page.goto(`${origin}/dashboard/admin/questions/${m.id}/preview`);
	await waitUntilLoaded(page);
	const vues = new Set<string>();
	for (let graine = 1; graine <= 25 && vues.size < m.variations.length; graine++) {
		await page.locator('#seed').fill(String(graine));
		const reponse = page.waitForResponse((r) => r.url().includes('/api/questions/generate/'));
		await page.getByRole('button', { name: 'Générer', exact: true }).click();
		await reponse;
		await page.waitForTimeout(250);
		const v = await page
			.locator('dt:has-text("Variation") + dd')
			.first()
			.innerText()
			.catch(() => String(graine));
		if (vues.has(v)) continue;
		vues.add(v);
		await page.getByRole('tab', { name: 'Contrôle blanc' }).click();
		await page.waitForTimeout(500);
		await page
			.locator('[role="tabpanel"]:visible')
			.first()
			.screenshot({ path: `${sortie}/${nom}-v${v}.png` });
		// Bloc de l'énoncé plus large que son cadre (tableau, dessin d'un choix) : coupé sur téléphone
		const coupe = await page.evaluate<string[]>(
			`[...document.querySelectorAll('[role="tabpanel"] *')].filter((e) => e.checkVisibility() && e.clientWidth > 60 && e.scrollWidth - e.clientWidth > 2 && getComputedStyle(e).overflowX !== 'visible').map((e) => e.tagName + ' +' + (e.scrollWidth - e.clientWidth) + ' px')`
		);
		if (coupe.length) console.log(`⚠️ ${nom} variation ${v} : énoncé coupé (${coupe.join(', ')})`);
		await page.getByRole('tab', { name: 'En classe' }).click();
		await page.waitForTimeout(300);
		const bouton = page.getByRole('button', { name: 'Voir le verso' });
		if (await bouton.count()) await bouton.click();
		await page.waitForTimeout(200);
		// La tuile coupe la correction : on l'agrandit pour la lire en entier
		const detail = page.getByRole('button', { name: 'Correction', exact: true });
		if (await detail.count()) await detail.first().click();
		await page.evaluate(
			`for (const e of document.querySelectorAll('[role="tabpanel"] [style*="12rem"]')) e.setAttribute('style', e.getAttribute('style').replaceAll('12rem', '640px'))`
		);
		await page.waitForTimeout(500);
		await page
			.locator('[role="tabpanel"]:visible')
			.first()
			.screenshot({ path: `${sortie}/${nom}-v${v}-corr.png` });
		// Formule plus large que l'écran : coupée à droite sur téléphone
		const large = await page.evaluate<number>(
			`Math.max(0, ...[...document.querySelectorAll('.correction-steps')].map((e) => e.scrollWidth - e.clientWidth))`
		);
		if (large > 0) console.log(`⚠️ ${nom} variation ${v} : correction trop large de ${large} px`);
	}
	const rouges = await page.locator('.katex-error, .ML__error').count();
	console.log(
		nom,
		`${vues.size}/${m.variations.length} variations`,
		rouges ? `⚠️ ${rouges} formule(s) en erreur` : ''
	);
}
console.log('exceptions :', erreurs.length, erreurs.slice(0, 3));
await browser.close();

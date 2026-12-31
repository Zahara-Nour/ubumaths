/**
 * Photographie l'énoncé et le corrigé de CHAQUE variation d'un lot créé en base LOCALE (aperçu admin, onglet « Contrôle
 * blanc » et verso de la flash-card, largeur d'un téléphone), puis les assemble en planches de quatre variations.
 *
 *   pnpm exec tsx docs/wip/questions/voir-le-lot.ts <dossier avec ids locaux> <sortie> <port> [filtre]
 */
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { chromium, type Page } from '@playwright/test';
import { login } from '../../../scripts/voir/navigateur';

const [dossier, sortie, port, filtre = ''] = process.argv.slice(2);
const origine = `http://localhost:${port}`;
const PAGES = 6;
mkdirSync(sortie, { recursive: true });

interface Vue {
	nom: string;
	images: string[];
}
const vues: Vue[] = [];
const soucis: string[] = [];
const fichiers = readdirSync(dossier)
	.filter((f) => f.endsWith('.json') && f.includes(filtre))
	.sort();

const navigateur = await chromium.launch();
const contexte = await navigateur.newContext({ viewport: { width: 390, height: 1600 } });
const premiere = await contexte.newPage();
await login(premiere, origine, 'admin');

/** Une graine par variation, cherchée par l'API de l'aperçu */
async function graines(page: Page, id: string, nombre: number): Promise<Map<number, number>> {
	const trouvees = new Map<number, number>();
	for (let g = 1; g <= 80 && trouvees.size < nombre; g++) {
		const r = await page.request.post(`${origine}/api/questions/generate/${id}`, {
			data: { seed: g },
			headers: { origin: origine }
		});
		const { instance } = await r.json();
		const vi = instance?.selectedVariationIndex ?? 0;
		if (instance && !trouvees.has(vi)) trouvees.set(vi, g);
	}
	return trouvees;
}

async function travailler(page: Page): Promise<void> {
	let graine = 1;
	await page.route('**/api/questions/generate/*', (route) =>
		route.continue({ postData: JSON.stringify({ seed: graine }) })
	);
	page.on('pageerror', (e) => soucis.push(`${page.url()} : ${e.message.slice(0, 150)}`));
	for (let f = fichiers.shift(); f; f = fichiers.shift()) {
		const { id, variations } = JSON.parse(readFileSync(join(dossier, f), 'utf8'));
		const choisies = await graines(page, id, variations.length);
		let ouverte = false;
		if (choisies.size < variations.length)
			soucis.push(`${f} : ${choisies.size} variation(s) sur ${variations.length}`);
		for (const [vi, g] of [...choisies].sort((a, b) => a[0] - b[0])) {
			const nom = `${f.replace('.json', '')}-v${vi}`;
			try {
				graine = g;
				// La page s'ouvre une fois par modèle ; ensuite « Régénérer », avec la graine imposée plus haut
				const recue = page.waitForResponse((r) => r.url().includes('/api/questions/generate/'));
				if (ouverte) await page.getByRole('button', { name: /Régénérer/ }).click();
				else await page.goto(`${origine}/dashboard/admin/questions/${id}/preview`);
				await recue;
				// Première ouverture : les figures se chargent à part (cadre gris en attendant)
				if (!ouverte) await page.waitForTimeout(2000);
				ouverte = true;
				const cadre = page.locator('[role="tabpanel"]:visible');
				await cadre.waitFor();
				await page.getByRole('tab', { name: 'Contrôle blanc' }).click();
				await page.waitForTimeout(500);
				const images = [];
				images.push((await cadre.screenshot()).toString('base64'));
				// « Valider » reste grisé sans réponse : le corrigé se lit au verso de la flash-card
				await page.getByRole('tab', { name: 'Flash-card' }).click();
				const carte = page.locator('[role="tabpanel"]:visible');
				await carte
					.getByRole('button', { name: /retourner|réponse|correction/i })
					.first()
					.click({ timeout: 2000 });
				await page.waitForTimeout(600);
				images.push((await carte.screenshot()).toString('base64'));
				const correction = carte.getByRole('button', { name: 'Correction', exact: true });
				if (await correction.count()) {
					await correction.first().click({ timeout: 2000 });
					await page.waitForTimeout(400);
					images.push((await carte.screenshot()).toString('base64'));
				}
				vues.push({ nom, images });
			} catch (e) {
				ouverte = false;
				soucis.push(`${nom} : ${String(e).split('\n')[0].slice(0, 160)}`);
			}
		}
	}
}
await Promise.all([
	travailler(premiere),
	...Array.from({ length: PAGES - 1 }, async () => travailler(await contexte.newPage()))
]);

vues.sort((a, b) => a.nom.localeCompare(b.nom));
const planche = await navigateur.newPage({ viewport: { width: 1600, height: 900 } });
for (let i = 0; i < vues.length; i += 4) {
	await planche.setContent(
		`<body style="margin:0;display:flex;gap:8px;align-items:flex-start;font:14px sans-serif">${vues
			.slice(i, i + 4)
			.map(
				(v) =>
					`<div style="width:392px"><b>${v.nom}</b>${v.images.map((b) => `<img style="width:100%;border:1px solid #999" src="data:image/png;base64,${b}">`).join('')}</div>`
			)
			.join('')}</body>`
	);
	await planche.screenshot({
		path: join(sortie, `planche-${String(i / 4 + 1).padStart(2, '0')}.png`),
		fullPage: true
	});
}
await navigateur.close();
writeFileSync(join(sortie, 'soucis.txt'), soucis.join('\n'));
console.log(`${vues.length} variations photographiées, ${soucis.length} souci(s)`);
if (soucis.length) console.log(soucis.join('\n'));

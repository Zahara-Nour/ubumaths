/**
 * Joue `O12a-representer` (droite graduée à représenter) dans l'aperçu admin LOCAL : réponse juste, mauvais crochet, mauvais
 * côté.
 *   pnpm exec tsx docs/wip/questions/objectifs-3e-equations/droite.ts <dossier avec ids locaux> <port>
 */
import { readFileSync } from 'node:fs';
import { chromium } from '@playwright/test';
import { login } from '../../../../scripts/voir/navigateur';

const [dossier, port] = process.argv.slice(2);
const origine = `http://localhost:${port}`;
const id = (f: string) => JSON.parse(readFileSync(`${dossier}/${f}.json`, 'utf8')).id as string;
const navigateur = await chromium.launch();
const page = await (
	await navigateur.newContext({ viewport: { width: 390, height: 1600 } })
).newPage();
await login(page, origine, 'admin');
let graine = 1;
await page.route('**/api/questions/generate/*', (r) =>
	r.continue({ postData: JSON.stringify({ seed: graine }) })
);
const cadre = page.locator('[role="tabpanel"]:visible');
for (graine = 1; graine <= 3; graine++) {
	for (const essai of ['juste', 'crochet', 'côté']) {
		const recue = page.waitForResponse((r) => r.url().includes('/api/questions/generate/'));
		await page.goto(`${origine}/dashboard/admin/questions/${id('O12a-representer')}/preview`);
		const { instance } = await (await recue).json();
		await page.waitForTimeout(1200);
		await page.getByRole('tab', { name: 'Contrôle blanc' }).click();
		const tire = (n: string) =>
			Number(instance.resolvedVariables.find((v: { name: string }) => v.name === n).value);
		const [k, s, g] = ['k', 's', 'g'].map(tire);
		const zone = cadre.locator('.representer-zone');
		await zone.focus();
		await zone.press('Home');
		for (let i = 0; i < k - g; i++) await zone.press('ArrowRight');
		const gauche = s < 2 !== (essai === 'côté');
		await cadre.getByRole('button', { name: gauche ? /gauche/ : /droite/ }).click();
		// La borne se pose incluse : on la bascule si elle doit être exclue
		if ((s % 2 === 0) !== (essai === 'crochet'))
			await cadre.locator('.representer-crochet').click();
		await cadre.getByRole('button', { name: 'Valider' }).click();
		await page.waitForTimeout(900);
		const texte = await cadre.innerText();
		console.log(
			`k=${k} s=${s} ${essai} → ${texte.match(/Question 1\s+(\S+)/)?.[1] ?? texte.slice(0, 200)}`
		);
	}
}
await navigateur.close();

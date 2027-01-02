/**
 * Joue les modèles « placer un point sur une droite graduée » (O14a, O14b) dans l'aperçu admin LOCAL, au clavier :
 * réponse juste, puis un petit intervalle de moins. Trois tirages par modèle.
 *   pnpm exec tsx docs/wip/questions/objectifs-6e-nombres-decimaux/placer.ts <dossier avec ids locaux> <port>
 */
import { readFileSync } from 'node:fs';
import { chromium } from '@playwright/test';
import { login } from '../../../../scripts/voir/navigateur';

const [dossier, port] = process.argv.slice(2);
const origine = `http://localhost:${port}`;
const navigateur = await chromium.launch();
const page = await (
	await navigateur.newContext({ viewport: { width: 390, height: 1400 } })
).newPage();
await login(page, origine, 'admin');
let graine = 1;
await page.route('**/api/questions/generate/*', (r) =>
	r.continue({ postData: JSON.stringify({ seed: graine }) })
);
const cadre = page.locator('[role="tabpanel"]:visible');
for (const fichier of ['O14a-partage-en-dix', 'O14b-autre-partage']) {
	const { id } = JSON.parse(readFileSync(`${dossier}/${fichier}.json`, 'utf8')) as { id: string };
	for (graine = 1; graine <= 3; graine++) {
		for (const moins of [0, 1]) {
			const recue = page.waitForResponse((r) => r.url().includes('/api/questions/generate/'));
			await page.goto(`${origine}/dashboard/admin/questions/${id}/preview`);
			const { instance } = await (await recue).json();
			await page.getByRole('tab', { name: 'Contrôle blanc' }).click();
			const j = Number(
				instance.resolvedVariables.find((v: { name: string }) => v.name === 'j').value
			);
			const zone = cadre.locator('.placer-zone');
			await zone.waitFor();
			await page.waitForTimeout(600);
			await zone.focus();
			await zone.press('Home');
			for (let i = 0; i < j - moins; i++) await zone.press('ArrowRight');
			await cadre.getByRole('button', { name: 'Valider' }).click();
			await page.waitForTimeout(700);
			const texte = await cadre.innerText();
			console.log(
				`${fichier} j=${j} ${moins ? 'faux ' : 'juste'} → ${texte.match(/Question 1\s+(\S+)/)?.[1] ?? texte.slice(0, 200)}`
			);
			if (moins && graine === 1)
				await page.screenshot({ path: `${dossier}/${fichier}-faux.png`, fullPage: true });
		}
	}
}
await navigateur.close();

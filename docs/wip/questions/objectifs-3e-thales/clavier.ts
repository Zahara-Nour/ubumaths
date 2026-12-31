/**
 * Où tombe le curseur quand on touche une case vide, puis saisie d'une longueur en majuscules au clavier virtuel.
 *   pnpm exec tsx docs/wip/questions/objectifs-3e-thales/clavier.ts <fichier local avec id> <sortie> <port> <doigt|souris> [majuscules|acote]
 */
import { mkdirSync, readFileSync } from 'node:fs';
import { chromium, devices, type Locator } from '@playwright/test';
import { login } from '../../../../scripts/voir/navigateur';

const [fichier, sortie, port, geste, essai] = process.argv.slice(2);
const doigt = geste === 'doigt';
const origine = `http://localhost:${port}`;
mkdirSync(sortie, { recursive: true });
const { id } = JSON.parse(readFileSync(fichier, 'utf8'));
const navigateur = await chromium.launch();
const contexte = await navigateur.newContext(
	doigt ? { ...devices['Pixel 7'] } : { viewport: { width: 1200, height: 1000 } }
);
const page = await contexte.newPage();
page.setDefaultTimeout(8000);
await login(page, origine, 'admin');
const cdp = await contexte.newCDPSession(page);
const reponse = page.waitForResponse((r) => r.url().includes('/api/questions/generate/'));
await page.goto(`${origine}/dashboard/admin/questions/${id}/preview`);
const { instance } = await (await reponse).json();
await page.getByRole('tab', { name: 'Contrôle blanc' }).click();
const champ = page.locator('[role="tabpanel"]:visible math-field').filter({ visible: true }).last();
await champ.scrollIntoViewIfNeeded();
await page.waitForTimeout(800);

const presser = async (x: number, y: number) => {
	if (!doigt) return page.mouse.click(x, y, { delay: 60 });
	await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] });
	await page.waitForTimeout(80);
	await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
	await page.waitForTimeout(150);
};
const appuyer = async (l: Locator) => {
	const r = (await l.boundingBox())!;
	await presser(r.x + r.width / 2, r.y + r.height / 2);
};
const centre = (n: number) =>
	champ.evaluate((el, i) => {
		const r = el.shadowRoot!.querySelectorAll('.ML__prompt')[i].getBoundingClientRect();
		return { x: r.x + r.width / 2, y: r.y + r.height / 2, l: r.width, h: r.height };
	}, n);
const etat = () =>
	champ.evaluate((e) => {
		const m = e as unknown as {
			getPrompts(): string[];
			getPromptValue(id: string): string;
			getPromptRange(id: string): number[];
			position: number;
		};
		const ids = m.getPrompts();
		return JSON.stringify({
			v: ids.map((i) => m.getPromptValue(i)),
			cases: ids.map((i) => m.getPromptRange(i)[0]),
			curseur: m.position
		});
	});
const ecran = () => page.screenshot({ path: `${sortie}/${geste}.png` });

const touche = (texte: RegExp) =>
	appuyer(
		page
			.locator('.ML__keyboard .MLK__layer.is-visible .MLK__keycap')
			.filter({ hasText: texte, visible: true })
			.first()
	);
console.log('départ', await etat());
if (essai === 'acote') {
	// Le doigt tombe d'abord sur le signe « = », entre deux fractions, puis sur la case
	const b = (await champ.boundingBox())!;
	await presser(b.x + b.width * 0.36, b.y + b.height / 2);
	await page.waitForTimeout(700);
	console.log('à côté', await etat());
}
for (const [n, { expectedAnswer }] of (instance.blanks as { expectedAnswer: string }[]).entries()) {
	const c = await centre(n);
	await presser(c.x, c.y);
	await page.waitForTimeout(700);
	console.log(`case ${n + 1} touchée`, await etat());
	if (essai === 'majuscules') {
		if (!n)
			await appuyer(
				page
					.locator('.ML__keyboard .MLK__toolbar div')
					.filter({ hasText: /^abc$/, visible: true })
					.first()
			);
		for (const lettre of expectedAnswer) {
			await appuyer(page.locator('.ML__keyboard .MLK__layer.is-visible .shift').first());
			await touche(new RegExp(`^${lettre.toLowerCase()}?${lettre}$`));
		}
	} else await page.keyboard.type('5');
	await page.waitForTimeout(200);
	console.log(`  saisi (attendu ${expectedAnswer})`, await etat());
}
await ecran();
if (essai === 'majuscules') {
	const valider = page
		.locator('[role="tabpanel"]:visible')
		.getByRole('button', { name: 'Valider' });
	await valider.evaluate((b) => (b as HTMLButtonElement).click());
	await page.waitForTimeout(900);
	console.log(
		(await page.locator('[role="tabpanel"]:visible').innerText()).match(/Question 1\s+\S+/)?.[0]
	);
}
await navigateur.close();

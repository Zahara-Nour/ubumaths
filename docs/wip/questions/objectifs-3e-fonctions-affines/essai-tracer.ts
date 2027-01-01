import { chromium } from '@playwright/test';
import { readFileSync } from 'node:fs';
import { login } from '../../../../scripts/voir/navigateur';
const S = process.argv[2],
	o = 'http://localhost:5190';
const { id } = JSON.parse(
	readFileSync(S + '/local-3e-objectifs-fonctions-affines-droite/O8a-tracer-constante.json', 'utf8')
);
const nav = await chromium.launch();
const p = await (await nav.newContext({ viewport: { width: 390, height: 1400 } })).newPage();
await login(p, o, 'admin');
for (const juste of [true, false]) {
	const rep = p.waitForResponse((r) => r.url().includes('/api/questions/generate/'));
	await p.goto(`${o}/dashboard/admin/questions/${id}/preview`);
	const { instance } = await (await rep).json();
	console.log(JSON.stringify(instance.blanks));
	const b = Number(
		JSON.stringify(instance.blanks).match(/y = (-?\d+)/)?.[1] ??
			JSON.stringify(instance).match(/f\(x\)=(-?\d+)/)![1]
	);
	const c = p.locator('[role="tabpanel"]:visible');
	await c.waitFor();
	await p.getByRole('tab', { name: 'Contrôle blanc' }).click();
	await p.waitForTimeout(600);
	const sl = c.locator('[role="slider"]');
	for (const [n, [x, y]] of [
		[0, b],
		[2, juste ? b : b > 0 ? b - 1 : b + 1]
	].entries()) {
		await c
			.getByRole('button', { name: String(n + 1), exact: false })
			.filter({ hasText: new RegExp(`^\\s*${n + 1}\\s*$`) })
			.click();
		await sl.focus();
		await sl.press('Home');
		for (let k = 0; k < Math.abs(x); k++) await sl.press('ArrowRight');
		for (let k = 0; k < Math.abs(y); k++) await sl.press(y > 0 ? 'ArrowUp' : 'ArrowDown');
		console.log(await sl.getAttribute('aria-valuetext'));
	}
	await c.getByRole('button', { name: 'Valider' }).click({ timeout: 4000 });
	await p.waitForTimeout(800);
	await c.screenshot({ path: `${S}/tracer-${juste}.png` });
	console.log(juste, (await c.innerText()).slice(0, 200));
}
await nav.close();

// Sonde : taper au clavier dans le vrai champ de /nouvelle-calculatrice (Lycée), lire le LaTeX puis la réponse
import { chromium } from 'playwright';
const groups = JSON.parse(process.argv[2]);
const browser = await chromium.launch();
for (const g of groups) {
	const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
	const page = await ctx.newPage();
	await page.goto('http://localhost:5176/nouvelle-calculatrice', { waitUntil: 'networkidle' });
	await page.getByRole('button', { name: /Lycée/ }).first().click();
	await page
		.getByRole('button', { name: /^Calculs/ })
		.first()
		.click();
	const field = page.locator('math-field').first();
	await field.waitFor();
	for (const typed of g) {
		await field.click();
		await page.evaluate(() => {
			const f = document.querySelector('math-field');
			f.value = '';
		});
		await page.waitForTimeout(400);
		await page.keyboard.type(typed, { delay: 30 });
		await page.waitForTimeout(250);
		const latex = await page.evaluate(() => document.querySelector('math-field').value);
		const props = await page.evaluate(() =>
			[...document.querySelectorAll('[role="option"]')]
				.map((e) => e.textContent.trim())
				.slice(0, 4)
				.join(' | ')
		);
		await page.keyboard.press('Escape'); // ferme d'éventuelles propositions
		await field.click();
		await page.keyboard.press('End');
		await page.keyboard.press('Enter');
		await page.waitForTimeout(500);
		const last = await page.evaluate(() => {
			const li = [...document.querySelectorAll('ol li')];
			return li.length ? li.at(-1).innerText.replace(/\s+/g, ' ').trim() : '(rien)';
		});
		const other = await page.evaluate(() =>
			[...document.querySelectorAll('[role="alert"],[aria-live]')]
				.map((e) => e.innerText.trim())
				.filter(Boolean)
				.join(' / ')
		);
		console.log(
			`${JSON.stringify(typed)}\n   CHAMP : ${latex}${props ? `\n   PROPOSÉ : ${props}` : ''}\n   CALC  : ${last}${other ? `\n   LIVE  : ${other}` : ''}`
		);
	}
	console.log('--');
	await ctx.close();
}
await browser.close();

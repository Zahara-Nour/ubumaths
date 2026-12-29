/**
 * Joue dans l'aperçu admin (base LOCALE) les gestes que `essai-du-lot.ts` ne sait pas faire :
 * le bouton « pas factorisable » et le programme Python écrit par l'élève. Une réponse juste, une fausse.
 *
 *   pnpm exec tsx …/gestes.ts <dossier avec ids locaux> <sortie> <port>
 */
import { mkdirSync, readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { chromium, type Page } from '@playwright/test';
import { login } from '../../../../scripts/voir/navigateur';

const [dossier, sortie, port] = process.argv.slice(2);
const origine = `http://localhost:${port}`;
mkdirSync(sortie, { recursive: true });
const file = readdirSync(dossier, { recursive: true })
	.map(String)
	.filter((f) => /O(24e|34|35).*\.json$/.test(f))
	.sort();
const navigateur = await chromium.launch();
const contexte = await navigateur.newContext({ viewport: { width: 390, height: 1800 } });
const premiere = await contexte.newPage();
await login(premiere, origine, 'admin');

async function jouer(page: Page, f: string, juste: boolean): Promise<string> {
	const { id } = JSON.parse(readFileSync(join(dossier, f), 'utf8'));
	const reponse = page.waitForResponse((r) => r.url().includes('/api/questions/generate/'));
	await page.goto(`${origine}/dashboard/admin/questions/${id}/preview`);
	const { instance } = await (await reponse).json();
	const cadre = page.locator('[role="tabpanel"]:visible');
	await cadre.waitFor();
	await page.waitForTimeout(500);
	const attendu: string = instance.blanks[0].expectedAnswer;
	if (attendu.startsWith('python-attendu')) {
		const { solution } = JSON.parse(attendu.slice(attendu.indexOf('{')));
		const editeur = cadre.locator('.cm-content');
		// Une fausse réponse : la même fonction, qui ajoute 1 au résultat
		await editeur.fill(juste ? solution : solution.replace(/return (.*)$/, 'return 1 + $1'));
	} else if (juste) await cadre.getByRole('button', { name: 'pas factorisable' }).click();
	else
		await cadre.locator('math-field').evaluateAll((els) => {
			for (const e of els as unknown as {
				getPrompts?(): string[];
				setPromptValue(id: string, v: string, o: object): void;
				dispatchEvent(e: Event): void;
			}[])
				for (const t of e.getPrompts?.() ?? []) {
					e.setPromptValue(t, '(x-1)(x+1)', {});
					e.dispatchEvent(new Event('input', { bubbles: true }));
				}
		});
	// « Python se charge… » au premier passage
	await cadre.getByRole('button', { name: 'Valider' }).click({ timeout: 40_000 });
	await page.getByRole('button', { name: 'Recommencer' }).waitFor({ timeout: 40_000 });
	await page.waitForTimeout(400);
	const nom = f.split('/').pop()!.replace('.json', '');
	await cadre.screenshot({ path: join(sortie, `${nom}-${juste ? 'juste' : 'faux'}.png`) });
	return (await cadre.innerText()).match(/Question 1\s+(\S+)/)?.[1] ?? '?';
}

await Promise.all(
	[premiere, await contexte.newPage()].map(async (page) => {
		for (let f = file.shift(); f; f = file.shift())
			for (const juste of [true, false])
				console.log(
					f,
					juste ? 'juste →' : 'faux →',
					await jouer(page, f, juste).catch((e) => 'ÉCHEC ' + String(e).slice(0, 200))
				);
	})
);
await navigateur.close();

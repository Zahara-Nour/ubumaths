/**
 * Joue les constructions d'images par translation (O1a, O1b, O2a, O2b) du lot créé en base LOCALE : la bonne
 * construction, puis un point décalé d'un carreau (ou un côté en moins), dans la carte « Contrôle blanc » de l'aperçu admin.
 *
 *   pnpm exec tsx docs/wip/questions/objectifs-3e-vecteurs/essai-translation.ts <dossier avec ids locaux> <sortie> <port>
 */
import { mkdirSync, readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { chromium, type Locator, type Page } from '@playwright/test';
import { login } from '../../../../scripts/voir/navigateur';

type Pt = [number, number];

const [dossier, sortie, port] = process.argv.slice(2);
const origine = `http://localhost:${port}`;
const TOURS = 4; // tirages par modèle : les variations passent au hasard
mkdirSync(sortie, { recursive: true });
const navigateur = await chromium.launch();
const contexte = await navigateur.newContext({ viewport: { width: 390, height: 1400 } });
const page = await contexte.newPage();
await login(page, origine, 'admin');

async function jouer(p: Page, cadre: Locator, enonce: string, juste: boolean): Promise<void> {
	const pts: Record<string, Pt> = {};
	for (const m of enonce.matchAll(/^(\w) = point\((-?[\d.]+), (-?[\d.]+)/gm))
		pts[m[1]] = [+m[2], +m[3]];
	const [, w, h] = enonce.match(/fenetre: 0 ; (\d+) ; 0 ; (\d+)/)!.map(Number);
	const zone = cadre.getByTestId('zone-de-trace');
	await zone.evaluate((e) => e.scrollIntoView({ block: 'center' }));
	const toucher = async (...liste: Pt[]) => {
		for (const [x, y] of liste) {
			const b = (await zone.boundingBox())!;
			await p.mouse.click(b.x + (x / w) * b.width, b.y + (1 - y / h) * b.height);
			await p.waitForTimeout(60);
		}
	};
	const [, de, vers] = enonce.match(/translation de (\w) vers (\w)/) ?? ['', 'A', 'B'];
	const image = ([x, y]: Pt): Pt => [x + pts[vers][0] - pts[de][0], y + pts[vers][1] - pts[de][1]];
	const figure = enonce.match(/polygone\(([^)]*)\)/)?.[1].split(', ');
	if (figure) {
		const im = figure.map((s) => image(pts[s]));
		const cotes = im.map((q, i) => [q, im[(i + 1) % im.length]]);
		for (const [q, r] of juste ? cotes : cotes.slice(1)) await toucher(q, r);
		return;
	}
	if (!enonce.includes('grille: 1') && juste) {
		// Papier uni : deux reports au compas, puis le point
		await cadre.getByRole('button', { name: 'Report' }).click();
		await toucher(pts.A, pts.B, pts.M);
		// L'écartement est gardé : toucher Report de nouveau en prend un autre
		await cadre.getByRole('button', { name: 'Report' }).click();
		await toucher(pts.A, pts.M, pts.B);
		await cadre.getByRole('button', { name: 'Point', exact: true }).click();
	}
	// Faux : un carreau d'écart, vers le milieu de la figure
	const [x, y] = image(pts.M);
	await toucher(juste ? [x, y] : [x > w / 2 ? x - 1 : x + 1, y]);
}

const fichiers = readdirSync(dossier)
	.filter((f) => /^O[12][ab]-.*\.json$/.test(f))
	.sort();
for (const f of fichiers) {
	const { id } = JSON.parse(readFileSync(join(dossier, f), 'utf8'));
	for (const juste of [true, false]) {
		const verdicts: string[] = [];
		for (let t = 0; t < TOURS; t++) {
			const reponse = page.waitForResponse((r) => r.url().includes('/api/questions/generate/'));
			await page.goto(`${origine}/dashboard/admin/questions/${id}/preview`);
			const { instance } = await (await reponse).json();
			const cadre = page.locator('[role="tabpanel"]:visible');
			await cadre.waitFor();
			await page.getByRole('tab', { name: 'Contrôle blanc' }).click();
			await page.waitForTimeout(500);
			try {
				await jouer(
					page,
					cadre,
					JSON.stringify(instance).replaceAll('\\n', '\n').replaceAll('\\"', '"'),
					juste
				);
				await cadre.screenshot({
					path: join(sortie, `${f.slice(0, 3)}-${juste ? 'juste' : 'faux'}-${t}-avant.png`)
				});
				await cadre.getByRole('button', { name: 'Valider' }).click({ timeout: 4000 });
				await page.waitForTimeout(600);
				await cadre.screenshot({
					path: join(sortie, `${f.slice(0, 3)}-${juste ? 'juste' : 'faux'}-${t}.png`)
				});
				verdicts.push((await cadre.innerText()).match(/Question 1\s+(\S+)/)?.[1] ?? '?');
			} catch (e) {
				verdicts.push('ÉCHEC ' + String(e).split('\n')[0].slice(0, 90));
			}
		}
		console.log(
			f.slice(0, 3),
			juste ? 'construction juste :' : 'construction fausse :',
			verdicts.join(', ')
		);
	}
}
await navigateur.close();

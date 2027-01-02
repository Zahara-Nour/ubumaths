/**
 * Joue chaque modèle d'un lot créé en base LOCALE : une réponse juste puis une fausse, dans la carte
 * « Contrôle blanc » de l'aperçu admin (la même que l'élève). Choix, cases à remplir, flèche à tracer, étapes à
 * ranger, signes et flèches d'un tableau, étiquettes à associer, boîte à moustaches à construire, termes à placer
 * sur un escalier, points à placer dans un repère, droite passant par l'origine à tracer et division posée.
 *
 *   pnpm exec tsx docs/wip/questions/essai-du-lot.ts <dossier avec ids locaux> <sortie> <port> [filtre]
 */
import { mkdirSync, readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { chromium, type Page } from '@playwright/test';
import { login } from '../../../scripts/voir/navigateur';

const [dossier, sortie, port, filtre = ''] = process.argv.slice(2);
const origine = `http://localhost:${port}`;
const PAGES = 3;
mkdirSync(sortie, { recursive: true });

interface Case {
	expectedAnswer: string;
	type: string;
	construire?: string;
	choice?: { order: number[]; choices: string[] };
}
const file = readdirSync(dossier, { recursive: true })
	.map(String)
	.filter((f) => f.endsWith('.json') && f.includes(filtre))
	.sort();
const bilan: string[] = [];

const navigateur = await chromium.launch();
const contexte = await navigateur.newContext({ viewport: { width: 390, height: 1800 } });
const premiere = await contexte.newPage();
await login(premiere, origine, 'admin');

// La pastille en haut de la carte de correction
const verdict = (t: string) => t.match(/Question 1\s+(\S+)/)?.[1].toLowerCase() ?? '?';

async function repondre(page: Page, cases: Case[], juste: boolean): Promise<void> {
	const cadre = page.locator('[role="tabpanel"]:visible');
	let choix = 0;
	let signes = 0;
	const champs: string[] = [];
	const etiquettes = await cadre.locator('[aria-label^="Étiquette"]').elementHandles();
	for (const [i, c] of cases.entries()) {
		// Case de signe ou de flèche d'un tableau : une touche l'écrit
		const touche = { '+': '+', '-': '-', '↗': 'c', '↘': 'd' }[c.expectedAnswer];
		if (touche) {
			const inverse = { '+': '-', '-': '+', c: 'd', d: 'c' }[touche]!;
			await cadre
				.locator('[data-signe-case]')
				.nth(signes++)
				.press(juste || i ? touche : inverse);
			continue;
		}
		if (c.construire === 'solide') {
			const [origineFleche, fin] = c.expectedAnswer.split('/');
			const points = cadre.locator('circle[role="button"]');
			const vise = juste
				? points.and(cadre.locator(`[aria-label="Point ${fin}"]`))
				: points
						.and(
							cadre.locator(
								`:not([aria-label="Point ${fin}"]):not([aria-label="Point ${origineFleche}"])`
							)
						)
						.first();
			await vise.click({ force: true });
			continue;
		}
		if (c.construire === 'ranger') {
			// Fausse réponse : les deux premières étapes échangées
			const rang = juste || i > 1 ? i : 1 - i;
			await etiquettes[Number(cases[rang].expectedAnswer)].click();
			await cadre.locator(`[data-ranger-place="${i}"]`).click();
			continue;
		}
		if (c.construire === 'associer') {
			// Faux : la première place reçoit une autre étiquette
			const bonne = Number(c.expectedAnswer);
			await etiquettes[juste || i ? bonne : (bonne + 1) % etiquettes.length].click();
			await cadre.locator(`[data-associer-place="${i}"]`).click();
			continue;
		}
		if (c.construire === 'courbe') {
			const repere = cadre.locator('[role="slider"]');
			const point = c.expectedAnswer.match(/^(-?\d+);(-?\d+)$/);
			// Flèche à tracer, origine imposée : « vecteur a;b depuis xa;ya », on place l'extrémité
			const fleche = c.expectedAnswer.match(/^vecteur (-?\d+);(-?\d+) depuis (-?\d+);(-?\d+)$/);
			if (point || fleche) {
				// Points à placer (repère gradué de 1 en 1) ; faux : le premier reste à l'origine
				const noms = cadre.locator('[aria-label="Point à déplacer"] button');
				if (await noms.count()) await noms.nth(i).click();
				await repere.focus();
				await repere.press('Home');
				if (!juste && !i) continue;
				const n4 = (fleche ?? point)!.slice(1).map(Number);
				const [x, y] = fleche ? [n4[0] + n4[2], n4[1] + n4[3]] : n4;
				for (let n = 0; n < Math.abs(x); n++)
					await repere.press(x > 0 ? 'ArrowRight' : 'ArrowLeft');
				for (let n = 0; n < Math.abs(y); n++) await repere.press(y > 0 ? 'ArrowUp' : 'ArrowDown');
				continue;
			}
			const droite = c.expectedAnswer.match(/^y = \((-?\d+)\)\/\((\d+)\)\*x$/);
			if (droite) {
				// Droite y = (p)/(q)*x à tracer par l'origine et (q ; p) ; faux : pente opposée
				const [p, q] = droite.slice(1).map(Number);
				const arrivee = juste ? p : -p;
				for (const [n, [x, y]] of [
					[0, 0],
					[q, arrivee]
				].entries()) {
					await cadre.locator('[aria-label="Point à déplacer"] button').nth(n).click();
					await repere.focus();
					await repere.press('Home');
					for (let t = 0; t < x; t++) await repere.press('ArrowRight');
					for (let t = 0; t < Math.abs(y); t++) await repere.press(y > 0 ? 'ArrowUp' : 'ArrowDown');
				}
				continue;
			}
			await cadre.locator('[aria-label="Terme à placer"] button').nth(i).click();
			await repere.focus();
			// La première flèche pose le terme sur le précédent ; faux : il y reste
			await repere.press('ArrowRight');
			const lire = async () =>
				Number(
					(await repere.getAttribute('aria-valuetext'))!
						.split(' en ')[1]
						.replace(',', '.')
						.replace('−', '-')
				);
			// « escalier k=2 ; u0=12 ; marge=… ; f=2*(x)/3+1 » : le terme de rang k
			const [, k, u0, f] = c.expectedAnswer.match(/k=(\d+) ; u0=(\S+) ;.* f=(.+)$/)!;
			const image = new Function('x', `return ${f.replaceAll('^', '**')}`) as (x: number) => number;
			let but = Number(u0);
			for (let rang = 0; rang < Number(k); rang++) but = image(but);
			for (let n = 0, x = await lire(); juste && n < 2000; n++) {
				await repere.press(x < but ? 'ArrowRight' : 'ArrowLeft');
				const suivant = await lire();
				if ((suivant - but) * (x - but) <= 0) break;
				x = suivant;
			}
			continue;
		}
		if (c.construire === 'boite-a-moustaches') {
			// Une case par trait (minimum, Q1, médiane, Q3, maximum) ; faux : le premier trait une graduation trop loin
			await cadre.locator('[aria-label="Trait à placer"] button').nth(i).click();
			const axe = cadre.locator('[role="slider"]');
			await axe.focus();
			await axe.press('Home');
			const but = Number(c.expectedAnswer);
			for (let n = 0; n < 60 && Number(await axe.getAttribute('aria-valuenow')) < but; n++)
				await axe.press('ArrowRight');
			if (!juste && !i) await axe.press('ArrowRight');
			continue;
		}
		if (c.construire) throw new Error(`geste ${c.construire}`);
		const quotient = cadre.locator('[data-operation-cell="quotient"]');
		if (await quotient.count()) {
			// Division posée : le quotient de gauche à droite, virgule comprise ; le reste à partir de la droite
			const texte = juste || i ? c.expectedAnswer.replace('.', ',') : '77';
			if (!i) await quotient.first().pressSequentially(texte[0]);
			else await cadre.locator('[data-operation-cell="reste"]').last().focus();
			const suite = i ? [...texte].reverse().join('') : texte.slice(1);
			await page.keyboard.type(suite, { delay: 30 });
			continue;
		}
		if (c.choice) {
			const bons = c.expectedAnswer.split(';').map(Number);
			const pris = juste || i ? bons : [c.choice.choices.findIndex((_, n) => !bons.includes(n))];
			const options = cadre.locator(
				'[role="radio"], [role="checkbox"], input[type="radio"], input[type="checkbox"]'
			);
			for (const n of pris)
				await options.nth(choix + c.choice.order.indexOf(n)).click({ force: true });
			choix += c.choice.order.length;
		} else champs.push(juste || i ? c.expectedAnswer : '77');
	}
	if (!champs.length) return;
	await cadre.locator('math-field').evaluateAll((els, valeurs) => {
		const reste = [...valeurs];
		for (const e of els as unknown as {
			getPrompts?(): string[];
			setPromptValue(id: string, v: string, o: object): void;
			dispatchEvent(e: Event): void;
		}[]) {
			const trous = e.getPrompts?.() ?? [];
			for (const id of trous) e.setPromptValue(id, reste.shift() ?? '', {});
			if (trous.length) e.dispatchEvent(new Event('input', { bubbles: true }));
		}
		if (reste.length) throw new Error(`${reste.length} valeurs non posées`);
	}, champs);
}

async function travailler(page: Page): Promise<void> {
	for (let f = file.shift(); f; f = file.shift()) {
		const { id } = JSON.parse(readFileSync(join(dossier, f), 'utf8'));
		const nom = f.split('/').pop()!.replace('.json', '');
		const verdicts: string[] = [];
		for (const juste of [true, false]) {
			try {
				const reponse = page.waitForResponse((r) => r.url().includes('/api/questions/generate/'));
				await page.goto(`${origine}/dashboard/admin/questions/${id}/preview`);
				const { instance } = await (await reponse).json();
				const cadre = page.locator('[role="tabpanel"]:visible');
				await cadre.waitFor();
				await page.getByRole('tab', { name: 'Contrôle blanc' }).click();
				await page.waitForTimeout(500);
				await repondre(page, instance.blanks, juste);
				await cadre.getByRole('button', { name: 'Valider' }).click({ timeout: 4000 });
				await page.waitForTimeout(700);
				await cadre.screenshot({ path: join(sortie, `${nom}-${juste ? 'juste' : 'faux'}.png`) });
				verdicts.push(verdict(await cadre.innerText()));
			} catch (e) {
				verdicts.push('ÉCHEC ' + String(e).split('\n')[0].slice(0, 120));
			}
		}
		bilan.push(`${nom}\n  juste : ${verdicts[0]}\n  faux  : ${verdicts[1]}`);
	}
}
await Promise.all([
	travailler(premiere),
	...Array.from({ length: PAGES - 1 }, async () => travailler(await contexte.newPage()))
]);
await navigateur.close();
const mauvais = bilan.filter((b) => !/juste : juste\n {2}faux {2}: faux$/.test(b));
console.log(`${bilan.length} modèles joués, ${mauvais.length} à regarder`);
if (mauvais.length) console.log(mauvais.sort().join('\n'));

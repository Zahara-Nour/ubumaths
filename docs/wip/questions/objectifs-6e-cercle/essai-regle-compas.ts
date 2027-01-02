/**
 * Joue les modèles à construire du chapitre (règle graduée, compas, point, segment) créés en base LOCALE : la bonne
 * construction puis une fausse, dans la carte « Contrôle blanc » de l'aperçu admin, comme un élève à la souris.
 *
 *   pnpm exec tsx docs/wip/questions/objectifs-6e-cercle/essai-regle-compas.ts <sortie> <port> <dossier avec ids locaux>…
 */
import { mkdirSync, readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { chromium, type Locator, type Page } from '@playwright/test';
import { login } from '../../../../scripts/voir/navigateur';

type Pt = [number, number];
const [sortie, port, ...dossiers] = process.argv.slice(2);
const origine = `http://localhost:${port}`;
let retouches = 0; // appuis sur ‹ 1 mm ›
const TOURS = 4; // tirages par modèle : les variations passent au hasard
mkdirSync(sortie, { recursive: true });
const nombre = (t: string) => Number(t.replace(',', '.'));
const dist = (p: Pt, q: Pt) => Math.hypot(q[0] - p[0], q[1] - p[1]);
/** Le point à `l` cm de p, dans la direction de q */
const vers = (p: Pt, q: Pt, l: number): Pt => [
	p[0] + ((q[0] - p[0]) * l) / dist(p, q),
	p[1] + ((q[1] - p[1]) * l) / dist(p, q)
];

async function jouer(page: Page, cadre: Locator, enonce: string, juste: boolean): Promise<void> {
	const [x0, x1, y0, y1] = enonce
		.match(/fenetre: (-?\d+) ; (-?\d+) ; (-?\d+) ; (-?\d+)/)!
		.slice(1)
		.map(Number);
	const pts: Record<string, Pt> = {};
	for (const m of enonce.matchAll(/^(\w) = point\((-?[\d.]+), (-?[\d.]+)/gm))
		pts[m[1]] = [+m[2], +m[3]];
	const biais = enonce.match(/^B = point\(A, longueur=([\d.,]+), angle=(-?\d+)/m);
	if (biais) {
		const a = (+biais[2] * Math.PI) / 180;
		const l = nombre(biais[1]);
		pts.B = [pts.A[0] + l * Math.cos(a), pts.A[1] + l * Math.sin(a)];
	}
	const zone = cadre.getByTestId('zone-de-trace');
	await zone.evaluate((e) => e.scrollIntoView({ block: 'center' }));
	const toucher = async (...liste: Pt[]) => {
		for (const [x, y] of liste) {
			const b = (await zone.boundingBox())!;
			await page.mouse.click(
				b.x + ((x - x0) / (x1 - x0)) * b.width,
				b.y + ((y1 - y) / (y1 - y0)) * b.height
			);
			await page.waitForTimeout(80);
		}
	};
	// Un seul outil dans la palette : pas de bouton, il est déjà pris
	const outil = async (nom: string) => {
		const bouton = cadre.getByRole('button', { name: nom, exact: true });
		if (await bouton.count()) await bouton.click();
	};
	let zeroRegle: Pt | null = null;
	/** Règle posée : le tracé s'accroche au millimètre ; l'élève lit la longueur et l'ajuste par ‹ › */
	const ajuster = async (longueur: number) => {
		if (!zeroRegle) return;
		const voulu = Math.round(longueur * 10);
		for (let k = 0; k < 12; k++) {
			const lu = Number(await cadre.getByRole('slider').first().getAttribute('aria-valuenow'));
			if (lu === voulu) return;
			retouches++;
			await cadre.getByRole('button', { name: lu < voulu ? '1 mm ›' : '‹ 1 mm' }).click();
		}
		throw new Error(`longueur ${voulu} mm jamais atteinte`);
	};
	const regle = async (zero: Pt, direction: Pt) => {
		zeroRegle = zero;
		await outil('Règle graduée');
		await toucher(zero, direction);
	};
	const cercle = async (centre: Pt, passant: Pt) => {
		await outil('Compas');
		await toucher(centre, passant);
		await ajuster(dist(centre, passant));
	};
	const { A, B, O } = pts;
	const triangle = enonce.match(/triangle ABC : AC = ([\d.,]+) cm ; BC = ([\d.,]+) cm/);
	const rayon = enonce.match(/cercle\(\w, rayon=([\d.,]+) cm\)/);
	if (triangle) {
		// Deux cercles ouverts sur la règle, puis les deux côtés ; faux : distances échangées
		let [a, b] = triangle.slice(1).map(nombre);
		if (!juste) [a, b] = [b, a];
		const n = dist(A, B);
		const u = (n * n + a * a - b * b) / (2 * n);
		const w = Math.sqrt(a * a - u * u);
		const [dx, dy] = [(B[0] - A[0]) / n, (B[1] - A[1]) / n];
		const C: Pt = [A[0] + u * dx - w * dy, A[1] + u * dy + w * dx];
		await regle(A, B);
		await cercle(A, vers(A, B, a));
		await regle(B, A);
		await cercle(B, vers(B, A, b));
		await outil('Segment');
		await toucher(A, C, B, C);
	} else if (enonce.includes('verifier: segment AB')) {
		// O12a ; faux : le cercle de rayon donné est ouvert d'un centimètre de trop
		const n = nombre(enonce.match(/segment AB = ([\d.,]+) cm/)![1]);
		const r = nombre(rayon![1]) + (juste ? 0 : 1);
		const bout: Pt = [A[0] + n, A[1]];
		await regle(A, bout);
		await outil('Segment');
		await toucher(A, bout);
		await cercle(A, bout);
		if (enonce.includes('cercle(B, rayon=')) {
			await regle(bout, A);
			await cercle(bout, [bout[0] - r, A[1]]);
		} else await cercle(A, [A[0] + r, A[1]]);
	} else if (O) {
		// Cercle de rayon donné ; faux : un demi-centimètre de trop
		const r = nombre(rayon![1]) + (juste ? 0 : 0.5);
		await regle(O, [O[0] + 5, O[1]]);
		await cercle(O, [O[0] + r, O[1]]);
	} else {
		// Milieu, puis les cercles demandés ; faux : milieu trop loin, ou premier cercle piqué en A
		// L'énoncé peut revenir deux fois dans l'instance : chaque cercle une seule fois
		const cercles = [...new Set(enonce.match(/cercle\(\w, passant=\w\)/g))].map((c) => [
			'',
			c[7],
			c[18]
		]);
		const decale = juste || cercles.length ? 0 : enonce.includes('grille') ? 2 : 0.6;
		const I = vers(A, B, dist(A, B) / 2 + decale);
		if (!enonce.includes('outils: compas\n')) {
			if (!enonce.includes('grille')) await regle(A, B);
			if (cercles.length || !enonce.includes('grille')) await outil('Point');
			await toucher(I);
			if (zeroRegle) await ajuster(dist(A, I));
		}
		const P: Record<string, Pt> = { ...pts, I };
		for (const [i, c] of cercles.entries())
			await (juste || i ? cercle(P[c[1]], P[c[2]]) : cercle(A, B));
	}
}

const file = dossiers.flatMap((d) =>
	readdirSync(d)
		.filter(
			(f) =>
				f.endsWith('.json') && readFileSync(join(d, f), 'utf8').includes('```figure-a-completer')
		)
		.map((f) => join(d, f))
);
const navigateur = await chromium.launch();
const contexte = await navigateur.newContext({ viewport: { width: 390, height: 1400 } });
const premiere = await contexte.newPage();
await login(premiere, origine, 'admin');
const bilan: string[] = [];

async function travailler(page: Page): Promise<void> {
	for (let f = file.shift(); f; f = file.shift()) {
		const { id } = JSON.parse(readFileSync(f, 'utf8'));
		const nom = f.split('/').pop()!.split('-')[0];
		for (const juste of [true, false]) {
			const verdicts: string[] = [];
			for (let t = 0; t < TOURS; t++) {
				try {
					const reponse = page.waitForResponse((r) => r.url().includes('/api/questions/generate/'));
					await page.goto(`${origine}/dashboard/admin/questions/${id}/preview`);
					const { instance } = await (await reponse).json();
					const cadre = page.locator('[role="tabpanel"]:visible');
					await cadre.waitFor();
					await page.getByRole('tab', { name: 'Contrôle blanc' }).click();
					await page.waitForTimeout(500);
					const enonce = JSON.stringify(instance).replaceAll('\\n', '\n').replaceAll('\\"', '"');
					await jouer(page, cadre, enonce, juste);
					await cadre.screenshot({
						path: join(sortie, `${nom}-${juste ? 'juste' : 'faux'}-${t}-avant.png`)
					});
					await cadre.getByRole('button', { name: 'Valider' }).click({ timeout: 4000 });
					await page.waitForTimeout(600);
					await cadre.screenshot({
						path: join(sortie, `${nom}-${juste ? 'juste' : 'faux'}-${t}.png`)
					});
					verdicts.push((await cadre.innerText()).match(/Question 1\s+(\S+)/)?.[1] ?? '?');
				} catch (e) {
					verdicts.push('ÉCHEC ' + String(e).split('\n')[0].slice(0, 90));
				}
			}
			bilan.push(`${nom} ${juste ? 'juste' : 'faux '} : ${verdicts.join(', ')}`);
		}
	}
}
await Promise.all([
	travailler(premiere),
	contexte.newPage().then(travailler),
	contexte.newPage().then(travailler)
]);
await navigateur.close();
console.log(bilan.sort().join('\n'));
console.log(`${retouches} retouche(s) d'un millimètre`);

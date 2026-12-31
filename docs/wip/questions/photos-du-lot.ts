/**
 * Photographie un lot de modèles au format iPhone, énoncé et correction, sans rien écrire en base.
 *
 * L'aperçu admin d'un modèle local quelconque sert de cadre : la réponse de l'API de génération est
 * remplacée par la question tirée ici, une variation à la fois. Planches de `PAR_PLANCHE` variations.
 *
 *   pnpm exec tsx docs/wip/questions/photos-du-lot.ts <dossier du lot> <dossier de sortie> <port> [filtre]
 */
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { chromium, type Page } from '@playwright/test';
import { createClient } from '@supabase/supabase-js';
import { generateInstance } from '../../../src/lib/questions/generator/instance-generator';
import type { QuestionTemplate } from '../../../src/lib/questions/types';
import { login } from '../../../scripts/voir/navigateur';
import { ACCOUNTS } from '../../../scripts/voir/logique';

const [dossier, sortie, port, filtre = ''] = process.argv.slice(2);
const origine = `http://localhost:${port}`;
const PAGES = 3;
const PAR_PLANCHE = 4;
mkdirSync(sortie, { recursive: true });

interface Photo {
	nom: string;
	instance: unknown;
	images: string[];
	deborde: string[];
}
const photos: Photo[] = [];
for (const f of readdirSync(dossier).filter((n) => n.endsWith('.json') && n.includes(filtre))) {
	const modele = JSON.parse(readFileSync(join(dossier, f), 'utf8'));
	modele.variations.forEach((v: unknown, i: number) => {
		const seul = { ...modele, id: modele.id ?? crypto.randomUUID(), variations: [v] };
		const r = generateInstance(seul as QuestionTemplate, 7 + i);
		if (!r.success) throw new Error(`${f} variation ${i + 1} : ${JSON.stringify(r)}`);
		photos.push({
			nom: `${f.replace('.json', '')} v${i + 1}`,
			instance: r.instance,
			images: [],
			deborde: []
		});
	});
}

const env = readFileSync('.env.local', 'utf8');
const lire = (cle: RegExp) =>
	env
		.match(cle)?.[1]
		.trim()
		.replace(/^["']|["']$/g, '') ?? '';
const url = lire(/^PUBLIC_SUPABASE_URL=(.*)$/m);
if (!/127\.0\.0\.1|localhost/.test(url)) throw new Error('base non locale : arrêt');
const base = createClient(url, lire(/^PUBLIC_SUPABASE_(?:ANON|PUBLISHABLE)_KEY=(.*)$/m));
const compte = ACCOUNTS.admin[0];
await base.auth.signInWithPassword({ email: compte.email, password: compte.password });
const { data } = await base.from('question_templates').select('id').limit(1).single();
if (!data) throw new Error('aucun modèle dans la base locale');

const navigateur = await chromium.launch();
const contexte = await navigateur.newContext({
	viewport: { width: 390, height: 2600 },
	deviceScaleFactor: 1.5,
	hasTouch: true,
	isMobile: true
});
const premiere = await contexte.newPage();
await login(premiere, origine, 'admin');

const debordements = (page: Page) =>
	page.evaluate(() => {
		const r: string[] = [];
		for (const e of document.querySelectorAll<HTMLElement>('[role="tabpanel"] *')) {
			const b = e.getBoundingClientRect();
			// Une formule est coupée au bord de la carte avant de sortir de l'écran
			const bord = String(e.className).includes('math') ? innerWidth - 12 : innerWidth + 1;
			if (b.width && b.right > bord && !e.closest('svg') && !e.closest('.sr-only'))
				r.push(`${e.tagName}.${String(e.className).slice(0, 30)} ${Math.round(b.right)}`);
		}
		return r.slice(0, 2);
	});

const file = [...photos];
async function travailler(page: Page): Promise<void> {
	let courante: Photo | undefined;
	await page.route('**/api/questions/generate/**', (route) =>
		route.fulfill({ json: { success: true, instance: courante?.instance } })
	);
	courante = file.shift();
	if (!courante) return;
	await page.goto(`${origine}/dashboard/admin/questions/${data!.id}/preview`);
	const cadre = page.locator('[role="tabpanel"]:visible');
	while (courante) {
		await cadre.waitFor();
		// La bannière des notifications et le bouton « Signaler » cachent la carte
		const fermer = page.locator('button[aria-label*="ermer"]:visible').first();
		if (await fermer.count()) await fermer.click({ timeout: 1000 }).catch(() => undefined);
		await page.getByRole('tab', { name: 'Contrôle blanc' }).click();
		await page.waitForTimeout(500);
		// Figures chargées à la demande : la première photo d'une page montrait un cadre gris
		await page.locator('.figure-chargement').first().waitFor({ state: 'detached' });
		courante.deborde.push(...(await debordements(page)));
		courante.images.push((await cadre.screenshot()).toString('base64'));
		await page.getByRole('tab', { name: 'En classe' }).click();
		await page.getByRole('button', { name: 'Voir le verso' }).click();
		const detail = cadre.getByRole('button', { name: 'Correction', exact: true });
		if (await detail.count()) await detail.first().click();
		// La tuile coupe la correction : on l'agrandit pour la lire en entier, figures comprises
		await page.evaluate(
			`for (const e of document.querySelectorAll('[role="tabpanel"] [style*="12rem"]')) e.setAttribute('style', e.getAttribute('style').replaceAll('12rem', '640px'))`
		);
		await page.locator('.figure-chargement').first().waitFor({ state: 'detached' });
		await page.waitForTimeout(400);
		courante.deborde.push(...(await debordements(page)).map((d) => 'correction ' + d));
		courante.images.push((await cadre.screenshot()).toString('base64'));
		courante = file.shift();
		if (courante) await page.getByRole('button', { name: 'Générer', exact: true }).click();
	}
}
await Promise.all([
	travailler(premiere),
	...Array.from({ length: PAGES - 1 }, async () => travailler(await contexte.newPage()))
]);

const planche = await navigateur.newPage({ viewport: { width: 1640, height: 800 } });
for (let i = 0; i < photos.length; i += PAR_PLANCHE) {
	const html = photos
		.slice(i, i + PAR_PLANCHE)
		.map(
			(p) =>
				`<div style="width:400px"><b>${p.nom}</b>${p.images.map((s) => `<img style="width:390px;border:1px solid #999" src="data:image/png;base64,${s}">`).join('')}</div>`
		)
		.join('');
	await planche.setContent(
		`<body style="margin:4px;display:flex;gap:8px;font:14px sans-serif">${html}</body>`
	);
	await planche.screenshot({
		path: join(sortie, `planche-${String(i / PAR_PLANCHE + 1).padStart(2, '0')}.png`),
		fullPage: true
	});
}
await navigateur.close();
const larges = photos.filter((p) => p.deborde.length);
writeFileSync(
	join(sortie, 'debordements.txt'),
	larges.map((p) => `${p.nom} : ${p.deborde.join(' | ')}`).join('\n')
);
console.log(
	`${photos.length} variations photographiées, ${larges.length} avec un élément trop large`
);
for (const p of larges.slice(0, 15)) console.log(p.nom, p.deborde);

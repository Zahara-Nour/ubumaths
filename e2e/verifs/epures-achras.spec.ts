import { readFileSync, readdirSync } from 'node:fs';
import { expect, test, type Page } from '@playwright/test';
import { dateDuJour } from '../../src/lib/games/comptes/comptes';
import { assertLocalServerEnv, login, PHONE, sql } from './helpers/carnet';

/**
 * Les Épures d'Achras (chantier `epures-achras`, étape 4) : la première médiatrice construite
 * au toucher, sur un écran de téléphone ; fausse, puis trop longue, puis gagnée. Trois réponses
 * enregistrées, l'épure 2 ouverte, l'avancement gardé après rechargement.
 *
 * L'épure du jour (2026-12-24) : gagnée au toucher, elle entre au classement de l'école. Seule la
 * médiatrice est publiée pendant ce test, quel que soit le jour où il tourne.
 *
 *   VERIFS_PORT=5181 pnpm test:verifs epures-achras --project=ordi-chrome
 *
 * Les traces et les modèles posés par le test sont effacés ; la gidouille du jour reste.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.use({ viewport: PHONE });
// L'un après l'autre : l'épure du jour masque des modèles que les autres tests jouent
test.describe.configure({ mode: 'default' });

const STUDENT = 'eleve01@local.test';
const DOSSIER = 'scripts/questions/epures-lot1';
const MODELES = readdirSync(DOSSIER)
	.filter((f) => f.endsWith('.json'))
	.sort()
	.map((f) => JSON.parse(readFileSync(`${DOSSIER}/${f}`, 'utf8')));
let startedAt = '';
/** Les modèles posés par le test : lui seul les retire */
const poses: string[] = [];

test.beforeEach(() => {
	test.skip(test.info().project.name !== 'ordi-chrome', 'écrit en base : un seul navigateur');
});

test.beforeAll(async () => {
	assertLocalServerEnv();
	for (const m of MODELES) {
		const rows = await sql<{ id: string }>(
			`insert into question_templates (id, title, type, level, grades, delay, status, variations)
			 values ($1, $2, 'fill_in_blanks', $3, $4, $5, 'published', $6)
			 on conflict (id) do nothing returning id::text`,
			[m.id, m.title, m.level, m.grades, m.delay, JSON.stringify(m.variations)]
		);
		poses.push(...rows.map((r) => r.id));
	}
	[{ now: startedAt }] = await sql<{ now: string }>('select now()::text as now');
});

const traces = () =>
	sql<{ id: string; success: boolean }>(
		`select a.id::text, a.success from skill_attempts a join profiles p on p.id = a.student_id
		  where p.email = $1 and a.place = 'recreation' and a.template_id = $2
		    and a.created_at >= $3::timestamptz order by a.created_at`,
		[STUDENT, MODELES[0].id, startedAt]
	);

test.afterAll(async () => {
	if (!startedAt) return;
	await sql('delete from skill_attempts where id::text = any($1)', [
		(await traces()).map((t) => t.id)
	]);
	await sql('delete from srs_card_stats where card_reference_id::text = any($1)', [poses]);
	await sql('delete from question_templates where id::text = any($1)', [poses]);
});

/** Centre à l'écran du point nommé de la figure (son nom est un bouton de la figure) */
async function point(page: Page, nom: string) {
	const boite = await page.getByRole('button', { name: `Point ${nom}`, exact: true }).boundingBox();
	if (!boite) throw new Error(`point ${nom} introuvable`);
	return { x: boite.x + boite.width / 2, y: boite.y + boite.height / 2 };
}

test('médiatrice au toucher : fausse, trop longue, puis gagnée', async ({ page }) => {
	await login(page, STUDENT, 'local-eleve');
	await page.goto('/games/epures');
	await page.waitForLoadState('networkidle');
	const compteur = page.getByTestId('compteur-gestes');
	const verifier = page.getByRole('button', { name: 'Vérifier' });
	await expect(compteur).toHaveText(/Gestes : 0 sur 3/);
	await expect(page.getByRole('button', { name: 'Épure 2, fermée' })).toBeDisabled();
	await page.screenshot({ path: '.captures/verifs/epures-depart.png', fullPage: true });

	await page.getByTestId('zone-de-trace').scrollIntoViewIfNeeded();
	const a = await point(page, 'A');
	const b = await point(page, 'B');
	const toucher = ({ x, y }: { x: number; y: number }) => page.mouse.click(x, y);

	await page.getByRole('button', { name: 'Compas', exact: true }).click();
	for (const p of [a, b, b, a]) await toucher(p);
	await expect(compteur).toHaveText(/Gestes : 2 sur 3/);
	await verifier.click();
	await expect.poll(async () => (await traces()).map((t) => t.success)).toEqual([false]);

	// Les deux croisements des cercles : à √3/2 de [AB], de part et d'autre du milieu
	const h = Math.sqrt(3) / 2;
	const m = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
	const p = { x: m.x - (b.y - a.y) * h, y: m.y + (b.x - a.x) * h };
	const q = { x: m.x + (b.y - a.y) * h, y: m.y - (b.x - a.x) * h };
	await page.getByRole('button', { name: /^(Règle|Droite)$/ }).click();
	await toucher(p);
	await toucher(q);
	await expect(compteur).toHaveText(/Gestes : 3 sur 3/);

	await page.getByRole('button', { name: 'Compas', exact: true }).click();
	await toucher(p);
	await toucher(a);
	await expect(compteur).toHaveText(/Gestes : 4 sur 3/);
	await verifier.click();
	await expect(page.getByText('Juste, mais en 4 gestes : on peut en 3.')).toBeVisible();
	await expect(page.getByRole('button', { name: 'Épure 2', exact: true })).toBeEnabled();
	await expect.poll(async () => (await traces()).map((t) => t.success)).toEqual([false, true]);
	await page.screenshot({ path: '.captures/verifs/epures-trop-longue.png', fullPage: true });

	await page.getByRole('button', { name: 'Effacer', exact: true }).click();
	await verifier.click();
	await expect(page.getByText('Épure gagnée en 3 gestes.')).toBeVisible();
	await expect(page.getByText(/gidouille/i).last()).toBeVisible();
	await expect
		.poll(async () => (await traces()).map((t) => t.success))
		.toEqual([false, true, true]);
	await page.screenshot({ path: '.captures/verifs/epures-gagnee.png', fullPage: true });

	await page.reload();
	await expect(page.getByRole('button', { name: 'Épure 1, gagnée' })).toBeVisible();
});

test('les 20 figures, sans compte', async ({ page }) => {
	await page.addInitScript(() =>
		localStorage.setItem(
			'chiphre:epures-achras:epures',
			JSON.stringify({ gagnees: Array.from({ length: 19 }, (_, i) => i + 1), justes: [] })
		)
	);
	await page.goto('/games/epures');
	await page.waitForLoadState('networkidle');
	await expect(page.getByRole('link', { name: 'Connecte-toi' })).toBeVisible();
	for (let n = 1; n <= 20; n++) {
		await page.getByRole('button', { name: new RegExp(`^Épure ${n}(,|$)`) }).click();
		await expect(page.getByRole('heading', { name: `Épure ${n}`, exact: true })).toBeVisible();
		await expect(page.getByTestId('zone-de-trace')).toBeAttached();
		await page
			.getByRole('group', { name: /construis/ })
			.screenshot({ path: `.captures/verifs/epures-${String(n).padStart(2, '0')}.png` });
	}
	expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(390);
});

test('épure du jour : gagnée, elle entre au classement', async ({ page }) => {
	const autres = MODELES.slice(1).map((m) => m.id);
	const lignes = () =>
		sql<{ jour: string }>(
			`select w.played_on::text as jour from epures_daily_wins w
			   join profiles p on p.id = w.student_id
			  where p.email = $1 and w.played_on = $2::date`,
			[STUDENT, dateDuJour()]
		);
	const effacer = () =>
		sql(
			`delete from epures_daily_wins w using profiles p
			  where p.id = w.student_id and p.email = $1 and w.played_on = $2::date`,
			[STUDENT, dateDuJour()]
		);
	// Remis dans leur état : seuls les modèles alors publiés sont republiés
	const caches = await sql<{ id: string }>(
		`update question_templates set status = 'draft'
		  where id::text = any($1) and status = 'published' returning id::text`,
		[autres]
	);
	await effacer();
	try {
		await login(page, STUDENT, 'local-eleve');
		await page.goto('/games/epures');
		await page.waitForLoadState('networkidle');
		await page.getByRole('button', { name: 'Épure du jour', exact: true }).click();
		await expect(page.getByText('Classement de l’école, ce mois-ci')).toBeVisible();
		const compteur = page.getByTestId('compteur-gestes');
		await expect(compteur).toHaveText(/Gestes : 0 sur 3/);
		await page.screenshot({ path: '.captures/verifs/epures-jour-depart.png', fullPage: true });

		// Choisir un outil peut faire défiler la page : A et B relus après chaque choix
		await page.getByRole('button', { name: 'Compas', exact: true }).click();
		let a = await point(page, 'A');
		let b = await point(page, 'B');
		for (const c of [a, b, b, a]) await page.mouse.click(c.x, c.y);
		await expect(compteur).toHaveText(/Gestes : 2 sur 3/);
		await page.getByRole('button', { name: /^(Règle|Droite)$/ }).click();
		a = await point(page, 'A');
		b = await point(page, 'B');
		const h = Math.sqrt(3) / 2;
		const m = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
		await page.mouse.click(m.x - (b.y - a.y) * h, m.y + (b.x - a.x) * h);
		await page.mouse.click(m.x + (b.y - a.y) * h, m.y - (b.x - a.x) * h);
		await expect(compteur).toHaveText(/Gestes : 3 sur 3/);
		await page.getByRole('button', { name: 'Vérifier' }).click();

		await expect(page.getByText('Épure gagnée en 3 gestes.')).toBeVisible();
		await expect(page.getByText('Épure du jour gagnée. Tu peux la refaire.')).toBeVisible();
		await expect(page.getByRole('listitem').filter({ hasText: '(toi)' })).toContainText('épure');
		// La figure gagnée reste à l'écran quand le classement se recharge
		await expect(compteur).toHaveText(/Gestes : 3 sur 3/);
		expect(await lignes()).toHaveLength(1);
		await page.screenshot({ path: '.captures/verifs/epures-jour-gagnee.png', fullPage: true });

		await page.getByRole('listitem').filter({ hasText: '(toi)' }).scrollIntoViewIfNeeded();
		await page.screenshot({ path: '.captures/verifs/epures-jour-classement.png' });

		await page.getByRole('button', { name: 'Refaire l’épure' }).click();
		await expect(compteur).toHaveText(/Gestes : 0 sur 3/);
		await expect(page.getByRole('button', { name: 'Refaire l’épure' })).toBeHidden();
		expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(
			390
		);
	} finally {
		await effacer();
		await sql(`update question_templates set status = 'published' where id::text = any($1)`, [
			caches.map((c) => c.id)
		]);
	}
});

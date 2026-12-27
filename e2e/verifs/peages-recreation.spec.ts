import { readFileSync } from 'node:fs';
import { expect, test, type Page } from '@playwright/test';
import { dateDuJour } from '../../src/lib/games/comptes/comptes';
import { NOMBRE_GRILLES, grilleDe, type Partie } from '../../src/lib/games/peages/peages';
import { assertLocalServerEnv, login, PHONE, sql } from './helpers/carnet';

/**
 * Les Péages d'Empoche-les-Bains (chantier `peages`, PR 3), sur un écran de téléphone :
 * - un visiteur joue le premier Péage, ouvre le deuxième, et garde son avancement ;
 * - les 21 grilles tiennent dans la largeur de l'écran ;
 * - un élève réussit l'Écluse du jour : une réponse, une place au classement.
 *
 *   VERIFS_PORT=5181 pnpm test:verifs 'verifs/peages-recreation\.spec' --project=ordi-chrome
 *
 * Les traces, le jour réussi et le modèle posés par le test sont effacés ; la gidouille reste.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.use({ viewport: PHONE });

const STUDENT = 'eleve01@local.test';
const MODELE = JSON.parse(
	readFileSync('scripts/questions/traverser-modeles/06-traverser-distances-grande.json', 'utf8')
);

test.beforeEach(() => {
	test.skip(test.info().project.name !== 'ordi-chrome', 'écrit en base : un seul navigateur');
});

async function tracer(page: Page, partie: Partie) {
	for (const c of grilleDe(partie)!.chemin) {
		await page
			.getByRole('button', { name: new RegExp(`^ligne ${c.ligne}, colonne ${c.col} :`) })
			.click();
	}
}

const debordement = (page: Page) =>
	page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);

test('visiteur : le premier Péage, puis l’avancement gardé', async ({ page }) => {
	await page.goto('/games/peages');
	await page.waitForLoadState('networkidle');
	await expect(page.getByRole('link', { name: 'Connecte-toi' })).toBeVisible();
	await expect(page.getByRole('button', { name: 'Péage 2, fermé' })).toBeDisabled();
	await page.screenshot({ path: '.captures/verifs/peages-depart.png', fullPage: true });
	await tracer(page, { kind: 'grille', campagne: 'peages', numero: 1 });
	await expect(page.getByText(/Tu es à la sortie avec/)).toBeVisible();
	await page.getByRole('button', { name: 'Vérifier' }).click();
	await expect(page.getByText(/le compte est bon/)).toBeVisible();
	await page.screenshot({ path: '.captures/verifs/peages-juste.png', fullPage: true });
	await page.reload();
	await expect(page.getByRole('button', { name: 'Péage 1, réussi' })).toBeVisible();
	await expect(page.getByRole('button', { name: 'Péage 2', exact: true })).toBeEnabled();
});

test('les 21 grilles tiennent sur un téléphone', async ({ page }) => {
	await page.addInitScript(() => {
		const tout = (n: number) => JSON.stringify(Array.from({ length: n }, (_, i) => i + 1));
		localStorage.setItem('chiphre:peages:peages', tout(12));
		localStorage.setItem('chiphre:peages:ecluses', tout(9));
	});
	await page.goto('/games/peages');
	await page.waitForLoadState('networkidle');
	for (const [campagne, onglet, une, reussi] of [
		['peages', /^Les Péages/, 'Péage', 'réussi'],
		['ecluses', /^Les Écluses/, 'Écluse', 'réussie']
	] as const) {
		await page.getByRole('button', { name: onglet }).click();
		for (let n = 1; n <= NOMBRE_GRILLES[campagne]; n++) {
			await page.getByRole('button', { name: `${une} ${n}, ${reussi}` }).click();
			await expect(page.getByRole('heading', { name: `${une} ${n}`, exact: true })).toBeVisible();
			expect(await debordement(page)).toBeLessThanOrEqual(0);
			await page
				.getByRole('group', { name: new RegExp(`^${une} ${n}\\. Trace`) })
				.screenshot({ path: `.captures/verifs/peages-${campagne}-${n}.png` });
		}
	}
	await page.getByRole('button', { name: 'Libre', exact: true }).click();
	await expect(page.getByRole('heading', { name: 'Écluse libre' })).toBeVisible();
});

test('élève : l’Écluse du jour, comptée une fois au classement', async ({ page }) => {
	assertLocalServerEnv();
	const [{ now, id: eleve }] = await sql<{ now: string; id: string }>(
		'select now()::text as now, id::text from profiles where email = $1',
		[STUDENT]
	);
	const poses = await sql<{ id: string }>(
		`insert into question_templates (id, title, type, level, grades, delay, status, variations)
		 values ($1, $2, 'fill_in_blanks', $3, $4, $5, 'published', $6)
		 on conflict (id) do nothing returning id::text`,
		[
			MODELE.id,
			MODELE.title,
			MODELE.level,
			MODELE.grades,
			MODELE.delay,
			JSON.stringify(MODELE.variations)
		]
	);
	const traces = () =>
		sql<{ success: boolean }>(
			`select success from skill_attempts where student_id = $1 and place = 'recreation'
			    and template_id = $2 and created_at >= $3::timestamptz`,
			[eleve, MODELE.id, now]
		);
	try {
		await login(page, STUDENT, 'local-eleve');
		await page.goto('/games/peages');
		await page.waitForLoadState('networkidle');
		await page.getByRole('button', { name: /^Écluse du jour/ }).click();
		const date = dateDuJour();
		await tracer(page, { kind: 'jour', campagne: 'ecluses', date });
		await expect(page.getByText('Tu es à la sortie. Avec quel nombre ?')).toBeVisible();
		await page.screenshot({ path: '.captures/verifs/peages-jour.png', fullPage: true });
		await page.getByRole('button', { name: 'Vérifier' }).click();
		await expect(page.getByText('Ta journée compte déjà au classement.')).toBeVisible();
		await expect(page.getByText(/gidouille.*(jour|gagnée)/i).last()).toBeVisible();
		await expect.poll(async () => (await traces()).map((t) => t.success)).toEqual([true]);
		await page.reload();
		await page.waitForLoadState('networkidle');
		await page.getByRole('button', { name: /^Péage du jour/ }).click();
		await expect(page.getByText('Ta journée compte déjà au classement.')).toBeVisible();
		await expect(page.getByText(/\(toi\)/)).toBeVisible();
		await page.screenshot({ path: '.captures/verifs/peages-classement.png', fullPage: true });
	} finally {
		await sql('delete from peages_daily_wins where student_id = $1 and created_at >= $2', [
			eleve,
			now
		]);
		await sql(
			`delete from skill_attempts where student_id = $1 and place = 'recreation'
			    and template_id = $2 and created_at >= $3::timestamptz`,
			[eleve, MODELE.id, now]
		);
		if (poses.length === 1) {
			await sql('delete from srs_card_stats where card_reference_id = $1', [MODELE.id]);
			await sql('delete from question_templates where id = $1', [MODELE.id]);
		}
	}
});

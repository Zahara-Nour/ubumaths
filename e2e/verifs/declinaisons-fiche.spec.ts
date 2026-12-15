import { mkdir } from 'node:fs/promises';
import { expect, test } from '@playwright/test';
import { login, sql, TEACHER } from './helpers/carnet';

/**
 * Déclinaisons d'une fiche dans l'éditeur (ADR 0050, PR 2b-2), sur la base locale
 * ===============================================================================
 *
 * Une fiche au brouillon du prof local, trois exercices, posée par SQL puis effacée. Le test joue
 * les gestes de l'éditeur que `pnpm voir` ne joue pas :
 * 1. « Ajouter une déclinaison » : la carte « Déclinaisons » apparaît, chaque exercice a sa
 *    pastille « Toutes ».
 * 2. Réserver le 3e exercice aux Autonomes (cases de la pastille, Principale décochée) : pastille
 *    « Réservé à : Autonomes », numéro « 2+ ».
 * 3. Décocher la Principale du 1er : refusé (« + » en tête), la pastille reste « Toutes ».
 * 4. Onglet PDF : menu « Déclinaison à imprimer », Principale par défaut, Autonomes au choix.
 *
 *   VERIFS_PORT=<port> bash scripts/with-db-lock.sh pnpm test:verifs declinaisons-fiche
 *
 * Captures : `.captures/verifs/declinaisons/`.
 */

const SHOTS_DIR = '.captures/verifs/declinaisons';
const TITLE = `Verifs déclinaisons ${Date.now().toString(36)}`;

let worksheetId: string;

test.describe.configure({ mode: 'serial' });

test.beforeAll(async () => {
	await mkdir(SHOTS_DIR, { recursive: true });
	const [teacher] = await sql<{ id: string }>('select id from auth.users where email = $1', [
		TEACHER.email
	]);
	const exercises = await sql<{ id: string; version: string }>(
		`select e.id, v.id as version
		   from exercises e join exercise_versions v on v.exercise_id = e.id and v.number = 1
		  where e.created_by = $1 order by e.created_at limit 3`,
		[teacher.id]
	);
	expect(exercises).toHaveLength(3);
	const [worksheet] = await sql<{ id: string }>(
		`insert into worksheets (title, type, status, created_by)
		 values ($1, 'worksheet', 'draft', $2) returning id`,
		[TITLE, teacher.id]
	);
	worksheetId = worksheet.id;
	for (const [i, exercise] of exercises.entries()) {
		await sql(
			`insert into worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points)
			 values ($1, $2, $3, $4, 1)`,
			[worksheetId, exercise.id, exercise.version, i]
		);
	}
});

test.afterAll(async () => {
	if (worksheetId) await sql('delete from worksheets where id = $1', [worksheetId]);
});

test('déclinaisons : ajouter, réserver un exercice, refus du « + » en tête, PDF', async ({
	page
}) => {
	await login(page, TEACHER.email, TEACHER.password);
	await page.goto(`/dashboard/teacher/contenu/worksheets/${worksheetId}`);
	// Clic avant l'hydratation = perdu : attendre la page prête
	await page.waitForLoadState('networkidle');

	// 1. Ajouter une déclinaison
	await page.getByRole('button', { name: 'Ajouter une déclinaison' }).click();
	await page.getByLabel('Nom de la déclinaison').fill('Autonomes');
	await page.getByRole('button', { name: 'Ajouter', exact: true }).click();
	await expect(page.getByText('Déclinaisons', { exact: true })).toBeVisible();
	const badges = page.getByTitle('Déclinaisons qui contiennent cet exercice');
	await expect(badges).toHaveCount(3);
	await expect(badges.nth(2)).toHaveText('Toutes');

	// 2. Réserver le 3e exercice aux Autonomes
	await badges.nth(2).click();
	await page.getByRole('checkbox', { name: 'Principale' }).click();
	await page.keyboard.press('Escape');
	await expect(badges.nth(2)).toHaveText('Réservé à : Autonomes');
	await expect(page.getByText('2+', { exact: true })).toBeVisible();
	await page.screenshot({ path: `${SHOTS_DIR}/editeur.png`, fullPage: true });

	// 3. Décocher la Principale du 1er : refusé
	await badges.nth(0).click();
	await page.getByRole('checkbox', { name: 'Principale' }).click();
	await page.keyboard.press('Escape');
	await expect(
		page.getByText(/La fiche doit commencer par un exercice de la Principale/)
	).toBeVisible();
	await expect(badges.nth(0)).toHaveText('Toutes');

	// 4. Onglet PDF : menu de déclinaison
	await page.getByRole('tab', { name: 'PDF' }).click();
	const menu = page.getByLabel('Déclinaison à imprimer');
	await expect(menu).toHaveText(/Principale/);
	await menu.click();
	await page.getByRole('option', { name: 'Autonomes' }).click();
	await expect(menu).toHaveText(/Autonomes/);
	await page.screenshot({ path: `${SHOTS_DIR}/pdf.png`, fullPage: true });
});

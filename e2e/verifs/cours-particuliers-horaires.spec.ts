import { expect, test, type Page } from '@playwright/test';
import { mkdirSync } from 'node:fs';
import { assertLocalServerEnv, login, PHONE, sql, TEACHER } from './helpers/carnet';

/**
 * Cours particuliers : des cours datés, à heure libre (chantier `horaires-cours-particuliers`)
 * ==========================================================================================
 *
 * Le prof ajoute un cours un samedi à 17 h 20, puis un cours par semaine ; il en déplace un seul,
 * en annule un seul, le rétablit, puis arrête la suite. Le cahier de texte suit les dates.
 *
 * Base LOCALE seulement. Le test crée SA classe dans l'école de cours particuliers locale et
 * l'efface à la fin (ses cours partent avec elle).
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

const SHOTS = '.captures/verifs/horaires';
const CLASS_NAME = `ZZ Horaires ${process.pid}`;

let classId = '';

/** Jour à venir, `AAAA-MM-JJ` : le prochain `weekday` (0 = dimanche) après une semaine. */
function upcoming(weekday: number, extraWeeks = 0): string {
	const day = new Date(Date.now() + 7 * 86_400_000);
	while (day.getUTCDay() !== weekday) day.setUTCDate(day.getUTCDate() + 1);
	day.setUTCDate(day.getUTCDate() + 7 * extraWeeks);
	return day.toISOString().slice(0, 10);
}

async function lessons() {
	return sql<{ day: string; start: string; status: string }>(
		`select lesson_date::text as day, to_char(start_time, 'HH24:MI') as start, status
		   from class_lessons where class_id = $1 order by lesson_date`,
		[classId]
	);
}

async function choose(page: Page, label: string, option: string) {
	await page.getByRole('dialog').getByLabel(label, { exact: true }).click();
	await page.getByRole('option', { name: option, exact: true }).click();
}

test.beforeAll(async () => {
	assertLocalServerEnv();
	mkdirSync(SHOTS, { recursive: true });
	const [school] = await sql<{ id: string }>(
		`select id from schools where is_private_lessons limit 1`
	);
	test.skip(!school, 'aucune école de cours particuliers dans la base locale');
	const [row] = await sql<{ id: string }>(
		`insert into classes (name, school_id, is_active, join_code)
		 values ($1, $2, true, $3) returning id`,
		[CLASS_NAME, school.id, crypto.randomUUID().slice(0, 8).toUpperCase()]
	);
	classId = row.id;
});

test.afterAll(async () => {
	if (classId) await sql(`delete from classes where id = $1`, [classId]);
});

test('cours datés : ajouter, répéter, déplacer, annuler, rétablir, arrêter ; le cahier suit', async ({
	page
}) => {
	test.setTimeout(120_000);
	const saturday = upcoming(6);
	const wednesday = upcoming(3);

	await login(page, TEACHER.email, TEACHER.password);
	await page.goto(`/dashboard/teacher/classes?classe=${classId}`);
	await page.waitForLoadState('networkidle');

	const panel = page.getByRole('tabpanel');
	await expect(panel.getByText('Aucun cours prévu.')).toBeVisible();
	// La grille du lycée n'est plus dessinée sous une classe de cours particuliers
	await expect(panel.getByText('Pause')).toHaveCount(0);
	await expect(panel.getByText("Modifier l'Emploi du Temps")).toHaveCount(0);

	// Une seule fois, un samedi à 17 h 20
	await panel.getByRole('button', { name: 'Ajouter un cours' }).click();
	const dialog = page.getByRole('dialog');
	await dialog.getByLabel('Jour').fill(saturday);
	await dialog.getByLabel('Début').fill('17:20');
	await page.screenshot({ path: `${SHOTS}/ajouter.png` });
	await dialog.getByRole('button', { name: 'Ajouter', exact: true }).click();
	await expect(page.getByText('Cours ajouté', { exact: true })).toBeVisible();
	expect(await lessons()).toEqual([{ day: saturday, start: '17:20', status: 'planned' }]);

	// Chaque semaine, quatre mercredis
	await panel.getByRole('button', { name: 'Ajouter un cours' }).click();
	await dialog.getByLabel('Jour').fill(wednesday);
	await dialog.getByLabel('Début').fill('10:05');
	await choose(page, 'Répétition', 'Chaque semaine');
	await dialog.getByLabel('Jusqu’au (facultatif)').fill(upcoming(3, 3));
	await page.screenshot({ path: `${SHOTS}/chaque-semaine.png` });
	await dialog.getByRole('button', { name: 'Ajouter', exact: true }).click();
	await expect(page.getByText('4 cours ajoutés')).toBeVisible();
	await expect(panel.getByText('10h05 - 11h05')).toHaveCount(4);

	// Déplacer le premier mercredi seulement
	const firstWeekly = panel.getByRole('listitem').filter({ hasText: '10h05 - 11h05' }).first();
	await firstWeekly.getByRole('button', { name: 'Déplacer' }).click();
	await dialog.getByLabel('Début').fill('14:30');
	await dialog.getByRole('button', { name: 'Déplacer', exact: true }).click();
	await expect(page.getByText('Cours déplacé', { exact: true })).toBeVisible();
	await expect(panel.getByText('Prévu d’abord')).toHaveCount(1);
	await expect(panel.getByText('10h05 - 11h05')).toHaveCount(3);

	// Annuler le suivant, puis le rétablir
	await firstWeekly.getByRole('button', { name: 'Annuler' }).click();
	await dialog.getByRole('button', { name: 'Annuler le cours' }).click();
	await expect(panel.getByText('Annulé', { exact: true })).toBeVisible();
	await page.screenshot({ path: `${SHOTS}/liste.png`, fullPage: true });
	await page.setViewportSize(PHONE);
	await panel.getByText('Prochains cours').scrollIntoViewIfNeeded();
	await page.screenshot({ path: `${SHOTS}/liste-telephone.png` });
	await page.setViewportSize({ width: 1280, height: 800 });
	await panel.getByRole('button', { name: 'Rétablir' }).click();
	await expect(panel.getByText('Annulé', { exact: true })).toHaveCount(0);

	// Arrêter la suite : il ne reste que le samedi et le cours déplacé
	await firstWeekly.getByRole('button', { name: 'Annuler' }).click();
	await choose(page, 'Quels cours', 'Celui-ci et les suivants');
	await dialog.getByRole('button', { name: 'Annuler le cours' }).click();
	await expect(page.getByText('3 cours retirés')).toBeVisible();
	expect((await lessons()).map((l) => l.start).sort()).toEqual(['14:30', '17:20']);

	// Cahier de texte : le samedi s'ouvre, et sert d'échéance
	const monday = new Date(Date.parse(`${saturday}T00:00:00Z`) - 5 * 86_400_000)
		.toISOString()
		.slice(0, 10);
	await page.goto(`/dashboard/teacher/cahier-texte?class=${classId}&week=${monday}`);
	await page.waitForLoadState('networkidle');
	await page.screenshot({ path: `${SHOTS}/cahier.png`, fullPage: true });
	await expect(page.getByText('Cours prévu').first()).toBeVisible();
});

test('vacances : à la main, un cours régulier saute, se maintient, puis ressaute ; académie', async ({
	page
}) => {
	test.setTimeout(120_000);
	await sql(`delete from class_lessons where class_id = $1`, [classId]);
	const statuses = async () => (await lessons()).map((l) => l.status);

	await login(page, TEACHER.email, TEACHER.password);
	await page.goto(`/dashboard/teacher/classes?classe=${classId}`);
	await page.waitForLoadState('networkidle');
	const panel = page.getByRole('tabpanel');
	const dialog = page.getByRole('dialog');
	await expect(panel.getByText('Aucune : les cours ont lieu toute l’année.')).toBeVisible();

	// À la main : le deuxième mercredi est en vacances
	await panel.getByRole('button', { name: 'Régler les vacances' }).click();
	await choose(page, 'Quelles vacances', 'Écrites à la main');
	await dialog.getByRole('button', { name: 'Enregistrer' }).click();
	await expect(panel.getByText('Écrites à la main.')).toBeVisible();
	await panel.getByRole('button', { name: 'Ajouter des vacances' }).click();
	await dialog.getByLabel('Nom').fill('ZZ Pause');
	await dialog.getByLabel('Du', { exact: true }).fill(upcoming(3, 1));
	await dialog.getByLabel('Au', { exact: true }).fill(upcoming(3, 1));
	await dialog.getByRole('button', { name: 'Enregistrer' }).click();
	await expect(panel.getByText('ZZ Pause')).toBeVisible();

	await panel.getByRole('button', { name: 'Ajouter un cours' }).click();
	await dialog.getByLabel('Jour').fill(upcoming(3));
	await dialog.getByLabel('Début').fill('10:05');
	await choose(page, 'Répétition', 'Chaque semaine');
	await dialog.getByLabel('Jusqu’au (facultatif)').fill(upcoming(3, 2));
	await expect(dialog.getByText('Cours aussi pendant les vacances')).toBeVisible();
	await page.screenshot({ path: `${SHOTS}/vacances-ajouter.png` });
	await dialog.getByRole('button', { name: 'Ajouter', exact: true }).click();
	await expect(page.getByText('3 cours ajoutés, dont 1 pendant les vacances')).toBeVisible();
	expect(await statuses()).toEqual(['planned', 'skipped', 'planned']);
	await page.screenshot({ path: `${SHOTS}/vacances-liste.png`, fullPage: true });
	await page.setViewportSize(PHONE);
	await panel.getByText('Prochains cours').scrollIntoViewIfNeeded();
	await page.screenshot({ path: `${SHOTS}/vacances-telephone.png` });
	await page.setViewportSize({ width: 1280, height: 800 });

	await panel.getByRole('button', { name: 'Maintenir la série' }).click();
	await expect(panel.getByText('Chaque semaine, vacances comprises').first()).toBeVisible();
	expect(await statuses()).toEqual(['planned', 'planned', 'planned']);
	await panel.getByRole('button', { name: 'Sauter les vacances' }).click();
	await expect(panel.getByRole('button', { name: 'Maintenir la série' })).toBeVisible();
	expect(await statuses()).toEqual(['planned', 'skipped', 'planned']);

	// Académie : dates officielles (réseau), la période écrite à la main est remplacée
	await panel.getByRole('button', { name: 'Régler les vacances' }).click();
	await choose(page, 'Quelles vacances', 'Celles d’une académie');
	await choose(page, 'Académie', 'Lyon');
	await page.screenshot({ path: `${SHOTS}/vacances-academie-choix.png` });
	await dialog.getByRole('button', { name: 'Enregistrer' }).click();
	await expect(panel.getByText('Académie : Lyon.')).toBeVisible({ timeout: 15_000 });
	await expect(panel.getByText('ZZ Pause')).toHaveCount(0);
	await expect(panel.getByText(/^Vacances d/).first()).toBeVisible();
	await page.screenshot({ path: `${SHOTS}/vacances-academie.png`, fullPage: true });
});

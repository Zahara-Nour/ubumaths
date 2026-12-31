import { expect, test } from '@playwright/test';
import { assertLocalServerEnv, login, sql, TEACHER } from './helpers/carnet';

/**
 * Tableau de bord du prof : « Auto-détecter » pendant un cours particulier (écart M85)
 * ===================================================================================
 *
 * Base LOCALE seulement. Le test crée SA classe et un cours qui dure toute la journée de Paris,
 * puis l'efface à la fin. Le navigateur est réglé un samedi : le cours est proposé quand même ;
 * annulé, il ne l'est plus.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

const CLASS_NAME = `ZZ Particulier ${process.pid}`;
let classId = '';

test.beforeAll(async () => {
	assertLocalServerEnv();
	const [school] = await sql<{ id: string }>(
		`select id from schools where is_private_lessons limit 1`
	);
	test.skip(!school, 'aucune école de cours particuliers dans la base locale');
	const [row] = await sql<{ id: string }>(
		`insert into classes (name, school_id, is_active, join_code) values ($1, $2, true, $3)
		 returning id`,
		[CLASS_NAME, school.id, crypto.randomUUID().slice(0, 8).toUpperCase()]
	);
	classId = row.id;
	await sql(
		`insert into class_lessons (class_id, lesson_date, start_time, end_time)
		 values ($1, (now() at time zone 'Europe/Paris')::date, '00:00', '24:00')`,
		[classId]
	);
});

test.afterAll(async () => {
	if (classId) await sql(`delete from classes where id = $1`, [classId]);
});

test('la classe du cours particulier est proposée ; annulé, elle ne l’est plus', async ({
	page
}) => {
	const saturday = new Date();
	saturday.setDate(saturday.getDate() - ((saturday.getDay() + 1) % 7));
	await login(page, TEACHER.email, TEACHER.password);
	await page.clock.setFixedTime(saturday);
	await page.goto('/dashboard');
	await page.waitForLoadState('networkidle');

	const detect = page.getByRole('button', { name: 'Auto-détecter' });
	await detect.click();
	await expect(page.getByText(`Classe trouvée : ${CLASS_NAME} - (0h00-24h00)`)).toBeVisible();
	await expect(page.getByLabel('Classe affichée')).toContainText(CLASS_NAME);

	await sql(`update class_lessons set status = 'cancelled' where class_id = $1`, [classId]);
	await page.reload();
	await page.waitForLoadState('networkidle');
	await detect.click();
	// La base locale peut avoir un autre cours au même moment : seule la classe du test compte
	await expect(
		page.getByText(/Pas de cours aujourd'hui \(week-end\)|Classe trouvée/)
	).toBeVisible();
	await expect(page.getByText(`Classe trouvée : ${CLASS_NAME}`)).toHaveCount(0);
});

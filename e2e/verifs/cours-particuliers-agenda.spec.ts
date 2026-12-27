import { createHash, randomBytes } from 'node:crypto';
import { mkdirSync } from 'node:fs';
import { expect, test, type Page } from '@playwright/test';
import { assertLocalServerEnv, login, PHONE, sql, TEACHER } from './helpers/carnet';

/**
 * Cours particuliers : les prochains cours vus par l'élève et le parent (chantier
 * `horaires-cours-particuliers`, PR 3)
 * ==============================================================================
 *
 * Le prof règle le fuseau de l'élève sur Doha ; l'élève lit sur son tableau de bord l'heure de
 * chez lui puis celle de Paris, les vacances, un cours annulé ; le parent lit la même chose par
 * son lien du carnet.
 *
 * Base LOCALE seulement. Le test crée SA classe et SON adresse de parent, et les efface à la fin.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

const SHOTS = '.captures/verifs/horaires';
const STUDENT = { email: 'eleve08@local.test', password: 'local-eleve' };
const CLASS_NAME = `ZZ Agenda ${process.pid}`;
const TOKEN = randomBytes(32).toString('base64url');

let classId = '';
let contactId = '';

/** Un mercredi de janvier à venir : Doha a alors deux heures d'avance sur Paris. */
function winterWednesday(week: number): string {
	const now = new Date();
	const day = new Date(Date.UTC(now.getUTCFullYear() + 1, 0, 8));
	while (day.getUTCDay() !== 3) day.setUTCDate(day.getUTCDate() + 1);
	day.setUTCDate(day.getUTCDate() + 7 * week);
	return day.toISOString().slice(0, 10);
}

/** Ce que lisent l'élève et le parent, à l'identique. */
async function expectAgenda(page: Page) {
	const lessons = page.getByRole('listitem').filter({ hasText: '19h20 - 20h20 (17h20 à Paris)' });
	await expect(page.getByText('Prochains cours')).toBeVisible();
	await expect(page.getByText('Heure locale : Doha (Qatar)')).toBeVisible();
	await expect(lessons).toHaveCount(3);
	await expect(lessons.nth(1)).toContainText('Annulé');
	await expect(lessons.nth(2)).toContainText('Déplacé');
	await expect(page.getByText(/^Pas de cours du .* : vacances ZZ$/)).toBeVisible();
	await expect(page.getByText('Lyon')).toHaveCount(0);
}

test.beforeAll(async () => {
	assertLocalServerEnv();
	mkdirSync(SHOTS, { recursive: true });
	const [school] = await sql<{ id: string }>(
		`select id from schools where is_private_lessons limit 1`
	);
	test.skip(!school, 'aucune école de cours particuliers dans la base locale');
	const [classe] = await sql<{ id: string }>(
		`insert into classes (name, school_id, is_active, join_code)
		 values ($1, $2, true, $3) returning id`,
		[CLASS_NAME, school.id, crypto.randomUUID().slice(0, 8).toUpperCase()]
	);
	classId = classe.id;
	const [member] = await sql<{ student_id: string }>(
		`insert into class_members (class_id, student_id)
		 select $1, id from profiles where email = $2 returning student_id`,
		[classId, STUDENT.email]
	);
	await sql(`insert into class_carnet_settings (class_id, enabled) values ($1, true)`, [classId]);
	await sql(
		`insert into class_lessons (class_id, lesson_date, start_time, end_time, status, original_date, original_start_time)
		 values ($1, $2, '17:20', '18:20', 'planned', null, null),
		        ($1, $3, '17:20', '18:20', 'cancelled', null, null),
		        ($1, $4, '17:20', '18:20', 'planned', $3, '10:00')`,
		[classId, winterWednesday(0), winterWednesday(1), winterWednesday(2)]
	);
	await sql(
		`insert into class_holiday_settings (class_id, mode, academy) values ($1, 'academy', 'Lyon')`,
		[classId]
	);
	await sql(
		`insert into class_holidays (class_id, name, start_date, end_date)
		 values ($1, 'Vacances ZZ', $2::date + 2, $2::date + 5)`,
		[classId, winterWednesday(2)]
	);
	const [contact] = await sql<{ id: string }>(
		`insert into parent_contacts (student_id, email, status, confirmed_at, source)
		 values ($1, $2, 'confirmed', now(), 'teacher') returning id`,
		[member.student_id, `parent-agenda-${process.pid}@local.test`]
	);
	contactId = contact.id;
	await sql(`select issue_parent_carnet_link($1, $2, now() + interval '1 day')`, [
		contactId,
		createHash('sha256').update(TOKEN).digest('hex')
	]);
});

test.afterAll(async () => {
	if (contactId) {
		await sql(`delete from parent_carnet_links where contact_id = $1`, [contactId]);
		await sql(`delete from parent_contacts where id = $1`, [contactId]);
	}
	if (classId) await sql(`delete from classes where id = $1`, [classId]);
});

test('fuseau réglé par le prof, puis mêmes cours pour l’élève et le parent', async ({
	page,
	browser
}) => {
	test.setTimeout(120_000);

	await login(page, TEACHER.email, TEACHER.password);
	await page.goto(`/dashboard/teacher/classes?classe=${classId}`);
	await page.waitForLoadState('networkidle');
	const panel = page.getByRole('tabpanel');
	await panel.getByLabel('Fuseau de l’élève : Paris').click();
	await page.getByRole('option', { name: 'Doha (Qatar)' }).click();
	await expect(page.getByText('Fuseau enregistré')).toBeVisible();
	await expect(
		panel.getByText('L’élève et le parent lisent aussi leur heure locale : Doha (Qatar).')
	).toBeVisible();
	// Le prof garde l'heure de Paris
	await expect(panel.getByText('17h20 - 18h20')).toHaveCount(3);
	await page.screenshot({ path: `${SHOTS}/prof-fuseau.png`, fullPage: true });

	const student = await (await browser.newContext({ viewport: PHONE })).newPage();
	await login(student, STUDENT.email, STUDENT.password);
	await student.goto('/dashboard');
	await expectAgenda(student);
	await student.screenshot({ path: `${SHOTS}/eleve.png` });

	const parent = await (await browser.newContext({ viewport: PHONE })).newPage();
	await parent.goto(`/carnet/${TOKEN}`);
	await expectAgenda(parent);
	await parent.screenshot({ path: `${SHOTS}/parent.png` });

	await student.context().close();
	await parent.context().close();
});

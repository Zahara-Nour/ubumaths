import { mkdirSync } from 'node:fs';
import { expect, test } from '@playwright/test';
import { assertLocalServerEnv, login, PHONE, sql, TEACHER } from './helpers/carnet';

/**
 * Cours particuliers : le lien d'abonnement de Calendrier d'Apple (chantier
 * `horaires-cours-particuliers`, PR 4)
 * ==========================================================================
 *
 * Le prof crée le lien, l'agenda lit ses cours sans compte ; le lien remplacé rend une 404.
 * Base LOCALE seulement. Le test efface sa classe et rend au prof local l'état de départ.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

const SHOTS = '.captures/verifs/horaires';
const CLASS_NAME = `ZZ Abonnement ${process.pid}`;
const TEACHER_LINK = `teacher_id = (select id from profiles where email = $1)`;

let classId = '';
let otherClassId = '';
let saved: Record<string, unknown>[] = [];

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
	const [other] = await sql<{ id: string }>(
		`insert into classes (name, school_id, is_active, join_code)
		 values ($1, $2, true, $3) returning id`,
		[`${CLASS_NAME} bis`, school.id, crypto.randomUUID().slice(0, 8).toUpperCase()]
	);
	otherClassId = other.id;
	await sql(
		`insert into class_lessons (class_id, lesson_date, start_time, end_time)
		 values ($1, current_date + 7, '17:20', '18:20')`,
		[classId]
	);
	saved = await sql(
		`select teacher_id, token_hash, created_at, last_read_at from lesson_calendar_links where ${TEACHER_LINK}`,
		[TEACHER.email]
	);
	await sql(`delete from lesson_calendar_links where ${TEACHER_LINK}`, [TEACHER.email]);
});

test.afterAll(async () => {
	if (!classId) return;
	await sql(`delete from classes where id = any($1)`, [[classId, otherClassId].filter(Boolean)]);
	await sql(`delete from lesson_calendar_links where ${TEACHER_LINK}`, [TEACHER.email]);
	for (const link of saved) {
		await sql(`insert into lesson_calendar_links values ($1, $2, $3, $4)`, [
			link.teacher_id,
			link.token_hash,
			link.created_at,
			link.last_read_at
		]);
	}
});

test('créer le lien, le lire sans compte, le remplacer', async ({ page, playwright }) => {
	test.setTimeout(120_000);
	await login(page, TEACHER.email, TEACHER.password);
	await page.goto(`/dashboard/teacher/classes?classe=${classId}`);
	await page.waitForLoadState('networkidle');
	const panel = page.getByRole('tabpanel');
	const field = panel.getByLabel('Lien d’abonnement');

	await panel.getByRole('button', { name: 'Créer le lien' }).click();
	await expect(field).toHaveValue(/\/agenda\/[A-Za-z0-9_-]{43}$/);
	const first = await field.inputValue();
	await expect(panel.getByText('Aucun agenda ne l’a encore lu.')).toBeVisible();
	await field.scrollIntoViewIfNeeded();
	await page.screenshot({ path: `${SHOTS}/abonnement.png` });

	// Sans compte : aucun cookie
	const calendar = await playwright.request.newContext();
	const response = await calendar.get(first);
	expect(response.status()).toBe(200);
	expect(response.headers()['content-type']).toContain('text/calendar');
	expect(await response.text()).toContain(`SUMMARY:${CLASS_NAME}`);

	// Remplacé depuis l'onglet d'une autre classe : le premier onglet montre le nouveau lien
	await page.getByRole('tab', { name: `${CLASS_NAME} bis`, exact: true }).click();
	await expect(field).toHaveValue(first);
	await panel.getByRole('button', { name: 'Remplacer le lien' }).click();
	await page.getByRole('dialog').getByRole('button', { name: 'Remplacer', exact: true }).click();
	await expect(field).not.toHaveValue(first);
	const second = await field.inputValue();
	await page.getByRole('tab', { name: CLASS_NAME, exact: true }).click();
	await expect(field).toHaveValue(second);
	expect((await calendar.get(first)).status()).toBe(404);
	expect((await calendar.get(second)).status()).toBe(200);
	await calendar.dispose();

	await page.setViewportSize(PHONE);
	await field.scrollIntoViewIfNeeded();
	await page.screenshot({ path: `${SHOTS}/abonnement-telephone.png` });

	// Montré une seule fois
	await page.reload();
	await expect(panel.getByText(/Lu par un agenda le/)).toBeVisible();
	await expect(field).toHaveCount(0);
});

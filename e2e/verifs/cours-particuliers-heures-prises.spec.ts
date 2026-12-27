import { mkdirSync } from 'node:fs';
import { expect, test } from '@playwright/test';
import { assertLocalServerEnv, login, PHONE, sql, TEACHER } from './helpers/carnet';

/**
 * Cours particuliers : heures prises dans l'agenda du professeur (chantier
 * `horaires-cours-particuliers`, PR 5)
 * =======================================================================
 *
 * Un lien refusé, un agenda illisible, puis une journée chargée. Les heures d'iCloud sont simulées
 * dans la page : aucun vrai calendrier n'est lu. Base LOCALE seulement.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

const SHOTS = '.captures/verifs/horaires';
const CLASS_NAME = `ZZ Heures prises ${process.pid}`;
const CALENDAR_NAME = `ZZ Perso ${process.pid}`;

let classId = '';
let calendarId = '';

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
	const [calendar] = await sql<{ id: string }>(
		`insert into busy_calendars (teacher_id, name, url)
		 select id, $2, 'https://p52-caldav.icloud.com/published/2/exemple-' || $3
		   from profiles where email = $1 returning id`,
		[TEACHER.email, CALENDAR_NAME, String(process.pid)]
	);
	calendarId = calendar.id;
});

test.afterAll(async () => {
	if (calendarId) await sql(`delete from busy_calendars where id = $1`, [calendarId]);
	if (classId) await sql(`delete from classes where id = $1`, [classId]);
});

test('lien refusé, agenda illisible, heure déjà prise, agenda retiré', async ({ page }) => {
	test.setTimeout(120_000);
	await login(page, TEACHER.email, TEACHER.password);
	await page.goto(`/dashboard/teacher/classes?classe=${classId}`);
	await page.waitForLoadState('networkidle');
	const panel = page.getByRole('tabpanel');

	// Le lien n'arrive jamais dans la page
	expect(await page.content()).not.toContain('caldav.icloud.com');

	await panel.getByLabel('Nom', { exact: true }).fill('Travail');
	await panel.getByLabel('Lien « Calendrier public »').fill('https://exemple.fr/agenda.ics');
	await panel.getByRole('button', { name: 'Ajouter cet agenda' }).click();
	await expect(page.getByText('Ce lien n’est pas un calendrier public d’iCloud.')).toBeVisible();
	await panel.getByText('Heures prises dans votre agenda').scrollIntoViewIfNeeded();
	await page.screenshot({ path: `${SHOTS}/heures-prises-carte.png` });

	// Ce lien n'existe pas chez iCloud : la journée n'est pas dite libre
	const date = new Date(Date.now() + 9 * 86_400_000).toISOString().slice(0, 10);
	await panel.getByRole('button', { name: 'Ajouter un cours' }).click();
	const dialog = page.getByRole('dialog');
	await dialog.getByLabel('Jour', { exact: true }).fill(date);
	await expect(dialog.getByText(`Agenda indisponible : ${CALENDAR_NAME}.`)).toBeVisible({
		timeout: 15_000
	});
	await expect(dialog.getByText('Aucune heure prise.')).toHaveCount(0);

	await page.route('**/api/teacher/busy-day?*', (route) =>
		route.fulfill({
			json: {
				lessons: [{ id: crypto.randomUUID(), class_name: 'Jade 4e', start: '17:20', end: '18:20' }],
				busy: [{ start: '14:00', end: '15:30' }],
				allDay: 1,
				unavailable: []
			}
		})
	);
	const next = new Date(Date.now() + 10 * 86_400_000).toISOString().slice(0, 10);
	await dialog.getByLabel('Jour', { exact: true }).fill(next);
	await dialog.getByLabel('Début', { exact: true }).fill('15:00');
	await expect(dialog.getByText('Cette heure est déjà prise.')).toBeVisible();
	await page.screenshot({ path: `${SHOTS}/heures-prises.png` });
	await page.setViewportSize(PHONE);
	await page.screenshot({ path: `${SHOTS}/heures-prises-telephone.png` });

	// Avertir ne bloque pas
	await dialog.getByRole('button', { name: 'Ajouter', exact: true }).click();
	await expect(page.getByText('Cours ajouté')).toBeVisible();

	await panel.getByRole('button', { name: `Retirer l’agenda ${CALENDAR_NAME}` }).click();
	await expect(page.getByText('Agenda retiré')).toBeVisible();
	await expect(panel.getByText(CALENDAR_NAME)).toHaveCount(0);
});

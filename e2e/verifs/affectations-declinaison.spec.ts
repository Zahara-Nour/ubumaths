import { mkdir } from 'node:fs/promises';
import { expect, test } from '@playwright/test';
import { login, sql, TEACHER } from './helpers/carnet';

/**
 * Déclinaison d'une affectation (ADR 0050, PR 2c-2 ; Q31, Q32, Q33), sur la base locale
 * ====================================================================================
 *
 * Une fiche publiée du prof local, une déclinaison « Soutien », et une affectation active à une
 * classe A, posées par SQL puis effacées. Le test joue les gestes de l'onglet « Assignations » :
 * 1. La carte de l'affectation sur la Principale n'a pas de badge de déclinaison (Q32).
 * 2. « Nouvelle assignation » : menu « Déclinaison », Principale par défaut (Q31) ; classe B,
 *    puis un élève de A nommé → avertissement (Q33) ; Soutien choisie, la carte neuve porte
 *    « Soutien » (Q32).
 * 3. Modifier l'affectation de A : Soutien → une seule confirmation « Changer la déclinaison ? »
 *    (Q31) ; sa carte porte « Soutien ».
 *
 *   VERIFS_PORT=<port> pnpm test:verifs affectations-declinaison
 *
 * Captures : `.captures/verifs/affectations-declinaison/`.
 */

const SHOTS_DIR = '.captures/verifs/affectations-declinaison';
const TITLE = `Verifs affectation déclinaison ${Date.now().toString(36)}`;

let worksheetId: string;
let classA: { id: string; name: string };
let classB: { id: string; name: string };
let studentA: string;

test.describe.configure({ mode: 'serial' });

test.beforeAll(async () => {
	await mkdir(SHOTS_DIR, { recursive: true });
	const [teacher] = await sql<{ id: string }>('select id from auth.users where email = $1', [
		TEACHER.email
	]);
	const [exercise] = await sql<{ id: string; version: string }>(
		`select e.id, v.id as version
		   from exercises e join exercise_versions v on v.exercise_id = e.id and v.number = 1
		  where e.created_by = $1 order by e.created_at limit 1`,
		[teacher.id]
	);
	// Deux classes actives qui ont des élèves (les noms du décor local, jamais de vrais noms)
	const classes = await sql<{ id: string; name: string }>(
		`select c.id, c.name from classes c
		  where c.is_active and exists (select 1 from class_members m where m.class_id = c.id)
		  order by c.name limit 2`
	);
	expect(classes).toHaveLength(2);
	[classA, classB] = classes;
	const [student] = await sql<{ name: string }>(
		`select trim(p.firstname || ' ' || coalesce(p.lastname, '')) as name
		   from class_members m join profiles p on p.id = m.student_id
		  where m.class_id = $1 order by p.firstname, p.lastname limit 1`,
		[classA.id]
	);
	studentA = student.name;

	const [worksheet] = await sql<{ id: string }>(
		`insert into worksheets (title, type, status, created_by)
		 values ($1, 'worksheet', 'published', $2) returning id`,
		[TITLE, teacher.id]
	);
	worksheetId = worksheet.id;
	await sql(
		`insert into worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points)
		 values ($1, $2, $3, 0, 1)`,
		[worksheetId, exercise.id, exercise.version]
	);
	await sql(
		`insert into worksheet_tracks (worksheet_id, name, position) values ($1, 'Soutien', 1)`,
		[worksheetId]
	);
	const [version] = await sql<{ id: string }>(
		'select id from worksheet_versions where worksheet_id = $1',
		[worksheetId]
	);
	const [assignment] = await sql<{ id: string }>(
		`insert into worksheet_assignments (worksheet_id, worksheet_version_id, created_by, status)
		 values ($1, $2, $3, 'active') returning id`,
		[worksheetId, version.id, teacher.id]
	);
	await sql('insert into worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)', [
		assignment.id,
		classA.id
	]);
});

test.afterAll(async () => {
	if (worksheetId) {
		await sql('delete from worksheet_assignments where worksheet_id = $1', [worksheetId]);
		await sql('delete from worksheets where id = $1', [worksheetId]);
	}
});

test('affectation : menu Déclinaison, avertissement, badge, confirmation unique', async ({
	page
}) => {
	await login(page, TEACHER.email, TEACHER.password);
	await page.goto(`/dashboard/teacher/contenu/worksheets/${worksheetId}`);
	// Clic avant l'hydratation = perdu : attendre la page prête
	await page.waitForLoadState('networkidle');
	await page.getByRole('tab', { name: 'Assignations' }).click();
	// La carte « Déclinaisons » de l'éditeur nomme aussi Soutien : on ne regarde que l'onglet
	const panel = page.getByRole('tabpanel', { name: 'Assignations' });
	const soutienBadges = panel.getByText('Soutien', { exact: true });

	// 1. Affectation sur la Principale : aucun badge de déclinaison
	const editButtons = page.getByTitle("Modifier l'assignation");
	await expect(editButtons).toHaveCount(1);
	await expect(soutienBadges).toHaveCount(0);

	// 2. Nouvelle affectation
	await page.getByRole('button', { name: 'Nouvelle assignation' }).click();
	const trackMenu = page.getByLabel('Déclinaison', { exact: true });
	await expect(trackMenu).toHaveText(/Principale/);

	await page.getByText(/Selectionnez un ou plusieurs/).click();
	await page.getByRole('option', { name: classB.name, exact: true }).click();
	await page.keyboard.press('Escape');

	// Un élève de la classe A, déjà servie par l'autre affectation
	await page.getByRole('button', { name: new RegExp(classA.name) }).click();
	await page
		.locator('div.gap-3', { has: page.getByText(studentA, { exact: true }) })
		.getByRole('checkbox')
		.click();
	await expect(
		page.getByText(new RegExp(`reçoit déjà cette fiche par sa classe \\(${classA.name}\\)`))
	).toBeVisible();

	await trackMenu.click();
	await page.getByRole('option', { name: 'Soutien' }).click();
	await expect(trackMenu).toHaveText(/Soutien/);
	await page.screenshot({ path: `${SHOTS_DIR}/formulaire.png`, fullPage: true });
	await page.getByRole('button', { name: "Creer l'assignation" }).click();

	await expect(editButtons).toHaveCount(2);
	await expect(soutienBadges).toHaveCount(1);

	// 3. L'affectation de A (la plus ancienne, en bas) passe à Soutien : une confirmation
	await editButtons.nth(1).click();
	await trackMenu.click();
	await page.getByRole('option', { name: 'Soutien' }).click();
	await page.getByRole('button', { name: "Mettre a jour l'assignation" }).click();
	await expect(page.getByText('Changer la déclinaison ?')).toBeVisible();
	await page.getByRole('button', { name: 'Changer de déclinaison' }).click();

	await expect(soutienBadges).toHaveCount(2);
	await page.screenshot({ path: `${SHOTS_DIR}/liste.png`, fullPage: true });
});

import { expect as baseExpect, test, type Page } from '@playwright/test';
import { assertLocalServerEnv, login, PHONE, sql, TEACHER } from './helpers/carnet';
import { shoot } from './helpers/pages';

/**
 * Donner une série à un élève choisi — base LOCALE (chantier `donner-serie`)
 * ==========================================================================
 *
 * Le parcours entier : le prof donne depuis « Mes séries », l'élève la trouve dans « Mon
 * travail », la termine avec une erreur, la carte passe en « Fait » avec « 1 sur 2 », le prof lit
 * le résultat et retire la série.
 *
 *   VERIFS_PORT=5181 pnpm test:verifs e2e/verifs/donner-serie.spec.ts --project=ordi-chrome
 *
 * Décor : un modèle et une série « VerifsDon … », retirés en `afterAll` (et au passage suivant).
 */

/** Serveur de dev partagé : première compilation d'une page longue */
const expect = baseExpect.configure({ timeout: 40_000 });

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.describe.configure({ mode: 'serial' });

const TITLE = 'VerifsDon Tables de 7';
const TEMPLATE_TITLE = 'VerifsDon modèle';
const NOTE = 'Fais-la sans calculatrice';

let student: { id: string; email: string; name: string };

async function cleanup(): Promise<void> {
	await sql(
		`delete from series_assignments where series_id in (select id from series where title = $1)`,
		[TITLE]
	);
	await sql(`delete from series where title = $1`, [TITLE]);
	await sql(
		`delete from skill_attempts where template_id in (select id from question_templates where title = $1)`,
		[TEMPLATE_TITLE]
	);
	await sql(`delete from question_templates where title = $1`, [TEMPLATE_TITLE]);
}

test.beforeAll(async () => {
	assertLocalServerEnv();
	await cleanup();
	// Un élève que le prof voit dans son mode du moment (test ou vrais élèves)
	const [row] = await sql<{ id: string; email: string; name: string }>(
		`select p.id::text, p.email, trim(coalesce(p.firstname, '') || ' ' || coalesce(p.lastname, '')) as name
		 from class_members cm
		 join profiles p on p.id = cm.student_id
		 join classes c on c.id = cm.class_id and c.is_active
		 where cm.status = 'active' and p.email like 'eleve%@local.test' and p.firstname <> ''
		   and p.is_test = coalesce((select test_mode_enabled from user_preferences up
		         join profiles t on t.id = up.user_id where t.email = $1), false)
		 order by p.email desc limit 1`,
		[TEACHER.email]
	);
	if (!row) throw new Error('Aucun élève fictif visible du prof : lancer pnpm db:seed-riche');
	student = row;

	const [template] = await sql<{ id: string }>(
		`insert into question_templates (type, grades, level, variations, status, title, created_by, options)
		 values ('fill_in_blanks', array['6'], 1, $1::jsonb, 'published', $2,
		         (select id from profiles where email = $3), '{}'::jsonb)
		 returning id::text`,
		[
			JSON.stringify([
				{
					statement: 'Calcule : 7 × {{x}} = [_]',
					variables: [{ name: 'x', expression: '{{random:2..9}}' }],
					blanks: [{ expectedAnswer: '{{eval:7*x}}' }]
				}
			]),
			TEMPLATE_TITLE,
			TEACHER.email
		]
	);
	await sql(
		`insert into series (title, grade, items, created_by)
		 values ($1, '6', $2::jsonb, (select id from profiles where email = $3))`,
		[TITLE, JSON.stringify([{ templateId: template.id, quantity: 2, delay: 20 }]), TEACHER.email]
	);
});

test.afterAll(cleanup);

/** « Mes séries » → « Donner » ; reprend un clic parti avant l'hydratation */
async function openGive(page: Page) {
	await page.goto('/dashboard/teacher/series');
	await page.waitForLoadState('networkidle');
	await page.getByPlaceholder(/Rechercher/).fill(TITLE);
	const button = page.getByRole('button', { name: 'Donner', exact: true });
	await expect(button).toHaveCount(1);
	const dialog = page.getByRole('dialog');
	await expect(async () => {
		if (!(await dialog.isVisible())) await button.click({ timeout: 2_000 });
		await expect(dialog).toBeVisible({ timeout: 2_000 });
	}).toPass();
	await expect(dialog.getByText('Lecture des élèves…')).toHaveCount(0);
	return dialog;
}

test('le prof donne, l’élève termine, le prof lit le résultat et retire', async ({ browser }) => {
	test.setTimeout(240_000);
	const teacher = await (await browser.newContext()).newPage();
	await login(teacher, TEACHER.email, TEACHER.password);
	let dialog = await openGive(teacher);
	const box = dialog.getByRole('checkbox', { name: student.name }).first();
	await box.click();
	await dialog.getByLabel('Consigne (facultatif)').fill(NOTE);
	await shoot(teacher, 'donner-serie-prof-avant', 'ordi-chrome');
	await dialog.getByRole('button', { name: 'Donner à 1 élève' }).click();
	await expect(dialog.getByTestId('given-series')).toContainText('Pas encore faite');

	const pupil = await (await browser.newContext({ viewport: PHONE })).newPage();
	await login(pupil, student.email, 'local-eleve');
	await pupil.goto('/dashboard/student/work');
	const card = pupil.getByRole('link', { name: `Série : ${TITLE}` });
	await pupil.waitForLoadState('networkidle');
	if (!(await card.first().isVisible())) {
		await pupil.getByRole('button', { name: /Sans échéance/ }).click();
	}
	await expect(card.first()).toContainText(NOTE);
	await shoot(pupil, 'donner-serie-eleve-a-faire', 'ordi-chrome');
	await card.first().click();

	for (const [index, juste] of [true, false].entries()) {
		await expect(pupil.getByTestId('typing-position')).toHaveText(`Question ${index + 1} / 2`);
		const field = pupil.getByTestId('typing-card').locator('math-field, input').first();
		await expect(field).toBeVisible();
		const text = await pupil.getByTestId('typing-card').innerText();
		const x = Number(/7\D*(\d)/.exec(text)?.[1] ?? NaN);
		expect(x, `énoncé lu : ${text}`).toBeGreaterThan(1);
		await field.click();
		await pupil.keyboard.type(String(juste ? 7 * x : 1));
		await pupil.getByRole('button', { name: 'Valider' }).first().click();
		await pupil.locator('[data-typing-next]').click();
	}
	await expect(pupil.getByText('Série terminée')).toBeVisible();
	await expect(pupil.getByText('1 question réussie sur 2')).toBeVisible();
	await expect
		.poll(
			async () =>
				(await sql(`select 1 from series_assignment_runs where student_id = $1`, [student.id]))
					.length
		)
		.toBeGreaterThan(0);
	await pupil.getByRole('button', { name: 'Retour à Mon travail' }).click();
	const done = pupil.getByRole('button', { name: /Fait cette semaine/ });
	await expect(async () => {
		if (!(await card.first().isVisible())) await done.click({ timeout: 2_000 });
		await expect(card.first()).toContainText('1 sur 2', { timeout: 2_000 });
	}).toPass();
	await expect(card.first()).toContainText('Refaire');
	await shoot(pupil, 'donner-serie-eleve-fait', 'ordi-chrome');

	dialog = await openGive(teacher);
	const line = dialog.getByTestId('given-series');
	await expect(line).toContainText('1 juste sur 2');
	await expect(line).toContainText(TEMPLATE_TITLE);
	await shoot(teacher, 'donner-serie-prof-apres', 'ordi-chrome');
	await line.getByRole('button', { name: /Retirer/ }).click();
	await line.getByRole('button', { name: 'Oui, retirer' }).click();
	await expect(line).toHaveCount(0);
});

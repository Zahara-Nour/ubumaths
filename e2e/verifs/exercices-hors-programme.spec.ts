import { expect, test } from '@playwright/test';
import { login, PHONE, sql, TEACHER } from './helpers/carnet';
import { assignWorksheet, createWorksheet, TEACHER_ID } from './helpers/fiches';
import { expectNoHorizontalOverflow, gotoSettled, SHOTS_DIR } from './helpers/pages';

/**
 * Exercice hors programme et « Grand classique » (ADR 0058, chantier aller-plus-loin, PR 2)
 * ========================================================================================
 *
 * 1. L'éditeur : case sans niveau refusée ; avec un niveau et une note, tout revient au rechargement.
 * 2. L'évaluation écrite nomme ses exercices hors programme ; une fiche ordinaire ne dit rien.
 * 3. L'élève, au téléphone, voit « Grand classique » et jamais la note du prof.
 *
 * Décor à soi, retiré à la fin.
 */

// Constantes
const LOCAL = process.env.VERIFS_URL === undefined;
const NOTE = 'programme de 2012';
const STUDENT_PASSWORD = 'local-eleve';
const VARIATIONS = JSON.stringify([
	{ label: 'guided', hints: [], statement_md: 'Calculer $1+1$.', solution_md: '$2$' }
]);

// Variables
/** Début des titres du décor, propre au navigateur : ils tournent en parallèle sur la même base */
let run: string;
let editedId: string;
let classicId: string;
let assessmentId: string;
let worksheetId: string;
let assignmentId: string;

async function newExercise(title: string, offProgramme: boolean): Promise<string> {
	const [{ id }] = await sql<{ id: string }>(
		`insert into exercises (title, extra_grades, off_programme, created_by, category)
		 values ($1, $2, $3, $4, 'technique') returning id`,
		[title, offProgramme ? ['1_SPE'] : [], offProgramme, TEACHER_ID]
	);
	await sql(
		`insert into exercise_versions (exercise_id, number, variations, created_by)
		 values ($1, 1, $2::jsonb, $3)`,
		[id, VARIATIONS, TEACHER_ID]
	);
	return id;
}

test.describe('exercice hors programme (base locale)', () => {
	test.skip(!LOCAL, 'base locale');
	// Un seul worker par navigateur : le `beforeAll` d'un second effacerait le décor du premier
	test.describe.configure({ mode: 'default' });

	test.beforeAll(async () => {
		// « VerifsHP », collé : le ménage de `fiches.spec` efface toute fiche « Verifs … »
		const prefix = `VerifsHP ${test.info().project.name}`;
		run = `${prefix} ${Date.now().toString(36)}`;
		// Restes d'un passage interrompu de CE navigateur
		await sql('delete from exercises where created_by = $1 and title like $2', [
			TEACHER_ID,
			`${prefix} %`
		]);
		editedId = await newExercise(`${run} à cocher`, false);
		classicId = await newExercise(`${run} suites adjacentes`, true);
		await sql('insert into exercise_off_programme_notes (exercise_id, note) values ($1, $2)', [
			classicId,
			NOTE
		]);
		await sql(
			`insert into resource_tags (resource_kind, resource_id, tag_id)
			 select 'exercise', $1, id from tags where slug = 'grand-classique'`,
			[classicId]
		);
		const exercises = [{ exercise: { id: classicId, title: run } }];
		assessmentId = await createWorksheet({ title: `${run} éval`, type: 'assessment', exercises });
		worksheetId = await createWorksheet({ title: `${run} fiche`, exercises });
		assignmentId = await assignWorksheet(worksheetId, ['eleve01@local.test']);
	});

	test.afterAll(async () => {
		await sql('delete from worksheets where id = any($1)', [[assessmentId, worksheetId]]);
		await sql(`delete from resource_tags where resource_kind = 'exercise' and resource_id = $1`, [
			classicId
		]);
		await sql('delete from exercises where id = any($1)', [[editedId, classicId]]);
	});

	test('éditeur : niveau exigé, puis case et note gardées', async ({ page }) => {
		await login(page, TEACHER.email, TEACHER.password);
		await gotoSettled(page, `/dashboard/teacher/contenu/exercices/${editedId}`);

		const box = page.getByRole('checkbox', { name: 'Hors programme' });
		if (!(await box.isVisible())) await page.getByText('Métadonnées').first().click();
		await box.click();
		const save = page.getByRole('button', { name: 'Mettre à jour' }).first();
		await save.click();
		await expect(page.getByText(/choisis au moins un niveau/).first()).toBeVisible();

		await sql(`update exercises set extra_grades = '{1_SPE}' where id = $1`, [editedId]);
		await gotoSettled(page, `/dashboard/teacher/contenu/exercices/${editedId}`);
		if (!(await box.isVisible())) await page.getByText('Métadonnées').first().click();
		await box.click();
		await page.getByLabel('Note pour toi').fill(NOTE);
		await box.scrollIntoViewIfNeeded();
		await page.screenshot({ path: `${SHOTS_DIR}/hors-programme-editeur.png` });
		await save.click();
		await expect
			.poll(async () => {
				const [row] = await sql<{ off_programme: boolean; note: string | null }>(
					`select e.off_programme, n.note from exercises e
					 left join exercise_off_programme_notes n on n.exercise_id = e.id where e.id = $1`,
					[editedId]
				);
				return row;
			})
			.toEqual({ off_programme: true, note: NOTE });

		await gotoSettled(page, `/dashboard/teacher/contenu/exercices/${editedId}`);
		if (!(await box.isVisible())) await page.getByText('Métadonnées').first().click();
		await expect(box).toBeChecked();
		await expect(page.getByLabel('Note pour toi')).toHaveValue(NOTE);
		const card = page.getByText(/est hors programme : elle ne porte aucun point/);
		await card.scrollIntoViewIfNeeded();
		await expect(card).toBeVisible();
		await page.screenshot({ path: `${SHOTS_DIR}/hors-programme-page.png` });
	});

	test('évaluation écrite : exercice nommé ; fiche ordinaire : rien', async ({ page }) => {
		await login(page, TEACHER.email, TEACHER.password);
		await gotoSettled(page, `/dashboard/teacher/contenu/worksheets/${assessmentId}`);
		const notice = page.getByText('1 exercice hors programme');
		await notice.scrollIntoViewIfNeeded();
		await expect(notice).toBeVisible();
		await page.screenshot({ path: `${SHOTS_DIR}/hors-programme-evaluation.png` });

		await gotoSettled(page, `/dashboard/teacher/contenu/worksheets/${worksheetId}`);
		await expect(page.getByText(`${run} suites adjacentes`).first()).toBeVisible();
		await expect(page.getByText('1 exercice hors programme')).toHaveCount(0);
	});

	test('élève au téléphone : la mention, jamais la note', async ({ page }) => {
		await page.setViewportSize(PHONE);
		const bodies: string[] = [];
		page.on('response', async (response) => {
			if (response.url().includes('worksheets')) bodies.push(await response.text().catch(() => ''));
		});
		await login(page, 'eleve01@local.test', STUDENT_PASSWORD);
		await gotoSettled(page, `/dashboard/student/worksheets/${assignmentId}`);
		await expect(page.getByText('Grand classique').first()).toBeVisible();
		await expectNoHorizontalOverflow(page, 'fiche de l’élève');
		await page.screenshot({ path: `${SHOTS_DIR}/grand-classique-eleve.png` });
		expect(bodies.some((body) => body.includes('great_classic'))).toBe(true);
		expect(bodies.join('')).not.toContain(NOTE);
		await expect(page.getByText(NOTE)).toHaveCount(0);
	});
});

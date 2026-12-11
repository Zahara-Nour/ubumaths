import { expect, test, type Page } from '@playwright/test';
import { login, sql, TEACHER } from './helpers/carnet';
import { gotoSettled, shoot } from './helpers/pages';

/**
 * Cahier de texte — encadrés d'activité dans le texte de la séance
 * ================================================================
 *
 * Chantier cahier-de-texte, PR 2 : menu `/` en début de ligne, bouton
 * « Activité ▾ », étiquette de l'encadré (changer de type, retirer). Ce que les
 * tests de l'éditeur ne voient pas : la popup du menu `/` et les clics dans la
 * vraie page.
 *
 *   VERIFS_PORT=5177 pnpm test:verifs e2e/verifs/cahier-encadres.spec.ts --project=ordi-chrome
 *
 * LECTURE SEULE : la séance n'est jamais enregistrée.
 */

// Constantes

const SHOTS = 'cahier-encadres';

// Functions

/** Une séance de la base locale (toutes les classes locales sont au prof fictif). */
async function anyLessonUrl(): Promise<string> {
	// Séance sans travaux à faire : un essai à la main en laisse avec une échéance hors des jours
	// de cours, et le serveur refuse alors tout enregistrement (nuit du 2026-12-11).
	const rows = await sql<{ class_id: string; entry_date: string }>(
		`select e.class_id, to_char(e.entry_date, 'YYYY-MM-DD') as entry_date
		   from class_journal_entries e join classes c on c.id = e.class_id
		  -- hors 1re spé : ses séances sont à cahier-pastilles et cahier-pastilles-auto
		  where c.grade <> '1_SPE' and not exists (select 1 from journal_entry_homework h where h.entry_id = e.id)
		  order by e.entry_date desc, e.id limit 1`
	);
	test.skip(rows.length === 0, 'aucune séance dans la base locale');
	return `/dashboard/teacher/cahier-texte/${rows[0].class_id}/${rows[0].entry_date}`;
}

/** Éditeur du texte de la séance : le premier de la page. */
function lessonEditor(page: Page) {
	return page.locator('.ProseMirror').first();
}

/** Nouvelle ligne vide à la fin du texte de la séance. */
async function newLineAtEnd(page: Page): Promise<void> {
	const editor = lessonEditor(page);
	// Tout sélectionner puis flèche droite : curseur à la fin du document (les
	// raccourcis « fin du document » et le clic ne la donnent pas sûrement). Le
	// texte chargé peut être remis en place juste après l'ouverture : recommencer
	// tant que la dernière ligne n'est pas une ligne vide.
	await expect(async () => {
		await editor.click();
		await page.keyboard.press('ControlOrMeta+a');
		await page.keyboard.press('ArrowRight');
		const lastIsEmpty = await editor.evaluate(
			(el) => el.lastElementChild?.tagName === 'P' && el.lastElementChild.textContent === ''
		);
		if (!lastIsEmpty) await page.keyboard.press('Enter');
		await page.waitForTimeout(300);
		expect(
			await editor.evaluate(
				(el) => el.lastElementChild?.tagName === 'P' && el.lastElementChild.textContent === ''
			)
		).toBe(true);
	}).toPass({ timeout: 10_000 });
}

// Tests

test.describe('encadrés d’activité', () => {
	test.beforeEach(async ({ page }) => {
		await login(page, TEACHER.email, TEACHER.password);
		await gotoSettled(page, await anyLessonUrl());
		await expect(lessonEditor(page)).toBeVisible();
	});

	test('menu `/` en début de ligne : filtre, Entrée insère l’encadré', async ({ page }) => {
		// La séance peut déjà porter des encadrés (base locale, essais à la main) : on compte
		// à partir de ce qu'elle contient (nuit du 2026-12-09).
		const exercises = lessonEditor(page).locator('[data-activity="exercises"]');
		const before = await exercises.count();
		await newLineAtEnd(page);
		await page.keyboard.type('/ex');
		const menu = page.getByRole('listbox', { name: 'Types d’encadré' });
		await expect(menu).toBeVisible();
		await expect(menu.getByRole('option')).toHaveText(['Exercices']);
		await page.keyboard.press('Enter');
		await page.keyboard.type('Manuel p. 112');

		await expect(exercises).toHaveCount(before + 1);
		const box = exercises.filter({ hasText: 'Manuel p. 112' });
		await expect(box).toContainText('Exercices');
		await expect(box).toContainText('Manuel p. 112');
		await expect(lessonEditor(page)).not.toContainText('/ex');
		// Encadré neuf, sur sa ligne : il ne contient que ce qu'on y a tapé
		await expect(box.locator('p')).toHaveText(['Manuel p. 112']);
		await shoot(page, `${SHOTS}-menu-slash`, test.info().project.name);
	});

	test('`/` au milieu d’une phrase : pas de menu', async ({ page }) => {
		await newLineAtEnd(page);
		await page.keyboard.type('1 /2');
		await expect(page.getByRole('listbox', { name: 'Types d’encadré' })).toHaveCount(0);
		await expect(lessonEditor(page)).toContainText('1 /2');
	});

	test('bouton « Activité ▾ », puis étiquette : changer de type, retirer', async ({ page }) => {
		// Encadrés « Évaluation » déjà présents dans la séance : on revient à leur nombre
		const assessments = lessonEditor(page).locator('[data-activity="assessment"]');
		const before = await assessments.count();
		await newLineAtEnd(page);
		await page.getByRole('button', { name: 'Activité ▾' }).click();
		await page.getByRole('menuitem', { name: 'Correction' }).click();
		// Menu fermé et focus rendu à l'éditeur (pas au bouton) avant de taper
		await expect(page.getByRole('menuitem')).toHaveCount(0);
		await expect(lessonEditor(page)).toBeFocused();
		await page.keyboard.type('Devoir 3');
		const box = lessonEditor(page).locator('[data-activity="correction"]').last();
		await expect(box.locator('p')).toHaveText(['Devoir 3']);

		await box.getByRole('button', { name: /Correction/ }).click();
		await page.getByRole('menuitem', { name: 'Évaluation' }).click();
		const changed = assessments.filter({ hasText: 'Devoir 3' });
		await expect(changed).toContainText('Devoir 3');

		await changed.getByRole('button', { name: /Évaluation/ }).click();
		await page.getByRole('menuitem', { name: 'Retirer l’encadré' }).click();
		await expect(assessments).toHaveCount(before);
		await expect(lessonEditor(page)).toContainText('Devoir 3');
	});
});

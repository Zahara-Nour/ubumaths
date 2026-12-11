import { expect, test, type Page } from '@playwright/test';
import { login, sql, TEACHER } from './helpers/carnet';
import { gotoSettled, shoot } from './helpers/pages';

/**
 * Cahier de texte — pastilles de points et bilan « Programme travaillé »
 * =====================================================================
 *
 * Chantier cahier-de-texte, PR 3 : `[[point:` propose les points, la pastille
 * s'insère d'un bloc, le bilan l'affiche aussitôt (origine « pastille »),
 * l'enregistrement la garde. Plus aucune case à cocher.
 *
 *   VERIFS_PORT=5176 pnpm test:verifs e2e/verifs/cahier-pastilles.spec.ts --project=ordi-chrome
 *
 * ÉCRIT dans la base locale, puis remet la séance comme avant (pastille
 * effacée, séance réenregistrée).
 */

// Constantes

const SHOTS = 'cahier-pastilles';

/** Pastille MANUELLE (nœud du texte) : les automatiques, en décoration, portent aussi `.curriculum-point`. */
const MANUELLE = '.curriculum-point[data-point-id]';

// Functions

/** Une séance d'une classe de 1re spé de la base locale. */
async function lessonUrl(): Promise<string> {
	// Séance sans travaux à faire : un essai à la main en laisse avec une échéance hors des jours
	// de cours, et le serveur refuse alors tout enregistrement (nuit du 2026-12-11).
	const rows = await sql<{ class_id: string; entry_date: string }>(
		`select e.class_id, to_char(e.entry_date, 'YYYY-MM-DD') as entry_date
		   from class_journal_entries e join classes c on c.id = e.class_id
		  where c.grade = '1_SPE' and not exists (select 1 from journal_entry_homework h where h.entry_id = e.id)
		  order by e.entry_date desc, e.id limit 1`
	);
	test.skip(rows.length === 0, 'aucune séance de 1re spé dans la base locale');
	return `/dashboard/teacher/cahier-texte/${rows[0].class_id}/${rows[0].entry_date}`;
}

function lessonEditor(page: Page) {
	return page.locator('.ProseMirror').first();
}

/** Curseur sur une ligne vide à la fin du texte de la séance (voir cahier-encadres). */
async function newLineAtEnd(page: Page): Promise<void> {
	const editor = lessonEditor(page);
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

function bilan(page: Page) {
	return page.locator('[data-slot="card"]', { hasText: 'Programme travaillé' });
}

/** Lignes du bilan dont l'origine est une pastille (« — pastille »). */
function pastilleLines(page: Page) {
	return bilan(page).locator('li', { hasText: /— pastille/ });
}

async function save(page: Page): Promise<void> {
	await page.getByRole('button', { name: 'Enregistrer' }).click();
	await expect(page.getByRole('button', { name: 'Enregistrer' })).toBeEnabled({ timeout: 15_000 });
}

// Tests

test('`[[point:` insère une pastille, le bilan la montre, l’enregistrement la garde', async ({
	page
}) => {
	await login(page, TEACHER.email, TEACHER.password);
	const url = await lessonUrl();
	await gotoSettled(page, url);
	await expect(lessonEditor(page)).toBeVisible();
	// Séance de départ sans pastille (un essai interrompu en laisserait une)
	await expect(lessonEditor(page).locator(MANUELLE)).toHaveCount(0);
	// Plus de case à cocher dans le bilan
	await expect(bilan(page).getByRole('checkbox')).toHaveCount(0);

	// `[[` : « Point du programme » en tête des types
	await newLineAtEnd(page);
	await page.keyboard.type('[[');
	const popup = page.getByRole('listbox').last();
	await expect(popup.getByRole('option').first()).toContainText('Point du programme');
	await page.keyboard.type('point:tangente');
	await expect(popup.getByRole('option').first()).toContainText(/tangente/i);
	await page.keyboard.press('Enter');

	const pastille = lessonEditor(page).locator(MANUELLE);
	await expect(pastille).toHaveCount(1);
	const title = await pastille.getAttribute('title');
	expect(title).toMatch(/tangente/i);
	await expect(pastilleLines(page)).toHaveCount(1);
	await shoot(page, `${SHOTS}-insertion`, test.info().project.name);

	// Enregistrée, relue : la pastille et le bilan restent
	await save(page);
	await gotoSettled(page, url);
	await expect(lessonEditor(page).locator(MANUELLE)).toHaveCount(1);
	await expect(pastilleLines(page)).toHaveCount(1);
	await bilan(page).scrollIntoViewIfNeeded();
	await shoot(page, `${SHOTS}-relue`, test.info().project.name);

	// Remise en état : la pastille s'efface d'un bloc, le bilan la perd
	await lessonEditor(page).locator(MANUELLE).click();
	await page.keyboard.press('Backspace');
	await expect(lessonEditor(page).locator(MANUELLE)).toHaveCount(0);
	await expect(pastilleLines(page)).toHaveCount(0);
	await save(page);
});

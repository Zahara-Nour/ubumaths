import { expect, test, type Page } from '@playwright/test';
import { login, sql, TEACHER } from './helpers/carnet';
import { gotoSettled, shoot } from './helpers/pages';

/**
 * Cahier de texte — pastilles AUTOMATIQUES derrière une référence citée
 * =====================================================================
 *
 * Chantier cahier-de-texte, PR 4 : une série citée par `[[` montre, après une
 * pause de frappe, ses points en pastilles pointillées (deux, puis « +N » qui
 * déplie au survol) ; le bilan les reçoit sans « Enregistrer » ; rien n'est
 * écrit en base.
 *
 *   VERIFS_PORT=5176 pnpm test:verifs e2e/verifs/cahier-pastilles-auto.spec.ts --project=ordi-chrome
 *
 * N'ENREGISTRE rien : la séance est quittée sans « Enregistrer ».
 */

// Constantes

const SHOTS = 'cahier-pastilles-auto';

// Functions

/** Une séance d'une classe de 1re spé de la base locale. */
async function lesson(): Promise<{ url: string; entryId: string }> {
	// Séance sans travaux à faire : un essai à la main en laisse avec une échéance hors des jours
	// de cours, et le serveur refuse alors tout enregistrement (nuit du 2026-12-11).
	const rows = await sql<{ id: string; class_id: string; entry_date: string }>(
		`select e.id, e.class_id, to_char(e.entry_date, 'YYYY-MM-DD') as entry_date
		   from class_journal_entries e join classes c on c.id = e.class_id
		  -- la deuxième : la première est à cahier-pastilles, joué en même temps
		  where c.grade = '1_SPE' and not exists (select 1 from journal_entry_homework h where h.entry_id = e.id)
		  order by e.entry_date desc, e.id limit 1 offset 1`
	);
	test.skip(rows.length === 0, 'aucune séance de 1re spé dans la base locale');
	return {
		url: `/dashboard/teacher/cahier-texte/${rows[0].class_id}/${rows[0].entry_date}`,
		entryId: rows[0].id
	};
}

/** Une série dont plus de deux points de 1re spé sont tagués (pour voir « +N »). */
async function taggedSeries(): Promise<string> {
	const rows = await sql<{ title: string }>(
		`select s.title
		   from series s
		   cross join lateral jsonb_array_elements(s.items) it
		   join question_templates qt on qt.id = (it->>'templateId')::uuid and qt.status = 'published'
		   join question_template_points qtp on qtp.template_id = qt.id
		   join curriculum_points cp on cp.id = qtp.point_id and cp.grade = '1_SPE' and cp.archived_at is null
		  where s.title like '1ère Spé%Bilan'
		  group by s.id, s.title having count(distinct qtp.point_id) > 3
		  order by s.title limit 1`
	);
	test.skip(rows.length === 0, 'aucune série de 1re spé taguée dans la base locale');
	return rows[0].title;
}

async function storedPoints(entryId: string): Promise<number> {
	const rows = await sql<{ n: string }>(
		'select count(*) as n from journal_entry_points where entry_id = $1',
		[entryId]
	);
	return Number(rows[0].n);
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

// Tests

test('une série citée montre ses points en pastilles pointillées, le bilan suit, rien n’est écrit', async ({
	page
}) => {
	await login(page, TEACHER.email, TEACHER.password);
	const { url, entryId } = await lesson();
	const title = await taggedSeries();
	const before = await storedPoints(entryId);
	await gotoSettled(page, url);
	await expect(lessonEditor(page)).toBeVisible();

	// `[[serie:` puis le titre : la série est citée
	await newLineAtEnd(page);
	await page.keyboard.type('[[');
	const popup = page.getByRole('listbox').last();
	// Un mot : la recherche s'arrête à l'espace. Puis l'option de cette série.
	await page.keyboard.type(`serie:${title.split(' · ')[1].split(' ')[0]}`);
	const option = popup.getByRole('option', { name: title });
	await expect(option).toBeVisible();
	await option.click();

	// Après la pause de frappe : deux pastilles pointillées, puis « +N »
	const group = lessonEditor(page).locator('[data-reference-points]').last();
	await expect(group).toBeVisible({ timeout: 10_000 });
	const shown = group.locator(':scope > .curriculum-point--auto');
	await expect(shown).toHaveCount(3); // deux pastilles + « +N »
	await expect(shown.nth(2)).toHaveText(/^\+\d+$/);
	// Pointeur écarté : sur iPhone, le tap sur l'option tombe là où le groupe s'affiche, et la
	// souris de Playwright, restée sur place, le survole et le déplie (nuits des 2026-12-11 et 13).
	await page.mouse.move(0, 0);
	await expect(group.locator('.reference-points__extra')).toBeHidden();
	await shoot(page, `${SHOTS}-citee`, test.info().project.name);

	// Survol : le reste se déplie
	await group.hover();
	await expect(group.locator('.reference-points__extra')).toBeVisible();
	await shoot(page, `${SHOTS}-depliee`, test.info().project.name);

	// Le bilan les a reçus sans « Enregistrer », origine = le libellé de la série
	await expect(bilan(page).locator('li', { hasText: title }).first()).toBeVisible();
	await bilan(page).scrollIntoViewIfNeeded();
	await shoot(page, `${SHOTS}-bilan`, test.info().project.name);

	// A3 : rien d'écrit en base
	expect(await storedPoints(entryId)).toBe(before);
});

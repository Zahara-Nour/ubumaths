import { mkdirSync } from 'node:fs';
import { expect, test, type Page } from '@playwright/test';
import { assertLocalServerEnv, login, sql, TEACHER, withFirstVersion } from './helpers/carnet';
import { createWorksheet, TEACHER_ID, type FicheExercise } from './helpers/fiches';

/**
 * Sélecteur d'exercices d'une fiche : les filtres de la bibliothèque, gardés dans
 * l'adresse de la fiche (ADR 0058 point 9, annales-bac PR 5b) — base LOCALE
 * ==============================================================================
 *
 * Décor « VerifsSel … » seulement (exercices de source `verifs-selecteur …`), un par
 * navigateur : ils tournent en parallèle sur la même base.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.describe.configure({ mode: 'serial' });

// Constantes

const SHOTS = '.captures/verifs/selecteur';
let worksheetId = '';
/** Mot de l'énoncé, propre au navigateur ; `source` et titre de la fiche en portent un aussi */
let word = '';
let source = '';
let worksheetTitle = '';
let technique = '';
let application = '';
/** « Pas encore donné à » (PR 6) : la classe a déjà eu l'exercice technique */
let className = '';
let givenTitle = '';

// Functions

async function wipe(): Promise<void> {
	await sql(`delete from worksheets where created_by = $1 and title = any($2)`, [
		TEACHER_ID,
		[worksheetTitle, givenTitle]
	]);
	await sql(`delete from classes where name = $1`, [className]);
	await sql(`delete from exercises where created_by = $1 and source = $2`, [TEACHER_ID, source]);
}

async function createExercise(title: string, category: string): Promise<FicheExercise> {
	const variations = [{ label: 'guided', hints: [], statement_md: `Calculer (${word}).` }];
	const rows = await sql<{ id: string }>(
		withFirstVersion(
			`insert into exercises (title, source, grades, topic, created_by, category)
			 values ($1, $5, '{}', 'Verifs', $2, $4) returning id`,
			{ variations: '$3::jsonb' }
		),
		[title, TEACHER_ID, JSON.stringify(variations), category, source]
	);
	return { id: rows[0].id, title };
}

const dialog = (page: Page) => page.getByRole('dialog');
const params = (page: Page) => new URL(page.url()).searchParams;

async function openSelector(page: Page): Promise<void> {
	await page.getByRole('button', { name: /^Ajouter des/ }).click();
	await expect(dialog(page)).toBeVisible();
}

// Tests

test.beforeAll(async () => {
	assertLocalServerEnv();
	const project = test.info().project.name;
	word = `verifsel${project.replaceAll('-', '')}`;
	source = `verifs-selecteur ${project}`;
	worksheetTitle = `VerifsSel fiche ${project}`;
	technique = `VerifsSel technique ${project}`;
	application = `VerifsSel application ${project}`;
	className = `VerifsSel classe ${project}`;
	givenTitle = `VerifsSel fiche donnée ${project}`;
	mkdirSync(SHOTS, { recursive: true });
	await wipe();
	const given = await createExercise(technique, 'technique');
	await createExercise(application, 'application');
	worksheetId = await createWorksheet({
		title: worksheetTitle,
		status: 'draft',
		exercises: []
	});
	const givenId = await createWorksheet({ title: givenTitle, exercises: [{ exercise: given }] });
	await sql(
		`with c as (
			insert into classes (name, join_code) values ($1, $2) returning id
		), a as (
			insert into worksheet_assignments (worksheet_id, worksheet_version_id, created_by, status)
			select v.worksheet_id, v.id, $4, 'active' from worksheet_versions v where v.worksheet_id = $3
			returning id
		)
		insert into worksheet_assignment_classes (assignment_id, class_id) select a.id, c.id from a, c`,
		[className, crypto.randomUUID().slice(0, 8).toUpperCase(), givenId, TEACHER_ID]
	);
});

test.afterAll(wipe);

test('filtrer, recharger, rouvrir : mêmes filtres ; puis ajouter un exercice', async ({ page }) => {
	await login(page, TEACHER.email, TEACHER.password);
	await page.goto(`/dashboard/teacher/contenu/worksheets/${worksheetId}?version=1`);
	await page.waitForLoadState('networkidle');
	await openSelector(page);

	// Recherche dans l'énoncé : le champ garde le curseur quand l'adresse change
	const search = dialog(page).getByRole('searchbox');
	await search.pressSequentially(word, { delay: 20 });
	await expect(dialog(page).getByText(application)).toBeVisible();
	await expect(dialog(page).getByText(technique)).toBeVisible();
	await expect(search).toBeFocused();

	// Panneau : Catégorie = Technique
	await dialog(page).getByRole('button', { name: 'Afficher les filtres' }).click();
	await page.screenshot({ path: `${SHOTS}/${test.info().project.name}-panneau.png` });
	await dialog(page)
		.getByRole('combobox', { name: /^Catégorie :/ })
		.click();
	await page.getByRole('option', { name: 'Technique' }).click();
	await dialog(page).getByRole('button', { name: 'Tamiser' }).click();
	await expect(dialog(page).getByText(application)).toHaveCount(0);
	await expect(dialog(page).getByText(technique)).toBeVisible();
	await page.screenshot({ path: `${SHOTS}/${test.info().project.name}-liste.png` });
	expect(params(page).get('category')).toBe('technique');
	expect(params(page).get('search')).toBe(word);
	expect(params(page).get('version')).toBe('1');

	// Recharger la fiche, rouvrir : même liste
	await page.reload();
	await page.waitForLoadState('networkidle');
	await openSelector(page);
	await expect(dialog(page).getByRole('searchbox')).toHaveValue(word);
	await expect(dialog(page).getByText(technique)).toBeVisible();
	await expect(dialog(page).getByText(application)).toHaveCount(0);

	// Ajouter : la fiche le montre, l'adresse garde les filtres
	await dialog(page).getByRole('checkbox', { name: technique }).click();
	await dialog(page)
		.getByRole('button', { name: /^Ajouter 1/ })
		.click();
	await expect(dialog(page)).toHaveCount(0);
	await expect(page.getByText(technique).first()).toBeVisible();
	expect(params(page).get('category')).toBe('technique');
});

test('aucun résultat : message, puis « Retirer les filtres »', async ({ page }) => {
	await login(page, TEACHER.email, TEACHER.password);
	await page.goto(
		`/dashboard/teacher/contenu/worksheets/${worksheetId}?search=${word}&category=synthese&level=inconnu`
	);
	await page.waitForLoadState('networkidle');
	await openSelector(page);
	await expect(dialog(page).getByText(/ne correspond à ces filtres/)).toBeVisible();
	await dialog(page).getByRole('button', { name: 'Retirer les filtres' }).click();
	await expect(dialog(page).getByText(/ne correspond à ces filtres/)).toHaveCount(0);
	await expect.poll(() => params(page).has('category')).toBe(false);
	expect(params(page).has('search')).toBe(false);
});

test('« Pas encore donné à » : la fiche et la bibliothèque cachent ce que la classe a eu', async ({
	page
}) => {
	await login(page, TEACHER.email, TEACHER.password);
	await page.goto(`/dashboard/teacher/contenu/worksheets/${worksheetId}?search=${word}`);
	await page.waitForLoadState('networkidle');
	await openSelector(page);
	await expect(dialog(page).getByText(technique)).toBeVisible();
	await dialog(page).getByRole('button', { name: 'Afficher les filtres' }).click();
	await dialog(page)
		.getByRole('combobox', { name: /^Pas encore donné à :/ })
		.click();
	await page.getByRole('option', { name: className }).click();
	await page.screenshot({ path: `${SHOTS}/${test.info().project.name}-classe-panneau.png` });
	await dialog(page).getByRole('button', { name: 'Tamiser' }).click();
	await expect(dialog(page).getByText(technique)).toHaveCount(0);
	await expect(dialog(page).getByText(application)).toBeVisible();
	const classId = params(page).get('not_given_to');
	expect(classId).not.toBeNull();

	// Bibliothèque : la même adresse donne la même liste, le champ montre la classe
	await page.goto(
		`/dashboard/teacher/contenu/exercices?search=${word}&not_given_to=${classId ?? ''}`
	);
	await page.waitForLoadState('networkidle');
	await expect(page.getByText(application).first()).toBeVisible();
	await expect(page.getByText(technique)).toHaveCount(0);
	await expect(
		page.getByRole('combobox', { name: `Pas encore donné à : ${className}` })
	).toBeVisible();
	await page.screenshot({ path: `${SHOTS}/${test.info().project.name}-classe-bibliotheque.png` });

	// Classe inconnue dans l'adresse : ignorée
	await page.goto(
		`/dashboard/teacher/contenu/exercices?search=${word}&not_given_to=${crypto.randomUUID()}`
	);
	await expect(page.getByText(technique).first()).toBeVisible();
});

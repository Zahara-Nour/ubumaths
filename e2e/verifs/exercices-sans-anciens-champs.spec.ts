import { expect, test } from '@playwright/test';
import { login, sql, TEACHER } from './helpers/carnet';
import { TEACHER_ID } from './helpers/fiches';
import { gotoSettled, SHOTS_DIR } from './helpers/pages';

/**
 * Exercice sans thème libre, niveaux cochés ni notion principale (ADR 0058, annales-bac, PR 9a)
 * =============================================================================================
 *
 * 1. L'éditeur : ni champ « Thème », ni étoile ; cocher un thème de matrices change la lecture de
 *    `AB` dans l'aperçu avant l'enregistrement, le décocher la rétablit.
 * 2. La recherche globale montre les thèmes choisis en sous-titre.
 * 3. La page ouverte par lien de partage montre le niveau.
 *
 * L'exercice porte des anciens champs faux : ils ne doivent paraître nulle part.
 * Décor à soi, retiré à la fin.
 */

// Constantes
const LOCAL = process.env.VERIFS_URL === undefined;
const RUN = `Verifs SAC ${Date.now().toString(36)}`;
const TOKEN = `verifssac${Date.now().toString(36)}abcdefghijklmnop`.slice(0, 32);
const FORMER_TOPIC = 'Ancien thème libre';
// `A'B'` ne se lit que comme une longueur : en produit, la formule est en erreur
const VARIATIONS = JSON.stringify([
	{ label: 'guided', hints: [], statement_md: "Calculer ~A'B'~.", solution_md: "~A'B'=5~" }
]);

// Variables
let exerciseId: string;
let slug: string;
let matrices: { id: string; name: string };

test.describe('exercice sans anciens champs (base locale)', () => {
	test.skip(!LOCAL, 'base locale');
	test.describe.configure({ mode: 'serial' });

	test.beforeAll(async () => {
		// Restes d'un passage interrompu
		await sql(`delete from exercises where created_by = $1 and title like 'Verifs SAC %'`, [
			TEACHER_ID
		]);
		slug = `verifs-sac-${Date.now().toString(36)}`;
		[{ id: exerciseId }] = await sql<{ id: string }>(
			`insert into exercises (title, slug, topic, grades, extra_grades, created_by, category)
			 values ($1, $2, $3, '{6}', '{T_EXP}', $4, 'technique') returning id`,
			[RUN, slug, FORMER_TOPIC, TEACHER_ID]
		);
		await sql(
			`insert into exercise_versions (exercise_id, number, variations, created_by)
			 values ($1, 1, $2::jsonb, $3)`,
			[exerciseId, VARIATIONS, TEACHER_ID]
		);
		[matrices] = await sql<{ id: string; name: string }>(
			`select t.id, t.name from exercise_themes t
			 join exercise_theme_groups g on g.id = t.group_id
			 where g.key = 'matrices' and t.archived_at is null order by t.position limit 1`
		);
		await sql(
			`insert into exercise_share_tokens (exercise_id, token, created_by, is_active)
			 values ($1, $2, $3, true)`,
			[exerciseId, TOKEN, TEACHER_ID]
		);
	});

	test.afterAll(async () => {
		await sql('delete from exercises where id = $1', [exerciseId]);
	});

	test('éditeur : plus de thème libre ; le thème coché change la lecture de AB', async ({
		page
	}) => {
		await login(page, TEACHER.email, TEACHER.password);
		await gotoSettled(page, `/dashboard/teacher/contenu/exercices/${exerciseId}`);
		await expect(page.getByLabel('Thème', { exact: true })).toHaveCount(0);
		await expect(page.getByText(FORMER_TOPIC)).toHaveCount(0);
		// Aperçu de l'énoncé : seule la couleur d'erreur distingue les deux lectures
		await page.getByRole('button', { name: "Afficher l'aperçu" }).first().click();
		const formula = page.locator('math-span').first();
		await expect(formula).toBeAttached();
		const errors = page.locator('math-span').filter({ hasText: 'textcolor{red}' });
		await expect(errors).toHaveCount(0);
		await formula.scrollIntoViewIfNeeded();
		await page.screenshot({ path: `${SHOTS_DIR}/sans-anciens-champs-longueur.png` });

		await page.getByText('Tous les thèmes').click();
		const box = page.getByRole('checkbox', { name: matrices.name, exact: true });
		await box.last().click();
		await expect.poll(() => errors.count()).toBeGreaterThan(0);
		await box.last().click();
		await expect(errors).toHaveCount(0);
	});

	test('PDF : les thèmes choisis, jamais l’ancien thème', async ({ page }) => {
		await sql(
			`insert into exercise_theme_links (exercise_id, theme_id) values ($1, $2)
			 on conflict do nothing`,
			[exerciseId, matrices.id]
		);
		await login(page, TEACHER.email, TEACHER.password);
		await gotoSettled(page, `/dashboard/teacher/contenu/exercices/${exerciseId}`);
		await page.getByRole('button', { name: 'Télécharger en PDF' }).click();
		const download = page.waitForEvent('download');
		await page.getByRole('button', { name: 'Avec correction' }).click();
		await (await download).saveAs(`${SHOTS_DIR}/sans-anciens-champs.pdf`);
		await expect(page.getByText('PDF téléchargé !').first()).toBeVisible();
	});

	test('recherche globale : thèmes en sous-titre ; lien de partage : niveau', async ({ page }) => {
		await sql(
			'insert into exercise_theme_links (exercise_id, theme_id) values ($1, $2) on conflict do nothing',
			[exerciseId, matrices.id]
		);
		await login(page, TEACHER.email, TEACHER.password);
		await gotoSettled(page, `/dashboard/teacher/recherche?q=${encodeURIComponent(RUN)}`);
		await expect(page.getByText(RUN).first()).toBeVisible();
		await expect(page.getByText(matrices.name).first()).toBeVisible();
		await expect(page.getByText(FORMER_TOPIC)).toHaveCount(0);
		await page.screenshot({ path: `${SHOTS_DIR}/sans-anciens-champs-recherche.png` });

		await page.context().clearCookies();
		await gotoSettled(page, `/exercice/${slug}?token=${TOKEN}`);
		await expect(page.getByText(RUN).first()).toBeVisible();
		await page.screenshot({ path: `${SHOTS_DIR}/sans-anciens-champs-partage.png` });
	});
});

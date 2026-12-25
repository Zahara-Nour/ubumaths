import { expect, test } from '@playwright/test';
import { sql } from './helpers/carnet';
import { TEACHER_ID } from './helpers/fiches';
import { gotoSettled, SHOTS_DIR } from './helpers/pages';

/**
 * Page publique d'un exercice à valeurs tirées (écart L247)
 * =========================================================
 *
 * « Régénérer » paraît dès que la version de l'exercice porte des variables, et change les valeurs ;
 * un exercice sans variables ne le montre pas. Décor à soi, retiré à la fin.
 */

// Constantes
const LOCAL = process.env.VERIFS_URL === undefined;

// Variables
/** Décor propre au navigateur : ils tournent en parallèle sur la même base */
let titlePrefix: string;
let slugs: { drawn: string; fixed: string };

// Fonctions
async function createPublicExercise(slug: string, statement: string, shared: unknown) {
	const [{ id }] = await sql<{ id: string }>(
		`insert into exercises (title, slug, created_by, category, is_public)
		 values ($1, $2, $3, 'technique', true) returning id`,
		[`${titlePrefix} ${slug}`, slug, TEACHER_ID]
	);
	await sql(
		`insert into exercise_versions (exercise_id, number, variations, shared, created_by)
		 values ($1, 1, $2::jsonb, $3::jsonb, $4)`,
		[
			id,
			JSON.stringify([{ label: 'autonomous', statement_md: statement, solution_md: 'Voir.' }]),
			shared === null ? null : JSON.stringify(shared),
			TEACHER_ID
		]
	);
}

test.describe('exercice à valeurs tirées (base locale)', () => {
	test.skip(!LOCAL, 'base locale');
	test.describe.configure({ mode: 'serial' });

	test.beforeAll(async () => {
		const project = test.info().project.name;
		const stamp = `${project}-${Date.now().toString(36)}`;
		titlePrefix = `Verifs VT ${project}`;
		slugs = { drawn: `verifs-tirage-${stamp}`, fixed: `verifs-fixe-${stamp}` };
		// Restes d'un passage interrompu de CE navigateur
		await sql('delete from exercises where created_by = $1 and title like $2', [
			TEACHER_ID,
			`${titlePrefix} %`
		]);
		await createPublicExercise(slugs.drawn, 'Nombre tiré : {{a}}.', {
			variables: [{ name: 'a', expression: '{{1000..999999}}' }]
		});
		await createPublicExercise(slugs.fixed, 'Nombre fixe : 12.', null);
	});

	test.afterAll(async () => {
		await sql('delete from exercises where slug = any($1)', [Object.values(slugs)]);
	});

	test('avec variables : « Régénérer » change les valeurs', async ({ page }) => {
		await gotoSettled(page, `/exercice/${slugs.drawn}`);
		const statement = page.getByText(/Nombre tiré : \d+/).first();
		await expect(statement).toBeVisible();
		// Un seul bouton de tirage : la page impose sa graine (V377)
		await expect(page.getByRole('button', { name: 'Nouveau problème' })).toHaveCount(0);
		const before = await statement.innerText();
		await page.screenshot({ path: `${SHOTS_DIR}/valeurs-tirees.png` });
		await page.getByRole('button', { name: 'Régénérer' }).click();
		await expect.poll(() => statement.innerText()).not.toBe(before);
	});

	test('sans variables : pas de « Régénérer »', async ({ page }) => {
		await gotoSettled(page, `/exercice/${slugs.fixed}`);
		await expect(page.getByText('Nombre fixe : 12.').first()).toBeVisible();
		await expect(page.getByRole('button', { name: 'Régénérer' })).toHaveCount(0);
	});
});

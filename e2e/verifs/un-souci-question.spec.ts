import { expect, test } from '@playwright/test';
import { assertLocalServerEnv, login, sql } from './helpers/carnet';

/**
 * « Un souci ? » en pleine question (chantier `un-souci`, partie 2) : le signalement dit
 * quelle question était affichée, et le panneau l'annonce.
 *
 *   VERIFS_PORT=5180 pnpm test:verifs un-souci-question --project=ordi-chrome
 *
 * Écrit un signalement de eleve01, effacé à la fin.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

const SHOTS = '.captures/verifs/un-souci-question';
const NOTE = 'Vérification automatique de un-souci en question, à effacer.';

test.beforeAll(async () => {
	assertLocalServerEnv();
	// 10 signalements par heure : sans remise à zéro, des passages rapprochés finissent en 429
	await sql(
		`delete from rate_limits where key in (
		   select prefix || id from profiles, unnest(array['bug-report:', 'bug-report-screenshot:']) prefix
		    where email = 'eleve01@local.test')`
	);
});
test.beforeEach(() => {
	test.skip(test.info().project.name !== 'ordi-chrome', 'téléphone simulé sous Chrome seul');
});
test.afterAll(async () => {
	await sql('delete from bug_reports where description = $1', [NOTE]);
});

test('contrôle blanc : la question et la réponse tapée partent', async ({ browser, baseURL }) => {
	test.setTimeout(90_000);
	const context = await browser.newContext({
		baseURL,
		viewport: { width: 375, height: 667 },
		isMobile: true,
		hasTouch: true
	});
	const page = await context.newPage();
	await login(page, 'eleve01@local.test', 'local-eleve');
	const [template] = await sql<{ id: string }>(
		`select id::text from question_templates
		  where status = 'published' and type = 'fill_in_blanks'
		  order by created_at limit 1`
	);
	expect(template, 'un modèle publié').toBeDefined();
	const items = [{ templateId: template.id, quantity: 1, delay: 300 }];
	const query = encodeURIComponent(encodeURIComponent(JSON.stringify(items)));
	await page.goto(`/automaths/test?modeles=${query}&mode=interactive`);
	await page.waitForLoadState('networkidle');
	await page.getByRole('button', { name: "C'est parti !" }).click();

	const question = page.getByTestId('interactive-question');
	await expect(question).toBeVisible();
	const field = question.locator('math-field').first();
	// Champ prêt un instant après son affichage : retaper tant que rien n'est arrivé
	await expect(async () => {
		await field.click();
		await page.keyboard.type('12', { delay: 80 });
		await expect
			.poll(
				() =>
					question
						.locator('math-field')
						.first()
						.evaluate((el) => (el as HTMLElement & { value: string }).value),
				{ timeout: 2_000 }
			)
			.toContain('12');
	}).toPass({ timeout: 30_000 });
	await page.screenshot({ path: `${SHOTS}/question.png` });

	await page.getByRole('button', { name: 'Un souci ?' }).click();
	const dialog = page.getByRole('dialog', { name: 'Un souci sur cette page ?' });
	await expect(dialog.getByText(/ta réponse en cours/)).toBeVisible();
	// Le clavier de maths se referme : il cacherait la ligne qui annonce ce qui part
	await expect(page.locator('.math-keyboard-close')).toHaveCount(0);
	await expect
		.poll(() => page.evaluate(() => window.mathVirtualKeyboard?.visible ?? false), {
			timeout: 3_000
		})
		.toBe(false);
	await page.waitForTimeout(500);
	await page.screenshot({ path: `${SHOTS}/panneau.png` });
	await dialog.getByRole('textbox', { name: /précision/ }).fill(NOTE);
	await dialog.getByRole('button', { name: 'Erreur dans l’exercice' }).click();
	await expect(page.getByText('Merci, c’est envoyé !')).toBeVisible();

	const [row] = await sql<{ work: { kind: string; id: string; seed: number; answer: string[] }[] }>(
		`select session_context->'work' as work from bug_reports where description = $1`,
		[NOTE]
	);
	expect(row.work).toHaveLength(1);
	expect(row.work[0]).toMatchObject({ kind: 'question', id: template.id });
	expect(row.work[0].seed).toEqual(expect.any(Number));
	expect(row.work[0].answer.join('')).toContain('12');
	await context.close();
});

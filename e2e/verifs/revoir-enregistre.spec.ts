import { expect, test, type Page } from '@playwright/test';
import { assertLocalServerEnv, login, sql } from './helpers/carnet';

/**
 * « Revoir » en fin de Flash-cards (chantier `regles-reponses`, PR 2, ADR 0060) : les réponses
 * du second tour sont écrites en base, comme celles du premier.
 *
 *   VERIFS_PORT=5181 pnpm test:verifs revoir-enregistre --project=ordi-chrome
 *
 * Les traces écrites par le test sont effacées ; la date de révision du modèle, elle, a bougé.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

const STUDENT = 'eleve01@local.test';
let startedAt = '';

test.beforeEach(() => {
	test.skip(test.info().project.name !== 'ordi-chrome', 'écrit en base : un seul navigateur');
});

const traces = () =>
	sql<{ id: string; success: boolean }>(
		`select a.id::text, a.success from skill_attempts a join profiles p on p.id = a.student_id
		  where p.email = $1 and a.place = 'flash_cards' and a.created_at >= $2::timestamptz
		  order by a.created_at`,
		[STUDENT, startedAt]
	);

test.afterAll(async () => {
	if (!startedAt) return;
	const ids = (await traces()).map((t) => t.id);
	await sql('delete from skill_attempts where id::text = any($1)', [ids]);
});

async function answer(page: Page, label: 'Réussi' | 'Pas réussi') {
	await page.getByRole('button', { name: 'Voir la correction' }).first().click();
	await page.getByRole('button', { name: label, exact: true }).click();
}

test('Flash-cards : la carte revue laisse une trace de plus', async ({ page }) => {
	assertLocalServerEnv();
	const [template] = await sql<{ id: string }>(
		`select id::text from question_templates
		  where status = 'published' and type = 'fill_in_blanks' order by created_at limit 1`
	);
	[{ now: startedAt }] = await sql<{ now: string }>('select now()::text as now');
	await login(page, STUDENT, 'local-eleve');
	const modeles = encodeURIComponent(
		JSON.stringify([{ templateId: template.id, quantity: 2, delay: 60 }])
	);
	await page.goto(`/automaths/test?modeles=${modeles}&mode=flash&graine=7`);
	await page.waitForLoadState('networkidle');

	await answer(page, 'Réussi');
	await answer(page, 'Pas réussi');
	await expect.poll(async () => (await traces()).map((t) => t.success)).toEqual([true, false]);

	await page.getByRole('button', { name: "Revoir celles que je n'avais pas trouvées" }).click();
	await answer(page, 'Réussi');
	await expect(page.getByTestId('flash-summary')).toContainText('1 carte trouvée sur 1');
	await expect
		.poll(async () => (await traces()).map((t) => t.success))
		.toEqual([true, false, true]);
	await page.screenshot({ path: '.captures/verifs/revoir-enregistre.png' });
});

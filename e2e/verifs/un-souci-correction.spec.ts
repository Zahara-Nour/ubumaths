import { randomUUID } from 'node:crypto';
import { expect, test, type Page } from '@playwright/test';
import { savePreview } from './helpers/signalement';
import { ADMIN, assertLocalServerEnv, login, sql } from './helpers/carnet';

/**
 * « Un souci ? » sur une correction (chantier `un-souci`, partie 4) : le lien vise SA correction,
 * l'admin lit la réponse, l'attendu et le verdict, puis rejoue la question ; le modèle caché d'un
 * contrôle ne se montre qu'à l'admin.
 *
 *   VERIFS_PORT=5181 pnpm test:verifs un-souci-correction --project=ordi-chrome
 *
 * Écrit des signalements et une tentative de eleve01, effacés à la fin.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.describe.configure({ mode: 'serial' });

const SHOTS = '.captures/verifs/un-souci-correction';
const STUDENT = 'eleve01@local.test';
const NOTE = 'Vérification automatique de un-souci en correction, à effacer.';
const NOTE_HIDDEN = 'Vérification automatique de un-souci en contrôle, à effacer.';
const attemptId = randomUUID();

let template = { id: '', title: '' };

test.beforeAll(async () => {
	assertLocalServerEnv();
	await sql(
		`delete from rate_limits where key in (
		   select prefix || id from profiles, unnest(array['bug-report:', 'bug-report-screenshot:']) prefix
		    where email = $1)`,
		[STUDENT]
	);
	[template] = await sql<{ id: string; title: string }>(
		`select id::text, title from question_templates
		  where status = 'published' and type = 'fill_in_blanks'
		  order by created_at limit 1`
	);
});
test.beforeEach(() => {
	test.skip(test.info().project.name !== 'ordi-chrome', 'téléphone simulé sous Chrome seul');
});
test.afterAll(async () => {
	await sql('delete from bug_reports where description = any($1)', [[NOTE, NOTE_HIDDEN]]);
	await sql('delete from test_sessions where id = $1', [attemptId]);
});

async function openReport(page: Page, note: string) {
	await page.goto('/dashboard/admin/bug-reports');
	await page.waitForLoadState('networkidle');
	await page.getByText(note).first().click();
	const work = page.getByRole('dialog').getByTestId('reported-work');
	await expect(work).toBeVisible();
	return work;
}

test('contrôle blanc : le lien d’une correction, puis l’admin la rejoue', async ({
	browser,
	baseURL
}) => {
	test.setTimeout(120_000);
	const phone = await browser.newContext({
		baseURL,
		viewport: { width: 375, height: 667 },
		isMobile: true,
		hasTouch: true
	});
	const page = await phone.newPage();
	await login(page, STUDENT, 'local-eleve');
	const items = [{ templateId: template.id, quantity: 2, delay: 300 }];
	const query = encodeURIComponent(encodeURIComponent(JSON.stringify(items)));
	await page.goto(`/automaths/test?modeles=${query}&mode=interactive`);
	await page.waitForLoadState('networkidle');
	await page.getByRole('button', { name: "C'est parti !" }).click();

	for (const typed of ['12', '13']) {
		const question = page.getByTestId('interactive-question').last();
		// La carte précédente glisse encore : attendre la nouvelle, case vide (le champ porte
		// toute la formule, énoncé compris)
		await expect(page.getByTestId('interactive-question')).toHaveCount(1);
		await expect
			.poll(() =>
				question
					.locator('math-field')
					.first()
					.evaluate((el) => (el as HTMLElement & { value: string }).value)
			)
			.toMatch(/\\placeholder\[0\]\{\}/);
		await expect(async () => {
			await question.locator('math-field').first().click();
			await page.keyboard.type(typed, { delay: 80 });
			await expect
				.poll(
					() =>
						question
							.locator('math-field')
							.first()
							.evaluate((el) => (el as HTMLElement & { value: string }).value),
					{ timeout: 2_000 }
				)
				.toMatch(new RegExp(`\\{\\d*${typed}\\}`));
		}).toPass({ timeout: 30_000 });
		await question.getByRole('button', { name: 'Valider' }).click();
		await page.waitForTimeout(1_200);
	}

	const links = page.getByRole('button', { name: 'Un souci avec cette correction ?' });
	await expect(links).toHaveCount(2);
	await links.nth(1).scrollIntoViewIfNeeded();
	await page.screenshot({ path: `${SHOTS}/correction.png` });
	await links.nth(1).click();
	const dialog = page.getByRole('dialog', { name: 'Un souci sur cette page ?' });
	await expect(dialog.getByText(/ta réponse et sa correction/)).toBeVisible();
	await page.waitForTimeout(500);
	await page.screenshot({ path: `${SHOTS}/panneau.png` });
	await savePreview(
		dialog.getByRole('img', { name: /Ce qui sera envoyé/ }),
		`${SHOTS}/image-envoyee.png`
	);
	await dialog.getByRole('textbox', { name: /précision/ }).fill(NOTE);
	await dialog.getByRole('button', { name: 'Erreur dans l’exercice' }).click();
	await expect(page.getByText('Merci, c’est envoyé !')).toBeVisible();
	await phone.close();

	const [row] = await sql<{ work: Record<string, unknown>[] }>(
		`select session_context->'work' as work from bug_reports where description = $1`,
		[NOTE]
	);
	expect(row.work).toHaveLength(1);
	expect(row.work[0]).toMatchObject({ id: template.id, seed: expect.any(Number) });
	expect(String(row.work[0].answer)).toContain('13');
	expect(row.work[0].correction).toMatchObject({ verdict: expect.any(String) });

	const admin = await browser.newContext({ baseURL, viewport: { width: 1280, height: 900 } });
	const desk = await admin.newPage();
	await login(desk, ADMIN.email, ADMIN.password);
	const work = await openReport(desk, NOTE);
	await expect(work).toContainText('13');
	await expect(work).toContainText('attendu');
	await work.scrollIntoViewIfNeeded();
	await desk.screenshot({ path: `${SHOTS}/admin.png` });
	await work.getByRole('link', { name: 'Rejouer cette question' }).click();
	await expect(desk.getByRole('heading', { name: 'Rejouer la question' })).toBeVisible();
	await expect(desk.getByTestId('global-verdict').first()).toBeVisible();
	await desk.waitForTimeout(800);
	await desk.screenshot({ path: `${SHOTS}/rejouer.png`, fullPage: true });
	await admin.close();
});

test('contrôle : le modèle caché, pour l’admin seulement', async ({ browser, baseURL }) => {
	test.setTimeout(90_000);
	await sql(
		`insert into test_sessions (id, user_id, mode, items, total_questions)
		 select $1, id, 'interactive', '[]'::jsonb, 1 from profiles where email = $2`,
		[attemptId, STUDENT]
	);
	await sql(
		`insert into evaluation_attempt_questions
		   (test_session_id, position, template_id, seed, delay_seconds)
		 values ($1, 0, $2, 4242, 60)`,
		[attemptId, template.id]
	);

	const context = await browser.newContext({ baseURL });
	const page = await context.newPage();
	await login(page, STUDENT, 'local-eleve');
	const own = await page.evaluate(
		async ([note, id]) => {
			const headers = { 'Content-Type': 'application/json' };
			const created = await fetch('/api/bug-reports', {
				method: 'POST',
				headers,
				body: JSON.stringify({
					category: 'content',
					description: note,
					sessionContext: {
						capturedAt: new Date().toISOString(),
						work: [
							{
								kind: 'question',
								statement: 'Énoncé vu',
								answer: ['13'],
								values: ['13'],
								source: { kind: 'assessment', id, position: 0 }
							}
						]
					}
				})
			});
			const list = await fetch('/api/bug-reports');
			return { status: created.status, body: (await created.text()) + (await list.text()) };
		},
		[NOTE_HIDDEN, attemptId]
	);
	expect(own.status).toBeLessThan(300);
	expect(own.body).toContain(attemptId);
	expect(own.body).not.toContain('4242');
	await page.goto('/dashboard/bug-reports');
	expect(await page.content()).not.toContain('4242');
	const refused = await page.goto(`/dashboard/admin/bug-reports/${randomUUID()}/rejouer`);
	expect(new URL(page.url()).pathname.endsWith('/rejouer') && refused?.ok()).toBeFalsy();
	await context.close();

	const admin = await browser.newContext({ baseURL, viewport: { width: 1280, height: 900 } });
	const desk = await admin.newPage();
	await login(desk, ADMIN.email, ADMIN.password);
	const work = await openReport(desk, NOTE_HIDDEN);
	await expect(work).toContainText('graine 4242');
	await expect(work.getByRole('link', { name: 'Voir le modèle' })).toHaveAttribute(
		'href',
		`/dashboard/admin/questions/${template.id}/preview`
	);
	await work.getByRole('link', { name: 'Rejouer cette question' }).click();
	await expect(desk.getByRole('heading', { name: 'Rejouer la question' })).toBeVisible();
	await expect(desk.getByTestId('global-verdict').first()).toBeVisible();
	await admin.close();
});

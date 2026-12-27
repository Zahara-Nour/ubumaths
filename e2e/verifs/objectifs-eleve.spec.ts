import { expect, test, type Page } from '@playwright/test';
import { assertLocalServerEnv, login, PHONE, sql } from './helpers/carnet';
import { expectNoHorizontalOverflow, gotoSettled } from './helpers/pages';

/**
 * Objectifs d'un chapitre, vus par l'élève — base LOCALE
 * =======================================================
 *
 * Chantier `objectifs-chapitre`, étape 3, PR 3 : groupes repliables, état calculé,
 * « M'entraîner » avec coup de pouce, « Me tester » sans, retour au chapitre, et
 * une réponse qui fait passer l'objectif du gris à l'orange.
 *
 * Décor posé en base dans la classe locale « 1SPE 1 » (`eleve01`), retiré avant et
 * après, réponses de l'élève comprises.
 */

const STUDENT = { email: 'eleve01@local.test', password: 'local-eleve' };
const CLASS_ID = 'c700e4dc-a61c-4904-848a-9c408ab324ad';
const CHAPTER_TITLE = 'Verifs objectifs élève';
const SHOTS = '.captures/verifs/objectifs';

let chapterId = '';
let templates: string[] = [];
const startedAt = new Date().toISOString();

async function cleanup(): Promise<void> {
	await sql(`delete from class_chapters where title = $1`, [CHAPTER_TITLE]);
	if (templates.length > 0) {
		await sql(
			`delete from skill_attempts where template_id = any($1::uuid[]) and created_at >= $2
			 and student_id = (select id from auth.users where email = $3)`,
			[templates, startedAt, STUDENT.email]
		);
	}
}

// Base locale seulement : contre la prod (`VERIFS_URL`), les comptes `local-*` n'existent pas
test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.use({ viewport: PHONE });

/** Image des objectifs seuls (la page défile dans un cadre), fondus terminés. */
async function shootObjectives(page: Page, name: string): Promise<void> {
	await settle(page);
	await page
		.locator('[data-slot="card"]', { hasText: 'Objectifs du chapitre' })
		.screenshot({ path: `${SHOTS}/${name}.png` });
}

async function settle(page: Page): Promise<void> {
	await page.waitForLoadState('networkidle');
	await page.waitForTimeout(800);
}

test.beforeAll(async () => {
	assertLocalServerEnv();
	await cleanup();
	// Des modèles dont CHAQUE variation a un indice (elle est tirée au hasard), auxquels cet élève n'a jamais répondu : l'état part du gris
	const rows = await sql<{ id: string }>(
		`select t.id from question_templates t
		 where t.status = 'published' and jsonb_array_length(t.variations::jsonb) > 0
		 and not exists (select 1 from jsonb_array_elements(t.variations::jsonb) v
			where coalesce(v->>'hint', '') = '' or v->'blanks'->0->>'expectedAnswer' is null)
		 and not exists (select 1 from skill_attempts a where a.template_id = t.id
			and a.student_id = (select id from auth.users where email = $1))
		 order by t.id limit 2`,
		[STUDENT.email]
	);
	templates = rows.map((r) => r.id);
	expect(templates).toHaveLength(2);

	const [chapter] = await sql<{ id: string }>(
		`insert into class_chapters (class_id, title, display_order, is_visible)
		 values ($1, $2, 99, true) returning id`,
		[CLASS_ID, CHAPTER_TITLE]
	);
	chapterId = chapter.id;
	const objectives: [string, string | null, string[], string[]][] = [
		['Développer une forme factorisée ou canonique', 'Formes', templates, [templates[0]]],
		['Trouver la forme canonique', 'Formes', [templates[1]], templates],
		['Vérifier qu’un nombre est une racine', 'Racines', [], [templates[1]]],
		['Présenter une démonstration à l’oral', null, [], []]
	];
	for (const [i, [content, group, practice, tests]] of objectives.entries()) {
		await sql(
			`insert into chapter_checklist_items
			 (chapter_id, content, group_name, practice_template_ids, test_template_ids,
			  display_order, section_order, published_at)
			 values ($1, $2, $3, $4::uuid[], $5::uuid[], $6, $6, now() - interval '1 minute')`,
			[chapterId, content, group, practice, tests, i]
		);
	}
});

test.afterAll(cleanup);

test('élève : état, groupes, « M’entraîner » avec aide, « Me tester » sans, retour au chapitre', async ({
	page
}) => {
	const address = `/dashboard/student/cours/${chapterId}`;
	await login(page, STUDENT.email, STUDENT.password);
	await gotoSettled(page, address);

	// Premier groupe inachevé ouvert, l'autre replié
	const formes = page.getByRole('button', { name: /Formes/ });
	await expect(formes).toHaveAttribute('aria-expanded', 'true');
	await expect(formes).toContainText('0 / 2');
	await expect(page.getByRole('button', { name: /Racines/ })).toHaveAttribute(
		'aria-expanded',
		'false'
	);
	await expect(page.getByText('à cocher toi-même')).toHaveCount(1);
	await expect(page.getByText('Réviser ce chapitre', { exact: false })).toBeVisible();
	await expectNoHorizontalOverflow(page, 'chapitre');
	await shootObjectives(page, 'chapitre-avant');

	const first = page.getByRole('listitem').filter({ hasText: 'Développer une forme' });
	await expect(first).toHaveAttribute('data-mastery', 'not-started');

	// « M'entraîner » : coup de pouce proposé, cinq questions au moins
	await first.getByRole('link', { name: "M'entraîner" }).click();
	await expect(page.getByTestId('typing-position')).toHaveText('Question 1 / 6');
	await expect(page.getByRole('button', { name: 'Coup de pouce' })).toBeVisible();
	await settle(page);
	await page.screenshot({ path: `${SHOTS}/entrainer.png` });
	await page.getByRole('link', { name: 'Quitter' }).click();
	await page.waitForURL(`**${address}`);

	// « Me tester » : une question, aucun coup de pouce
	await first.getByRole('link', { name: 'Me tester' }).click();
	await expect(page.getByTestId('typing-position')).toHaveText('Question 1 / 1');
	await expect(page.getByRole('button', { name: 'Valider' })).toBeVisible();
	await expect(page.getByRole('button', { name: 'Coup de pouce' })).toHaveCount(0);
	await settle(page);
	await page.screenshot({ path: `${SHOTS}/tester.png` });
	const saved = page.waitForResponse((r) => r.url().includes('/api/skill-attempts'));
	await page.getByRole('button', { name: 'Valider' }).click();
	expect((await saved).ok()).toBe(true);
	await page.locator('[data-typing-next]').click();
	await page.getByRole('button', { name: 'Retour au chapitre' }).click();
	await page.waitForURL(`**${address}`);

	// La réponse (fausse) a commencé l'objectif : orange, « 0 / 1 »
	await expect(first).toHaveAttribute('data-mastery', 'started');
	await expect(first).toContainText('0 / 1');
	await shootObjectives(page, 'chapitre-apres');
});

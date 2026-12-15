import { mkdirSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { expect, test, type Page } from '@playwright/test';
import { assertLocalServerEnv, login, sql, TEACHER } from './helpers/carnet';
import { acquireLock, LOCK_WAIT_MAX_MS, releaseLock } from './helpers/verrou';

/**
 * Grand Prix — une réponse en cours de saisie survit à la relecture de l'état
 * ===========================================================================
 *
 * B3 du chantier `grand-prix` (course du 2026-12-11) : « l'élève validait, puis
 * sa réponse disparaissait ». La page relit l'état du cavalier toutes les 12 s ;
 * l'objet question neuf remettait à zéro les réponses de la carte. Un tableau de
 * signes de 7 cases, plus long à remplir que 12 s, ne pouvait plus être envoyé.
 *
 * Décor, base LOCALE seulement : classe « Grand Prix B3 » (eleve28, eleve29),
 * série du prof avec le vrai modèle publié « Dresser le tableau de signes d'une
 * fonction lu sur sa courbe ». Captures : `.captures/verifs/grand-prix-b3/`.
 */

// Constantes
const CLASS_ID = '6a9d0000-0000-4000-8000-00000000c1a6';
const TEMPLATE_ID = '5397c20f-7b3a-4d56-b441-644607e0138a';
const SERIES_TITLE = 'Grand Prix B3';
const STUDENTS = ['eleve28@local.test', 'eleve29@local.test'];
const STUDENT_PASSWORD = 'local-eleve';
const LOCK = 'eleves-28-29';
const PHONE = { width: 390, height: 844 };
/** Plus long que la relecture de la page (12 s) */
const SLOW_STUDENT_MS = 14_000;
const SHOTS = resolve('.captures/verifs/grand-prix-b3');

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

// Functions
async function api(page: Page, url: string, body: unknown) {
	return page.evaluate(
		async ({ url, body }) => {
			const r = await fetch(url, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify(body)
			});
			return { status: r.status, body: (await r.json().catch(() => null)) as unknown };
		},
		{ url, body }
	);
}

async function prepareDecor(): Promise<{ seriesId: string; studentId: string }> {
	const [teacher] = await sql<{ id: string }>('select id from profiles where email = $1', [
		TEACHER.email
	]);
	const students = await sql<{ id: string }>(
		'select id from profiles where email = any($1) order by email',
		[STUDENTS]
	);
	expect(students, 'décor : eleve28 et eleve29 (pnpm db:neuf)').toHaveLength(2);
	const [template] = await sql<{ id: string }>(
		"select id from question_templates where id = $1 and status = 'published'",
		[TEMPLATE_ID]
	);
	expect(template, 'décor : modèle « tableau de signes lu sur la courbe » publié').toBeDefined();

	await sql('delete from grand_prix_races where class_id = $1', [CLASS_ID]);
	await sql(
		`insert into classes (id, name, grade, join_code, is_active, registration_open)
		 values ($1, 'Grand Prix B3', '1_SPE', 'GPB3VERI', true, false)
		 on conflict (id) do update set is_active = true`,
		[CLASS_ID]
	);
	await sql('delete from class_members where class_id = $1', [CLASS_ID]);
	for (const s of students) {
		await sql(
			`insert into class_members (class_id, student_id, status) values ($1, $2, 'active')`,
			[CLASS_ID, s.id]
		);
	}
	await sql('delete from series where title = $1 and created_by = $2', [SERIES_TITLE, teacher.id]);
	const [series] = await sql<{ id: string }>(
		`insert into series (title, grade, items, created_by)
		 values ($1, '1_SPE', $2::jsonb, $3) returning id`,
		[
			SERIES_TITLE,
			JSON.stringify([{ templateId: TEMPLATE_ID, quantity: 3, delay: 60 }]),
			teacher.id
		]
	);
	return { seriesId: series.id, studentId: students[0].id };
}

// Tests
test('une réponse en cours de saisie survit à la relecture de l’état (B3)', async ({ browser }) => {
	test.setTimeout(LOCK_WAIT_MAX_MS + 120_000);
	assertLocalServerEnv();
	mkdirSync(SHOTS, { recursive: true });
	await acquireLock(LOCK);
	try {
		const { seriesId, studentId } = await prepareDecor();

		const prof = await (await browser.newContext()).newPage();
		await login(prof, TEACHER.email, TEACHER.password);
		const launched = await api(prof, '/api/grand-prix', {
			seriesId,
			classId: CLASS_ID,
			format: 'solo',
			length: 'short'
		});
		expect(launched.status, JSON.stringify(launched.body)).toBe(200);
		const { raceId, joinCode } = launched.body as { raceId: string; joinCode: string };

		const riders: Page[] = [];
		for (const email of STUDENTS) {
			const page = await (await browser.newContext({ viewport: PHONE, hasTouch: true })).newPage();
			await login(page, email, STUDENT_PASSWORD);
			expect((await api(page, '/api/grand-prix/join', { code: joinCode })).status).toBe(200);
			riders.push(page);
		}
		const started = await api(prof, `/api/grand-prix/${raceId}/start`, {});
		expect(started.status, JSON.stringify(started.body)).toBe(200);

		const a = riders[0];
		await a.goto(`/grand-prix/${raceId}`);
		await a.waitForLoadState('networkidle');
		const [row] = await sql<{ expected: string[] }>(
			`select (select array_agg(b->>'expectedAnswer') from jsonb_array_elements(q.instance->'blanks') b) as expected
			   from grand_prix_riders r
			   join grand_prix_races g on g.id = r.race_id
			   join grand_prix_questions q on q.race_id = r.race_id and q.position = r.next_position % g.question_count
			  where r.race_id = $1 and r.student_id = $2`,
			[raceId, studentId]
		);

		// L'élève remplit le tableau : valeurs de x (MathLive), puis signes et zéros
		const fields = a.locator('table math-field');
		const signs = a.locator('table button[aria-label^="Case"]');
		await expect(signs.first()).toBeVisible();
		const fieldCount = await fields.count();
		for (let i = 0; i < fieldCount; i++) {
			await fields.nth(i).focus();
			await a.keyboard.type(row.expected[i], { delay: 60 });
		}
		const signCount = await signs.count();
		for (let i = 0; i < signCount; i++) {
			const token = row.expected[fieldCount + i];
			await signs.nth(i).focus();
			await a.keyboard.press(token === 'z' ? '0' : token);
		}
		await expect(a.locator('table button[aria-label$=", vide"]')).toHaveCount(0);

		// Il réfléchit plus longtemps qu'une relecture : rien ne s'efface
		await a.waitForTimeout(SLOW_STUDENT_MS);
		await a.screenshot({ path: join(SHOTS, '01-apres-relecture.png'), fullPage: true });
		await expect(a.locator('table button[aria-label$=", vide"]')).toHaveCount(0);
		const validate = a.getByRole('button', { name: 'Valider' });
		await expect(validate).toBeEnabled();

		const answered = a.waitForResponse((r) => /\/api\/grand-prix\/.*\/answer$/.test(r.url()));
		await validate.click();
		const body = (await (await answered).json()) as { outcome: string; isCorrect: boolean };
		expect(body).toMatchObject({ outcome: 'recorded', isCorrect: true });
		await expect(a.getByText('+1 foulée').first()).toBeAttached();
		await a.screenshot({ path: join(SHOTS, '02-foulee.png'), fullPage: true });
	} finally {
		await sql('delete from grand_prix_races where class_id = $1', [CLASS_ID]).catch(() => {});
		releaseLock(LOCK);
	}
});

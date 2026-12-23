import { mkdirSync, readFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { expect, test, type Browser, type Page } from '@playwright/test';
import { assertLocalServerEnv, login, sql, TEACHER } from './helpers/carnet';
import {
	checkReportAsAdmin,
	removeReports,
	reportFromHeader,
	resetReportLimit
} from './helpers/signalement';
import { acquireLock, LOCK_WAIT_MAX_MS, releaseLock } from './helpers/verrou';
import { playedSounds, spyOnSounds } from './helpers/sons-grand-prix';

/**
 * Grand Prix de Phynances — une course entière, à l'écran (PR 3, chantier course-chevaux)
 * ======================================================================================
 *
 * Le prof lance la course depuis « Mes séries » (sixième carte), deux élèves la
 * rejoignent par le code au téléphone, le prof donne le départ ; un élève répond
 * faux à l'écran (trébuchement, bonne réponse montrée), puis les bonnes réponses
 * partent par l'API jusqu'à l'arrivée : photo-finish, podium, questions
 * difficiles (« 1 juste sur 2 »…), bilan de l'élève. Jamais un prénom au tableau.
 * « Signaler cette question » (chantier grand-prix, PR B) : sous la correction du
 * trébuchement (signalée seulement), puis sous la question en course individuelle
 * (signalée et sautée) ; compteur du prof.
 *
 * Ambiance sonore (chantier grand-prix-son) : un espion posé sur Web Audio relève
 * ce que joue le tableau (bips, trompette, fond, sabots, hourra, clameur,
 * fanfare), reconnu à la durée de son fichier ; puis le bouton « Son ».
 *
 * Foule des tribunes (chantier grand-prix-foule) : une tribune par écurie, bulle à
 * la prise de tête, fête sur la piste avant la photo-finish ; foule mêlée en solo.
 *
 * Décor, base LOCALE seulement : une classe « Grand Prix verifs » (eleve28,
 * eleve29), un modèle publié (copie figée de `tests/fixtures`), une série du prof.
 * Captures : `.captures/verifs/grand-prix/`.
 */

// Constantes
const CLASS_ID = '6a9d0000-0000-4000-8000-00000000c1a5';
const TEMPLATE_ID = '6a9d0000-0000-4000-8000-0000000071e1';
const SERIES_TITLE = 'Grand Prix verifs';
const STUDENTS = ['eleve28@local.test', 'eleve29@local.test'];
const STUDENT_PASSWORD = 'local-eleve';
const NOTE_ASKED = 'Vérification automatique : souci en course, à effacer.';
const NOTE_CORRECTED = 'Vérification automatique : souci sur une correction de course, à effacer.';
const LOCK = 'eleves-28-29';
const PHONE = { width: 390, height: 844 };
const SHOTS = resolve('.captures/verifs/grand-prix');

test.describe.configure({ mode: 'serial' });
test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

// Functions
async function shoot(page: Page, name: string): Promise<void> {
	mkdirSync(SHOTS, { recursive: true });
	await page.screenshot({ path: join(SHOTS, `${name}.png`) });
}

/**
 * Rapports de bug écrits par les signalements des courses du décor (auteur : le prof), et ceux
 * dont la course n'existe plus : une course effacée sans son rapport (essai à la main du
 * 2026-12-12) laissait un 11e signalement, et `base-locale-paquet9 › #3011` en attend 10
 * (nuit du 2026-12-13).
 */
async function removeFlagReports(): Promise<void> {
	await sql(
		`delete from bug_reports b
		  where b.session_context ? 'raceId'
		    and (b.session_context->>'raceId' in (select id::text from grand_prix_races where class_id = $1)
		         or not exists (select 1 from grand_prix_races r where r.id::text = b.session_context->>'raceId'))`,
		[CLASS_ID]
	).catch(() => {});
}

async function prepareDecor(): Promise<{ studentIds: string[] }> {
	const [teacher] = await sql<{ id: string }>('select id from profiles where email = $1', [
		TEACHER.email
	]);
	const students = await sql<{ id: string; email: string }>(
		'select id, email from profiles where email = any($1) order by email',
		[STUDENTS]
	);
	expect(students, 'décor : eleve28 et eleve29 (pnpm db:neuf)').toHaveLength(2);

	await removeFlagReports();
	await sql('delete from grand_prix_races where class_id = $1', [CLASS_ID]);
	await sql(
		`insert into classes (id, name, grade, join_code, is_active, registration_open)
		 values ($1, 'Grand Prix verifs', '6', 'GPVERIFS', true, false)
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

	// Vrai modèle publié (copie figée sous tests/fixtures) : « Moitié d'un nombre »
	const fixture = JSON.parse(
		readFileSync('tests/fixtures/relecture/entiers/142.json', 'utf-8')
	) as { template: { variations: unknown } };
	await sql(
		`insert into question_templates (id, type, title, level, grades, status, variations)
		 values ($1, 'fill_in_blanks', 'Moitié ZZ Grand Prix verifs', 1, '{6}', 'published', $2::jsonb)
		 on conflict (id) do update set status = 'published', variations = excluded.variations`,
		[TEMPLATE_ID, JSON.stringify(fixture.template.variations)]
	);
	await sql('delete from series where title = $1 and created_by = $2', [SERIES_TITLE, teacher.id]);
	await sql(
		`insert into series (title, grade, items, created_by) values ($1, '6', $2::jsonb, $3)`,
		[
			SERIES_TITLE,
			JSON.stringify([{ templateId: TEMPLATE_ID, quantity: 3, delay: 20 }]),
			teacher.id
		]
	);
	return { studentIds: students.map((s) => s.id) };
}

async function phone(browser: Browser, email: string): Promise<Page> {
	const context = await browser.newContext({ viewport: PHONE, hasTouch: true });
	const page = await context.newPage();
	await login(page, email, STUDENT_PASSWORD);
	return page;
}

/** Bonnes réponses envoyées par l'API, depuis la page de l'élève (sa session) */
async function answerRight(page: Page, raceId: string, studentId: string, count: number) {
	for (let i = 0; i < count; i++) {
		const [row] = await sql<{ position: number; values: string[] }>(
			`select r.next_position as position,
			        (select array_agg(b->>'expectedAnswer') from jsonb_array_elements(q.instance->'blanks') b) as values
			   from grand_prix_riders r
			   join grand_prix_races g on g.id = r.race_id
			   join grand_prix_questions q on q.race_id = r.race_id and q.position = r.next_position % g.question_count
			  where r.race_id = $1 and r.student_id = $2`,
			[raceId, studentId]
		);
		const status = await page.evaluate(
			async ({ raceId, body }) =>
				(
					await fetch(`/api/grand-prix/${raceId}/answer`, {
						method: 'POST',
						headers: { 'Content-Type': 'application/json' },
						body: JSON.stringify(body)
					})
				).status,
			{ raceId, body: { position: row.position, values: row.values } }
		);
		expect(status).toBe(200);
	}
}

// Tests
test('une course entière : lancement, écuries, départ, trébuchement, arrivée, questions', async ({
	browser
}) => {
	test.setTimeout(LOCK_WAIT_MAX_MS + 180_000);
	assertLocalServerEnv();
	await acquireLock(LOCK);
	try {
		const { studentIds } = await prepareDecor();

		// 1. Le prof lance la course depuis « Mes séries »
		const profContext = await browser.newContext({ viewport: { width: 1440, height: 900 } });
		await profContext.addInitScript(spyOnSounds);
		const prof = await profContext.newPage();
		await login(prof, TEACHER.email, TEACHER.password);
		await prof.goto('/dashboard/teacher/series');
		// Clic avant l'hydratation = fenêtre jamais ouverte
		await prof.waitForLoadState('networkidle');
		await prof.getByPlaceholder(/Rechercher/).fill(SERIES_TITLE);
		await prof.getByRole('button', { name: 'Lancer' }).first().click();
		await prof.getByRole('button', { name: /Grand Prix/ }).click();
		await prof.getByRole('combobox', { name: 'Classe qui court' }).click();
		await prof.getByRole('option', { name: /Grand Prix verifs/ }).click();
		await prof.getByRole('button', { name: '2', exact: true }).click();
		await prof.getByRole('button', { name: 'Courte' }).click();
		await shoot(prof, '01-lancement');
		await prof.getByRole('button', { name: 'Ouvrir les écuries' }).click();
		await prof.waitForURL(/\/dashboard\/teacher\/grand-prix\//);
		const raceId = prof.url().split('/').pop() ?? '';
		const [{ join_code: code }] = await sql<{ join_code: string }>(
			'select join_code from grand_prix_races where id = $1',
			[raceId]
		);
		await expect(prof.getByText(code, { exact: true })).toBeVisible();
		await shoot(prof, '02-tableau-attente-vide');

		// 2. Deux élèves rejoignent par le QR (code rempli)
		const a = await phone(browser, STUDENTS[0]);
		await a.goto(`/grand-prix?code=${code}`);
		await a.waitForLoadState('networkidle');
		await shoot(a, '03-eleve-rejoindre');
		await a.getByRole('button', { name: 'Monter en selle' }).click();
		await expect(a.getByText('Attends le départ…')).toBeVisible();
		await shoot(a, '04-eleve-attend');
		const b = await phone(browser, STUDENTS[1]);
		await b.goto('/grand-prix');
		await b.waitForLoadState('networkidle');
		await b.getByLabel('Code affiché au tableau').fill(code.toLowerCase());
		await b.getByRole('button', { name: 'Monter en selle' }).click();
		await expect(b.getByText('Attends le départ…')).toBeVisible();

		await expect(prof.getByText('2 cavaliers en selle')).toBeVisible();
		await shoot(prof, '05-tableau-attente');
		// Un élève arrive : sabots au pas au tableau
		await expect.poll(() => playedSounds(prof), { timeout: 5_000 }).toContain('arrival');
		// Jamais un identifiant ni une adresse d'élève au tableau
		const lobbyText =
			(await prof.locator('section[aria-label="Tableau de la course"]').innerText()) ?? '';
		expect(lobbyText).not.toMatch(/eleve2[89]/);

		// 3. Départ : trois bips, la trompette sur « Partez ! », le fond de foule
		await expect(prof.getByRole('button', { name: 'Son', exact: true })).toBeVisible();
		await prof.getByRole('button', { name: 'Donner le départ' }).click();
		await expect(prof.getByText('Arrivée')).toBeVisible();
		await expect
			.poll(() => playedSounds(prof), { timeout: 8_000 })
			.toEqual(expect.arrayContaining(['beep', 'start', 'crowd (boucle)']));
		expect((await playedSounds(prof)).filter((s) => s === 'beep')).toHaveLength(3);
		await expect(a.getByRole('button', { name: 'Valider' })).toBeVisible();
		await shoot(a, '06-eleve-question');

		// 4. Une réponse fausse, tapée : trébuchement, bonne réponse montrée
		// MathLive perd parfois la première frappe : on recommence tant que « Valider » reste grisé
		const validate = a.getByRole('button', { name: 'Valider' });
		const field = a.locator('math-field').first();
		for (let attempt = 1; attempt <= 3 && !(await validate.isEnabled()); attempt++) {
			await field.focus();
			await expect
				.poll(() => a.evaluate(() => document.activeElement?.tagName.toLowerCase()))
				.toBe('math-field');
			await a.keyboard.type('987654', { delay: 80 });
		}
		const close = a.locator('.math-keyboard-close');
		if ((await close.count()) > 0) await close.click();
		await validate.click();
		await expect(a.getByRole('heading', { name: 'Ton cheval a trébuché !' })).toBeVisible();
		// La carte apparaît en fondu
		await a.waitForTimeout(700);
		await shoot(a, '07-eleve-trebuche');
		// Signaler sous la correction : signalée, rien de sauté, le bouton disparaît
		await a.getByRole('button', { name: 'Signaler cette question' }).click();
		await expect(a.getByText('Question signalée, merci').first()).toBeVisible();
		await expect(a.getByRole('button', { name: 'Signaler cette question' })).toHaveCount(0);
		await shoot(a, '07b-eleve-correction-signalee');
		await expect(prof.getByText('1 signalement de question')).toBeVisible();
		const [report] = await sql<{ user_id: string; title: string }>(
			`select user_id, title from bug_reports where session_context->>'raceId' = $1`,
			[raceId]
		);
		expect(report.title).toMatch(/\(1 élève\)$/);
		const [{ id: teacherId }] = await sql<{ id: string }>(
			'select id from profiles where email = $1',
			[TEACHER.email]
		);
		expect(report.user_id).toBe(teacherId);
		await a.getByRole('button', { name: 'Repartir' }).click({ timeout: 10_000 });
		await expect(a.getByRole('button', { name: 'Valider' })).toBeVisible();

		// 5. Bonnes réponses : A en donne 1, puis B mène son écurie à la ligne (courte : 3)
		await answerRight(a, raceId, studentIds[0], 1);
		await answerRight(b, raceId, studentIds[1], 2);
		await prof.waitForTimeout(800);
		await shoot(prof, '08-tableau-course');
		// Une tribune par écurie ; la prise de tête de B fait parler la foule
		await expect(prof.locator('[data-crowd="stands"]')).toBeVisible();
		await expect(prof.getByText(/^Vas-y [A-F] !$/)).toBeVisible();
		// Des sabots à chaque foulée (filtrées), un hourra quand B prend la tête
		expect(await playedSounds(prof)).toEqual(expect.arrayContaining(['hooves', 'cheer']));
		await answerRight(b, raceId, studentIds[1], 1);

		// 6. Arrivée : la foule fête sur la piste, puis photo-finish, podium, questions difficiles
		await expect(prof.getByText('On a gagné !')).toBeVisible();
		await prof.waitForTimeout(900);
		await shoot(prof, '08b-tableau-arrivee-foule');
		await expect(prof.getByText('Photo-finish')).toBeVisible({ timeout: 10_000 });
		await shoot(prof, '09-photo-finish');
		const atFinish = await playedSounds(prof);
		expect(atFinish).toEqual(expect.arrayContaining(['roar', 'fanfare']));
		expect(
			atFinish.filter((s) => s === 'roar'),
			'une seule clameur'
		).toHaveLength(1);
		await prof.getByRole('button', { name: 'Voir le podium' }).click();
		await expect(prof.getByText(/remporte le Grand Prix/)).toBeVisible();
		await shoot(prof, '10-podium');
		await prof.getByRole('button', { name: 'Revenir sur les questions difficiles' }).click();
		// Question 1 : A faux puis… A juste en question 2 ; B juste aux questions 1 à 3
		await expect(prof.getByText('1 juste sur 2')).toBeVisible();
		await prof.waitForTimeout(700);
		await shoot(prof, '11-questions-difficiles');
		await prof.getByRole('button', { name: 'Voir la correction' }).first().click();
		await prof.waitForTimeout(900);
		await shoot(prof, '11b-question-retournee');

		// 7. Bilans, sur chaque téléphone seulement
		await expect(a.getByText('foulées apportées')).toBeVisible();
		await shoot(a, '12-eleve-bilan');
		await expect(b.getByText('1re')).toBeVisible();

		// 8. Son coupé : retenu après rechargement
		await prof.getByRole('button', { name: 'Son', exact: true }).click();
		await expect(prof.getByRole('button', { name: 'Son coupé' })).toBeVisible();
		await prof.reload();
		await expect(prof.getByRole('button', { name: 'Son coupé' })).toBeVisible();
		await shoot(prof, '13-son-coupe');
		await prof.getByRole('button', { name: 'Son coupé' }).click();
		await expect(prof.getByRole('button', { name: 'Son', exact: true })).toBeVisible();

		await profContext.close();
	} finally {
		await removeFlagReports();
		await sql('delete from grand_prix_races where class_id = $1', [CLASS_ID]).catch(() => {});
		releaseLock(LOCK);
	}
});

test('course individuelle : un couloir par cavalier, nommé par son nom de course', async ({
	browser
}) => {
	test.setTimeout(LOCK_WAIT_MAX_MS + 120_000);
	assertLocalServerEnv();
	await acquireLock(LOCK);
	try {
		await prepareDecor();
		const profContext = await browser.newContext({ viewport: { width: 1440, height: 900 } });
		const prof = await profContext.newPage();
		await login(prof, TEACHER.email, TEACHER.password);
		await prof.goto('/dashboard/teacher/series');
		await prof.waitForLoadState('networkidle');
		await prof.getByPlaceholder(/Rechercher/).fill(SERIES_TITLE);
		await prof.getByRole('button', { name: 'Lancer' }).first().click();
		await prof.getByRole('button', { name: /Grand Prix/ }).click();
		await prof.getByRole('combobox', { name: 'Classe qui court' }).click();
		await prof.getByRole('option', { name: /Grand Prix verifs/ }).click();
		await prof.getByRole('button', { name: 'Individuelle' }).click();
		await prof.getByRole('button', { name: 'Ouvrir la piste' }).click();
		await prof.waitForURL(/\/dashboard\/teacher\/grand-prix\//);
		const raceId = prof.url().split('/').pop() ?? '';
		const [{ join_code: code }] = await sql<{ join_code: string }>(
			'select join_code from grand_prix_races where id = $1',
			[raceId]
		);

		const names: string[] = [];
		const phones: Page[] = [];
		for (const email of STUDENTS) {
			const page = await phone(browser, email);
			phones.push(page);
			await page.goto(`/grand-prix?code=${code}`);
			await page.waitForLoadState('networkidle');
			await page.getByRole('button', { name: 'Monter en selle' }).click();
			await expect(page.getByText('Attends le départ…')).toBeVisible();
			names.push((await page.locator('h1').innerText()).trim());
		}
		await expect(prof.getByText('2 cavaliers en selle')).toBeVisible();
		for (const name of names) await expect(prof.getByText(name).first()).toBeVisible();
		await shoot(prof, '20-individuelle-attente');

		await prof.getByRole('button', { name: 'Donner le départ' }).click();
		await expect(prof.getByText('Arrivée')).toBeVisible();
		await prof.waitForTimeout(3_800);
		// Les couloirs portent les noms de course ; longueur normale : 10 bonnes réponses
		for (const name of names) await expect(prof.getByText(`· ${name}`)).toBeVisible();
		await expect(prof.getByText('0/10').first()).toBeVisible();
		// Solo : une foule mêlée, pas de tribune par cavalier
		await expect(prof.locator('[data-crowd="mixed"]')).toBeVisible();
		await shoot(prof, '21-individuelle-course');

		// Signaler la question en cours : sautée, ni juste ni fausse ; compteur du prof
		const [first] = phones;
		await expect(first.getByRole('button', { name: 'Valider' })).toBeVisible();
		await first.getByRole('button', { name: 'Signaler cette question' }).click();
		await expect(first.getByText('Question signalée, merci').first()).toBeVisible();
		await expect(first.getByRole('button', { name: 'Valider' })).toBeVisible();
		await shoot(first, '22-individuelle-question-sautee');
		const [rider] = await sql<{
			next_position: number;
			correct_count: number;
			wrong_count: number;
		}>(
			`select next_position, correct_count, wrong_count from grand_prix_riders
			 where race_id = $1 and race_name = $2`,
			[raceId, names[0]]
		);
		expect(rider).toEqual({ next_position: 1, correct_count: 0, wrong_count: 0 });
		await expect(prof.getByText('1 signalement de question')).toBeVisible();
		await shoot(prof, '23-individuelle-compteur');

		await prof.getByRole('button', { name: 'Abandonner' }).click();
		await prof.getByRole('button', { name: "Confirmer l'abandon" }).click();
		await prof.waitForURL(/\/dashboard\/teacher\/series/);
		await profContext.close();
	} finally {
		await removeFlagReports();
		await sql('delete from grand_prix_races where class_id = $1', [CLASS_ID]).catch(() => {});
		releaseLock(LOCK);
	}
});

test('depuis le panier : la course part sans série enregistrée, nommée « Ma série »', async ({
	browser
}) => {
	test.setTimeout(LOCK_WAIT_MAX_MS + 120_000);
	assertLocalServerEnv();
	await acquireLock(LOCK);
	try {
		await prepareDecor();
		const profContext = await browser.newContext({ viewport: { width: 1440, height: 900 } });
		const prof = await profContext.newPage();
		await login(prof, TEACHER.email, TEACHER.password);
		const [{ count: seriesBefore }] = await sql<{ count: string }>(
			'select count(*) from series where created_by = (select id from profiles where email = $1)',
			[TEACHER.email]
		);

		// Le panier se remplit par un lien de série (contexte neuf : panier vide)
		const items = [{ templateId: TEMPLATE_ID, quantity: 3, delay: 20 }];
		await prof.goto(`/automaths/panier?modeles=${encodeURIComponent(JSON.stringify(items))}`);
		await prof.waitForLoadState('networkidle');
		await prof.getByRole('button', { name: 'Commencer' }).click();
		await shoot(prof, '30-panier-cartes');
		await prof.getByRole('button', { name: /Grand Prix/ }).click();
		await expect(prof.getByText('« Ma série » (3 questions)')).toBeVisible();
		await prof.getByRole('combobox', { name: 'Classe qui court' }).click();
		await prof.getByRole('option', { name: /Grand Prix verifs/ }).click();
		await shoot(prof, '31-panier-fenetre');
		await prof.getByRole('button', { name: 'Ouvrir les écuries' }).click();
		await prof.waitForURL(/\/dashboard\/teacher\/grand-prix\//);
		const raceId = prof.url().split('/').pop() ?? '';
		await expect(prof.getByText('Ma série').first()).toBeVisible();
		await shoot(prof, '32-panier-tableau');

		const [race] = await sql<{ series_id: string | null; title: string }>(
			'select series_id, title from grand_prix_races where id = $1',
			[raceId]
		);
		expect(race).toEqual({ series_id: null, title: 'Ma série' });
		const [{ count: seriesAfter }] = await sql<{ count: string }>(
			'select count(*) from series where created_by = (select id from profiles where email = $1)',
			[TEACHER.email]
		);
		expect(seriesAfter).toBe(seriesBefore);

		await prof.getByRole('button', { name: 'Abandonner' }).click();
		await prof.getByRole('button', { name: "Confirmer l'abandon" }).click();
		await profContext.close();
	} finally {
		await removeFlagReports();
		await sql('delete from grand_prix_races where class_id = $1', [CLASS_ID]).catch(() => {});
		releaseLock(LOCK);
	}
});

/** Réponse tapée, pas validée : MathLive perd parfois la première frappe */
async function typeWrongAnswer(page: Page): Promise<void> {
	const validate = page.getByRole('button', { name: 'Valider' });
	const field = page.locator('math-field').first();
	for (let attempt = 1; attempt <= 3 && !(await validate.isEnabled()); attempt++) {
		await field.focus();
		await expect
			.poll(() => page.evaluate(() => document.activeElement?.tagName.toLowerCase()))
			.toBe('math-field');
		await page.keyboard.type('987654', { delay: 80 });
	}
	await expect(validate).toBeEnabled();
	const close = page.locator('.math-keyboard-close');
	if ((await close.count()) > 0) await close.click();
}

// Écart E124
test('« Un souci ? » en jeu : question et réponse jointes, modèle retrouvé pour l’admin seul', async ({
	browser
}) => {
	test.setTimeout(LOCK_WAIT_MAX_MS + 180_000);
	assertLocalServerEnv();
	await acquireLock(LOCK);
	try {
		await prepareDecor();
		await removeReports([NOTE_ASKED, NOTE_CORRECTED]);
		await resetReportLimit(STUDENTS[0]);
		const profContext = await browser.newContext({ viewport: { width: 1440, height: 900 } });
		const prof = await profContext.newPage();
		await login(prof, TEACHER.email, TEACHER.password);
		await prof.goto('/dashboard/teacher/series');
		await prof.waitForLoadState('networkidle');
		await prof.getByPlaceholder(/Rechercher/).fill(SERIES_TITLE);
		await prof.getByRole('button', { name: 'Lancer' }).first().click();
		await prof.getByRole('button', { name: /Grand Prix/ }).click();
		await prof.getByRole('combobox', { name: 'Classe qui court' }).click();
		await prof.getByRole('option', { name: /Grand Prix verifs/ }).click();
		await prof.getByRole('button', { name: 'Individuelle' }).click();
		await prof.getByRole('button', { name: 'Ouvrir la piste' }).click();
		await prof.waitForURL(/\/dashboard\/teacher\/grand-prix\//);
		const gameId = prof.url().split('/').pop() ?? '';
		const [{ join_code: code }] = await sql<{ join_code: string }>(
			'select join_code from grand_prix_races where id = $1',
			[gameId]
		);
		// Deux cavaliers au moins pour donner le départ
		const [a] = await Promise.all(
			STUDENTS.map(async (email) => {
				const page = await phone(browser, email);
				await page.goto(`/grand-prix?code=${code}`);
				await page.waitForLoadState('networkidle');
				await page.getByRole('button', { name: 'Monter en selle' }).click();
				await expect(page.getByText('Attends le départ…')).toBeVisible();
				return page;
			})
		);
		await prof.getByRole('button', { name: 'Donner le départ' }).click();
		await expect(a.getByRole('button', { name: 'Valider' })).toBeVisible({ timeout: 15_000 });
		const [stored] = await sql<{ seed: number }>(
			'select seed from grand_prix_questions where race_id = $1 and position = 0',
			[gameId]
		);

		// 1. Question en cours, réponse tapée : ni modèle, ni graine, ni bonne réponse
		await typeWrongAnswer(a);
		const asked = await reportFromHeader(a, {
			note: NOTE_ASKED,
			shots: SHOTS,
			name: 'souci-question'
		});
		expect(asked.source).toEqual({ kind: 'grand-prix', id: gameId, position: 0 });
		expect(asked.statement).toBeTruthy();
		expect(asked.answer?.join('')).toContain('987654');
		expect(asked).not.toHaveProperty('id');
		expect(asked).not.toHaveProperty('seed');
		expect(asked).not.toHaveProperty('correction');

		// 2. La partie continue où elle en était ; sous la correction, l'attendu et le verdict
		await a.getByRole('button', { name: 'Valider' }).click();
		await expect(a.getByRole('heading', { name: 'Ton cheval a trébuché !' })).toBeVisible();
		await a.waitForTimeout(700);
		const corrected = await reportFromHeader(a, {
			note: NOTE_CORRECTED,
			shots: SHOTS,
			name: 'souci-correction'
		});
		expect(corrected.source).toEqual({ kind: 'grand-prix', id: gameId, position: 0 });
		expect(corrected).not.toHaveProperty('seed');
		expect(corrected.correction).toMatchObject({ verdict: 'incorrect' });
		await a.getByRole('button', { name: 'Repartir' }).click({ timeout: 10_000 });
		await expect(a.getByRole('button', { name: 'Valider' })).toBeVisible();

		// 3. L'admin : le tirage retrouvé, puis la question rejouée
		const found = ['Grand Prix, question 1', `graine ${stored.seed}`, '987654'];
		await checkReportAsAdmin(browser, {
			note: NOTE_ASKED,
			shots: SHOTS,
			name: 'souci-question',
			seen: [...found, 'Réponse en cours, pas encore corrigée']
		});
		await checkReportAsAdmin(browser, {
			note: NOTE_CORRECTED,
			shots: SHOTS,
			name: 'souci-correction',
			seen: [...found, 'attendu']
		});
	} finally {
		await removeReports([NOTE_ASKED, NOTE_CORRECTED]).catch(() => {});
		await Promise.all(browser.contexts().map((c) => c.close().catch(() => {})));
		await removeFlagReports();
		await sql('delete from grand_prix_races where class_id = $1', [CLASS_ID]).catch(() => {});
		releaseLock(LOCK);
	}
});

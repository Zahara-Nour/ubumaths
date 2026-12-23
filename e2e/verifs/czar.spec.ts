import { mkdirSync, readFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { expect, test, type Browser, type BrowserContext, type Page } from '@playwright/test';
import { assertLocalServerEnv, login, sql, TEACHER } from './helpers/carnet';
import {
	checkReportAsAdmin,
	removeReports,
	reportFromHeader,
	resetReportLimit
} from './helpers/signalement';
import { acquireLock, LOCK_WAIT_MAX_MS, releaseLock } from './helpers/verrou';
import { playedSounds, spyOnSounds } from './helpers/sons-czar';

/**
 * Bataille contre le Czar — une bataille entière, à l'écran (PR 5, chantier boss)
 * ================================================================================
 *
 * Le prof lance la bataille depuis « Mes séries », deux élèves la rejoignent par le
 * code au téléphone, le prof la lance ; un élève répond faux à l'écran (correction,
 * « Le Czar n'a rien regagné. »), la signale sous la correction, puis les bonnes
 * réponses partent par l'API jusqu'à la victoire : écran de fin, questions
 * difficiles (« 1 juste sur 2 »), bilan de l'élève. Jamais un identifiant d'élève
 * au tableau. Puis l'arrêt par le prof (« Le Czar a tenu bon ») et le lancement
 * depuis le panier (« Ma série »), abandonné.
 *
 * Ambiance sonore (chantier czar-son) : un espion posé sur Web Audio relève ce que
 * joue le tableau (boucliers, tambours, cor, fond, coups, tonnerre, fracas,
 * clameur, fanfare, ricanement), reconnu à la durée de son fichier ; puis le
 * bouton « Son », commun avec le Grand Prix.
 *
 * Décor, base LOCALE seulement : une classe « Czar verifs » (eleve26, eleve27), un
 * modèle publié (copie figée de `tests/fixtures`), une série du prof.
 * Captures : `.captures/verifs/czar/`.
 */

// Constantes
const CLASS_ID = '6a9d0000-0000-4000-8000-00000000c2a7';
const TEMPLATE_ID = '6a9d0000-0000-4000-8000-0000000072e7';
const SERIES_TITLE = 'Czar verifs';
const STUDENTS = ['eleve26@local.test', 'eleve27@local.test'];
const STUDENT_PASSWORD = 'local-eleve';
const NOTE_ASKED = 'Vérification automatique : souci en bataille, à effacer.';
const NOTE_CORRECTED =
	'Vérification automatique : souci sur une correction de bataille, à effacer.';
const LOCK = 'eleves-26-27';
const PHONE = { width: 390, height: 844 };
const BOARD = { width: 1440, height: 900 };
const SHOTS = resolve('.captures/verifs/czar');

// Variables
/** Contextes ouverts par le test en cours, fermés dans son `finally` (pages abonnées au temps réel) */
const contexts: BrowserContext[] = [];

test.describe.configure({ mode: 'serial' });
test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

// Functions
async function shoot(page: Page, name: string): Promise<void> {
	mkdirSync(SHOTS, { recursive: true });
	await page.screenshot({ path: join(SHOTS, `${name}.png`) });
}

/**
 * Rapports de bug écrits par les signalements des batailles du décor (auteur : le prof), et
 * ceux dont la bataille n'existe plus : `base-locale-paquet9 › #3011` compte les rapports.
 */
async function removeFlagReports(): Promise<void> {
	await sql(
		`delete from bug_reports b
		  where b.session_context ? 'battleId'
		    and (b.session_context->>'battleId' in (select id::text from czar_battles where class_id = $1)
		         or not exists (select 1 from czar_battles c where c.id::text = b.session_context->>'battleId'))`,
		[CLASS_ID]
	).catch(() => {});
}

async function cleanDecor(): Promise<void> {
	await Promise.all(contexts.splice(0).map((c) => c.close().catch(() => {})));
	await removeFlagReports();
	await sql('delete from czar_battles where class_id = $1', [CLASS_ID]).catch(() => {});
}

async function prepareDecor(): Promise<{ studentIds: string[] }> {
	const [teacher] = await sql<{ id: string }>('select id from profiles where email = $1', [
		TEACHER.email
	]);
	const students = await sql<{ id: string; email: string }>(
		'select id, email from profiles where email = any($1) order by email',
		[STUDENTS]
	);
	expect(students, 'décor : eleve26 et eleve27 (pnpm db:neuf)').toHaveLength(2);

	await cleanDecor();
	await sql(
		`insert into classes (id, name, grade, join_code, is_active, registration_open)
		 values ($1, 'Czar verifs', '6', 'CZVERIFS', true, false)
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
		 values ($1, 'fill_in_blanks', 'Moitié ZZ Czar verifs', 1, '{6}', 'published', $2::jsonb)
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
	contexts.push(context);
	const page = await context.newPage();
	await login(page, email, STUDENT_PASSWORD);
	return page;
}

async function teacherBoard(browser: Browser): Promise<Page> {
	const context = await browser.newContext({ viewport: BOARD });
	contexts.push(context);
	await context.addInitScript(spyOnSounds);
	const page = await context.newPage();
	await login(page, TEACHER.email, TEACHER.password);
	return page;
}

/** Fenêtre de lancement depuis « Mes séries » : classe du décor, courte, 5 min */
async function launchFromSeries(prof: Page): Promise<{ battleId: string; code: string }> {
	await prof.goto('/dashboard/teacher/series');
	// Clic avant l'hydratation = fenêtre jamais ouverte
	await prof.waitForLoadState('networkidle');
	await prof.getByPlaceholder(/Rechercher/).fill(SERIES_TITLE);
	await prof.getByRole('button', { name: 'Lancer' }).first().click();
	await prof.getByRole('button', { name: /Bataille contre le Czar/ }).click();
	await prof.getByRole('combobox', { name: 'Classe qui affronte le Czar' }).click();
	await prof.getByRole('option', { name: /Czar verifs/ }).click();
	await prof.getByRole('button', { name: 'Courte' }).click();
	await prof.getByRole('button', { name: '5 min' }).click();
	return openBattle(prof);
}

async function openBattle(prof: Page): Promise<{ battleId: string; code: string }> {
	await prof.getByRole('button', { name: 'Ouvrir la bataille' }).click();
	await prof.waitForURL(/\/dashboard\/teacher\/czar\//);
	const battleId = prof.url().split('/').pop() ?? '';
	const [{ join_code: code }] = await sql<{ join_code: string }>(
		'select join_code from czar_battles where id = $1',
		[battleId]
	);
	return { battleId, code };
}

/** L'élève rejoint par le QR (code rempli) */
async function joinByQr(page: Page, code: string): Promise<void> {
	await page.goto(`/czar?code=${code}`);
	await page.waitForLoadState('networkidle');
	await page.getByRole('button', { name: 'Rejoindre' }).click();
	await expect(page.getByText('Tu es dans la bataille !')).toBeVisible();
}

/** Bonnes réponses envoyées par l'API, depuis la page de l'élève (sa session) */
async function answerRight(page: Page, battleId: string, studentId: string, count: number) {
	for (let i = 0; i < count; i++) {
		const [row] = await sql<{ position: number; values: string[] }>(
			`select f.next_position as position,
			        (select array_agg(b->>'expectedAnswer') from jsonb_array_elements(q.instance->'blanks') b) as values
			   from czar_fighters f
			   join czar_battles c on c.id = f.battle_id
			   join czar_questions q on q.battle_id = f.battle_id and q.position = f.next_position % c.question_count
			  where f.battle_id = $1 and f.student_id = $2`,
			[battleId, studentId]
		);
		const status = await page.evaluate(
			async ({ battleId, body }) =>
				(
					await fetch(`/api/czar/${battleId}/answer`, {
						method: 'POST',
						headers: { 'Content-Type': 'application/json' },
						body: JSON.stringify(body)
					})
				).status,
			{ battleId, body: { position: row.position, values: row.values } }
		);
		expect(status).toBe(200);
	}
}

// Tests
test('une bataille entière : lancement, attente, départ, erreur, signalement, victoire, questions', async ({
	browser
}) => {
	test.setTimeout(LOCK_WAIT_MAX_MS + 180_000);
	assertLocalServerEnv();
	await acquireLock(LOCK);
	try {
		const { studentIds } = await prepareDecor();

		// 1. Le prof ouvre la bataille depuis « Mes séries »
		const prof = await teacherBoard(browser);
		const { battleId, code } = await launchFromSeries(prof);
		await expect(prof.getByLabel(`Code ${code.split('').join(' ')}`)).toBeVisible();
		await shoot(prof, '01-tableau-attente-vide');

		// 2. Deux élèves rejoignent : par le QR, puis en tapant le code
		const a = await phone(browser, STUDENTS[0]);
		await joinByQr(a, code);
		await shoot(a, '02-eleve-attend');
		const b = await phone(browser, STUDENTS[1]);
		await b.goto('/czar');
		await b.waitForLoadState('networkidle');
		await b.getByLabel('Code donné par ton prof').fill(code.toLowerCase());
		await b.getByRole('button', { name: 'Rejoindre' }).click();
		await expect(b.getByText('Tu es dans la bataille !')).toBeVisible();

		await expect(prof.getByText('2 Galopins prêts')).toBeVisible();
		await expect(prof.getByText('Le Czar aura 6 PV (2 × 3)')).toBeVisible();
		await shoot(prof, '03-tableau-attente');
		// Jamais un identifiant ni une adresse d'élève au tableau
		const lobbyText =
			(await prof.locator('section[aria-label="Tableau de la bataille"]').innerText()) ?? '';
		expect(lobbyText).not.toMatch(/eleve2[67]/);

		// 3. Départ : trois tambours, le cor sur « En garde ! », puis le fond (vent, tambours)
		await expect(prof.getByRole('button', { name: 'Son', exact: true })).toBeVisible();
		await prof.getByRole('button', { name: 'Lancer la bataille' }).click();
		await expect(prof.getByText('6 / 6 PV')).toBeVisible();
		await expect
			.poll(() => playedSounds(prof), { timeout: 8_000 })
			.toEqual(expect.arrayContaining(['drum', 'horn', 'wind (boucle)', 'drums (boucle)']));
		expect((await playedSounds(prof)).filter((s) => s === 'drum')).toHaveLength(3);
		await expect(a.getByRole('button', { name: 'Valider' })).toBeVisible();
		await shoot(a, '04-eleve-question');

		// 4. Une réponse fausse, tapée : correction montrée, attente, signalement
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
		await expect(a.getByRole('heading', { name: 'Pas tout à fait…' })).toBeVisible();
		await expect(a.getByText("Le Czar n'a rien regagné.")).toBeVisible();
		await a.waitForTimeout(700);
		await shoot(a, '05-eleve-correction');
		// Signaler sous la correction : signalée, rien de sauté, le bouton disparaît
		await a.getByRole('button', { name: 'Signaler cette question' }).click();
		await expect(a.getByText('Question signalée, merci').first()).toBeVisible();
		await expect(a.getByRole('button', { name: 'Signaler cette question' })).toHaveCount(0);
		await expect(prof.getByText('1 signalement de question')).toBeVisible();
		const [report] = await sql<{ user_id: string; title: string }>(
			`select user_id, title from bug_reports where session_context->>'battleId' = $1`,
			[battleId]
		);
		const [{ id: teacherId }] = await sql<{ id: string }>(
			'select id from profiles where email = $1',
			[TEACHER.email]
		);
		expect(report.user_id).toBe(teacherId);
		expect(report.title).toMatch(/^Bataille contre le Czar : question signalée/);
		await a.getByRole('button', { name: 'Reprendre' }).click({ timeout: 10_000 });
		await expect(a.getByRole('button', { name: 'Valider' })).toBeVisible();

		// 5. Bonnes réponses : A en donne 2, B 3, puis le dernier coup (6 PV)
		await answerRight(a, battleId, studentIds[0], 2);
		await answerRight(b, battleId, studentIds[1], 3);
		await expect(prof.getByText('1 / 6 PV')).toBeVisible();
		// Furieux : les éclairs passent dans le ciel d'orage
		await expect(prof.locator('.cz-lightning')).toHaveCount(1);
		await prof.locator('section[aria-label="Tableau de la bataille"]').screenshot({
			path: join(SHOTS, '06a-tableau-eclair.png')
		});
		await prof.waitForTimeout(800);
		await shoot(prof, '06-tableau-furieux');
		// Des coups (filtrés : 5 coups rapides, moins de sons), le tonnerre et le grognement à 1 PV
		const hits = (await playedSounds(prof)).filter((s) => s === 'hit' || s === 'star');
		expect(hits.length).toBeGreaterThan(0);
		expect(await playedSounds(prof)).toEqual(expect.arrayContaining(['thunder', 'growl']));
		await answerRight(b, battleId, studentIds[1], 1);

		// 6. Victoire, questions difficiles
		await expect(prof.getByText('Victoire !')).toBeVisible();
		await expect(prof.getByText('6 coups portés par 2 Galopins')).toBeVisible();
		// Le Czar tombe, les flocons dorés tombent
		await expect(prof.locator('.cz-fall')).toHaveCount(1);
		await expect(prof.locator('.cz-gold-flake')).toHaveCount(28);
		await prof.waitForTimeout(1500);
		await shoot(prof, '07-tableau-victoire');
		// Victoire : fracas, clameur, fanfare, une seule fois ; jamais le ricanement
		await expect
			.poll(() => playedSounds(prof), { timeout: 5_000 })
			.toEqual(expect.arrayContaining(['fall', 'roar', 'fanfare']));
		const atVictory = await playedSounds(prof);
		expect(atVictory.filter((s) => s === 'fall')).toHaveLength(1);
		expect(atVictory).not.toContain('laugh');
		await prof.getByRole('button', { name: 'Revenir sur les questions difficiles' }).click();
		// Question 1 : A faux, B juste
		await expect(prof.getByText('1 juste sur 2')).toBeVisible();
		await prof.waitForTimeout(700);
		await shoot(prof, '08-questions-difficiles');

		// 7. Bilans, sur chaque téléphone seulement
		await expect(a.getByText('Victoire de la classe !')).toBeVisible();
		await expect(a.getByText("Ce bilan n'est visible que sur ton appareil.")).toBeVisible();
		await shoot(a, '09-eleve-bilan');
		await expect(b.getByText('Victoire de la classe !')).toBeVisible();

		const [battle] = await sql<{ status: string; outcome: string; hp: number }>(
			'select status, outcome, hp from czar_battles where id = $1',
			[battleId]
		);
		expect(battle).toEqual({ status: 'finished', outcome: 'victory', hp: 0 });
	} finally {
		await cleanDecor();
		releaseLock(LOCK);
	}
});

test('arrêtée par le prof : « Le Czar a tenu bon », jamais « perdu »', async ({ browser }) => {
	test.setTimeout(LOCK_WAIT_MAX_MS + 120_000);
	assertLocalServerEnv();
	await acquireLock(LOCK);
	try {
		const { studentIds } = await prepareDecor();
		const prof = await teacherBoard(browser);
		const { battleId, code } = await launchFromSeries(prof);
		const a = await phone(browser, STUDENTS[0]);
		await joinByQr(a, code);
		await expect(prof.getByText('1 Galopin prêt')).toBeVisible();

		await prof.getByRole('button', { name: 'Lancer la bataille' }).click();
		await expect(prof.getByText('3 / 3 PV')).toBeVisible();
		await answerRight(a, battleId, studentIds[0], 1);
		await expect(prof.getByText('2 / 3 PV')).toBeVisible();

		await prof.getByRole('button', { name: 'Arrêter la bataille' }).click();
		await prof.getByRole('button', { name: "Confirmer l'arrêt" }).click();
		await expect(prof.getByText('Le Czar a tenu bon')).toBeVisible();
		await expect(prof.getByText('Il ne restait que 2 PV sur 3 !')).toBeVisible();
		await expect(prof.getByText(/perdu/i)).toHaveCount(0);
		await shoot(prof, '10-tableau-arret');
		// Défaite : ni chute ni flocons dorés
		await expect(prof.locator('.cz-gold-flake')).toHaveCount(0);
		await expect(prof.locator('.cz-fall')).toHaveCount(0);
		// Le Czar ricane, une fois ; ni fracas ni fanfare
		await expect.poll(() => playedSounds(prof), { timeout: 5_000 }).toContain('laugh');
		const atStop = await playedSounds(prof);
		expect(atStop.filter((s) => s === 'laugh')).toHaveLength(1);
		expect(atStop).not.toContain('fanfare');

		// Son coupé : retenu après rechargement (même réglage que le Grand Prix)
		await prof.getByRole('button', { name: 'Son', exact: true }).click();
		await expect(prof.getByRole('button', { name: 'Son coupé' })).toBeVisible();
		await prof.reload();
		await expect(prof.getByRole('button', { name: 'Son coupé' })).toBeVisible();
		const stored = await prof.evaluate(() => localStorage.getItem('grand-prix-son'));
		expect(stored).toBe('off');
		await prof.getByRole('button', { name: 'Son coupé' }).click();
		await expect(prof.getByRole('button', { name: 'Son', exact: true })).toBeVisible();
		await expect(a.getByText('Le Czar a tenu bon')).toBeVisible();
		await shoot(a, '11-eleve-arret');

		const [battle] = await sql<{ status: string; outcome: string }>(
			'select status, outcome from czar_battles where id = $1',
			[battleId]
		);
		expect(battle).toEqual({ status: 'finished', outcome: 'defeat' });
	} finally {
		await cleanDecor();
		releaseLock(LOCK);
	}
});

test('sablier vide : tic-tac et sablier qui pulse à la fin, puis le Czar ricane', async ({
	browser
}) => {
	test.setTimeout(LOCK_WAIT_MAX_MS + 120_000);
	assertLocalServerEnv();
	await acquireLock(LOCK);
	try {
		const { studentIds } = await prepareDecor();
		const prof = await teacherBoard(browser);
		const { battleId, code } = await launchFromSeries(prof);
		const a = await phone(browser, STUDENTS[0]);
		await joinByQr(a, code);
		await expect(prof.getByText('1 Galopin prêt')).toBeVisible();
		await prof.getByRole('button', { name: 'Lancer la bataille' }).click();
		await expect(prof.getByText('3 / 3 PV')).toBeVisible();
		await answerRight(a, battleId, studentIds[0], 1);

		// Plus que 10 s au sablier ; le tableau relu les prend
		await sql(`update czar_battles set ends_at = now() + interval '10 seconds' where id = $1`, [
			battleId
		]);
		await prof.reload();
		await expect(prof.getByText('2 / 3 PV')).toBeVisible();
		// Page rechargée : le premier clic rend le son
		await prof.getByRole('heading', { name: /Bataille contre le Czar/ }).click();
		await expect(prof.locator('.cz-urgent')).toHaveCount(1);
		await expect
			.poll(async () => (await playedSounds(prof)).filter((s) => s === 'tick').length, {
				timeout: 8_000
			})
			.toBeGreaterThanOrEqual(3);
		await prof.locator('section[aria-label="Tableau de la bataille"]').screenshot({
			path: join(SHOTS, '10a-tableau-sablier-pulse.png')
		});

		// Sablier vide : la relecture termine la bataille, le Czar ricane (une fois)
		await expect(prof.getByText('Le Czar a tenu bon')).toBeVisible({ timeout: 20_000 });
		await expect(prof.getByText('Il ne restait que 2 PV sur 3 !')).toBeVisible();
		await expect.poll(() => playedSounds(prof), { timeout: 5_000 }).toContain('laugh');
		const atEnd = await playedSounds(prof);
		expect(atEnd.filter((s) => s === 'laugh')).toHaveLength(1);
	} finally {
		await cleanDecor();
		releaseLock(LOCK);
	}
});

test('depuis le panier : la bataille part sans série enregistrée, nommée « Ma série », puis abandonnée', async ({
	browser
}) => {
	test.setTimeout(LOCK_WAIT_MAX_MS + 120_000);
	assertLocalServerEnv();
	await acquireLock(LOCK);
	try {
		await prepareDecor();
		const prof = await teacherBoard(browser);
		const [{ count: seriesBefore }] = await sql<{ count: string }>(
			'select count(*) from series where created_by = (select id from profiles where email = $1)',
			[TEACHER.email]
		);

		// Le panier se remplit par un lien de série (contexte neuf : panier vide)
		const items = [{ templateId: TEMPLATE_ID, quantity: 3, delay: 20 }];
		await prof.goto(`/automaths/panier?modeles=${encodeURIComponent(JSON.stringify(items))}`);
		await prof.waitForLoadState('networkidle');
		await prof.getByRole('button', { name: 'Commencer' }).click();
		await prof.getByRole('button', { name: /Bataille contre le Czar/ }).click();
		await prof.getByRole('combobox', { name: 'Classe qui affronte le Czar' }).click();
		await prof.getByRole('option', { name: /Czar verifs/ }).click();
		await shoot(prof, '20-panier-fenetre');
		const { battleId, code } = await openBattle(prof);
		await expect(prof.getByText('Ma série').first()).toBeVisible();
		await shoot(prof, '21-panier-tableau');

		const [battle] = await sql<{ series_id: string | null; title: string }>(
			'select series_id, title from czar_battles where id = $1',
			[battleId]
		);
		expect(battle).toEqual({ series_id: null, title: 'Ma série' });
		const [{ count: seriesAfter }] = await sql<{ count: string }>(
			'select count(*) from series where created_by = (select id from profiles where email = $1)',
			[TEACHER.email]
		);
		expect(seriesAfter).toBe(seriesBefore);

		// Abandon : bataille effacée tout de suite, l'élève le voit
		const a = await phone(browser, STUDENTS[0]);
		await joinByQr(a, code);
		await prof.getByRole('button', { name: 'Abandonner' }).click();
		await prof.getByRole('button', { name: "Confirmer l'abandon" }).click();
		await prof.waitForURL(/\/dashboard\/teacher\/series/);
		await expect(a.getByText('Bataille annulée par ton prof')).toBeVisible();
		await shoot(a, '22-eleve-abandon');
		const rows = await sql('select 1 from czar_battles where id = $1', [battleId]);
		expect(rows).toHaveLength(0);
	} finally {
		await cleanDecor();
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
		const prof = await teacherBoard(browser);
		const { battleId: gameId, code } = await launchFromSeries(prof);
		const a = await phone(browser, STUDENTS[0]);
		await joinByQr(a, code);
		await expect(prof.getByText('1 Galopin prêt')).toBeVisible();
		await prof.getByRole('button', { name: 'Lancer la bataille' }).click();
		await expect(a.getByRole('button', { name: 'Valider' })).toBeVisible({ timeout: 15_000 });
		const [stored] = await sql<{ seed: number }>(
			'select seed from czar_questions where battle_id = $1 and position = 0',
			[gameId]
		);

		// 1. Question en cours, réponse tapée : ni modèle, ni graine, ni bonne réponse
		await typeWrongAnswer(a);
		const asked = await reportFromHeader(a, {
			note: NOTE_ASKED,
			shots: SHOTS,
			name: 'souci-question'
		});
		expect(asked.source).toEqual({ kind: 'czar', id: gameId, position: 0 });
		expect(asked.statement).toBeTruthy();
		expect(asked.answer?.join('')).toContain('987654');
		expect(asked).not.toHaveProperty('id');
		expect(asked).not.toHaveProperty('seed');
		expect(asked).not.toHaveProperty('correction');

		// 2. La partie continue où elle en était ; sous la correction, l'attendu et le verdict
		await a.getByRole('button', { name: 'Valider' }).click();
		await expect(a.getByRole('heading', { name: 'Pas tout à fait…' })).toBeVisible();
		await a.waitForTimeout(700);
		const corrected = await reportFromHeader(a, {
			note: NOTE_CORRECTED,
			shots: SHOTS,
			name: 'souci-correction'
		});
		expect(corrected.source).toEqual({ kind: 'czar', id: gameId, position: 0 });
		expect(corrected).not.toHaveProperty('seed');
		expect(corrected.correction).toMatchObject({ verdict: 'incorrect' });
		await a.getByRole('button', { name: 'Reprendre' }).click({ timeout: 10_000 });
		await expect(a.getByRole('button', { name: 'Valider' })).toBeVisible();

		// 3. L'admin : le tirage retrouvé, puis la question rejouée
		const found = ['Czar, question 1', `graine ${stored.seed}`, '987654'];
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
		await cleanDecor();
		releaseLock(LOCK);
	}
});

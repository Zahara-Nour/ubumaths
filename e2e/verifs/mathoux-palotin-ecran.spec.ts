import { expect, test, type Locator, type Page } from '@playwright/test';
import { MATHOU_RACES, normalizeRaceIndex } from '../../src/lib/components/mathoux/mathou-races';
import { calculateLevel, xpProgress } from '../../src/lib/utils/buddy-xp';
import { buildSeriesLink } from '../../src/lib/validation/series';
import { assertLocalServerEnv, login, sql, TEACHER } from './helpers/carnet';
import { acquireLock, LOCK_WAIT_MAX_MS, releaseLock } from './helpers/verrou';

/**
 * Mathoux et Palotin — ce qui se regardait à l'œil (E114, E115)
 * ==============================================================
 *
 * Les lignes de vérification à l'écran rendues aux sessions le 2026-12-17
 * (lot d'écarts `verifs-mathoux-palotin`). Chaque test pose l'état sur la base
 * locale, prend les images (une suite d'images pour une animation) et asserte
 * ce qui se lit dans la page.
 *
 *   VERIFS_PORT=5189 pnpm test:verifs mathoux-palotin-ecran --project ordi-chrome
 *
 * Élèves utilisés : eleve10 à eleve15, comme `gamification.spec.ts` (même
 * verrou). L'état de leurs lignes est photographié avant et remis après.
 *
 * Captures : `.captures/verifs/mathoux-palotin-ecran/`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.describe.configure({ mode: 'serial' });

// Constantes

const PASSWORD = 'local-eleve';
const E10 = { email: 'eleve10@local.test', id: '5eed0000-0000-4000-8000-000000000010' }; // 6e, Pile
const E11 = { email: 'eleve11@local.test', id: '5eed0000-0000-4000-8000-000000000011' }; // 1re spé, Pile
const E12 = { email: 'eleve12@local.test', id: '5eed0000-0000-4000-8000-000000000012' }; // Palotin lu en base
const E13 = { email: 'eleve13@local.test', id: '5eed0000-0000-4000-8000-000000000013' }; // 1re spé, Pile
const E14 = { email: 'eleve14@local.test', id: '5eed0000-0000-4000-8000-000000000014' }; // 2de, Cotice
const E15 = { email: 'eleve15@local.test', id: '5eed0000-0000-4000-8000-000000000015' }; // 6e, Pile
const ALL_IDS = [E10, E11, E12, E13, E14, E15].map((e) => e.id);
const SHOTS = '.captures/verifs/mathoux-palotin-ecran';
/** Titre des modèles posés par ce fichier (supprimés à la fin) */
const PREFIXE = 'Verifs ecran mathoux';
/** Tables de l'élève photographiées puis remises (clé : `student_id`). */
const SNAPSHOT_TABLES = [
	'student_buddies',
	'student_last_visits',
	// Décorations avant les Mathoux : les effacer remet à vide les chapeaux et lunettes portés
	'student_mathou_decorations',
	'student_mathoux',
	'student_point_state',
	'student_observable_state'
] as const;
/** Tables où une séance ajoute des lignes : on retire celles créées depuis le début. */
const APPENDED_TABLES = ['skill_attempts', 'gidouilles_activity', 'reward_events'] as const;

/** Les trois répliques de retour de Pile (`return_after_pause`, src/lib/config/buddy-messages.ts). */

// Décor

let startedAt = '';
const snapshot = new Map<string, unknown[]>();
let startGidouilles: { id: string; gidouilles: string }[] = [];

let lockHeld = false;

test.beforeAll(async () => {
	test.setTimeout(LOCK_WAIT_MAX_MS + 60_000);
	assertLocalServerEnv();
	// Mêmes élèves que mathoux-decorations : un seul des deux fichiers à la fois
	await acquireLock('eleves-10-15');
	lockHeld = true;
	startedAt = (await sql<{ now: string }>('select now()::text as now'))[0].now;
	for (const table of SNAPSHOT_TABLES) {
		const rows = await sql<{ r: unknown }>(
			`select to_jsonb(t) as r from ${table} t where student_id = any($1)`,
			[ALL_IDS]
		);
		snapshot.set(
			table,
			rows.map((row) => row.r)
		);
	}
	const stats = await sql<{ r: unknown }>(
		`select to_jsonb(t) as r from srs_card_stats t where user_id = any($1)`,
		[ALL_IDS]
	);
	snapshot.set(
		'srs_card_stats',
		stats.map((row) => row.r)
	);
	startGidouilles = await sql<{ id: string; gidouilles: string }>(
		'select id, gidouilles::text from profiles where id = any($1)',
		[ALL_IDS]
	);
});

test.afterAll(async () => {
	try {
		await restoreDecor();
	} finally {
		if (lockHeld) releaseLock('eleves-10-15');
	}
});

async function restoreDecor(): Promise<void> {
	if (!startedAt) return;
	// Chaque étape est isolée : une erreur n'empêche pas les suivantes ; échec à la fin
	const failures: string[] = [];
	const step = async (label: string, run: () => Promise<unknown>): Promise<void> => {
		try {
			await run();
		} catch (err) {
			failures.push(`${label} : ${err instanceof Error ? err.message : String(err)}`);
		}
	};
	for (const table of APPENDED_TABLES) {
		await step(`ajouts de ${table}`, () =>
			sql(`delete from ${table} where student_id = any($1) and created_at >= $2`, [
				ALL_IDS,
				startedAt
			])
		);
	}
	for (const table of SNAPSHOT_TABLES) {
		// Table pas photographiée (beforeAll interrompu) : on n'y touche pas
		const rows = snapshot.get(table);
		if (rows === undefined) continue;
		await step(table, () => putBack(table, 'student_id', rows));
	}
	// Les séances jouées écrivent les stats de révision des vrais modèles (clé `user_id`)
	const stats = snapshot.get('srs_card_stats');
	if (stats !== undefined)
		await step('srs_card_stats', () => putBack('srs_card_stats', 'user_id', stats));
	await step('gidouilles', async () => {
		for (const row of startGidouilles) {
			await sql('update profiles set gidouilles = $2::numeric where id = $1', [
				row.id,
				row.gidouilles
			]);
		}
	});
	// Paquets du fichier (cartes et séances de révision en cascade), puis ses modèles
	await step('paquets', () => sql(`delete from srs_decks where name like $1`, [`${PREFIXE} %`]));
	await step('modèles', async () => {
		await sql(
			`delete from skill_attempts where template_id in (select id from question_templates where title like $1)`,
			[`${PREFIXE} %`]
		);
		await sql(`delete from question_templates where title like $1`, [`${PREFIXE} %`]);
	});
	if (failures.length > 0) {
		throw new Error(`Remise de l'état d'origine incomplète :\n${failures.join('\n')}`);
	}
}

/** Remet les lignes photographiées d'une table pour les élèves du fichier */
async function putBack(table: string, key: string, rows: unknown[]): Promise<void> {
	await sql(`delete from ${table} where ${key} = any($1)`, [ALL_IDS]);
	if (rows.length > 0) {
		await sql(
			`insert into ${table} select * from jsonb_populate_recordset(null::${table}, $1::jsonb)`,
			[JSON.stringify(rows)]
		);
	}
}

// Functions

/** Les tests qui écrivent dans la base ne jouent que sur l'ordinateur Chrome. */
function onlyDesktopChrome(testInfo: { project: { name: string } }): void {
	test.skip(testInfo.project.name !== 'ordi-chrome', 'décor partagé : ordinateur Chrome seul');
}

async function studentPage(page: Page, student: { email: string }): Promise<void> {
	await login(page, student.email, PASSWORD);
	await page.waitForLoadState('networkidle');
}

async function goto(page: Page, path: string): Promise<void> {
	await page.goto(path);
	await page.waitForLoadState('networkidle');
}

/**
 * Une série d'une seule question (l'Entraînement de « Faire grandir » raccourci :
 * 1 question, 10 s), sans réponse : le temps passe, la question est comptée fausse,
 * ce qui suffit à gagner des pansées (3 par réponse, 5 au premier travail du jour).
 * Rend quand l'écran de résultats est affiché.
 */
async function playOneQuestionSeries(
	page: Page,
	beforeStart: () => Promise<void> = async () => undefined
): Promise<void> {
	await goto(page, '/dashboard/student/chatterie');
	const href = await page.locator('a[aria-label^="Faire grandir"]').first().getAttribute('href');
	expect(href, 'un « Faire grandir » sur la Chatterie').not.toBeNull();
	const url = new URL(href as string, 'http://local');
	const raw = url.searchParams.get('modeles') ?? '';
	const items = JSON.parse(decodeURIComponent(decodeURIComponent(raw))) as {
		templateId: string;
		quantity: number;
		delay: number;
	}[];
	// Une carte de cours ne se joue pas en série notée (« que des cartes de cours ») : le premier
	// modèle qui pose une question. Le décor du db:neuf change l'ordre (nuit du 2026-12-16)
	const answerable = await sql<{ id: string }>(
		`select id::text from question_templates where id = any($1::uuid[])
		    and type <> 'course_card' and (options->>'courseCard') is distinct from 'true'`,
		[items.map((item) => item.templateId)]
	);
	const first = items.find((item) => answerable.some((row) => row.id === item.templateId));
	expect(first, 'un modèle à question dans « Faire grandir »').toBeDefined();
	const one = [{ ...(first as (typeof items)[number]), quantity: 1, delay: 10 }];
	const query = encodeURIComponent(encodeURIComponent(JSON.stringify(one)));
	// Après la Chatterie : sa page calcule la collection et consommerait les nouveautés
	await beforeStart();
	// Deux essais : une page rechargée par le serveur de dev pendant la série la perd
	for (let attempt = 1; attempt <= 2; attempt++) {
		await goto(page, `/automaths/test?modeles=${query}&mode=interactive`);
		await startSeries(page);
		const done = await page
			.getByText('Résultats du test')
			.waitFor({ timeout: 30_000 })
			.then(() => true)
			.catch(() => false);
		if (done) return;
	}
	await expect(page.getByText('Résultats du test')).toBeVisible({ timeout: 1000 });
}

/** « C'est parti ! » : recliqué tant que la série n'a pas démarré (bouton pas encore hydraté). */
async function startSeries(page: Page): Promise<void> {
	await expect(async () => {
		const start = page.getByRole('button', { name: /C'est parti/ });
		if (await start.isVisible()) await start.click();
		await expect(page.getByText(/Question 1 sur \d+|Résultats du test/).first()).toBeVisible({
			timeout: 4000
		});
	}).toPass({ timeout: 30_000 });
}

/** Ligne de l'élève dans le tableau des Palotins du prof (par son nom affiché). */
async function displayName(id: string): Promise<string> {
	const [row] = await sql<{ name: string }>(
		`select coalesce(nullif(trim(concat_ws(' ', firstname, lastname)), ''), email) as name
		   from profiles where id = $1`,
		[id]
	);
	return row.name;
}

// ============================================================================
// E115 · #1484 — tableau du prof, Constance à 0
// ============================================================================

test.describe('E115 · tableau du professeur', () => {
	test('#1484 : Constance perdue → « 0 sem. », Constance tenue → « 2 sem. »', async ({
		page
	}, testInfo) => {
		onlyDesktopChrome(testInfo);
		// Constance d'eleve11 et eleve12 remise à la fin du test (les suivants les reprennent)
		const saved = await sql<{ r: unknown }>(
			`select to_jsonb(t) as r from student_buddies t where student_id = any($1)`,
			[[E11.id, E12.id]]
		);
		try {
			await constanceOnTeacherBoard(page);
		} finally {
			await sql(`delete from student_buddies where student_id = any($1)`, [[E11.id, E12.id]]);
			await sql(
				`insert into student_buddies select * from jsonb_populate_recordset(null::student_buddies, $1::jsonb)`,
				[JSON.stringify(saved.map((row) => row.r))]
			);
		}
	});
});

/** #1484 : eleve12 en Constance perdue, eleve11 en Constance tenue, sur le tableau du prof */
async function constanceOnTeacherBoard(page: Page): Promise<void> {
	// eleve12 : 3 semaines tenues, mais la dernière enregistrée date d'il y a deux
	// semaines (la semaine passée n'a pas été tenue) ; eleve11 : 2 semaines, en cours
	await sql(
		`update student_buddies set current_streak = 3, longest_streak = greatest(longest_streak, 3),
			   constance_week_start = date_trunc('week', now() at time zone 'utc')::date - 14,
			   constance_days_this_week = 3
			 where student_id = $1`,
		[E12.id]
	);
	await sql(
		`update student_buddies set current_streak = 2, longest_streak = greatest(longest_streak, 2),
			   constance_week_start = date_trunc('week', now() at time zone 'utc')::date,
			   constance_days_this_week = 1
			 where student_id = $1`,
		[E11.id]
	);
	await login(page, TEACHER.email, TEACHER.password);
	await goto(page, '/dashboard/teacher/gamification/buddies');
	// Une seule classe ouverte à la fois
	for (const [student, weeks, cls] of [
		[E12, 0, '2DE 3'],
		[E11, 2, '1SPE-TEST']
	] as const) {
		await expect(async () => {
			await page.getByRole('button', { name: new RegExp(`^${cls} `) }).click();
			await expect(page.getByText(await displayName(student.id))).toBeVisible({ timeout: 2000 });
		}).toPass({ timeout: 20_000 });
		const name = await displayName(student.id);
		const row = page.getByText(name).locator('xpath=ancestor::div[contains(., "sem.")][1]');
		// La ligne de l'élève seul (un seul « sem. »), pas un conteneur de la classe
		await expect(row, name).toContainText(new RegExp(`(^|\\D)${weeks} sem\\.`));
		expect((await row.innerText()).match(/sem\./g)?.length, name).toBe(1);
		await page.screenshot({ path: `${SHOTS}/1484-prof-constance-${cls}.png`, fullPage: true });
	}
}

// ============================================================================
// E115 · #2544 — maison et passages du Palotin
// ============================================================================

const palotinIn = (page: Page) => page.getByRole('button', { name: /^Mon Palotin/ });
const badgeOf = (page: Page) => page.getByTestId('palotin-badge');

/** Compteurs de la Chatterie, lus comme le widget (`/api/student/mathoux`) */
async function mathouxCounts(page: Page): Promise<{ born: number; napping: number }> {
	return page.evaluate(async () => {
		const response = await fetch('/api/student/mathoux');
		return (await response.json()) as { born: number; napping: number };
	});
}

test.describe('E115 · maison et passages', () => {
	test('#2544 : écusson de la pièce Cotice, annonce de la sieste avec de vrais Mathoux endormis', async ({
		page
	}, testInfo) => {
		onlyDesktopChrome(testInfo);
		test.setTimeout(180_000);
		const [buddy] = await sql<{ palotin_type: string }>(
			'select palotin_type from student_buddies where student_id = $1',
			[E12.id]
		);
		expect(buddy.palotin_type, 'eleve12 a Cotice').toBe('cotice');
		await studentPage(page, E12);
		// Les nouveautés (passage important) sont lues ici : la page suivante n'a que la sieste
		const counts = await mathouxCounts(page);
		console.log(`eleve12 : ${counts.born} Mathoux nés, ${counts.napping} en sieste`);
		expect(counts.napping, 'au moins un Mathou en sieste dans la base locale').toBeGreaterThan(0);
		await page.evaluate(() => localStorage.removeItem('chiphre:palotin:dernier-passage'));
		await goto(page, '/dashboard/student/cours');
		await expect(palotinIn(page)).toBeVisible({ timeout: 30_000 });
		const said =
			counts.napping === 1
				? /1 Mathou fait la sieste/
				: `${counts.napping} Mathoux font la sieste.`;
		await expect(page.locator('[data-buddy-bubble]')).toContainText(said);
		await page.screenshot({ path: `${SHOTS}/2544-sieste-reelle.png` });
		// Il repart : l'écusson de sa pièce revient
		await expect(badgeOf(page)).toBeVisible({ timeout: 45_000 });
		await expect(badgeOf(page)).toHaveAttribute('data-palotin', 'cotice');
		await page.screenshot({ path: `${SHOTS}/2544-ecusson-cotice-page.png` });
		await badgeOf(page).screenshot({ path: `${SHOTS}/2544-ecusson-cotice.png` });
		await page.emulateMedia({ colorScheme: 'dark' });
		await page.evaluate(() => document.documentElement.classList.add('dark'));
		await badgeOf(page).screenshot({ path: `${SHOTS}/2544-ecusson-cotice-sombre.png` });
	});

	test('#2544 : bulles de la maison, sur l’accueil et à la Chatterie', async ({
		page
	}, testInfo) => {
		onlyDesktopChrome(testInfo);
		test.setTimeout(120_000);
		await studentPage(page, E12);
		for (const path of ['/dashboard', '/dashboard/student/chatterie']) {
			await goto(page, path);
			await expect(palotinIn(page)).toBeVisible({ timeout: 20_000 });
			await expect(badgeOf(page)).toHaveCount(0);
			// La bulle de l'arrivée (salutation, ou annonce de la sieste hors Chatterie), 2 s après
			const bubble = page.locator('[data-buddy-bubble]');
			const seen: string[] = [];
			for (let i = 0; i < 40 && seen.length === 0; i++) {
				for (const text of await bubble.allInnerTexts()) if (text.trim()) seen.push(text.trim());
				if (seen.length === 0) await page.waitForTimeout(250);
			}
			console.log(`${path} : ${seen.join(' | ') || '(rien à l’arrivée)'}`);
			expect(seen.length, `${path} : une bulle à l'arrivée`).toBeGreaterThan(0);
			await page.screenshot({ path: `${SHOTS}/2544-maison-${path.split('/').pop()}.png` });
		}
	});
});

/** Un modèle publié posé par SQL : « Combien font 3 + 4 ? » → 7 */
async function makeTemplate(title: string): Promise<string> {
	const variations = [
		{
			statement: 'Combien font 3 + 4 ? (tirage n° {{n}}) [_]',
			variables: [{ name: 'n', expression: '1..99' }],
			blanks: [{ expectedAnswer: '7' }],
			correction: { steps: ['On additionne : $3 + 4 = 7$.'] }
		}
	];
	const rows = await sql<{ id: string }>(
		`insert into question_templates (type, grades, level, variations, status, title, created_by,
		                                 options, classification_node_id)
		 values ('fill_in_blanks', array['CE1'], 1, $1::jsonb, 'published', $2,
		         (select id from profiles where email = $3), '{}'::jsonb, null)
		 returning id::text`,
		[JSON.stringify(variations), `${PREFIXE} ${title}`, TEACHER.email]
	);
	return rows[0].id;
}

/** Ouvre un Contrôle blanc de `count` questions de ce modèle (délai 60 s) */
async function openMockTest(page: Page, template: string, count: number): Promise<void> {
	const link = buildSeriesLink('', [{ templateId: template, quantity: count, delay: 60 }], {
		mode: 'interactive',
		seed: 7
	});
	await goto(page, link);
	await startSeries(page);
}

/** Répond « 7 » à la question en cours du Contrôle blanc */
async function answerSeven(page: Page): Promise<void> {
	const question = page.getByTestId('interactive-question');
	await expect(question).toHaveCount(1);
	const field = question.locator('input:not([type=hidden]):not([type=radio]), math-field').first();
	await field.scrollIntoViewIfNeeded();
	await field.click();
	await page.keyboard.type('7', { delay: 60 });
	await page.getByRole('button', { name: 'Valider', exact: true }).click();
}

// ============================================================================
// E115 · #1580 — le Palotin en séance, le quiz de choix
// ============================================================================

test.describe('E115 · Palotin en séance et quiz de choix', () => {
	test('#1580 : 5 bonnes réponses d’affilée en Contrôle blanc, le Palotin passe, content, et bondit', async ({
		page
	}, testInfo) => {
		onlyDesktopChrome(testInfo);
		test.setTimeout(240_000);
		const template = await makeTemplate('1580 bond');
		await studentPage(page, E10);
		await openMockTest(page, template, 7);
		for (let n = 1; n <= 5; n++) {
			await expect(page.getByTestId('interactive-position')).toHaveText(`Question ${n} sur 7`);
			await answerSeven(page);
		}
		// Après la 5e : le Palotin entre (« happy » → bond), la question suivante attend
		const bond = page.locator('img[class*="reaction-bond"]');
		await expect(bond.first()).toBeAttached({ timeout: 15_000 });
		await expect(bond.first()).toHaveAttribute('src', /-happy\.svg$/);
		// Le passage : il glisse depuis la droite, dit sa réplique, repart (~3 s). V346 : le
		// calque plein écran de la série (z 50) le recouvre, l'élève ne le voit pas
		await expect(page.locator('[data-buddy-bubble]').filter({ hasText: /\S/ })).toHaveCount(1);
		console.log(`réplique : ${await page.locator('[data-buddy-bubble]').first().innerText()}`);
		await expect(palotinIn(page)).toHaveCount(0, { timeout: 10_000 });
		await expect(page.getByTestId('interactive-position')).toHaveText('Question 6 sur 7');
	});

	test('#1580 : le quiz de choix du Palotin, depuis le bandeau de l’accueil', async ({
		page
	}, testInfo) => {
		onlyDesktopChrome(testInfo);
		test.setTimeout(180_000);
		await studentPage(page, E12);
		await goto(page, '/dashboard');
		await page.getByRole('button', { name: 'Choisir', exact: true }).click();
		await page.waitForTimeout(800);
		await page.screenshot({ path: `${SHOTS}/1580-quiz-00.png` });
		await page.getByRole('button', { name: "C'est parti !" }).click();
		// Quatre questions, trois réponses chacune : la 2e réponse à chaque fois
		for (let n = 1; n <= 4; n++) {
			await expect(
				page.getByText(new RegExp(`${n}\\s*/\\s*4|Question ${n}`)).first()
			).toBeVisible();
			await page.waitForTimeout(400);
			await page.screenshot({ path: `${SHOTS}/1580-quiz-q${n}.png` });
			const answers = page.locator('.fixed.inset-0 button').filter({ hasNotText: 'Plus tard' });
			await answers.nth(1).click();
		}
		await expect(page.getByText(/tu preferes|tu préfères/)).toBeVisible();
		await page.waitForTimeout(400);
		await page.screenshot({ path: `${SHOTS}/1580-quiz-resultat.png` });
	});
});

// ============================================================================
// E115 · #1575 — annonces des nouveautés (lycée, après une évaluation)
// ============================================================================

test.describe('E115 · annonces des nouveautés', () => {
	test('#1575 : fin de séance d’un élève de 1re spé, la carte annonce le chaton né', async ({
		page
	}, testInfo) => {
		onlyDesktopChrome(testInfo);
		test.setTimeout(180_000);
		await studentPage(page, E11);
		await playOneQuestionSeries(page, async () => {
			// Lu après la Chatterie (qui remet la mémoire d'accord) : un Mathou oublié renaît
			const [first] = await sql<{ notion_id: string }>(
				`select notion_id from student_mathoux where student_id = $1 order by notion_id limit 1`,
				[E11.id]
			);
			await sql(`delete from student_mathoux where student_id = $1 and notion_id = $2`, [
				E11.id,
				first.notion_id
			]);
		});
		const card = page.getByTestId('mathou-news-card');
		await expect(card).toBeVisible({ timeout: 15_000 });
		await expect(card).toContainText(
			/Un chaton est né à la Chatterie : .+ !|est arrivé à la Chatterie/
		);
		await page.screenshot({ path: `${SHOTS}/1575-fin-de-seance-1re.png` });
		await card.screenshot({ path: `${SHOTS}/1575-carte-1re.png` });
	});

	test('#1575 : nouveauté que nul écran de fin n’a montrée (après une évaluation), le Palotin la dit au tableau de bord', async ({
		page
	}, testInfo) => {
		onlyDesktopChrome(testInfo);
		test.setTimeout(120_000);
		const [first] = await sql<{ notion_id: string }>(
			`select notion_id from student_mathoux where student_id = $1 order by notion_id limit 1`,
			[E10.id]
		);
		await sql(`delete from student_mathoux where student_id = $1 and notion_id = $2`, [
			E10.id,
			first.notion_id
		]);
		// L'arrivée sur l'accueil, à la connexion : le calcul y lit (et retient) la nouveauté
		await studentPage(page, E10);
		const bubble = page.locator('[data-buddy-bubble]');
		await expect(bubble).toContainText(/chaton est né|est arrivé à la Chatterie/, {
			timeout: 20_000
		});
		console.log(`bulle : ${await bubble.first().innerText()}`);
		await page.screenshot({ path: `${SHOTS}/1575-bulle-tableau-de-bord.png` });
	});
});

// ============================================================================
// E115 · #1471 et E114 · #1685, #1689 — fin d'une révision espacée
// ============================================================================

test.describe('E115 E114 · fin de la révision du jour', () => {
	test('#1471 #1685 : 10 cartes révisées → +20 pansées et « +2 gidouilles pour ta révision du jour » ; l’état du Palotin à jour sans recharger', async ({
		page
	}, testInfo) => {
		onlyDesktopChrome(testInfo);
		test.setTimeout(300_000);
		// Rien de gagné aujourd'hui : ni pansées, ni révision du jour déjà comptée
		await sql(
			`update student_buddies set xp_earned_today = 0, last_xp_date = (now() at time zone 'utc')::date - 1
			 where student_id = $1`,
			[E13.id]
		);
		// Ni révision ni gidouilles du jour dans le décor (celles d'un passage précédent du fichier
		// sont retirées par l'afterAll) : rien n'est effacé ici
		const [today] = await sql<{ sessions: number; gidouilles: number }>(
			`select (select count(*)::int from srs_review_sessions
			          where user_id = $1 and completed_at >= date_trunc('day', now())) as sessions,
			        (select count(*)::int from gidouilles_activity
			          where student_id = $1 and created_at >= date_trunc('day', now())) as gidouilles`,
			[E13.id]
		);
		expect(today, 'eleve13 sans révision ni gidouilles du jour').toEqual({
			sessions: 0,
			gidouilles: 0
		});
		const [deck] = await sql<{ id: string }>(
			`insert into srs_decks (name, owner_id, deck_type) values ($1, $2, 'personal') returning id::text`,
			[`${PREFIXE} 1471 paquet`, E13.id]
		);
		for (let n = 1; n <= 10; n++) {
			const template = await makeTemplate(`1471 carte ${n}`);
			await sql(
				`insert into srs_cards (deck_id, card_type, template_id) values ($1, 'template', $2)`,
				[deck.id, template]
			);
		}
		const xpBefore = (
			await sql<{ xp: number }>('select xp from student_buddies where student_id = $1', [E13.id])
		)[0].xp;
		await studentPage(page, E13);
		await goto(page, `/dashboard/revisions/decks/${deck.id}/study`);
		for (let n = 1; n <= 10; n++) {
			await expect(page.getByText(`Carte ${n} sur 10`)).toBeVisible();
			await page.getByRole('button', { name: 'Voir la correction' }).click();
			await page.getByRole('button', { name: 'Réussi', exact: true }).click();
		}
		await expect(page.getByText('Session terminée !')).toBeVisible();
		const gain = page.getByTestId('buddy-gain-card');
		await expect(gain).toBeVisible({ timeout: 15_000 });
		console.log(`carte de gain : ${(await gain.innerText()).replace(/\n/g, ' | ')}`);
		await expect(gain).toContainText(/a gagné 20 pansées/);
		await expect(page.getByText('+2 gidouilles pour ta révision du jour')).toBeVisible({
			timeout: 15_000
		});
		await page.screenshot({ path: `${SHOTS}/1471-1685-fin-de-revision.png`, fullPage: true });
		const xpAfter = (
			await sql<{ xp: number }>('select xp from student_buddies where student_id = $1', [E13.id])
		)[0].xp;
		expect(xpAfter - xpBefore).toBe(20);

		// Sans recharger : l'écusson de la page, puis l'état du Palotin
		await expect(badgeOf(page)).toBeVisible({ timeout: 30_000 });
		await page.screenshot({ path: `${SHOTS}/1471-ecusson-fin-de-revision.png` });
		await badgeOf(page).click();
		const panel = page
			.locator('h3', { hasText: /Giron|Pile|Cotice/ })
			.locator('..')
			.locator('..');
		await expect(panel).toBeVisible();
		const text = await panel.innerText();
		console.log(`état du Palotin : ${text.replace(/\n/g, ' | ')}`);
		// Le panneau dit les pansées d'APRÈS la révision (la page n'a pas été rechargée)
		const level = calculateLevel(xpAfter);
		const progress = xpProgress(xpAfter, level);
		expect(text).toContain(`Tour de panse ${level}`);
		expect(text).toContain(`${progress.current} / ${progress.needed} pansées`);
		expect(xpProgress(xpBefore, calculateLevel(xpBefore)).current).not.toBe(progress.current);
		await page.screenshot({ path: `${SHOTS}/1471-etat-sans-recharger.png` });
	});
});

// ============================================================================
// E114 · #1493, #1494, #1498 — la Chatterie
// ============================================================================

/** La carte d'un Mathou de la Chatterie, par le nom de sa notion */
function mathouCard(page: Page, notion: string) {
	return page
		.locator('li', { hasText: notion })
		.filter({ has: page.locator('svg') })
		.first();
}

/** Bascule le thème sombre de l'appli (classe `dark` de la page) */
async function setDark(page: Page, dark: boolean): Promise<void> {
	await page.emulateMedia({ colorScheme: dark ? 'dark' : 'light' });
	await page.evaluate((on) => document.documentElement.classList.toggle('dark', on), dark);
	await page.waitForTimeout(300);
}

test.describe('E114 · la Chatterie', () => {
	test('#1493 #1494 : grand matou (couronne, fraise, bâton, ★ et nom de la classe), endormi en bonnet, en clair et en sombre', async ({
		page
	}, testInfo) => {
		onlyDesktopChrome(testInfo);
		test.setTimeout(120_000);
		await studentPage(page, E14);
		await goto(page, '/dashboard/student/chatterie');
		// « Racines carrées : calculs » : grand matou, étoile de 3e dans la mémoire du décor
		const grand = mathouCard(page, 'Racines carrées : calculs');
		await expect(grand).toContainText('Grand matou');
		await expect(grand.getByRole('list', { name: 'Étoiles' })).toContainText('★ 3e');
		const sleeper = page
			.locator('li', { hasText: 'Fait la sieste' })
			.filter({ has: page.locator('svg') })
			.first();
		// Les dessins agrandis (×4) : couronne, fraise, bâton ; bonnet de l'endormi
		for (const [name, item] of [
			['grand-matou', grand],
			['endormi', sleeper]
		] as const) {
			const drawing = item.locator('svg').first();
			await drawing.evaluate((el) => {
				el.setAttribute('data-zoom', el.getAttribute('style') ?? '');
				el.style.width = '320px';
				el.style.height = '320px';
			});
			await drawing.screenshot({ path: `${SHOTS}/1493-${name}-x4.png` });
			await drawing.evaluate((el) => el.setAttribute('style', el.getAttribute('data-zoom') ?? ''));
		}
		for (const dark of [false, true]) {
			await setDark(page, dark);
			const scheme = dark ? 'sombre' : 'clair';
			await grand.screenshot({ path: `${SHOTS}/1493-grand-matou-${scheme}.png` });
			await sleeper.screenshot({ path: `${SHOTS}/1493-endormi-${scheme}.png` });
			await page.screenshot({ path: `${SHOTS}/1493-chatterie-${scheme}.png`, fullPage: true });
		}
	});

	test('#1494 : point acquis puis raté deux fois, le Mathou garde son stade et s’endort', async ({
		page
	}, testInfo) => {
		onlyDesktopChrome(testInfo);
		test.setTimeout(120_000);
		// Grand matou éveillé du décor (les autres Mathoux à point acquis dorment déjà)
		const notion = 'Racines carrées : calculs';
		// Révisions pas dues (sinon le badge FSRS l'endort déjà) ; dates remises à la fin
		try {
			await withNothingDue(() => sleepsAfterLoss(page, notion));
		} finally {
			// Les scènes de fin de séance réveillent ce Mathou : son point redevient acquis
			await sql(
				`update student_point_state set is_acquired = true
				  where student_id = $1 and point_id = '0118a993-ef74-4190-9830-dfe08ca80c75'`,
				[E14.id]
			);
		}
	});
});

/** #1494 : la carte de la notion, éveillée, puis endormie après la perte de son point acquis */
async function sleepsAfterLoss(page: Page, notion: string): Promise<void> {
	await studentPage(page, E14);
	await goto(page, '/dashboard/student/chatterie');
	const card = mathouCard(page, notion);
	await expect(card).toContainText('Grand matou');
	await expect(card).not.toContainText('Fait la sieste');
	await card.screenshot({ path: `${SHOTS}/1494-avant.png` });
	// Le grand matou éveillé, agrandi (×4) : couronne, fraise, bâton
	const drawing = card.locator('svg').first();
	await drawing.evaluate((el) => {
		el.style.width = '320px';
		el.style.height = '320px';
	});
	await drawing.screenshot({ path: `${SHOTS}/1493-grand-matou-eveille-x4.png` });
	await setDark(page, true);
	await drawing.screenshot({ path: `${SHOTS}/1493-grand-matou-eveille-x4-sombre.png` });
	await setDark(page, false);
	// Le point acquis de la notion n'est plus acquis après deux échecs (régime « diversité » :
	// deux modèles réussis, plus acquis = point perdu)
	await sql(
		`update student_point_state set is_acquired = false
			  where student_id = $1 and point_id = '0118a993-ef74-4190-9830-dfe08ca80c75'`,
		[E14.id]
	);
	await goto(page, '/dashboard/student/chatterie');
	await expect(card).toContainText('Fait la sieste');
	await expect(card).toContainText('Grand matou');
	await card.screenshot({ path: `${SHOTS}/1494-apres.png` });
	// #1498 : endormi sans carte due (révisions repoussées) : « Réveiller » seul, vers l'Entraînement
	await expect(card.getByRole('link', { name: /^Faire grandir/ })).toHaveCount(0);
	const wake = card.getByRole('link', { name: /^Réveiller/ });
	await expect(wake).toHaveAttribute('href', /^\/automaths\/test\?/);
	await wake.click();
	await page.waitForURL(/\/automaths\/test/);
	await expect(page.getByRole('button', { name: /C'est parti/ })).toBeVisible({ timeout: 30_000 });
	await page.screenshot({ path: `${SHOTS}/1498-reveiller-entrainement.png` });
}

// ============================================================================
// E114 · #1681 — race Matouriciel
// ============================================================================

test.describe('E114 · race Matouriciel', () => {
	test('#1681 : un Matouriciel garde son motif (arlequin), panse vide', async ({
		page
	}, testInfo) => {
		onlyDesktopChrome(testInfo);
		test.setTimeout(120_000);
		const name = 'le Matouriciel';
		const raceIndex = MATHOU_RACES.findIndex((race) => race.name === name);
		const branches = await sql<{ id: string; name: string; position: number }>(
			`select id::text, name, position from classification_nodes
			  where kind = 'branch' and archived_at is null`
		);
		branches.sort((a, b) => a.position - b.position || a.name.localeCompare(b.name, 'fr'));
		const branch = branches.find((_, index) => normalizeRaceIndex(index) === raceIndex);
		expect(branch, 'la branche du Matouriciel').toBeDefined();
		const [notion] = await sql<{ id: string; name: string }>(
			`select id::text, name from classification_nodes
			  where kind = 'notion' and parent_id = $1 and archived_at is null
			  order by position, name limit 1`,
			[branch!.id]
		);
		console.log(`branche ${branch!.name}, notion ${notion.name}`);
		await sql(
			`insert into student_mathoux (student_id, notion_id, best_stage)
			 values ($1, $2, 'matou') on conflict (student_id, notion_id) do update set best_stage = 'matou'`,
			[E13.id, notion.id]
		);
		await studentPage(page, E13);
		await goto(page, '/dashboard/student/chatterie');
		const section = page.locator('section[aria-labelledby^="race-"]', {
			has: page.locator('header p', { hasText: name })
		});
		const avatar = section.locator('svg[role="img"][data-stage]:not([data-silhouette])').first();
		await expect(avatar).toBeVisible();
		await expect(avatar.locator('[data-part="motif"] path').first()).toBeAttached();
		await expect(avatar.locator('[data-part="decoration"]')).toHaveCount(0);
		await section.screenshot({ path: `${SHOTS}/1681-matouriciel-section.png` });
		await avatar.evaluate((el) => {
			(el as SVGElement).style.width = '320px';
			(el as SVGElement).style.height = '320px';
		});
		await avatar.screenshot({ path: `${SHOTS}/1681-matouriciel-x4.png` });
	});
});

// ============================================================================
// E114 · #1582, #1747 — scènes de la carte de fin de séance
// ============================================================================

const RACINES = 'Racines carrées : calculs';

/** Joue `run` avec les révisions d'eleve14 repoussées (rien de dû : ses Mathoux s'éveillent) */
async function withNothingDue(run: () => Promise<void>): Promise<void> {
	const saved = await sql<{ id: string; next_review: string }>(
		`select id::text, next_review::text from srs_card_stats where user_id = $1`,
		[E14.id]
	);
	await sql(
		`update srs_card_stats set next_review = now() + interval '30 days' where user_id = $1`,
		[E14.id]
	);
	try {
		await run();
	} finally {
		for (const row of saved) {
			await sql('update srs_card_stats set next_review = $2::timestamptz where id = $1::uuid', [
				row.id,
				row.next_review
			]);
		}
	}
}

/** Fin de série d'eleve14 après `remember` (mémoire posée après la Chatterie), carte filmée */
async function newsScene(page: Page, name: string, remember: () => Promise<void>): Promise<string> {
	await studentPage(page, E14);
	await playOneQuestionSeries(page, remember);
	const card = page.getByTestId('mathou-news-card');
	await expect(card).toBeVisible({ timeout: 15_000 });
	const item = card.locator('li', { hasText: /Radical/ }).first();
	const scope = (await item.count()) > 0 ? item : card;
	for (let i = 0; i < 14; i++) {
		await scope.screenshot({ path: `${SHOTS}/${name}-${String(i).padStart(2, '0')}.png` });
		await page.waitForTimeout(120);
	}
	await card.screenshot({ path: `${SHOTS}/${name}-carte.png` });
	return card.innerText();
}

test.describe('E114 · scènes de fin de séance', () => {
	// Un Mathou ne porte que ce que l'élève possède : le remplissage ne donne ni lunettes ni béret
	// à eleve14 (nuit du 2026-12-22) ; achats retirés par l'`afterAll` du fichier
	test.beforeAll(async () => {
		await sql(
			`insert into student_mathou_decorations (student_id, decoration, price_paid)
			 values ($1, 'round_glasses', 0), ($1, 'beret', 0) on conflict do nothing`,
			[E14.id]
		);
	});

	test('#1747 : réveil d’un Mathou à lunettes et chapeau, ils reviennent en fondu après le bonnet', async ({
		page
	}, testInfo) => {
		onlyDesktopChrome(testInfo);
		test.setTimeout(240_000);
		await withNothingDue(async () => {
			const text = await newsScene(page, '1747-reveil', async () => {
				await sql(
					`update student_mathoux set asleep = true, glasses = 'round_glasses', hat = 'beret'
					  where student_id = $1
					    and notion_id = (select id from classification_nodes where kind = 'notion' and name = $2)`,
					[E14.id, RACINES]
				);
			});
			console.log(`carte : ${text.replace(/\n/g, ' | ')}`);
			expect(text).toMatch(/Radical s’est réveillé/);
			// Fin de la scène : bonnet envolé, lunettes et béret revenus (opaques)
			const avatar = page.getByTestId('mathou-news-card').locator('svg[role="img"]').first();
			await expect
				.poll(() => partOpacities(avatar), { timeout: 10_000 })
				.toEqual({ bonnet: 0, chapeau: 1, lunettes: 1 });
		});
	});

	test('#1582 #1747 : un matou à chapeau devient grand matou (transformation, bond, confettis) et gagne son étoile', async ({
		page
	}, testInfo) => {
		onlyDesktopChrome(testInfo);
		test.setTimeout(240_000);
		await withNothingDue(async () => {
			const text = await newsScene(page, '1582-croissance', async () => {
				await sql(
					`update student_mathoux set asleep = false, best_stage = 'matou', starred_grades = '{}',
					        rewarded_stage = 'matou', rewarded_grades = '{}', glasses = null, hat = 'beret'
					  where student_id = $1
					    and notion_id = (select id from classification_nodes where kind = 'notion' and name = $2)`,
					[E14.id, RACINES]
				);
			});
			console.log(`carte : ${text.replace(/\n/g, ' | ')}`);
			expect(text).toMatch(/Radical est devenu un grand matou/);
			// Transformation jouée, et le béret gardé par le grand matou
			const avatar = page.getByTestId('mathou-news-card').locator('svg[role="img"]').first();
			await expect(avatar).toHaveAttribute('data-stage', 'grand_matou');
			await expect(avatar.locator('[data-reaction="bond"][data-morph="true"]')).toBeAttached();
			await expect
				.poll(() => partOpacities(avatar), { timeout: 10_000 })
				.toMatchObject({ chapeau: 1 });
		});
	});

	test('#1582 : un grand matou gagne son étoile (un bond)', async ({ page }, testInfo) => {
		onlyDesktopChrome(testInfo);
		test.setTimeout(240_000);
		await withNothingDue(async () => {
			const text = await newsScene(page, '1582-etoile', async () => {
				await sql(
					`update student_mathoux set asleep = false, best_stage = 'grand_matou', starred_grades = '{}',
					        rewarded_grades = '{}', glasses = null, hat = null
					  where student_id = $1
					    and notion_id = (select id from classification_nodes where kind = 'notion' and name = $2)`,
					[E14.id, RACINES]
				);
			});
			console.log(`carte : ${text.replace(/\n/g, ' | ')}`);
			expect(text).toMatch(/étoile/);
		});
	});
});

/** Opacité affichée (produit des ancêtres) du bonnet, du chapeau et des lunettes ; 0 si absents */
async function partOpacities(avatar: Locator): Promise<Record<string, number>> {
	return avatar.evaluate((svg) => {
		const shown = (name: string): number => {
			const part = svg.querySelector(`[data-part="${name}"]`);
			if (!part) return 0;
			let opacity = 1;
			for (let el: Element | null = part; el && el !== svg.parentElement; el = el.parentElement) {
				const style = getComputedStyle(el);
				if (style.display === 'none' || style.visibility === 'hidden') return 0;
				opacity *= Number(style.opacity);
			}
			return Math.round(opacity * 100) / 100;
		};
		return { bonnet: shown('bonnet'), chapeau: shown('chapeau'), lunettes: shown('lunettes') };
	});
}

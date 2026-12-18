import { mkdirSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { expect, test, type Page } from '@playwright/test';
import { assertLocalServerEnv, login, sql, TEACHER } from './helpers/carnet';

/**
 * Grand Prix et Czar lancés du dashboard prof (chantier grand-prix-dashboard)
 * ===========================================================================
 *
 * Phase 0 du 2026-12-18 : boutons « Grand Prix » et « Czar » de la carte
 * « Ma classe ». Rien d'ouvert → « Quelle série ? » (récentes en premier,
 * recherche) → fenêtre de lancement, classe déjà choisie ; course ouverte →
 * le bouton y mène ; l'autre jeu → message et lien.
 *
 * Décor, base LOCALE seulement : classe « Dashboard GP », un élève fictif, deux
 * séries du prof. Captures : `.captures/verifs/grand-prix-dashboard/`.
 */

// Constantes
const CLASS_ID = '6a9d0000-0000-4000-8000-00000000d4b1';
const CLASS_NAME = 'Dashboard GP';
/** Modèle publié et corrigeable, déjà utilisé par `grand-prix-b3.spec.ts` */
const TEMPLATE_ID = '5397c20f-7b3a-4d56-b441-644607e0138a';
const OLD_SERIES = 'Dashboard GP ancienne';
const NEW_SERIES = 'Dashboard GP récente';
const SHOTS = resolve('.captures/verifs/grand-prix-dashboard');

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

// Functions
async function prepareDecor(): Promise<void> {
	const [teacher] = await sql<{ id: string }>('select id from profiles where email = $1', [
		TEACHER.email
	]);
	const [student] = await sql<{ id: string }>(
		"select id from profiles where role = 'student' and email like 'eleve%@local.test' order by email desc limit 1"
	);
	expect(student, 'décor : un élève fictif (pnpm db:neuf)').toBeDefined();

	await sql('delete from grand_prix_races where class_id = $1', [CLASS_ID]);
	await sql('delete from czar_battles where class_id = $1', [CLASS_ID]);
	await sql(
		`insert into classes (id, name, grade, join_code, is_active, registration_open)
		 values ($1, $2, '1_SPE', 'GPDASHVE', true, false)
		 on conflict (id) do update set is_active = true, name = excluded.name`,
		[CLASS_ID, CLASS_NAME]
	);
	await sql('delete from class_members where class_id = $1', [CLASS_ID]);
	await sql(`insert into class_members (class_id, student_id, status) values ($1, $2, 'active')`, [
		CLASS_ID,
		student.id
	]);
	await sql('delete from series where title = any($1) and created_by = $2', [
		[OLD_SERIES, NEW_SERIES],
		teacher.id
	]);
	const items = JSON.stringify([{ templateId: TEMPLATE_ID, quantity: 3, delay: 60 }]);
	for (const [title, age] of [
		[OLD_SERIES, '1 hour'],
		[NEW_SERIES, '0 seconds']
	]) {
		await sql(
			`insert into series (title, grade, items, created_by, updated_at)
			 values ($1, '1_SPE', $2::jsonb, $3, now() - $4::interval)`,
			[title, items, teacher.id, age]
		);
	}
}

async function openDashboard(page: Page) {
	await page.addInitScript((id) => localStorage.setItem('teacher_selected_class_id', id), CLASS_ID);
	await page.goto('/dashboard');
	await expect(page.getByRole('button', { name: 'Grand Prix' })).toBeEnabled();
}

// Tests
test('boutons Grand Prix et Czar de la carte « Ma classe »', async ({ page }) => {
	test.setTimeout(120_000);
	assertLocalServerEnv();
	mkdirSync(SHOTS, { recursive: true });
	try {
		await prepareDecor();
		await login(page, TEACHER.email, TEACHER.password);
		await openDashboard(page);
		await page.screenshot({ path: join(SHOTS, '01-boutons.png') });

		// Rien d'ouvert : « Quelle série ? », la plus récente en premier
		await page.getByRole('button', { name: 'Grand Prix' }).click();
		const picker = page.getByRole('dialog');
		await expect(picker.getByText('Quelle série ?')).toBeVisible();
		const titles = picker.getByRole('listitem').filter({ hasText: 'Dashboard GP' });
		await expect(titles).toHaveText([NEW_SERIES, OLD_SERIES]);
		await page.screenshot({ path: join(SHOTS, '02-quelle-serie.png') });

		// Recherche : casse et accents ignorés
		await picker.getByLabel('Chercher une série').fill('dashboard gp RECENTE');
		await expect(picker.getByRole('listitem')).toHaveText([NEW_SERIES]);

		// Série choisie : fenêtre de lancement, classe déjà choisie
		await picker.getByRole('button', { name: NEW_SERIES }).click();
		const launch = page.getByRole('dialog');
		await expect(launch.getByText('Grand Prix de Phynances')).toBeVisible();
		await expect(launch.getByText(`« ${NEW_SERIES} »`)).toBeVisible();
		await expect(launch.getByLabel('Classe qui court')).toContainText(CLASS_NAME);
		await page.screenshot({ path: join(SHOTS, '03-lancement.png') });
		await launch.getByRole('button', { name: 'Ouvrir les écuries' }).click();
		await page.waitForURL(/\/dashboard\/teacher\/grand-prix\/[0-9a-f-]{36}$/);
		const raceUrl = page.url();

		// Course ouverte : le bouton Grand Prix y mène sans demander de série
		await openDashboard(page);
		await page.getByRole('button', { name: 'Grand Prix' }).click();
		await page.waitForURL(raceUrl);

		// Course ouverte : le bouton Czar dit pourquoi, avec le lien vers la course
		await openDashboard(page);
		await page.getByRole('button', { name: 'Czar' }).click();
		const blocked = page.getByRole('dialog');
		await expect(blocked.getByRole('alert')).toContainText('Grand Prix en cours');
		await expect(blocked.getByRole('link', { name: 'Aller au Grand Prix' })).toHaveAttribute(
			'href',
			new URL(raceUrl).pathname
		);
		await page.screenshot({ path: join(SHOTS, '04-czar-bloque.png') });
	} finally {
		await sql('delete from grand_prix_races where class_id = $1', [CLASS_ID]).catch(() => {});
	}
});

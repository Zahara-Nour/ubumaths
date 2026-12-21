import { expect, test, type Locator, type Page } from '@playwright/test';
import { assertLocalServerEnv, login, sql } from './helpers/carnet';
import { acquireLock, LOCK_WAIT_MAX_MS, releaseLock } from './helpers/verrou';

/**
 * Lot d'écarts `palotins-2` (V346, V348) : le Palotin vu à l'écran, par-dessus ou
 * par-dessous les calques de la page.
 *
 *   VERIFS_PORT=5179 pnpm test:verifs palotins-2-ecran --project=ordi-chrome
 *
 * Lecture seule des élèves eleve10 (1re spé, sans question d'âge) et eleve12
 * (2de, âge pas déclaré : la fenêtre « As-tu 15 ans ou plus ? » s'ouvre), sous le
 * verrou des élèves 10 à 15. Captures : `.captures/verifs/palotins-2-ecran/`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.describe.configure({ mode: 'serial' });

// Constantes

const PASSWORD = 'local-eleve';
const E10 = { email: 'eleve10@local.test' };
const E12 = { email: 'eleve12@local.test', id: '5eed0000-0000-4000-8000-000000000012' };
const SHOTS = '.captures/verifs/palotins-2-ecran';

// Variables

let lockHeld = false;

// Décor

test.beforeAll(async () => {
	test.setTimeout(LOCK_WAIT_MAX_MS + 60_000);
	assertLocalServerEnv();
	await acquireLock('eleves-10-15');
	lockHeld = true;
});

test.afterAll(() => {
	if (lockHeld) releaseLock('eleves-10-15');
});

// Functions

async function studentPage(page: Page, email: string): Promise<void> {
	await login(page, email, PASSWORD);
	await page.waitForLoadState('networkidle');
}

/** Vrai si l'élément le plus haut, au centre de `target`, est dans le Palotin. */
async function palotinOnTop(target: Locator): Promise<boolean> {
	return target.evaluate((element) => {
		const box = element.getBoundingClientRect();
		const top = document.elementFromPoint(box.left + box.width / 2, box.top + box.height / 2);
		return top !== null && top.closest('[data-testid="palotin-presence"]') !== null;
	});
}

// Tests

test('V346 : en séance plein écran, l’écusson du Palotin se voit par-dessus la série', async ({
	page
}, testInfo) => {
	test.skip(testInfo.project.name !== 'ordi-chrome', 'ordinateur Chrome seul');
	const [template] = await sql<{ id: string }>(
		`select id::text from question_templates
		  where status = 'published' and type <> 'course_card'
		    and (options->>'courseCard') is distinct from 'true'
		  order by created_at limit 1`
	);
	expect(template, 'un modèle publié').toBeDefined();
	const items = [{ templateId: template.id, quantity: 1, delay: 30 }];
	const query = encodeURIComponent(encodeURIComponent(JSON.stringify(items)));

	await studentPage(page, E10.email);
	await page.goto(`/automaths/test?modeles=${query}&mode=interactive`);
	await page.waitForLoadState('networkidle');
	await expect(page.getByTestId('series-fullscreen')).toBeVisible();
	const badge = page.getByTestId('palotin-badge');
	await expect(badge).toBeVisible({ timeout: 30_000 });
	await page.screenshot({ path: `${SHOTS}/v346-seance-plein-ecran.png` });
	expect(await palotinOnTop(badge), 'écusson recouvert par le calque de la série').toBe(true);
});

test('V348 : fenêtre « As-tu 15 ans ou plus ? » ouverte, le Palotin passe sous le voile', async ({
	page
}, testInfo) => {
	test.skip(testInfo.project.name !== 'ordi-chrome', 'ordinateur Chrome seul');
	const [profile] = await sql<{ age_declaration: string | null }>(
		'select age_declaration from profiles where id = $1',
		[E12.id]
	);
	test.skip(profile?.age_declaration !== null, 'eleve12 a déjà déclaré son âge');

	await studentPage(page, E12.email);
	await page.goto('/dashboard/student/cours');
	await page.waitForLoadState('networkidle');
	await expect(page.getByRole('dialog', { name: 'As-tu 15 ans ou plus ?' })).toBeVisible();
	const palotin = page.getByTestId('palotin-presence');
	await expect(palotin).toBeAttached({ timeout: 30_000 });
	// Page de passage : le Palotin entre et dit sa réplique
	const avatar = page.getByRole('button', { name: /^Mon Palotin/ });
	await expect(avatar).toBeVisible({ timeout: 30_000 });
	// La bulle est dans le même conteneur (même z-index) : le Palotin suffit
	expect(await palotinOnTop(avatar), 'Palotin au-dessus du voile de la fenêtre').toBe(false);
	await page.screenshot({ path: `${SHOTS}/v348-fenetre-age.png` });
});

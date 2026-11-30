import { expect, test, type Page } from '@playwright/test';
import { assertLocalServerEnv } from './helpers/carnet';
import { buildSeriesLink } from '../../src/lib/validation/series';

/**
 * Durée composée : mots en majuscule et « et » (outil 109) — base LOCALE
 * ======================================================================
 *
 * Tape au vrai clavier, dans la FlashCard d'un modèle de durée joué par le lien de série
 * public, « 2 Heures 15 Min », « 2 h et 15 min »… et lit l'état de la case (« Case 1 :
 * juste »). La graine 5 fixe l'énoncé (3 h 29 min + 39 min).
 *
 * Raccourcis de MathLive (2026-12-01) : dans un champ à case à unité, « Minutes » reste
 * `Minutes` (avant : `M\in utes`, affiché « M ∈ utes »), « années » reste `années`.
 *
 * Rien n'est écrit en base : la série est jouée sans compte.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

test.beforeAll(() => {
	assertLocalServerEnv();
});

// Constantes

/** « Ajouter des durées » : réponse en h et min */
const AJOUTER_DUREES = '90aaf9dd-9b0a-45d2-9fa9-8d71ca41ab29';
const SEED = 5;

// Functions

async function openQuestion(page: Page): Promise<void> {
	const link = buildSeriesLink(
		'',
		[{ templateId: AJOUTER_DUREES, quantity: 1, delay: 0, variations: [0] }],
		{ mode: 'typing', seed: SEED }
	);
	await page.goto(link);
	await page.waitForLoadState('networkidle');
	await page.getByTestId('typing-card').locator('math-field').first().waitFor();
}

/** Tape la réponse au vrai clavier, puis « Valider » ; rend l'état de la case et la saisie */
async function answer(
	page: Page,
	typed: string
): Promise<{ state: string; text: string; stored: string }> {
	const card = page.getByTestId('typing-card');
	const field = card.locator('math-field').first();
	const box = await field.boundingBox();
	if (!box) throw new Error('case de réponse introuvable');
	await field.click({ position: { x: Math.max(5, box.width - 15), y: box.height / 2 } });
	await page.waitForTimeout(500);
	await page.keyboard.type(typed, { delay: 80 });
	const stored = await field.evaluate(
		(element) => (element as HTMLElement & { value: string }).value
	);
	await page.getByRole('button', { name: 'Valider' }).click();
	const states = page.locator('[id$="-etats"]');
	await expect(states).toHaveCount(1);
	return {
		state: (await states.innerText()).trim(),
		text: (await card.innerText()).replace(/\s+/g, ' '),
		stored
	};
}

// L'énoncé de la graine 5 : 3 h 29 min + 39 min = 4 h 8 min
test('outil 109 — durée composée : majuscules et « et » au vrai clavier', async ({ page }) => {
	test.setTimeout(180_000);
	const cases: [string, string][] = [
		['4 Heures 8 Minutes', 'Case 1 : juste'],
		['4 Heures 8 Min', 'Case 1 : juste'],
		['4 h et 8 min', 'Case 1 : juste'],
		['4 Heures et 8 Minutes', 'Case 1 : juste'],
		// Une lettre seule en majuscule reste une autre unité (H = henry)
		['4 H 8 min', 'Case 1 : fausse'],
		// Unité oubliée après « et » : comme « 4 h 8 »
		['4 h et 8', 'Case 1 : forme à améliorer']
	];
	const seen: string[] = [];
	for (const [typed, state] of cases) {
		await openQuestion(page);
		const field = page.getByTestId('typing-card').locator('math-field').first();
		const statement = await field.evaluate(
			(element) => (element as HTMLElement & { value: string }).value
		);
		expect(statement).toContain('3~\\mathrm{h}~29~\\mathrm{min}+39~\\mathrm{min}');
		const result = await answer(page, typed);
		seen.push(`${typed} → ${result.stored} → ${result.state}`);
		expect(result.state, `${typed} (${result.stored})`).toBe(state);
		if (typed === '4 Heures et 8 Minutes') {
			await page.screenshot({ path: '.captures/verifs/programme/outil-109-heures-et-minutes.png' });
		}
	}
	console.log(seen.join('\n'));
});

test('case à unité — les noms de durée restent en lettres (raccourcis de MathLive coupés)', async ({
	page
}) => {
	test.setTimeout(120_000);
	for (const [typed, stored] of [
		['4 Heures 8 Minutes', '{4\\,Heures\\,8\\,Minutes}'],
		['248 minutes', '{248\\,\\min utes}'],
		['4 h 8 MIN', '{4\\,h\\,8\\,MIN}']
	]) {
		await openQuestion(page);
		const result = await answer(page, typed);
		expect(result.stored, typed).toContain(stored);
		expect(result.state, typed).toBe('Case 1 : juste');
		if (typed === '248 minutes') {
			await page.screenshot({
				path: '.captures/verifs/programme/case-unite-minutes-minuscules.png'
			});
		}
		if (typed === '4 Heures 8 Minutes') {
			await page.screenshot({ path: '.captures/verifs/programme/case-unite-minutes.png' });
		}
	}
});

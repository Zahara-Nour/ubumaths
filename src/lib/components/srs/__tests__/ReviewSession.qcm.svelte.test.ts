/**
 * Séance de révision en QCM (chantier `revision-qcm`)
 * ===================================================
 *
 * Phase 0 validée par David le 2026-12-17 : la séance demande ses cartes en QCM
 * (`mode=qcm`, le serveur tire) ; une carte en QCM se répond comme en saisie
 * (cocher, « Valider » corrige et retourne, « Suivante » envoie la note) ; le
 * corps dit « répondu en QCM » (Q4, le serveur en fait une demi-réussite) ;
 * une erreur prévue cochée affiche son message (Q5) ; une carte que le serveur
 * a laissée en saisie (Q2) se tape.
 */

import { describe, it, expect, vi, beforeAll, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import ReviewSession from '../ReviewSession.svelte';
import { studentCache } from '#lib/stores/studentDashboardCache.svelte.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { asChoiceInstance } from '#lib/questions/choice-from-errors.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// Constantes
const deck = { kind: 'deck', deckId: 'd1' } as const;
const SOUSTRAIT = 'Tu as soustrait au lieu d’additionner.';

// Functions
function respond(status: number, body: unknown) {
	return new Response(JSON.stringify(body), {
		status,
		headers: { 'Content-Type': 'application/json' }
	});
}

/** La question « 8 + 4 », telle que le serveur la tire : en QCM ou laissée en saisie */
function question(asChoice: boolean): QuestionInstance {
	const result = generateInstance(
		{
			id: 't1',
			title: 'Addition',
			status: 'published',
			variations: [
				{
					statement: templateMarkdown('Calcule $8+4=?$'),
					blanks: [
						{
							expectedAnswer: '12',
							expectedErrors: [
								{ answer: '4', message: SOUSTRAIT },
								{ answer: '32', message: 'Tu as multiplié.' }
							]
						}
					]
				}
			],
			grades: ['6'],
			level: 1
		} as unknown as QuestionTemplate,
		3
	);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	if (!asChoice) return result.instance;
	const instance = asChoiceInstance(result.instance, 3);
	if (!instance) throw new Error('restée en saisie');
	return instance;
}

function templateCard(n: number, instance: unknown) {
	return { cardId: `k${n}`, cardType: 'template', templateId: `t${n}`, instance };
}

/** Séance en QCM sur ces cartes ; renvoie les adresses lues et les corps envoyés */
async function open(cards: unknown[]) {
	const urls: string[] = [];
	const bodies: Record<string, unknown>[] = [];
	vi.stubGlobal(
		'fetch',
		vi.fn(async (url: string, init?: RequestInit) => {
			urls.push(url);
			if (url.startsWith('/api/srs/review/due')) return respond(200, { cards, skipped: 0 });
			if (url === '/api/srs/review/submit') {
				bodies.push(JSON.parse(String(init?.body)) as Record<string, unknown>);
				return respond(200, { success: true });
			}
			return respond(404, {});
		})
	);
	const result = await render(ReviewSession, { source: deck, answerMode: 'choice' });
	return { ...result, urls, bodies };
}

function radios(root: HTMLElement): HTMLButtonElement[] {
	return [...root.querySelectorAll<HTMLButtonElement>('.flip-card-front [role="radio"]')];
}

/** Coche le choix d'indice d'origine `choice` (0 = la bonne réponse) */
async function pick(container: HTMLElement, instance: QuestionInstance, choice: number) {
	await expect.poll(() => radios(container).length).toBe(3);
	const order = instance.blanks?.[0].choice?.order ?? [];
	radios(container)[order.indexOf(choice)].click();
}

beforeAll(async () => {
	await import('mathlive');
	await customElements.whenDefined('math-field');
});

afterEach(() => {
	vi.unstubAllGlobals();
	vi.restoreAllMocks();
	studentCache.hydrateBuddy(null);
});

describe('ReviewSession en QCM', () => {
	it('demande ses cartes en QCM (`mode=qcm`)', async () => {
		const { urls } = await open([templateCard(1, question(true))]);
		await expect.poll(() => urls.length).toBeGreaterThan(0);
		expect(urls[0]).toBe('/api/srs/review/due?deck_id=d1&mode=qcm');
	});

	it('bon choix : « Suivante » envoie Réussi (3), « répondu en QCM »', async () => {
		const instance = question(true);
		const { container, bodies } = await open([
			templateCard(1, instance),
			templateCard(2, question(true))
		]);
		await pick(container, instance, 0);
		await page.getByRole('button', { name: 'Valider' }).click();
		expect(bodies).toHaveLength(0);
		await page.getByRole('button', { name: 'Suivante' }).click();
		await expect.poll(() => bodies.length).toBe(1);
		expect(bodies[0]).toMatchObject({
			cardId: 'k1',
			grade: 3,
			answeredAsChoice: true,
			corrected: true
		});
	});

	it('erreur prévue cochée : son message, puis Pas réussi (1)', async () => {
		const instance = question(true);
		const { container, bodies } = await open([templateCard(1, instance)]);
		await pick(container, instance, 1);
		await page.getByRole('button', { name: 'Valider' }).click();
		await expect.poll(() => container.textContent ?? '').toContain(SOUSTRAIT);
		await page.getByRole('button', { name: 'Terminer' }).click();
		await expect.poll(() => bodies.length).toBe(1);
		expect(bodies[0]).toMatchObject({
			cardId: 'k1',
			grade: 1,
			answeredAsChoice: true,
			corrected: true
		});
	});

	it('Q2 : carte laissée en saisie par le serveur → à taper, sans « répondu en QCM »', async () => {
		const { container } = await open([templateCard(1, question(false))]);
		await expect.element(page.getByRole('button', { name: 'Valider' })).toBeVisible();
		await expect.poll(() => container.querySelector('.flip-card-front math-field')).toBeTruthy();
		expect(radios(container)).toHaveLength(0);
	});
});

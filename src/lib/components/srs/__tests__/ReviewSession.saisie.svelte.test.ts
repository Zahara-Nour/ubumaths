/**
 * Séance de révision en mode saisie (chantier `revision-saisie`)
 * ==============================================================
 *
 * L'élève tape sa réponse, « Valider » la corrige et retourne la carte,
 * « Suivante » envoie la note : juste → Réussi (3), fausse ou vide → Pas
 * réussi (1). Il ne se note plus lui-même. Carte de cours et carte personnelle :
 * rien à taper, elles restent en flash-card (retourner, puis se noter).
 */

import { describe, it, expect, vi, beforeAll, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import type { MathfieldElement } from 'mathlive';
import ReviewSession from '../ReviewSession.svelte';
import { studentCache } from '#lib/stores/studentDashboardCache.svelte.ts';
import { resolvedMarkdown } from '#lib/ubumark/index.ts';

// Constantes
const deck = { kind: 'deck', deckId: 'd1' } as const;

// Functions
function respond(status: number, body: unknown) {
	return new Response(JSON.stringify(body), {
		status,
		headers: { 'Content-Type': 'application/json' }
	});
}

function question(n: number) {
	return {
		templateId: `t${n}`,
		statement: resolvedMarkdown(`Question ${n} : $\\placeholder[0]{}$`),
		blanks: [{ expectedAnswer: '4', type: 'math' }],
		hint: `Indice ${n}`,
		grades: ['6'],
		level: 1,
		seed: 100 + n,
		generatedAt: new Date().toISOString(),
		correction: { steps: [resolvedMarkdown(`Correction ${n}`)] }
	};
}

function courseCard(n: number) {
	return {
		templateId: `t${n}`,
		statement: resolvedMarkdown(`Carte ${n}`),
		grades: ['6'],
		level: 1,
		seed: 100 + n,
		generatedAt: new Date().toISOString(),
		correction: { steps: [resolvedMarkdown(`Verso ${n}`)] },
		options: { courseCard: true }
	};
}

function templateCard(n: number, instance: unknown) {
	return { cardId: `k${n}`, cardType: 'template', templateId: `t${n}`, instance };
}

/** Séance sur ces cartes ; renvoie les corps envoyés à `submit` */
async function open(cards: unknown[]) {
	const bodies: Record<string, unknown>[] = [];
	vi.stubGlobal(
		'fetch',
		vi.fn(async (url: string, init?: RequestInit) => {
			if (url.startsWith('/api/srs/review/due')) return respond(200, { cards, skipped: 0 });
			if (url === '/api/srs/review/submit') {
				bodies.push(JSON.parse(String(init?.body)) as Record<string, unknown>);
				return respond(200, { success: true });
			}
			return respond(404, {});
		})
	);
	const result = await render(ReviewSession, { source: deck, answerMode: 'typing' });
	return { ...result, bodies };
}

/** Tape `keys` dans la première case de la carte affichée */
async function type(container: HTMLElement, keys: string) {
	await expect.poll(() => container.querySelector('.flip-card-front math-field')).toBeTruthy();
	const field = container.querySelector('.flip-card-front math-field') as MathfieldElement;
	await expect
		.poll(() => {
			field.focus();
			return document.activeElement === field;
		})
		.toBe(true);
	await userEvent.keyboard(keys);
	await expect.poll(() => field.getPromptValue('0')).not.toBe('');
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

describe('ReviewSession en saisie — une question à taper', () => {
	it('« Valider » au recto, ni « Voir la correction » ni « Réussi / Pas réussi »', async () => {
		await open([templateCard(1, question(1))]);
		await expect.element(page.getByRole('button', { name: 'Valider' })).toBeVisible();
		expect(page.getByRole('button', { name: 'Voir la correction' }).elements()).toHaveLength(0);
		expect(page.getByRole('button', { name: 'Réussi', exact: true }).elements()).toHaveLength(0);
	});

	it('réponse juste : « Suivante » envoie Réussi (3)', async () => {
		const { container, bodies } = await open([
			templateCard(1, question(1)),
			templateCard(2, question(2))
		]);
		await type(container, '4');
		await page.getByRole('button', { name: 'Valider' }).click();
		// Rien n'est envoyé avant « Suivante »
		expect(bodies).toHaveLength(0);
		expect(page.getByRole('button', { name: 'Réussi', exact: true }).elements()).toHaveLength(0);
		await page.getByRole('button', { name: 'Suivante' }).click();
		await expect.poll(() => bodies.length).toBe(1);
		expect(bodies[0]).toMatchObject({ cardId: 'k1', grade: 3, corrected: true });
		expect(bodies[0]).not.toHaveProperty('withHelp');
		// La carte suivante repart au recto, vide
		await expect.element(page.getByText('Question 2')).toBeVisible();
		await expect.element(page.getByRole('button', { name: 'Valider' })).toBeVisible();
	});

	it('réponse fausse : Pas réussi (1) ; dernière carte : « Terminer », puis le bilan', async () => {
		const { container, bodies } = await open([templateCard(1, question(1))]);
		await type(container, '7');
		await page.getByRole('button', { name: 'Valider' }).click();
		await page.getByRole('button', { name: 'Terminer' }).click();
		await expect.poll(() => bodies.length).toBe(1);
		expect(bodies[0]).toMatchObject({ cardId: 'k1', grade: 1 });
		await expect.poll(() => container.textContent).toContain('Session terminée');
	});

	it('« Valider » à vide : Pas réussi (1)', async () => {
		const { bodies } = await open([templateCard(1, question(1))]);
		await page.getByRole('button', { name: 'Valider' }).click();
		await page.getByRole('button', { name: 'Terminer' }).click();
		await expect.poll(() => bodies.length).toBe(1);
		expect(bodies[0]).toMatchObject({ grade: 1, corrected: true });
	});

	it('coup de pouce ouvert puis réponse juste : withHelp (demi-réussite côté serveur)', async () => {
		const { container, bodies } = await open([templateCard(1, question(1))]);
		await page.getByRole('button', { name: 'Coup de pouce' }).click();
		await expect.element(page.getByText('Indice 1')).toBeVisible();
		await type(container, '4');
		await page.getByRole('button', { name: 'Valider' }).click();
		await page.getByRole('button', { name: 'Terminer' }).click();
		await expect.poll(() => bodies.length).toBe(1);
		expect(bodies[0]).toMatchObject({ grade: 3, withHelp: true });
	});
});

describe('ReviewSession en saisie — rien à taper : flash-card', () => {
	it('carte de cours : retourner, puis « Réussi »', async () => {
		const { bodies } = await open([templateCard(1, courseCard(1))]);
		expect(page.getByRole('button', { name: 'Valider' }).elements()).toHaveLength(0);
		await page.getByRole('button', { name: 'Voir la correction' }).click();
		await page.getByRole('button', { name: 'Réussi', exact: true }).click();
		await expect.poll(() => bodies.length).toBe(1);
		expect(bodies[0]).toMatchObject({ cardId: 'k1', grade: 3 });
		// Jugée par l'élève : pas « corrigée »
		expect(bodies[0]).not.toHaveProperty('corrected');
	});

	it('carte personnelle : retourner, puis « Pas réussi »', async () => {
		const { bodies } = await open([
			{ cardId: 'k1', cardType: 'custom', frontContent: 'Recto', backContent: 'Verso' }
		]);
		await page.getByRole('button', { name: 'Voir la réponse' }).click();
		await page.getByRole('button', { name: 'Pas réussi' }).click();
		await expect.poll(() => bodies.length).toBe(1);
		expect(bodies[0]).toMatchObject({ cardId: 'k1', grade: 1 });
	});
});

describe('ReviewSession en saisie — clavier, enchaînement, erreur d’envoi', () => {
	it('après « Valider », le focus est sur « Suivante »', async () => {
		const { container } = await open([templateCard(1, question(1)), templateCard(2, question(2))]);
		await type(container, '4');
		await page.getByRole('button', { name: 'Valider' }).click();
		const next = page.getByRole('button', { name: 'Suivante' });
		await expect.element(next).toBeVisible();
		await expect.poll(() => document.activeElement === next.element()).toBe(true);
	});

	it('coup de pouce sur la 1re carte seulement ; puis une carte de cours en flash-card', async () => {
		const { container, bodies } = await open([
			templateCard(1, question(1)),
			templateCard(2, question(2)),
			templateCard(3, courseCard(3))
		]);
		await page.getByRole('button', { name: 'Coup de pouce' }).click();
		await type(container, '4');
		await page.getByRole('button', { name: 'Valider' }).click();
		await page.getByRole('button', { name: 'Suivante' }).click();
		await expect.poll(() => bodies.length).toBe(1);

		await type(container, '4');
		await page.getByRole('button', { name: 'Valider' }).click();
		await page.getByRole('button', { name: 'Suivante' }).click();
		await expect.poll(() => bodies.length).toBe(2);
		expect(bodies[0]).toMatchObject({ cardId: 'k1', grade: 3, withHelp: true });
		expect(bodies[1]).toMatchObject({ cardId: 'k2', grade: 3 });
		expect(bodies[1]).not.toHaveProperty('withHelp');

		await page.getByRole('button', { name: 'Voir la correction' }).click();
		await page.getByRole('button', { name: 'Pas réussi' }).click();
		await expect.poll(() => bodies.length).toBe(3);
		expect(bodies[2]).toMatchObject({ cardId: 'k3', grade: 1 });
	});

	it('envoi en échec puis réessayé : la carte compte une seule fois au bilan', async () => {
		let calls = 0;
		vi.stubGlobal(
			'fetch',
			vi.fn(async (url: string) => {
				if (url.startsWith('/api/srs/review/due'))
					return respond(200, { cards: [templateCard(1, question(1))], skipped: 0 });
				if (url === '/api/srs/review/submit') {
					calls += 1;
					return calls === 1 ? respond(500, { error: 'x' }) : respond(200, { success: true });
				}
				return respond(404, {});
			})
		);
		const { container } = await render(ReviewSession, { source: deck, answerMode: 'typing' });
		await type(container, '4');
		await page.getByRole('button', { name: 'Valider' }).click();
		await page.getByRole('button', { name: 'Terminer' }).click();
		await expect.poll(() => calls).toBe(1);
		await expect.element(page.getByRole('button', { name: 'Terminer' })).toBeEnabled();
		await page.getByRole('button', { name: 'Terminer' }).click();
		await expect.poll(() => container.textContent).toContain('Session terminée');
		const summary = container.textContent!.replace(/\s+/g, ' ');
		expect(summary).toContain('1 Cartes révisées 1 Réussies 0 Ratées');
	});
});

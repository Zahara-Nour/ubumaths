/**
 * « Retour en haut » de la Course aux nombres dans le calque plein écran de la page de
 * test (chantier `panier-test-ux`) : c'est le calque qui défile, plus la fenêtre. Le
 * bouton suit le défilement de son conteneur et le remonte.
 */
import { describe, it, expect, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import TestCourse from '../TestCourse.svelte';
import type { TestSession } from '#lib/types/test.ts';

function session(): TestSession {
	return {
		mode: 'course',
		items: [],
		instances: [],
		userAnswers: new Map(),
		startTime: Date.now(),
		timeLimit: 420,
		currentQuestionIndex: 0,
		isPaused: false
	};
}

describe('TestCourse — retour en haut dans un conteneur qui défile', () => {
	it('le bouton paraît quand le conteneur descend, et le remonte', async () => {
		// Calque comme `.series-fullscreen` : il défile, pas la fenêtre
		const calque = document.body.appendChild(document.createElement('div'));
		calque.style.cssText = 'position:fixed;inset:0;overflow-y:auto';
		await render(TestCourse, {
			target: calque,
			props: { session: session(), onComplete: vi.fn(), onBack: vi.fn() }
		});
		await page.getByRole('button', { name: "C'est parti !" }).click();
		const espace = calque.appendChild(document.createElement('div'));
		espace.style.height = '3000px';

		calque.scrollTop = 1000;
		calque.dispatchEvent(new Event('scroll'));
		await expect.element(page.getByRole('button', { name: 'Retour en haut' })).toBeVisible();

		await page.getByRole('button', { name: 'Retour en haut' }).click();
		await expect.poll(() => calque.scrollTop).toBe(0);
		calque.remove();
	});
});

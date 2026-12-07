/**
 * L1h (chantier lois-post-bac, phase 0 § 6h) dans l'historique de l'Atelier :
 * `.normale Y m s P(1 ⩽ Y ⩽ 2)`, puis le curseur de `m`. Le dessin suit et
 * dit « Avec m = … », la réponse de la ligne reste (Q-H-1) ; les poignées
 * restent où on les a mises ; « Écrire » écrit la probabilité de la loi du
 * moment (Q-H-2) ; une valeur interdite montre le refus à la place du dessin.
 *
 * Valeurs de référence : Φ(2,01) − Φ(1) = 0,136436 ; Φ(1,51) − Φ(0,5) = 0,243020.
 */

import { describe, it, expect, afterEach } from 'vitest';
import { mount, unmount, tick } from 'svelte';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { CalcDesk } from '#lib/atelier/desk.svelte.ts';
import CalculView from '../CalculView.svelte';

const LINE = '.normale Y m s P(1 ⩽ Y ⩽ 2)';

let monte: Record<string, unknown> | null = null;
let cible: HTMLDivElement | null = null;

afterEach(() => {
	if (monte !== null) unmount(monte);
	cible?.remove();
	monte = null;
	cible = null;
});

function afficher(...saisies: string[]): { racine: HTMLElement; desk: CalcDesk } {
	const desk = new CalcDesk(new Atelier());
	for (const saisie of saisies) desk.submit(saisie);
	cible = document.createElement('div');
	document.body.appendChild(cible);
	monte = mount(CalculView, { target: cible, props: { desk } });
	return { racine: cible, desk };
}

/** La ligne de l'historique qui porte le dessin de la loi */
function ligneDeLaLoi(racine: HTMLElement): HTMLElement {
	const ligne = [...racine.querySelectorAll('li')].find((li) => li.querySelector('svg') !== null);
	expect(ligne, 'ligne de la loi introuvable').toBeDefined();
	return ligne as HTMLElement;
}

function glisser(desk: CalcDesk, nom: string, valeur: number): void {
	expect(desk.atelier.slideTo(nom, valeur).ok).toBe(true);
	desk.atelier.endGesture();
}

async function appuyer(element: HTMLElement, key: string): Promise<void> {
	element.dispatchEvent(new KeyboardEvent('keydown', { key, bubbles: true, cancelable: true }));
	await tick();
}

function cliquer(element: HTMLElement): void {
	for (const type of ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click']) {
		element.dispatchEvent(new MouseEvent(type, { bubbles: true, cancelable: true }));
	}
}

describe('la loi suit le curseur de ses paramètres (L1h)', () => {
	it('le dessin dit « Avec m = 0,5 », la réponse de la ligne reste', async () => {
		const { racine, desk } = afficher('m = 0', 's = 1', LINE);
		const avant = ligneDeLaLoi(racine).textContent ?? '';
		expect(avant).toContain('Y suit N(0 ; 1)');
		expect(avant).not.toContain('Avec');
		glisser(desk, 'm', 0.5);
		await tick();
		const apres = ligneDeLaLoi(racine).textContent ?? '';
		expect(apres).toContain('Avec m = 0,5, s = 1 : Y suit N(0,5 ; 1)');
		expect(desk.entries.at(-1)!.text).toBe('Y suit N(0 ; 1)');
	});

	it('les poignées restent où on les a mises, « Écrire » lit la loi du moment', async () => {
		const { racine, desk } = afficher('m = 0', 's = 1', LINE);
		const haute = ligneDeLaLoi(racine).querySelector<HTMLInputElement>(
			'input[aria-label="Poignée de l’aire : borne droite"]'
		);
		expect(haute).not.toBeNull();
		await appuyer(haute!, 'ArrowRight');
		expect(ligneDeLaLoi(racine).textContent).toContain('P(1 ⩽ Y ⩽ 2,01) ≈ 0,136');
		glisser(desk, 'm', 0.5);
		await tick();
		expect(ligneDeLaLoi(racine).textContent).toContain('P(1 ⩽ Y ⩽ 2,01) ≈ 0,243');
		const ecrire = [...ligneDeLaLoi(racine).querySelectorAll('button')].find(
			(b) => b.textContent?.trim() === 'Écrire'
		);
		expect(ecrire, 'bouton « Écrire » introuvable').toBeDefined();
		cliquer(ecrire!);
		await tick();
		expect(desk.entries.at(-1)!.text).toBe('P(1 ⩽ Y ⩽ 2,01) ≈ 0,243');
	});

	it('la zone annoncée reste montée : vide, puis « Avec … », puis le refus', async () => {
		const { racine, desk } = afficher('m = 0', 's = 1', LINE);
		const zone = racine.querySelector('.suivi[aria-live="polite"]');
		expect(zone, 'zone annoncée absente avant le glissé').not.toBeNull();
		expect(zone!.textContent?.trim()).toBe('');
		glisser(desk, 'm', 0.5);
		await tick();
		expect(racine.querySelector('.suivi[aria-live="polite"]')).toBe(zone);
		expect(zone!.textContent).toContain('Avec m = 0,5, s = 1');
		glisser(desk, 's', 0);
		await tick();
		expect(racine.querySelector('.suivi[aria-live="polite"]')).toBe(zone);
		expect(zone!.classList.contains('refus')).toBe(true);
	});

	it('une valeur interdite : le refus à la place du dessin, puis le dessin revient', async () => {
		const { racine, desk } = afficher('m = 0', 's = 1', LINE);
		glisser(desk, 's', 0);
		await tick();
		const refus = racine.querySelector('.suivi.refus');
		expect(refus?.textContent?.trim()).toBe('σ est un nombre strictement positif');
		expect([...racine.querySelectorAll('li')].some((li) => li.querySelector('svg'))).toBe(false);
		glisser(desk, 's', 2);
		await tick();
		expect(racine.querySelector('.suivi.refus')).toBeNull();
		expect(ligneDeLaLoi(racine).textContent).toContain('Avec m = 0, s = 2 : Y suit N(0 ; 4)');
	});
});

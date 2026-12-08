/**
 * Le nuage aux points qu'on déplace, au clavier et avec ses deux boutons
 * (chantier lois-post-bac, L3f ; décidé le 2026-12-08 après L3e, et phase 0 du
 * lot 3 § 6, Q-L3-6) :
 * - un seul arrêt de Tab pour tous les points ; flèches pour déplacer ;
 *   Tab / Maj + Tab d'un point à l'autre ; Échap rend la main (le Tab suivant sort) ;
 * - la droite, G et r relus une demi-seconde après le dernier cran, pas à chaque cran ;
 * - « Carrés des écarts » et « Droite à la main » : les carrés, les poignées, les sommes.
 */

import { describe, it, expect, afterEach } from 'vitest';
import { mount, unmount, tick } from 'svelte';
import { userEvent } from 'vitest/browser';
import { scatterDragScene } from '#lib/atelier/scatter-drag.ts';
import type { ScatterScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import ScatterDragView from '../ScatterDragView.svelte';

// =============================================================================
// Helpers
// =============================================================================

const XS = ['1', '2', '3', '4', '5', '6', '7', '8'];
const YS = ['2', '4', '5', '7', '9', '10', '12', '15'];

let monte: Record<string, unknown> | null = null;
let cible: HTMLDivElement | null = null;

afterEach(() => {
	if (monte !== null) unmount(monte);
	cible?.remove();
	monte = null;
	cible = null;
});

function afficher(): { racine: HTMLElement; ecrites: string[]; apres: HTMLButtonElement } {
	const scene = scatterDragScene({ xs: XS, ys: YS, predictions: [] }, { x: 'L', y: 'M' });
	const ecrites: string[] = [];
	cible = document.createElement('div');
	document.body.appendChild(cible);
	monte = mount(ScatterDragView, {
		target: cible,
		props: { scene: scene as ScatterScene, write: (line: string) => ecrites.push(line) }
	});
	// Un bouton après le nuage : là où le Tab sort
	const apres = document.createElement('button');
	apres.textContent = 'après';
	cible.appendChild(apres);
	return { racine: cible, ecrites, apres };
}

/** L'unique arrêt de Tab des points */
function arret(racine: HTMLElement): HTMLElement {
	const arrets = [...racine.querySelectorAll<HTMLElement>('[data-nuage-points]')];
	expect(arrets).toHaveLength(1);
	return arrets[0];
}

function annonce(racine: HTMLElement): string {
	return racine.querySelector('[data-nuage-annonce]')?.textContent ?? '';
}

const attendre = (ms: number) => new Promise((resolve) => setTimeout(resolve, ms));

// =============================================================================
// Le clavier
// =============================================================================

describe('le clavier du nuage', () => {
	it('un seul arrêt de Tab pour les huit points', async () => {
		const { racine } = afficher();
		await tick();

		const tabulables = [...racine.querySelectorAll<HTMLElement>('button, [tabindex]')].filter(
			(el) => el.tabIndex >= 0 && el.closest('.nuage-glisse-points') !== null
		);

		expect(tabulables).toHaveLength(1);
		expect(arret(racine).getAttribute('aria-label')).toMatch(/^Point 1 : \(1 ; 2\)/);
	});

	it('flèches : le point bouge ; Tab, Maj + Tab : d’un point à l’autre, le focus reste', async () => {
		const { racine } = afficher();
		await tick();
		const el = arret(racine);
		el.focus();

		await userEvent.keyboard('{ArrowUp}');
		expect(el.getAttribute('aria-label')).toMatch(/^Point 1 : \(1 ; 3\)/);

		await userEvent.keyboard('{Tab}');
		expect(document.activeElement).toBe(el);
		expect(el.getAttribute('aria-label')).toMatch(/^Point 2 : \(2 ; 4\)/);

		await userEvent.keyboard('{Shift>}{Tab}{/Shift}');
		expect(el.getAttribute('aria-label')).toMatch(/^Point 1 : \(1 ; 3\)/);

		// Du premier, Maj + Tab va au dernier
		await userEvent.keyboard('{Shift>}{Tab}{/Shift}');
		expect(document.activeElement).toBe(el);
		expect(el.getAttribute('aria-label')).toMatch(/^Point 8 : \(8 ; 15\)/);
	});

	it('Échap rend la main : le Tab suivant sort du nuage, sans remonter à la page', async () => {
		const { racine, apres } = afficher();
		await tick();
		const el = arret(racine);
		let echapDehors = 0;
		const compter = (event: KeyboardEvent) => {
			if (event.key === 'Escape') echapDehors += 1;
		};
		document.addEventListener('keydown', compter);
		el.focus();

		await userEvent.keyboard('{Escape}');
		expect(echapDehors).toBe(0);
		expect(el.getAttribute('aria-label')).toMatch(/Flèches pour reprendre la main/);

		await userEvent.keyboard('{Tab}');
		document.removeEventListener('keydown', compter);
		expect(document.activeElement).not.toBe(el);
		void apres;
	});

	it('Échap une seconde fois, la main déjà rendue : il remonte (la console se ferme comme avant)', async () => {
		const { racine } = afficher();
		await tick();
		const el = arret(racine);
		let echapDehors = 0;
		const compter = (event: KeyboardEvent) => {
			if (event.key === 'Escape') echapDehors += 1;
		};
		document.addEventListener('keydown', compter);
		el.focus();

		await userEvent.keyboard('{Escape}{Escape}');
		document.removeEventListener('keydown', compter);

		expect(echapDehors).toBe(1);
	});

	it('après Échap, une flèche reprend la main', async () => {
		const { racine } = afficher();
		await tick();
		const el = arret(racine);
		el.focus();

		await userEvent.keyboard('{Escape}{ArrowUp}{Tab}');

		expect(document.activeElement).toBe(el);
		expect(el.getAttribute('aria-label')).toMatch(/^Point 2 : /);
	});

	it('la droite, G et r relus une demi-seconde après le dernier cran, pas à chaque cran', async () => {
		const { racine } = afficher();
		await tick();
		const el = arret(racine);
		el.focus();

		await userEvent.keyboard('{ArrowUp}{ArrowUp}{ArrowUp}');
		await attendre(150);
		expect(annonce(racine)).toBe('');

		await attendre(600);
		expect(annonce(racine)).toContain('Point 1 : (1 ; 5)');
		expect(annonce(racine)).toContain('Coefficient de corrélation');
	});

	it('le texte visible n’est pas une zone lue à chaque cran', async () => {
		const { racine } = afficher();
		await tick();

		const texte = racine.querySelector('.nuage-glisse-texte')!;

		expect(texte.getAttribute('aria-live')).toBeNull();
	});
});

// =============================================================================
// Les deux boutons
// =============================================================================

describe('« Carrés des écarts » et « Droite à la main »', () => {
	function bouton(racine: HTMLElement, nom: string): HTMLButtonElement {
		const trouve = [...racine.querySelectorAll('button')].find(
			(b) => b.textContent?.trim() === nom
		);
		expect(trouve, nom).toBeDefined();
		return trouve as HTMLButtonElement;
	}

	it('« Carrés des écarts » : huit carrés et leur somme ; un second clic les retire', async () => {
		const { racine } = afficher();
		await tick();
		const carres = bouton(racine, 'Carrés des écarts');
		expect(carres.getAttribute('aria-pressed')).toBe('false');

		carres.click();
		await tick();

		expect(carres.getAttribute('aria-pressed')).toBe('true');
		expect(racine.querySelectorAll('.stat-carre')).toHaveLength(8);
		expect(racine.textContent).toContain('Somme des carrés des écarts : S ≈ 1,619');

		carres.click();
		await tick();
		expect(racine.querySelectorAll('.stat-carre')).toHaveLength(0);
	});

	it('« Droite à la main » : la droite, deux poignées, les deux sommes ; ses poignées au Tab', async () => {
		const { racine } = afficher();
		await tick();

		bouton(racine, 'Droite à la main').click();
		await tick();

		expect(racine.querySelector('.stat-droite-main')).not.toBeNull();
		expect(racine.querySelectorAll('.stat-poignee-main')).toHaveLength(2);
		expect(racine.textContent).toContain('Somme des carrés, ta droite : S = 132');
		expect(racine.textContent).toContain('(la plus petite)');

		const el = arret(racine);
		el.focus();
		await userEvent.keyboard('{Shift>}{Tab}{/Shift}');
		expect(el.getAttribute('aria-label')).toMatch(/^Poignée 2 de ta droite : /);
		await userEvent.keyboard('{ArrowUp}');
		await tick();
		expect(racine.textContent).toMatch(/Ta droite : y = 0,\d+x \+ /);
	});

	it('la somme s’annonce une demi-seconde après le bouton pressé', async () => {
		const { racine } = afficher();
		await tick();

		bouton(racine, 'Carrés des écarts').click();
		await attendre(700);

		expect(annonce(racine)).toContain('Somme des carrés des écarts : S ≈ 1,619');
	});

	it('« Écrire » n’écrit que les points', async () => {
		const { racine, ecrites } = afficher();
		await tick();
		bouton(racine, 'Droite à la main').click();
		const el = arret(racine);
		el.focus();
		await userEvent.keyboard('{ArrowUp}');
		await tick();

		bouton(racine, 'Écrire').click();

		expect(ecrites).toEqual([
			'.ajustement 1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7 ; 8 : 3 ; 4 ; 5 ; 7 ; 9 ; 10 ; 12 ; 15'
		]);
	});
});

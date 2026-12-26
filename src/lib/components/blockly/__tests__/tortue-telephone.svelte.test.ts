import * as Blockly from 'blockly';
import { tick } from 'svelte';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { page } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';

import { PAUSE_DEPART_MS } from '#lib/shared/blockly/tortue/animation.ts';
import TortueBacASable from '../TortueBacASable.svelte';

// Sur téléphone (sous `lg`), un seul panneau à la fois : onglets « Blocs » / « Tortue ».
// Au-dessus, les deux panneaux côte à côte, sans onglets.

function panneauBlocs() {
	return page.getByRole('application', { name: 'Espace de travail Blockly', includeHidden: true });
}

function quadrillage() {
	return page.getByRole('img', { name: /Tracé de la tortue/, includeHidden: true });
}

/** Pose « avancer de 2 » dans l'espace de travail créé par le composant. */
async function poserAvancer(): Promise<void> {
	await expect.element(panneauBlocs()).toBeVisible();
	const espace = Blockly.getMainWorkspace();
	// Blockly annonce ses changements en différé, et chacun remet le tracé à zéro : on attend le
	// dernier (fin du chargement) avant de rendre la main
	const charge = new Promise<void>((resolve) => {
		espace.addChangeListener((event) => {
			if (event.type === Blockly.Events.FINISHED_LOADING) resolve();
		});
	});
	Blockly.serialization.workspaces.load(
		{
			blocks: {
				blocks: [
					{
						type: 'tortue_avancer',
						x: 10,
						y: 10,
						inputs: { VALEUR: { shadow: { type: 'math_number', fields: { NUM: 2 } } } }
					}
				]
			}
		},
		espace
	);
	await charge;
}

/**
 * Arrête l'horloge de l'animation : elle n'avance plus que par `vi.advanceTimersByTime`. Sans
 * cela, un clic lent (CI chargée) tombe après la pause de départ, et le test échoue (écart L243).
 */
function figerAnimation(): void {
	vi.useFakeTimers({ toFake: ['setTimeout', 'clearTimeout', 'setInterval', 'clearInterval'] });
}

afterEach(async () => {
	vi.useRealTimers();
	await page.viewport(1280, 900);
});

describe('La Tortue sur téléphone', () => {
	it('au départ : onglet Blocs, quadrillage masqué', async () => {
		await page.viewport(390, 844);
		await render(TortueBacASable);
		await expect
			.element(page.getByRole('tab', { name: 'Blocs' }))
			.toHaveAttribute('aria-selected', 'true');
		await expect.element(panneauBlocs()).toBeVisible();
		await expect.element(quadrillage()).not.toBeVisible();
	});

	it('onglet Tortue : le quadrillage remplace les blocs', async () => {
		await page.viewport(390, 844);
		await render(TortueBacASable);
		await page.getByRole('tab', { name: 'Tortue' }).click();
		await expect.element(quadrillage()).toBeVisible();
		await expect.element(panneauBlocs()).not.toBeVisible();
	});

	it('« Lancer » bascule sur l’onglet Tortue', async () => {
		await page.viewport(390, 844);
		await render(TortueBacASable);
		await page.getByRole('button', { name: 'Lancer' }).click();
		await expect
			.element(page.getByRole('tab', { name: 'Tortue' }))
			.toHaveAttribute('aria-selected', 'true');
		await expect.element(quadrillage()).toBeVisible();
	});

	it('retour aux blocs : l’espace de travail est toujours là', async () => {
		await page.viewport(390, 844);
		await render(TortueBacASable);
		await page.getByRole('tab', { name: 'Tortue' }).click();
		await page.getByRole('tab', { name: 'Blocs' }).click();
		await expect.element(panneauBlocs()).toBeVisible();
		await expect.element(page.getByText('Boucles', { exact: true })).toBeVisible();
	});
});

describe('Pause au départ', () => {
	it('après « Lancer », la tortue attend au départ avant le premier pas', async () => {
		await page.viewport(390, 844);
		await render(TortueBacASable);
		await poserAvancer();
		figerAnimation();
		await page.getByRole('button', { name: 'Lancer' }).click();
		await expect
			.element(quadrillage())
			.toHaveAttribute('aria-label', 'Tracé de la tortue : 0 segment');
		vi.advanceTimersByTime(PAUSE_DEPART_MS - 1);
		await tick();
		await expect
			.element(quadrillage())
			.toHaveAttribute('aria-label', 'Tracé de la tortue : 0 segment');
		vi.advanceTimersByTime(1);
		await expect
			.element(quadrillage())
			.toHaveAttribute('aria-label', 'Tracé de la tortue : 1 segment');
	});
});

describe('Tout de suite pendant la pause', () => {
	it('le tracé complet s’affiche sans attendre la fin de la pause', async () => {
		await page.viewport(390, 844);
		await render(TortueBacASable);
		await poserAvancer();
		figerAnimation();
		await page.getByRole('button', { name: 'Lancer' }).click();
		await page.getByRole('button', { name: 'Tout de suite' }).click();
		// L'horloge n'a pas avancé : le tracé ne vient que du bouton
		await expect
			.element(quadrillage())
			.toHaveAttribute('aria-label', 'Tracé de la tortue : 1 segment');
	});
});

describe('La Tortue sur ordinateur', () => {
	it('les deux panneaux côte à côte, sans onglets', async () => {
		await page.viewport(1280, 900);
		await render(TortueBacASable);
		await expect.element(panneauBlocs()).toBeVisible();
		await expect.element(quadrillage()).toBeVisible();
		await expect
			.element(page.getByRole('tab', { name: 'Blocs', includeHidden: true }))
			.not.toBeVisible();
	});
});

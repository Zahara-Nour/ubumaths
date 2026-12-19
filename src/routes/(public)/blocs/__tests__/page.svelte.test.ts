/**
 * Page « Blocs » (journal `blockly-playground`, étape 1 validée le 2026-12-09) : console, zone de
 * dessin seulement avec la tortue, erreur en français, dernier programme gardé dans le navigateur,
 * « Effacer tout ».
 *
 * Rendu dans <main> : décor réel de l'application (`app.css` y impose des règles).
 */
import * as Blockly from 'blockly';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { page } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';
import Page from '../+page.svelte';

// =============================================================================
// Outils
// =============================================================================

const CLE_SAUVEGARDE = 'chiphre:blocs:programme';

let mains: HTMLElement[] = [];
function mainElement(): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	return main;
}

beforeEach(() => localStorage.removeItem(CLE_SAUVEGARDE));
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
	localStorage.removeItem(CLE_SAUVEGARDE);
});

async function attendreBlocs(root: Element): Promise<void> {
	await expect
		.poll(() => root.querySelector('[aria-label="Espace de travail Blockly"] svg'), {
			timeout: 15_000
		})
		.not.toBeNull();
}

function poser(etat: object): void {
	Blockly.serialization.workspaces.load(etat, Blockly.getMainWorkspace());
}

const n = (NUM: number) => ({ shadow: { type: 'math_number', fields: { NUM } } });
const t = (TEXT: string) => ({ shadow: { type: 'text', fields: { TEXT } } });
const lire = (id: string) => ({ block: { type: 'variables_get', fields: { VAR: { id } } } });

/** Pour i de 1 à 3 : afficher i × 2 */
const TABLE_DE_2 = {
	variables: [{ name: 'i', id: 'vi' }],
	blocks: {
		blocks: [
			{
				type: 'controls_for',
				fields: { VAR: { id: 'vi' } },
				inputs: {
					FROM: n(1),
					TO: n(3),
					BY: n(1),
					DO: {
						block: {
							type: 'text_print',
							inputs: {
								TEXT: {
									block: {
										type: 'math_arithmetic',
										fields: { OP: 'MULTIPLY' },
										inputs: { A: lire('vi'), B: n(2) }
									}
								}
							}
						}
					}
				}
			}
		]
	}
};

const message = (root: Element) => root.querySelector('.blocs-message')?.textContent?.trim() ?? '';

const lignesConsole = (root: Element) =>
	[...root.querySelectorAll('.blocs-console li')].map((li) => li.textContent?.trim());

/** Zone de dessin, même dans un panneau masqué (fenêtre étroite : un panneau à la fois). */
const zoneDeDessin = (root: Element) =>
	root.querySelector('svg[role="img"][aria-label^="Tracé de la tortue"]');

async function lancer(root: Element): Promise<string> {
	await page.getByRole('button', { name: 'Lancer' }).click();
	await expect
		.poll(() => {
			const toutDeSuite = page.getByRole('button', { name: 'Tout de suite' }).query();
			if (toutDeSuite instanceof HTMLButtonElement && !toutDeSuite.disabled) toutDeSuite.click();
			return message(root);
		})
		.not.toBe('');
	return message(root);
}

// =============================================================================
// Tests
// =============================================================================

describe('page « Blocs »', () => {
	it('nominal : la console affiche, pas de zone de dessin, aperçu Python', async () => {
		const screen = await render(Page, { target: mainElement() });
		await attendreBlocs(screen.container);
		poser(TABLE_DE_2);
		expect(await lancer(screen.container)).toBe('Programme terminé.');
		expect(lignesConsole(screen.container)).toEqual(['2', '4', '6']);
		expect(zoneDeDessin(screen.container)).toBeNull();
		await page.getByText('Voir en Python').click();
		await expect.element(page.getByText(/for i in range\(1, 4\):/)).toBeVisible();
	});

	it('tortue : la zone de dessin apparaît et compte les segments', async () => {
		const screen = await render(Page, { target: mainElement() });
		await attendreBlocs(screen.container);
		poser({
			blocks: {
				blocks: [
					{
						type: 'controls_repeat_ext',
						inputs: {
							TIMES: n(4),
							DO: {
								block: {
									type: 'tortue_avancer',
									inputs: { VALEUR: n(2) },
									next: { block: { type: 'tortue_gauche', inputs: { ANGLE: n(90) } } }
								}
							}
						}
					}
				]
			}
		});
		await expect.poll(() => zoneDeDessin(screen.container)).not.toBeNull();
		expect(await lancer(screen.container)).toBe('Programme terminé : 4 segments tracés.');
	});

	it('erreur : variable sans valeur, message en français, bloc fautif surligné', async () => {
		const screen = await render(Page, { target: mainElement() });
		await attendreBlocs(screen.container);
		poser({
			variables: [{ name: 'x', id: 'vx' }],
			blocks: {
				blocks: [
					{
						type: 'text_print',
						inputs: {
							TEXT: {
								block: { type: 'variables_get', id: 'lecture-x', fields: { VAR: { id: 'vx' } } }
							}
						}
					}
				]
			}
		});
		expect(await lancer(screen.container)).toContain('La variable « x » n’a pas encore de valeur');
		const bloc = Blockly.getMainWorkspace().getBlockById('lecture-x') as Blockly.BlockSvg;
		expect(bloc.getSvgRoot().classList.contains('blocklyHighlighted')).toBe(true);
	});

	it('programme vide : « Ajoute des blocs »', async () => {
		const screen = await render(Page, { target: mainElement() });
		await attendreBlocs(screen.container);
		expect(await lancer(screen.container)).toContain('Ajoute des blocs');
	});

	it('programme gardé illisible (bloc inconnu) : oublié, page utilisable', async () => {
		localStorage.setItem(
			CLE_SAUVEGARDE,
			JSON.stringify({ blocks: { blocks: [{ type: 'bloc_inconnu' }] } })
		);
		const screen = await render(Page, { target: mainElement() });
		await attendreBlocs(screen.container);
		await expect
			.poll(() => localStorage.getItem(CLE_SAUVEGARDE) ?? '')
			.not.toContain('bloc_inconnu');
		expect(Blockly.getMainWorkspace().getAllBlocks(false)).toEqual([]);
		expect(await lancer(screen.container)).toContain('Ajoute des blocs');
	});

	it('le dernier programme est gardé dans le navigateur ; « Effacer tout » l’oublie', async () => {
		const premiere = await render(Page, { target: mainElement() });
		await attendreBlocs(premiere.container);
		poser({ blocks: { blocks: [{ type: 'text_print', inputs: { TEXT: t('gardé') } }] } });
		await expect.poll(() => localStorage.getItem(CLE_SAUVEGARDE) ?? '').toContain('gardé');
		await premiere.unmount();

		const seconde = await render(Page, { target: mainElement() });
		await attendreBlocs(seconde.container);
		expect(await lancer(seconde.container)).toBe('Programme terminé.');
		expect(lignesConsole(seconde.container)).toEqual(['gardé']);

		await page.getByRole('button', { name: 'Effacer tout' }).click();
		await expect.poll(() => Blockly.getMainWorkspace().getAllBlocks(false).length).toBe(0);
		await expect.poll(() => localStorage.getItem(CLE_SAUVEGARDE) ?? '').not.toContain('gardé');
	});
});

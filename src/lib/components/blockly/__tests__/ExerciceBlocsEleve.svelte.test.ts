/**
 * Page élève d'un exercice Blocs (journal `blockly-playground`, § 6, PR 2c) : consigne et
 * exigences, programme de départ (bloc figé marqué), « Lancer » avec les valeurs du cas visible
 * choisi, « Vérifier » (verdict par cas, cas caché sans valeurs), « Recommencer », programme
 * gardé par exercice.
 *
 * La vérification est celle du formulaire du prof (dans le navigateur) : même code que le serveur.
 */
import * as Blockly from 'blockly';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { page } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';

import type { ConfigurationExercice } from '#lib/shared/blockly/exercices/configuration.ts';
import { verifierExercice } from '#lib/shared/blockly/exercices/verification.ts';

import ExerciceBlocsEleve from '../ExerciceBlocsEleve.svelte';

// =============================================================================
// Outils
// =============================================================================

const CLE = 'chiphre:blocs:exercice:test';

const n = (NUM: number) => ({ shadow: { type: 'math_number', fields: { NUM } } });
const lire = (id: string) => ({ block: { type: 'variables_get', fields: { VAR: { id } } } });
const VARIABLES = [
	{ name: 'i', id: 'vi' },
	{ name: 'n', id: 'vn' }
];

/** Boucle figée « pour i de 1 à 3 » ; corps : afficher n × i (solution) ou rien (départ). */
function boucle(avecCorps: boolean) {
	return {
		variables: VARIABLES,
		blocks: {
			languageVersion: 0,
			blocks: [
				{
					type: 'controls_for',
					id: 'pour',
					x: 20,
					y: 20,
					deletable: false,
					movable: false,
					editable: false,
					fields: { VAR: { id: 'vi' } },
					inputs: {
						FROM: n(1),
						TO: n(3),
						BY: n(1),
						...(avecCorps
							? {
									DO: {
										block: {
											type: 'text_print',
											id: 'aff',
											inputs: {
												TEXT: {
													block: {
														type: 'math_arithmetic',
														fields: { OP: 'MULTIPLY' },
														inputs: { A: lire('vn'), B: lire('vi') }
													}
												}
											}
										}
									}
								}
							: {})
					}
				}
			]
		}
	};
}

const DEPART = boucle(false);
const SOLUTION = boucle(true);

const CONFIGURATION: ConfigurationExercice = {
	mode: 'solution',
	cas: [
		{ valeurs: { n: 4 }, cache: false },
		{ valeurs: { n: 9 }, cache: false },
		{ valeurs: { n: 7 }, cache: true }
	],
	exigences: { boucle: true, condition: false, fonction: false, blocsMax: 10, blocsInterdits: [] }
};

const CONFIGURATION_ELEVE = {
	mode: CONFIGURATION.mode,
	exigences: CONFIGURATION.exigences,
	casVisibles: [{ valeurs: { n: 4 } }, { valeurs: { n: 9 } }],
	casCaches: 1
};

let mains: HTMLElement[] = [];
function mainElement(): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	return main;
}

beforeEach(() => localStorage.removeItem(CLE));
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
	localStorage.removeItem(CLE);
});

async function afficher(autres: { bloque?: string | null } = {}) {
	const screen = await render(ExerciceBlocsEleve, {
		target: mainElement(),
		props: {
			...autres,
			consigne: 'Affiche n × 1, n × 2 et n × 3.',
			configuration: CONFIGURATION_ELEVE,
			depart: DEPART,
			cleSauvegarde: CLE,
			verifier: async (programme: Record<string, unknown>) =>
				verifierExercice(
					{ configuration: CONFIGURATION, depart: DEPART, solution: SOLUTION },
					programme
				)
		}
	});
	await expect
		.poll(() => screen.container.querySelector('.chiphre-bloc-fige'), {
			timeout: 15_000
		})
		.not.toBeNull();
	return screen;
}

const verdict = (root: Element) =>
	root.querySelector('.blocs-verdict')?.textContent?.replace(/\s+/g, ' ').trim() ?? '';

async function verifier(root: Element): Promise<string> {
	await page.getByRole('button', { name: 'Vérifier' }).click();
	await expect.poll(() => verdict(root)).not.toBe('');
	return verdict(root);
}

function poserSolution(): void {
	Blockly.getMainWorkspace().clear();
	Blockly.serialization.workspaces.load(SOLUTION, Blockly.getMainWorkspace());
}

// =============================================================================
// Tests
// =============================================================================

describe('page élève d’un exercice Blocs', () => {
	it('montre la consigne, les exigences et le nombre de cas, dont les cachés', async () => {
		const screen = await afficher();
		const texte = screen.container.textContent ?? '';
		expect(texte).toContain('Affiche n × 1, n × 2 et n × 3.');
		expect(texte).toContain('Utilise une boucle.');
		expect(texte).toContain('Au plus 10 blocs.');
		expect(texte).toContain('sur 3 cas, dont 1 caché');
	});

	it('départ seul : « Pas encore », attendu et obtenu d’un cas visible, rien d’un cas caché', async () => {
		const screen = await afficher();
		expect(await verifier(screen.container)).toBe('Pas encore : 0 cas réussi sur 3.');
		const cas = [...screen.container.querySelectorAll('li')].map((li) => li.textContent ?? '');
		const visible = cas.find((t) => t.includes('Cas 1 : n = 4'));
		expect(visible).toContain('Attendu');
		expect(visible).toContain('12');
		const cache = cas.find((t) => t.includes('Cas 3 (caché)'));
		expect(cache).toBeDefined();
		expect(cache).not.toContain('7');
		expect(cache).not.toContain('Attendu');
	});

	it('programme juste : tous les cas réussis ; il est gardé pour cet exercice', async () => {
		const screen = await afficher();
		poserSolution();
		expect(await verifier(screen.container)).toBe('Bravo : les 3 cas sont réussis !');
		await expect.poll(() => localStorage.getItem(CLE) ?? '').toContain('text_print');
	});

	it('reprend le programme gardé pour cet exercice, pas le départ', async () => {
		localStorage.setItem(CLE, JSON.stringify(SOLUTION));
		const screen = await afficher();
		expect(await verifier(screen.container)).toBe('Bravo : les 3 cas sont réussis !');
	});

	it('« Lancer » part des valeurs du cas visible choisi', async () => {
		const screen = await afficher();
		poserSolution();
		await page.getByRole('button', { name: 'Lancer' }).click();
		const lignes = () =>
			[...screen.container.querySelectorAll('.blocs-console li')].map((li) => li.textContent);
		await expect.poll(lignes).toEqual(['4', '8', '12']);
	});

	it('« Recommencer » remet le départ et efface le verdict', async () => {
		const screen = await afficher();
		poserSolution();
		await verifier(screen.container);
		await page.getByRole('button', { name: 'Recommencer' }).click();
		await expect.poll(() => verdict(screen.container)).toBe('');
		await expect
			.poll(() =>
				Blockly.getMainWorkspace()
					.getAllBlocks(false)
					.some((b) => b.type === 'text_print')
			)
			.toBe(false);
	});

	it('le bloc figé ne se supprime ni ne se déplace', async () => {
		await afficher();
		const pour = Blockly.getMainWorkspace().getBlockById('pour');
		expect(pour?.isDeletable()).toBe(false);
		expect(pour?.isMovable()).toBe(false);
	});

	it('essais épuisés : « Vérifier » grisé, le message dit pourquoi', async () => {
		const screen = await afficher({ bloque: 'Tu as utilisé tes 5 essais.' });
		await expect.element(page.getByRole('button', { name: 'Vérifier' })).toBeDisabled();
		expect(screen.container.textContent).toContain('Tu as utilisé tes 5 essais.');
	});

	it('« Reprendre ce programme » : l’essai revient dans l’éditeur', async () => {
		const screen = await afficher();
		const composant = screen.component as unknown as { reprendre: (p: unknown) => boolean };
		expect(composant.reprendre(SOLUTION)).toBe(true);
		expect(await verifier(screen.container)).toBe('Bravo : les 3 cas sont réussis !');
	});

	it('programme repris illisible : faux, le programme en cours reste', async () => {
		const screen = await afficher();
		poserSolution();
		const composant = screen.component as unknown as { reprendre: (p: unknown) => boolean };
		expect(composant.reprendre({ blocks: { blocks: [{ type: 'bloc_inconnu' }] } })).toBe(false);
		expect(await verifier(screen.container)).toBe('Bravo : les 3 cas sont réussis !');
	});
});

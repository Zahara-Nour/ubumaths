/**
 * « nombre aléatoire entre a et b » à l'écran (outil 125) : le champ « Essayer avec » disparaît
 * quand le programme tire au hasard sans nombre choisi ; le corrigé montre les résultats possibles
 * et leurs chances.
 *
 * Rendu dans <main> : décor réel de l'application (`app.css` y impose des règles).
 */
import * as Blockly from 'blockly';
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import CalculProgramme from '../CalculProgramme.svelte';
import CalculCorrige from '../CalculCorrige.svelte';
import { parseCalculContent } from '#lib/ubumark/parser/calcul-parser.ts';
import { texteVersEtatCalcul } from '#lib/shared/blockly/calcul/notation.ts';

let mains: HTMLElement[] = [];
function mainElement(): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	return main;
}
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

const DE = 'nombre aléatoire entre 1 et 6';
const SOMME = `afficher ${DE} + ${DE}`;
const node = (...lines: string[]) => parseCalculContent([...lines, 'niveau: 3e'].join('\n'));

function poser(texte: string): void {
	const lu = texteVersEtatCalcul(texte);
	if (!lu.ok) throw new Error(lu.message);
	Blockly.serialization.workspaces.load(lu.etat, Blockly.getMainWorkspace());
}

async function carte() {
	const recu: string[] = [];
	const screen = await render(CalculProgramme, {
		target: mainElement(),
		props: {
			node: node(`attendu: ${SOMME}`, 'case: 0'),
			answer: { value: '', isCorrect: null, disabled: false, onChange: (v: string) => recu.push(v) }
		}
	});
	await expect
		.poll(() => screen.container.querySelector('[aria-label="Espace de travail Blockly"] svg'), {
			timeout: 15_000
		})
		.not.toBeNull();
	return { screen, recu };
}

describe('écrire un programme qui tire au hasard', () => {
	it('réponse en texte ; « Essayer avec » caché sans nombre choisi, revenu avec lui', async () => {
		const { screen, recu } = await carte();
		const champ = page.getByLabelText('Essayer avec');
		await expect.element(champ).toBeVisible();
		poser(`afficher ${DE}`);
		await expect.poll(() => recu.at(-1)).toBe(`afficher ${DE}`);
		await expect.element(champ).not.toBeInTheDocument();
		await page.getByRole('button', { name: 'Lancer' }).click();
		await expect
			.poll(() => screen.container.querySelector('.calcul-sortie')?.textContent?.trim())
			.toMatch(/^Le programme affiche : [1-6]$/);
		poser(`afficher nombre + ${DE}`);
		await expect.element(champ).toBeVisible();
	});
});

describe('corrigé', () => {
	const cellules = (root: Element) =>
		[...root.querySelectorAll('tbody tr')].map((tr) =>
			[...tr.children].map((c) => c.textContent?.trim())
		);

	it('les résultats et leurs chances, ceux de l’élève et ceux qu’il fallait', async () => {
		const screen = await render(CalculCorrige, {
			target: mainElement(),
			props: {
				node: node(`attendu: ${SOMME}`),
				answer: 'afficher nombre aléatoire entre 1 et 12',
				correct: false
			}
		});
		// Sans nombre choisi : un seul tableau, sans parler du nombre
		expect(screen.container.querySelectorAll('table')).toHaveLength(1);
		expect(screen.container.textContent).not.toContain('Nombre choisi');
		const lignes = cellules(screen.container);
		expect(lignes).toHaveLength(12);
		expect(lignes[0]).toEqual(['1', '1 sur 12', 'jamais']);
		expect(lignes[6]).toEqual(['7', '1 sur 12', '6 sur 36']);
	});

	it('nombre de lancers choisi : un tableau par nombre d’essai faux', async () => {
		const screen = await render(CalculCorrige, {
			target: mainElement(),
			props: {
				node: node(
					`attendu: répéter nombre [ ajouter nombre aléatoire entre 0 et 1 à c ] ; afficher c`,
					'essais: 1 ; 2'
				),
				answer: 'afficher nombre aléatoire entre 0 et nombre',
				correct: false
			}
		});
		// Juste pour 1 ; faux pour 2 (1 sur 3 partout au lieu de 1, 2, 1 sur 4)
		expect(screen.container.querySelectorAll('table')).toHaveLength(1);
		expect(screen.container.textContent).toContain('Avec le nombre 2');
		expect(cellules(screen.container)).toEqual([
			['0', '1 sur 3', '1 sur 4'],
			['1', '1 sur 3', '2 sur 4'],
			['2', '1 sur 3', '1 sur 4']
		]);
	});

	it('beaucoup de résultats : le tableau est coupé et le dit', async () => {
		const screen = await render(CalculCorrige, {
			target: mainElement(),
			props: { node: node('attendu: afficher nombre aléatoire entre 1 et 100'), answer: null }
		});
		expect(cellules(screen.container).length).toBeLessThanOrEqual(20);
		expect(screen.container.textContent).toContain('autres résultats');
	});

	it('référence inconnue (évaluation notée) : rien d’inventé', async () => {
		const screen = await render(CalculCorrige, {
			target: mainElement(),
			props: { node: node('attendu: ?'), answer: `afficher ${DE}`, correct: false }
		});
		expect(screen.container.textContent).not.toContain('Il fallait');
		expect(cellules(screen.container)[0]).toEqual(['1', '1 sur 6']);
	});

	it('programme qui a trop de cas : le message, sans tableau faux', async () => {
		const screen = await render(CalculCorrige, {
			target: mainElement(),
			props: {
				node: node(`attendu: ${SOMME}`),
				answer: `répéter 100 [ afficher ${DE} ]`,
				correct: false
			}
		});
		expect(screen.container.textContent).toContain('trop de cas');
	});
});

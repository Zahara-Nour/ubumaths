/**
 * Robot à exécuter à l'écran (outil n° 104, `docs/wip/outil-robot-executer-progress.md`)
 *
 * Phase 0 validée le 2026-11-30 : le code en cartes qu'on ne touche pas, au-dessus du
 * quadrillage ; l'élève touche une case (une croix), une autre (la croix y passe), la même (la
 * croix s'en va) ; validé : le trajet, le robot sur son arrivée, la bonne case en vert, celle de
 * l'élève en rouge si elle est fausse ; cases colorées avec leur lettre.
 *
 * Rendu dans <main> : décor réel de l'application.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import RobotCode from '../RobotCode.svelte';
import RobotCorrige from '../RobotCorrige.svelte';
import { parseRobotContent } from '#lib/ubumark/parser/robot-parser.ts';
import { expectedRobotAnswer, ROBOT_PASSE_SANS_ARRET } from '#lib/ubumark/utils/robot-answer.ts';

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

const SOURCE = [
	'quadrillage: 6 x 5',
	'codage: avance-pivote',
	'départ: 1, 1, droite',
	'executer: avance de 3, pivote à gauche, avance de 2',
	'couleurs: rouge 4, 3 ; bleu 2, 2',
	'case: 0'
].join('\n');

const node = () => parseRobotContent(SOURCE);
const expected = () => {
	const spec = node().spec;
	if (spec === null) throw new Error('bloc en erreur');
	return expectedRobotAnswer(spec);
};

function caseDeReponse(valeur = '', isCorrect: boolean | null = null) {
	const recu: string[] = [];
	return {
		recu,
		answer: { value: valeur, isCorrect, disabled: false, onChange: (v: string) => recu.push(v) }
	};
}

const caseDuQuadrillage = (nom: string) => page.getByRole('button', { name: nom, exact: true });

describe('robot à exécuter : le geste', () => {
	it('le code en cartes, qu’on ne touche pas', async () => {
		const { answer } = caseDeReponse();
		await render(RobotCode, { target: mainElement(), props: { node: node(), answer } });
		const code = page.getByRole('list', { name: 'Code du robot' });
		await expect.element(code).toBeVisible();
		await expect.element(code.getByText('avance de 3')).toBeVisible();
		await expect.element(code.getByText('pivote à gauche')).toBeVisible();
		expect(code.element().querySelectorAll('button')).toHaveLength(0);
		// Aucune carte à ajouter
		await expect.element(page.getByText('Mon code')).not.toBeInTheDocument();
	});

	it('toucher une case la donne ; une autre : la croix y passe ; la même : la croix s’en va', async () => {
		const { answer, recu } = caseDeReponse();
		const props = $state({ node: node(), answer });
		await render(RobotCode, { target: mainElement(), props });
		await caseDuQuadrillage('colonne 4, ligne 3, rouge').click();
		expect(recu.at(-1)).toBe('4,3');
		props.answer = { ...answer, value: '4,3' };
		await expect
			.element(caseDuQuadrillage('colonne 4, ligne 3, rouge'))
			.toHaveAttribute('aria-pressed', 'true');
		await caseDuQuadrillage('colonne 5, ligne 1').click();
		expect(recu.at(-1)).toBe('5,1');
		props.answer = { ...answer, value: '5,1' };
		await caseDuQuadrillage('colonne 5, ligne 1').click();
		expect(recu.at(-1)).toBe('');
	});

	it('clavier : une seule case dans l’ordre de tabulation, les flèches passent d’une case à l’autre, Entrée la touche', async () => {
		const { answer, recu } = caseDeReponse();
		await render(RobotCode, { target: mainElement(), props: { node: node(), answer } });
		const cases = document.querySelectorAll('[data-robot-case]');
		expect(cases).toHaveLength(30);
		expect([...cases].filter((c) => c.getAttribute('tabindex') === '0')).toHaveLength(1);
		(document.querySelector('[data-robot-case][tabindex="0"]') as SVGElement).focus();
		// Départ : le robot (1, 1) ; → puis ↑ : (2, 2)
		await userEvent.keyboard('{ArrowRight}{ArrowUp}');
		expect(document.activeElement?.getAttribute('aria-label')).toBe('colonne 2, ligne 2, bleu');
		await userEvent.keyboard('{Enter}');
		expect(recu.at(-1)).toBe('2,2');
	});

	it('cases colorées : leur lettre écrite dedans', async () => {
		await render(RobotCode, { target: mainElement(), props: { node: node() } });
		const lettres = [...document.querySelectorAll('.robot-lettre')].map((t) => t.textContent);
		expect(lettres.sort()).toEqual(['B', 'R']);
	});

	it('sans case de question (aperçu) : le geste reste libre', async () => {
		await render(RobotCode, { target: mainElement(), props: { node: node() } });
		await caseDuQuadrillage('colonne 5, ligne 1').click();
		await expect
			.element(caseDuQuadrillage('colonne 5, ligne 1'))
			.toHaveAttribute('aria-pressed', 'true');
	});
});

describe('robot à exécuter : après la validation', () => {
	it('faux : plus de case à toucher, la bonne case en vert, celle de l’élève en rouge, le trajet', async () => {
		const { answer } = caseDeReponse('4,1', false);
		await render(RobotCode, {
			target: mainElement(),
			props: { node: node(), answer, expected: expected() }
		});
		expect(document.querySelectorAll('[data-robot-case][role="button"]')).toHaveLength(0);
		expect(document.querySelector('.robot-arrivee-bord')).not.toBeNull();
		expect(document.querySelector('.robot-marque-faux')).not.toBeNull();
		expect(document.querySelector('.robot-chemin')).not.toBeNull();
		// La case d'arrivée garde sa couleur (« note la couleur »), son bord vert la dit
		expect(document.querySelector('[data-robot-case="4,3"]')?.classList).toContain('robot-rouge');
	});

	it('juste : la case de l’élève en vert, sans croix rouge', async () => {
		const { answer } = caseDeReponse('4,3', true);
		await render(RobotCode, {
			target: mainElement(),
			props: { node: node(), answer, expected: expected() }
		});
		expect(document.querySelector('.robot-arrivee-bord')).not.toBeNull();
		expect(document.querySelector('.robot-marque-faux')).toBeNull();
	});
});

describe('robot à exécuter : le corrigé', () => {
	it('copie corrigée : la case de l’élève, pourquoi c’est faux, la bonne case', async () => {
		await render(RobotCorrige, {
			target: mainElement(),
			props: { node: node(), answer: '4,1', correct: false, expected: expected() }
		});
		await expect.element(page.getByText(ROBOT_PASSE_SANS_ARRET)).toBeVisible();
		expect(document.querySelector('.robot-arrivee-bord')).not.toBeNull();
		expect(document.querySelector('.robot-marque-faux')).not.toBeNull();
		await expect.element(page.getByText('Code du robot', { exact: false })).toBeVisible();
	});

	it('sans réponse : le trajet et la bonne case', async () => {
		await render(RobotCorrige, {
			target: mainElement(),
			props: { node: node(), answer: null, expected: expected() }
		});
		expect(document.querySelector('.robot-arrivee-bord')).not.toBeNull();
		expect(document.querySelector('.robot-chemin')).not.toBeNull();
		expect(document.querySelector('.robot-marque-faux')).toBeNull();
	});
});

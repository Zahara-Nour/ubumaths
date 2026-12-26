/**
 * K2 du chantier calculatrice : le clavier virtuel (décisions 27 à 29, 31).
 * Pavé fixe de 4 × 6, bloc de 12 touches propre au préréglage, « Outils »
 * par familles ; ni appui long ni touche « 2nde » (K2-E1).
 */

import { describe, expect, it } from 'vitest';
import {
	appBlock,
	fixedPad,
	isRepeatedRefusal,
	toolFamilies,
	type CalculatorKey
} from '../keyboard';
import { PRESETS } from '../presets';
import type { CalculsLine } from '../storage';

const labels = (keys: readonly CalculatorKey[]) => keys.map((key) => key.label);

describe('le pavé fixe (décision 27)', () => {
	it('K2-N1 : 4 rangées de 6, ↵ sur deux colonnes, à la même place dans les deux préréglages', () => {
		for (const preset of PRESETS) {
			const pad = fixedPad(preset);
			const columns = pad.reduce((sum, key) => sum + (key.wide ? 2 : 1), 0);
			expect(columns).toBe(24);
			expect(labels(pad)).toEqual([
				'7',
				'8',
				'9',
				'(',
				')',
				'⌫',
				'4',
				'5',
				'6',
				'×',
				'÷',
				'▢/▢',
				'1',
				'2',
				'3',
				'+',
				'−',
				// La touche de l'application : seule à changer (décision 27, K6)
				preset === 'college' ? '÷ reste' : 'x',
				'0',
				',',
				'×10ⁿ',
				'Ans',
				'↵'
			]);
		}
	});

	it('une seule touche « − » (décision 12), ↵ calcule (décision 28)', () => {
		const pad = fixedPad('lycee');
		expect(
			pad.filter((key) => key.action.kind === 'insert' && key.action.latex === '-')
		).toHaveLength(1);
		expect(pad.find((key) => key.label === '↵')?.action).toEqual({ kind: 'submit' });
		expect(pad.find((key) => key.label === '⌫')?.action).toEqual({
			kind: 'command',
			command: 'deleteBackward'
		});
	});

	it('Ans s’écrit droit, comme un mot (pas le produit A·n·s)', () => {
		expect(fixedPad('college').find((key) => key.label === 'Ans')?.action).toEqual({
			kind: 'insert',
			latex: '\\mathrm{Ans}'
		});
	});
});

describe('le bloc de l’application (décisions 27 et 31)', () => {
	it('lycée : les 12 touches de la maquette C, « Outils » en dernier', () => {
		expect(labels(appBlock('lycee'))).toEqual([
			'√▢',
			'x²',
			'▢^▢',
			'|x|',
			'π',
			'e',
			'sin',
			'cos',
			'tan',
			'ln',
			'eˣ',
			'Outils'
		]);
	});

	it('collège : réciproques dans le bloc, ni ln, ni e, ni |x|', () => {
		expect(labels(appBlock('college'))).toEqual([
			'√▢',
			'x²',
			'x³',
			'▢^▢',
			'π',
			'Outils',
			'cos',
			'sin',
			'tan',
			'cos⁻¹',
			'sin⁻¹',
			'tan⁻¹'
		]);
	});

	it('K2-N3 : chaque touche (sauf Outils) dit ce qu’on tape au clavier pour l’obtenir', () => {
		for (const preset of PRESETS) {
			for (const key of appBlock(preset)) {
				if (key.action.kind === 'tools') expect(key.shortcut).toBeUndefined();
				else expect(key.shortcut, key.label).toMatch(/^\S+$/);
			}
		}
		const sqrt = appBlock('lycee').find((key) => key.label === '√▢');
		expect(sqrt?.shortcut).toBe('sqrt');
	});

	it('une fonction pose ses parenthèses, le curseur dedans', () => {
		expect(appBlock('lycee').find((key) => key.label === 'cos')?.action).toEqual({
			kind: 'insert',
			latex: '\\cos\\left(#0\\right)'
		});
		expect(appBlock('college').find((key) => key.label === 'tan⁻¹')?.action).toEqual({
			kind: 'insert',
			latex: '\\arctan\\left(#0\\right)'
		});
	});
});

describe('« Outils » (décision 29)', () => {
	it('lycée : six familles, dans l’ordre de la maquette, Probabilités comprise (Q-K12-3)', () => {
		const families = toolFamilies('lycee', ['factoriser', 'dériver', 'aide']);
		expect(families.map((family) => family.title)).toEqual([
			'Commandes',
			'Comparer',
			'Trigonométrie',
			'Puissances et racines',
			'Probabilités',
			'Lettres'
		]);
		expect(labels(families[0].keys)).toEqual(['factoriser', 'dériver', 'aide']);
		expect(labels(families[1].keys)).toEqual(['=', '≠', '<', '≤', '>', '≥']);
		expect(labels(families[2].keys)).toEqual(['sin⁻¹', 'cos⁻¹', 'tan⁻¹', '°']);
		expect(labels(families[3].keys)).toEqual(['x³', 'x⁻¹', 'ⁿ√▢']);
		expect(labels(families[4].keys)).toEqual(['n!', 'k parmi n']);
		expect(families[4].keys.map((key) => key.action)).toEqual([
			{ kind: 'insert', latex: '!' },
			{ kind: 'insert', latex: '\\binom{#?}{#?}' }
		]);
	});

	it('avec les lois (binomiale acceptée) : la touche « ~ » pour X ~ B(10 ; 0,5) (outil 117)', () => {
		const families = toolFamilies('lycee', ['binomiale', 'aide']);
		const probabilities = families.find((family) => family.title === 'Probabilités');
		expect(labels(probabilities?.keys ?? [])).toEqual(['n!', 'k parmi n', '~']);
		expect(probabilities?.keys[2].action).toEqual({ kind: 'insert', latex: '\\sim' });
	});

	it('collège : pas de famille Probabilités (décision 11)', () => {
		const titles = toolFamilies('college', ['aide']).map((family) => family.title);
		expect(titles).not.toContain('Probabilités');
	});

	it('collège : les réciproques sont déjà dans le bloc, pas de racine n-ième (refusée)', () => {
		const families = toolFamilies('college', ['factoriser', 'aide']);
		const byTitle = new Map(families.map((family) => [family.title, labels(family.keys)]));
		expect(byTitle.get('Trigonométrie')).toEqual(['°']);
		expect(byTitle.get('Puissances et racines')).toEqual(['x⁻¹']);
	});

	it('une commande insère son modèle à trous (décision 21)', () => {
		const [commands] = toolFamilies('lycee', ['dériver']);
		expect(commands.keys[0].action).toEqual({ kind: 'template', french: 'dériver' });
	});

	it('K2-E1 : aucune touche cachée — ni appui long, ni « 2nde », ni « shift »', () => {
		for (const preset of PRESETS) {
			const all = [
				...fixedPad(preset),
				...appBlock(preset),
				...toolFamilies(preset, ['aide']).flatMap((family) => family.keys)
			];
			for (const key of all) {
				expect(Object.keys(key).sort()).toEqual(
					expect.arrayContaining(['action', 'label', 'name'])
				);
				expect(key).not.toHaveProperty('variants');
				expect(key.label.toLowerCase()).not.toMatch(/2nde|2nd|shift/);
			}
		}
	});

	it('chaque touche a un nom pour le lecteur d’écran', () => {
		for (const preset of PRESETS) {
			for (const key of [...fixedPad(preset), ...appBlock(preset)]) {
				expect(key.name.length, key.label).toBeGreaterThan(0);
			}
		}
		expect(fixedPad('lycee').find((key) => key.label === '⌫')?.name).toBe('Effacer');
	});
});

describe('Entrée répétée sur une ligne refusée (revue de Q11)', () => {
	const refused: CalculsLine = {
		input: '+3',
		outcome: { kind: 'refusal', message: 'Rien avant l’opération.' }
	};

	it('la même ligne refusée juste au-dessus : on ne l’ajoute pas une seconde fois', () => {
		expect(isRepeatedRefusal([refused], refused)).toBe(true);
	});

	it('une autre ligne, ou une réponse, s’ajoute', () => {
		expect(isRepeatedRefusal([], refused)).toBe(false);
		expect(isRepeatedRefusal([refused], { ...refused, input: '+4' })).toBe(false);
		const answered: CalculsLine = { input: '+3', outcome: { kind: 'answer', relation: '=' } };
		expect(isRepeatedRefusal([answered], refused)).toBe(false);
		expect(isRepeatedRefusal([refused], answered)).toBe(false);
	});
});

describe('K9a — le bloc de Résoudre (Q-K9-5)', () => {
	it('les signes, puis ce qu’on résout ; le reste dans « Outils »', () => {
		expect(appBlock('lycee', 'resoudre').map((key) => key.label)).toEqual([
			'=',
			'<',
			'>',
			'≤',
			'≥',
			'√▢',
			'x²',
			'ln',
			'eˣ',
			'cos',
			'π',
			'Outils'
		]);
		const [solving] = toolFamilies('lycee', ['aide'], 'resoudre');
		expect(solving.title).toBe('Résoudre');
		expect(solving.keys.map((key) => key.label)).toEqual(['sin', 'tan', '|x|', 'e', '▢^▢']);
		expect(toolFamilies('lycee', ['aide']).map((family) => family.title)).not.toContain('Résoudre');
	});
});

describe('K10a — le bloc de Suites (Q-K10-8)', () => {
	it('les termes, « avec », puis ce qu’écrit une relation ; n au pavé fixe', () => {
		expect(appBlock('lycee', 'suites').map((key) => key.label)).toEqual([
			'u(n)',
			'v(n)',
			'w(n)',
			'avec',
			'√▢',
			'x²',
			'▢^▢',
			'ln',
			'eˣ',
			'π',
			'<',
			'Outils'
		]);
		expect(appBlock('lycee', 'suites')[0].action).toEqual({
			kind: 'insert',
			latex: 'u\\left(n\\right)'
		});
		const appKey = fixedPad('lycee', 'suites').find((key) => key.accent === true);
		expect(appKey?.label).toBe('n');
		expect(appKey?.action).toEqual({ kind: 'insert', latex: 'n' });
	});
});

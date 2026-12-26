/**
 * K0 du chantier calculatrice (`docs/archive/wip/calculatrice-progress.md`, phase 0
 * validée le 2026-12-02) : ce que le registre rend de plus pour la calculatrice,
 * sans rien changer pour l'Atelier, `pnpm math` ni le corpus.
 *
 * - K0-N1 : la valeur approchée à pleine précision (`fullDecimal`), 15 chiffres
 *   significatifs, à côté de `decimal` (4 décimales, inchangé) ;
 * - K0-N2, N3 : le contexte de calcul en degrés (`angleUnit: 'deg'`) ;
 * - K0-L1 à L3, E1 : sans unité, en radians, et pour les commandes, rien ne change.
 */

import { describe, it, expect } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import type { CalculationContext } from '../../core/calculation-context';
import { parse } from '../../core/pipeline';
import type { MathNode } from '../../../types';

function ast(text: string): MathNode {
	const read = parse(text).ast;
	if (read === undefined) throw new Error(`illisible : ${text}`);
	return read;
}

function context(angleUnit?: 'deg' | 'rad'): CalculationContext {
	return {
		values: new Map([['a', ast('60')]]),
		functions: {},
		names: new Map([['a', 'value']]),
		...(angleUnit !== undefined && { angleUnit }),
		fullPrecision: true
	};
}

function typed(line: string, angleUnit?: 'deg' | 'rad') {
	return new WebReplEngine().executeTyped(line, context(angleUnit));
}

describe('K0-N1 — la valeur approchée à pleine précision', () => {
	it('√34 : 15 chiffres significatifs, arrondie', () => {
		const result = typed('√34');
		expect(result.fullDecimal).toBe('5{,}83095189484530');
		expect(result.fullDecimalExact).toBe(false);
		// `decimal` ne bouge pas
		expect(result.decimal).toBe('5{,}8310');
		expect(result.decimalExact).toBe(false);
	});

	it('1/4 : exacte, sans zéros inutiles', () => {
		const result = typed('1/4');
		expect(result.fullDecimal).toBe('0{,}25');
		expect(result.fullDecimalExact).toBe(true);
	});

	it('1/3 : 15 chiffres, arrondie', () => {
		const result = typed('1/3');
		expect(result.fullDecimal).toBe('0{,}333333333333333');
		expect(result.fullDecimalExact).toBe(false);
	});

	it('2/3 : arrondie au plus proche', () => {
		expect(typed('-2/3').fullDecimal).toBe('-0{,}666666666666667');
	});

	it('2^40 : un entier exact, écrit en entier', () => {
		const result = typed('2^40');
		expect(result.fullDecimal).toBe('1099511627776');
		expect(result.fullDecimalExact).toBe(true);
	});

	it('2^64 : notation scientifique, mantisse de 15 chiffres lue sur l’entier exact', () => {
		const result = typed('2^64');
		expect(result.fullDecimal).toBe('1{,}84467440737096 \\times 10^{19}');
		expect(result.fullDecimalExact).toBe(false);
	});

	it('0,3^1000 : mantisse de 15 chiffres × 10⁻⁵²³, sur la fraction exacte', () => {
		const result = typed('0,3^1000');
		expect(result.fullDecimal).toMatch(/^1\{,\}32207\d{9} \\times 10\^\{-523\}$/);
		expect(result.fullDecimalExact).toBe(false);
		expect(result.decimal).toBe('1{,}3221 \\times 10^{-523}');
	});

	it('1/7000000 : très petit, notation scientifique', () => {
		expect(typed('1/7000000').fullDecimal).toBe('1{,}42857142857143 \\times 10^{-7}');
	});

	it('une fonction transcendante passe par son flottant : e^1', () => {
		expect(typed('e^1').fullDecimal).toBe('2{,}71828182845905');
	});

	it('une grandeur porte aussi sa pleine précision', () => {
		const result = typed('2*5[km]/3');
		expect(result.decimal).toBe('3{,}3333~\\unit{km}');
		expect(result.fullDecimal).toBe('3{,}33333333333333~\\unit{km}');
		expect(result.fullDecimalExact).toBe(false);
	});

	it('par `execute`, au point', () => {
		const result = new WebReplEngine().execute('1/8', context());
		expect(result.fullDecimal).toBe('0.125');
		expect(result.fullDecimalExact).toBe(true);
	});

	it('pas de valeur approchée pour une expression littérale', () => {
		expect(typed('x+1').fullDecimal).toBeUndefined();
	});
});

describe('K0-N2 — sin, cos, tan en degrés', () => {
	it('cos(60) → 1/2', () => {
		const result = typed('cos(60)', 'deg');
		expect(result.answer).toBe('\\dfrac{1}{2}');
		expect(result.decimal).toBe('0{,}5');
	});

	it('sin(30) + 1 → 3/2', () => {
		expect(typed('sin(30) + 1', 'deg').answer).toBe('\\dfrac{3}{2}');
	});

	it('tan(45) → 1', () => {
		expect(typed('tan(45)', 'deg').answer).toBe('1');
	});

	it('cos(1) → cos 1°, valeur approchée', () => {
		const result = typed('cos(1)', 'deg');
		expect(result.fullDecimal).toBe('0{,}999847695156391');
		expect(result.fullDecimalExact).toBe(false);
	});

	it('une valeur du contexte se lit en degrés : cos(a), a = 60', () => {
		expect(typed('cos(a)', 'deg').answer).toBe('\\dfrac{1}{2}');
	});

	it('en LaTeX : \\cos\\left(60\\right)', () => {
		expect(typed('\\cos\\left(60\\right)', 'deg').answer).toBe('\\dfrac{1}{2}');
	});

	it('cos(60°) inchangé', () => {
		expect(typed('cos(60°)', 'deg')).toEqual(typed('cos(60°)'));
	});

	it('K0-E1 : tan(90) répond comme tan(90°) aujourd’hui', () => {
		const deg = typed('tan(90)', 'deg');
		const today = typed('tan(90°)');
		expect(deg.answer).toBe(today.answer);
		expect(deg.decimal).toBe(today.decimal);
		expect(deg.success).toBe(today.success);
	});
});

describe('K0-N3 — les réciproques répondent en degrés, sans °', () => {
	it('arccos(1/2) → 60', () => {
		const result = typed('arccos(1/2)', 'deg');
		expect(result.answer).toBe('60');
		expect(result.fullDecimal).toBe('60');
	});

	it('arctan(1) → 45', () => {
		expect(typed('arctan(1)', 'deg').answer).toBe('45');
	});

	it('arcsin(1) → 90, aussi écrit sin^{-1}', () => {
		expect(typed('arcsin(1)', 'deg').answer).toBe('90');
		expect(typed('\\sin^{-1}\\left(1\\right)', 'deg').answer).toBe('90');
	});

	it('arccos(0,6) ≈ 53,13010…', () => {
		const result = typed('arccos(0,6)', 'deg');
		expect(result.decimal).toBe('53{,}1301');
		expect(result.fullDecimal).toBe('53{,}1301023541560');
		expect(result.fullDecimalExact).toBe(false);
		expect(result.answer).not.toContain('°');
	});
});

describe('K0-L1, L2 — sans unité ou en radians, rien ne change', () => {
	it('cos(60) reste en radians sans angleUnit', () => {
		const result = typed('cos(60)');
		expect(result.answer).toBe('\\cos\\left( 60 \\right)');
		expect(result.decimal).toBe('-0{,}9524');
	});

	it('cos(60) reste en radians en rad', () => {
		expect(typed('cos(60)', 'rad').answer).toBe('\\cos\\left( 60 \\right)');
		expect(typed('arccos(1/2)', 'rad').answer).toBe('\\dfrac{\\pi}{3}');
	});

	it('en radians, cos(60°) reste en degrés', () => {
		expect(typed('cos(60°)', 'rad').answer).toBe('\\dfrac{1}{2}');
	});

	it('decimal reste à 4 décimales', () => {
		expect(typed('1/3', 'rad').decimal).toBe('0{,}3333');
		expect(typed('1/3').decimal).toBe('0{,}3333');
	});

	it('une lettre libre n’est pas un angle : cos(x) reste cos(x)', () => {
		expect(typed('cos(x)', 'deg').answer).toBe(typed('cos(x)').answer);
	});
});

describe('K0-L3 — les commandes ne lisent pas encore l’unité', () => {
	it('.simplify cos(60) reste en radians', () => {
		expect(typed('.simplify cos(60)', 'deg').answer).toBe(typed('.simplify cos(60)').answer);
	});

	it('.solve cos(x) = 1/2 répond comme sans unité', () => {
		expect(typed('.solve cos(x) = 1/2', 'deg').answer).toBe(typed('.solve cos(x) = 1/2').answer);
	});
});

describe('revue de K0 — aucun chiffre rendu n’est faux', () => {
	// Valeurs de référence calculées à haute précision ; un chiffre rendu doit en être un préfixe
	// (arrondi compris), quitte à en rendre moins de 15
	const cases: ReadonlyArray<readonly [string, string, number]> = [
		// [ligne, valeur juste (chiffres significatifs, sans virgule), exposant décimal]
		['e^100', '26881171418161354484', 43],
		['e^50', '51847055285870724641', 21],
		['e^20', '48516519540979027797', 8],
		['\\pi^30', '82128933040274958159', 14],
		['1.0000001^1000000', '11051709125497934166', 0]
	];

	/** La valeur juste arrondie à `count` chiffres significatifs. */
	function roundedTruth(truth: string, count: number): string {
		const head = BigInt(truth.slice(0, count));
		const next = Number(truth[count]);
		return (next >= 5 ? head + 1n : head).toString();
	}

	for (const [line, truth, exponent] of cases) {
		it(`${line} : les chiffres rendus sont justes`, () => {
			const result = new WebReplEngine().execute(line, context());
			const full = result.fullDecimal;
			expect(full).toBeDefined();
			expect(result.fullDecimalExact).toBe(false);
			const match = /^(\d+)(?:\.(\d+))?(?: \\times 10\^\{(-?\d+)\})?$/.exec(full ?? '');
			expect(match).not.toBeNull();
			const [, units, decimals = '', power] = match ?? [];
			const digits = `${units}${decimals}`.replace(/^0+/, '');
			// L'exposant de la première décimale significative
			const shownExponent = power === undefined ? units.length - 1 : Number(power);
			expect(shownExponent).toBe(exponent);
			expect(digits.length).toBeGreaterThanOrEqual(6);
			expect(digits).toBe(roundedTruth(truth, digits.length));
		});
	}

	it('une valeur mal conditionnée garde ses 15 chiffres sûrs : tan(1,5707963)', () => {
		const result = typed('tan(1,5707963)');
		// La vraie valeur : 37320539,5867… (le flottant de 1,5707963 faussait déjà le 9ᵉ chiffre ;
		// l'encadrement garanti les donne tous, PR 2 de `ecarts-mathast-refus-valeurs`)
		const full = result.fullDecimal ?? '';
		const digits = full.split(' ')[0].replace(/\D/g, '');
		expect(digits).toBe(roundedTruth('37320539586716541320', 15));
		expect(result.fullDecimalExact).toBe(false);
	});

	it('un calcul exact garde ses 15 chiffres : 0,3^1000, 2^64', () => {
		expect(typed('2^64').fullDecimal).toBe('1{,}84467440737096 \\times 10^{19}');
		expect(typed('1/3').fullDecimal).toBe('0{,}333333333333333');
	});
});

describe('revue de K0 — imbrications en degrés', () => {
	it('cos(arccos(1/2)) → 1/2', () => {
		expect(typed('cos(arccos(1/2))', 'deg').answer).toBe('\\dfrac{1}{2}');
	});

	it('sin(arcsin(0,3)) → 0,3, comme en radians', () => {
		const result = typed('sin(arcsin(0,3))', 'deg');
		expect(result.success).toBe(true);
		expect(result.answer).toBe(typed('sin(arcsin(0,3))').answer);
		expect(result.fullDecimal).toMatch(/^0\{,\}30*$/);
	});

	it('tan(arctan(2)) → 2, comme en radians (le moteur ne simplifie pas tan(arctan(2)))', () => {
		const result = typed('tan(arctan(2))', 'deg');
		expect(result.success).toBe(true);
		expect(result.answer).toBe(typed('tan(arctan(2))').answer);
		expect(result.fullDecimal).toMatch(/^2(?:\{,\}0+)?$/);
	});

	it('arccos(cos(60)) → 60, arcsin(sin(30)) → 30, sans unité', () => {
		expect(typed('arccos(cos(60))', 'deg').answer).toBe('60');
		expect(typed('arcsin(sin(30))', 'deg').answer).toBe('30');
	});

	it('cos(1) et tan(90) répondent comme cos(1°) et tan(90°)', () => {
		for (const [bare, measured] of [
			['cos(1)', 'cos(1°)'],
			['tan(90)', 'tan(90°)']
		]) {
			const deg = typed(bare, 'deg');
			const today = typed(measured);
			expect(deg.answer).toBe(today.answer);
			expect(deg.decimal).toBe(today.decimal);
		}
	});
});

describe('revue de K0 — cot, sec, csc en degrés', () => {
	it('cot(45) → 1, sec(60) → 2, csc(30) → 2', () => {
		// Le moteur calcule sec(π/3) par son flottant : 2, ou 2,000… arrondi
		for (const [line, value] of [
			['cot(45)', '1'],
			['sec(60)', '2'],
			['csc(30)', '2']
		]) {
			expect(typed(line, 'deg').fullDecimal).toMatch(new RegExp(`^${value}(?:\\{,\\}0+)?$`));
		}
	});

	it('en radians, cot(45) reste en radians', () => {
		expect(typed('cot(45)', 'rad').answer).toBe(typed('cot(45)').answer);
		expect(typed('cot(45)').decimal).toBe('0{,}6174');
	});
});

describe('seconde revue de K0 — sur demande, et honnête', () => {
	it('sans le drapeau fullPrecision, pas de fullDecimal (l’Atelier ne paie rien)', () => {
		const engine = new WebReplEngine();
		expect(engine.execute('\\sqrt{34}').fullDecimal).toBeUndefined();
		const bare = engine.executeTyped('√34', { values: new Map(), functions: {}, names: new Map() });
		expect(bare.fullDecimal).toBeUndefined();
		expect(bare.fullDecimalExact).toBeUndefined();
		expect(bare.decimal).toBe('5{,}8310');
		const quantity = engine.executeTyped('2*5[km]/3', {
			values: new Map(),
			functions: {},
			names: new Map()
		});
		expect(quantity.fullDecimal).toBeUndefined();
		expect(quantity.decimal).toBe('3{,}3333~\\unit{km}');
	});

	it('cos(10^30) : l’encadrement réduit l’argument avec un π assez long (bc : −0,99593…)', () => {
		// Avant l'encadrement garanti : pas de champ (le premier ordre ne valait plus)
		expect(typed('cos(10^30)').fullDecimal).toBe('-0{,}995931194405396');
		// 10³⁰ degrés = 280° modulo 360 : cos 80° (bc : 0,17364817766693…)
		expect(typed('cos(10^30)', 'deg').fullDecimal).toBe('0{,}173648177666930');
	});

	it('une fonction d’arrondi d’un argument flottant : tranchée par l’encadrement', () => {
		// Avant : pas de champ (le flottant pouvait se tromper d'entier, V173)
		expect(typed('floor(1-π·10^(-20))').fullDecimal).toBe('0');
		expect(typed('floor(e^40)').fullDecimal).toBe('2{,}35385266837020 \\times 10^{17}');
		expect(typed('round(√2)').fullDecimal).toBe('1');
	});

	it('une fonction d’arrondi d’un rationnel reste exacte : floor(7/2) → 3', () => {
		const result = typed('floor(7/2)');
		expect(result.fullDecimal).toBe('3');
		expect(result.fullDecimalExact).toBe(true);
	});

	it('16 termes flottants : le champ est là (plafond de sources relevé)', () => {
		const terms = Array.from({ length: 16 }, (_, k) => `sin(${k + 1})·e^(${k + 1}/7)`).join(' + ');
		expect(typed(terms).fullDecimal).toBeDefined();
	});
});

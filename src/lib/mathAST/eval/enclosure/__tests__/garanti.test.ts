/**
 * La valeur garantie (PR 2 de `ecarts-mathast-refus-valeurs`, V170 à V173) : l'encadrement de π,
 * e, des racines et des fonctions de la calculatrice contient TOUJOURS la vraie valeur, et se
 * resserre assez pour la donner au dernier chiffre.
 *
 * Références : calculées par `bc -l` (scale=70), un calcul indépendant ; 60 décimales et plus
 * (50 pour sin(10²²), la réduction de l'argument en coûte 22 à `bc`).
 */

import { describe, it, expect } from 'vitest';
import { parseCustom } from '#lib/mathAST/parser/custom/index.ts';
import { compare, guaranteed, isPoint, toFraction, type Enclosure } from '../index';

// =============================================================================
// Fonctions
// =============================================================================

/** L'encadrement d'une saisie, resserré sous 10⁻⁶⁰ en largeur. */
function boxOf(input: string): Enclosure {
	const narrow = (box: Enclosure): Enclosure | null => {
		const lo = toFraction(box.lo);
		const hi = toFraction(box.hi);
		// (hi − lo) × 10⁶⁰ < 1
		const gap = (hi.n * lo.d - lo.n * hi.d) * 10n ** 60n;
		return gap < lo.d * hi.d ? box : null;
	};
	const result = guaranteed(parseCustom(input), narrow);
	if (result.status !== 'decided') throw new Error(`${input} : ${result.status}`);
	return result.value;
}

/** La référence décimale écrite contient-elle, à 10⁻⁶⁰ près, une valeur de l'encadrement ? */
function contains(box: Enclosure, reference: string): boolean {
	const negative = reference.startsWith('-');
	const [whole, decimals = ''] = reference.replace('-', '').split('.');
	const d = 10n ** BigInt(decimals.length);
	const n = BigInt(whole + decimals) * (negative ? -1n : 1n);
	const lo = toFraction(box.lo);
	const hi = toFraction(box.hi);
	const slack = d / 10n ** 60n || 1n;
	// lo ⩽ référence + marge et référence − marge ⩽ hi
	return lo.n * d <= (n + slack) * lo.d && (n - slack) * hi.d <= hi.n * d;
}

// =============================================================================
// Constantes
// =============================================================================

const REFERENCES: readonly (readonly [string, string])[] = [
	['π', '3.14159265358979323846264338327950288419716939937510582097494459'],
	['e', '2.71828182845904523536028747135266249775724709369995957496696763'],
	['ln(2)', '0.693147180559945309417232121458176568075500134360255254120680009'],
	['ln(10)', '2.30258509299404568401799145468436420760110148862877297603332790'],
	['sqrt(2)', '1.41421356237309504880168872420969807856967187537694807317667974'],
	['cbrt(2)', '1.25992104989487316476721060727822835057025146470150798008197511'],
	['sin(1)', '0.841470984807896506652502321630298999622563060798371065672751709'],
	['cos(1)', '0.540302305868139717400936607442976603732310420617922227670097255'],
	['tan(1)', '1.55740772465490223050697480745836017308725077238152003838394661'],
	['arctan(1)', '0.785398163397448309615660845819875721049292349843776455243736148'],
	['arcsin(1/2)', '0.523598775598298873077107230546583814032861566562517636829157433'],
	['arccos(1/2)', '1.04719755119659774615421446109316762806572313312503527365831487'],
	['sinh(1)', '1.17520119364380145688238185059560081515571798133409587022956541'],
	['cosh(1)', '1.54308063481524377847790562075706168260152911236586370473740222'],
	['tanh(1)', '0.761594155955764888119458282604793590412768597257936551596810500'],
	['e^(-1)', '0.367879441171442321595523770161460867445811131031767834507836801'],
	['2^(1/2)', '1.41421356237309504880168872420969807856967187537694807317667974'],
	['log(2)', '0.301029995663981195213738894724493026768189881462108541310427461'],
	['sin(10^22)', '-0.85220084976718880177270589375302936826176215041004'],
	['e^40', '235385266837019985.407899910749034804508871617254555467236651'],
	// ln sous 1 : un terme de série négatif ne doit pas boucler (décalage vers −∞)
	['ln(0.9)', '-0.105360515657826301227500980839312798306120372983274072563939233'],
	['ln(0.8)', '-0.223143551314209755766295090309834503374601085548007213671287872'],
	['ln(1-10^(-12))', '-0.00000000000100000000000050000000000033333333333358333333333353333']
];

// =============================================================================
// Tests
// =============================================================================

describe('l’encadrement contient la vraie valeur, à 10⁻⁶⁰ près', () => {
	for (const [input, reference] of REFERENCES) {
		it(input, () => {
			expect(contains(boxOf(input), reference)).toBe(true);
		});
	}
});

describe('une valeur exacte reste un point', () => {
	for (const input of ['sqrt(16)', 'cbrt(-27)', '4^(1/2)', 'floor(e^40)', 'abs(-3)']) {
		it(input, () => {
			const result = guaranteed(parseCustom(input), (box) => (isPoint(box) ? box : null));
			expect(result.status).toBe('decided');
		});
	}
});

describe('un encadrement qui ne se tranche pas', () => {
	it('une partie entière pile sur un entier non reconnu : indécise', () => {
		// 4 cos(π/5) − √5 vaut exactement 1 ; l'encadrement reste à cheval sur 1
		const result = guaranteed(parseCustom('floor(4*cos(π/5)-sqrt(5))'), () => 0);
		expect(result.status).toBe('undecided');
		expect(result.status === 'undecided' && result.reason).toBe('integer');
	});

	it('une valeur nulle non reconnue reste autour de 0', () => {
		const result = guaranteed(parseCustom('cos(π/5)-(1+sqrt(5))/4'), () => null);
		expect(result.status).toBe('undecided');
		const box = result.status === 'undecided' ? result.enclosure : null;
		expect(box !== null && compare(box.lo, box.hi) < 0).toBe(true);
	});

	it('une variable : pas d’encadrement', () => {
		expect(guaranteed(parseCustom('x+1'), () => 0).status).toBe('unsupported');
	});

	it('ln d’un négatif : hors du domaine, pas d’encadrement', () => {
		expect(guaranteed(parseCustom('ln(-2)'), () => 0).status).toBe('unsupported');
	});
});

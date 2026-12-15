/**
 * PR C10c du chantier `registre-reference` : la grille demande sa valeur au
 * registre. Elle lit sa formule, remplace les cases, les plages, les appels et
 * les objets, puis le registre calcule par la même fonction que la ligne tapée
 * dans Calcul (Q-C10c-1 (a)) ; la grille garde ses fonctions et son affichage.
 *
 * Décisions de David du 2026-12-04 (« je valide », Q-C10c-1 à 5 (a)). Écart V196.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import type { CellValue } from '../formula';

// =============================================================================
// Outils
// =============================================================================

/** Un Atelier avec f, a, une suite récurrente u, et les cases données (colonne D et après). */
function withCells(cells: Record<string, string>): Atelier {
	const atelier = new Atelier();
	const session = { atelier, engine: new WebReplEngine() };
	runInput(session, 'f(x) = x^2-4x+1');
	runInput(session, 'a = 2');
	runInput(session, 'u(n+1) = 2u(n)+1');
	runInput(session, 'u(0) = 1');
	atelier.editCells(
		Object.entries(cells).map(([address, text]) => ({
			column: address.charCodeAt(0) - 65,
			row: Number(address.slice(1)),
			text
		}))
	);
	return atelier;
}

/** La valeur de la case D1 pour la formule donnée. */
function cell(formula: string): CellValue {
	return withCells({ D1: formula }).cellValue(3, 1);
}

function numberCell(formula: string): Extract<CellValue, { kind: 'number' }> {
	const v = cell(formula);
	if (v.kind !== 'number') throw new Error(`pas un nombre : ${JSON.stringify(v)}`);
	return v;
}

function message(formula: string): string {
	const v = cell(formula);
	return v.kind === 'error' ? v.message : `(${v.kind})`;
}

// =============================================================================
// C10c-N1 : la valeur du registre
// =============================================================================

describe('C10c-N1 : les angles en degrés, exacts comme dans Calcul', () => {
	it('=sin(30°) : 0,5, exacte (1/2)', () => {
		const v = numberCell('=sin(30°)');
		expect(v.exact).toBe(true);
		expect(v.shown).toBe('0,5');
		expect(v.exactLatex).toBe('\\frac{1}{2}');
	});

	it('=cos(60°) : 0,5, exacte', () => {
		const v = numberCell('=cos(60°)');
		expect(v.exact).toBe(true);
		expect(v.shown).toBe('0,5');
	});

	it('=tan(45°) : 1, exacte', () => {
		const v = numberCell('=tan(45°)');
		expect(v.exact).toBe(true);
		expect(v.shown).toBe('1');
		expect(v.shownExact).toBe(true);
	});

	it('=sin(45°) : ≈ 0,7071, valeur exacte √2/2', () => {
		const v = numberCell('=sin(45°)');
		expect(v.exact).toBe(true);
		expect(v.shown).toBe('≈ 0,7071');
		expect(v.exactLatex).toBe('\\frac{\\sqrt{2}}{2}');
	});
});

describe('C10c-N2 : termes de suite et écritures exactes', () => {
	it('=u(3) : 15, exact', () => {
		const v = numberCell('=u(3)');
		expect(v.exact).toBe(true);
		expect(v.shown).toBe('15');
	});

	it('=u(10) : 2047, exact', () => {
		const v = numberCell('=u(10)');
		expect(v.exact).toBe(true);
		expect(v.shown).toBe('2047');
	});

	it('=(1+sqrt(5))/2 : valeur exacte (1 + √5)/2', () => {
		const v = numberCell('=(1+sqrt(5))/2');
		expect(v.exact).toBe(true);
		expect(v.exactLatex).toContain('\\sqrt{5}');
		expect(v.value).toBeCloseTo(1.618034);
	});

	it('une case citée suit : =u(3)+1 en D2 vaut 16, exact', () => {
		const v = withCells({ D1: '=u(3)', D2: '=D1+1' }).cellValue(3, 2);
		expect(v.kind).toBe('number');
		if (v.kind === 'number') {
			expect(v.exact).toBe(true);
			expect(v.shown).toBe('16');
		}
	});
});

// =============================================================================
// Q-C10c-4 : un très grand nombre s'écrit comme dans Calcul
// =============================================================================

describe('Q-C10c-4 : un très grand nombre', () => {
	it('=2^100 : ≈ 1,2677 × 10^30, l’entier sous la barre', () => {
		const v = numberCell('=2^100');
		expect(v.exact).toBe(true);
		expect(v.shown).toBe('≈ 1,2677 × 10^30');
		expect(v.exactLatex).toBe('1267650600228229401496703205376');
	});

	it('=100! : ≈ 9,3326 × 10^157', () => {
		const v = numberCell('=100!');
		expect(v.exact).toBe(true);
		expect(v.shown).toBe('≈ 9,3326 × 10^157');
	});

	it('=10^20 : 1 × 10^20, sans ≈ (la valeur est juste)', () => {
		const v = numberCell('=10^20');
		expect(v.exact).toBe(true);
		expect(v.shown).toBe('1 × 10^20');
	});
});

// =============================================================================
// Q-C10c-3 : une cellule calcule sans unités
// =============================================================================

describe('Q-C10c-3 : une unité tapée dans une formule', () => {
	const PHRASE = (unit: string) =>
		`Une cellule calcule sans unités : écris le nombre seul, et l’unité (${unit}) dans le titre de la colonne.`;

	it('=5 km + 300 m', () => {
		expect(message('=5 km + 300 m')).toBe(PHRASE('km'));
	});

	it('=3 m * 2', () => {
		expect(message('=3 m * 2')).toBe(PHRASE('m'));
	});

	it('un nom inconnu sans unité garde sa phrase : =b+1', () => {
		expect(message('=b+1')).toBe(
			'b n’est pas défini dans l’atelier : crée-le dans Mes objets (b = 2).'
		);
	});
});

// =============================================================================
// C10c-E1 : les refus du registre (V192, Q-C10c-2)
// =============================================================================

describe('C10c-E1 : les refus sont ceux du registre', () => {
	it('=ln(0)', () => {
		expect(message('=ln(0)')).toBe(
			'Le logarithme n’est défini que pour un nombre strictement positif.'
		);
	});

	it('=sqrt(-1)', () => {
		expect(message('=sqrt(-1)')).toBe('Le résultat n’est pas un nombre réel.');
	});

	it('=arcsin(2)', () => {
		expect(message('=arcsin(2)')).toBe('arcsin n’est défini que pour un nombre entre -1 et 1.');
	});

	it('=1/0', () => {
		expect(message('=1/0')).toBe('Division par zéro.');
	});
});

describe('V214 : un morceau hors du domaine refuse toute la case', () => {
	// Avant : 0, le calcul exact simplifiait d'abord (phase 0 de David, 2026-12-06)
	it.each([
		['=0*ln(0)', 'Le logarithme n’est défini que pour un nombre strictement positif.'],
		['=ln(-1)*0', 'Le logarithme n’est défini que pour un nombre strictement positif.'],
		['=arcsin(2)*0', 'arcsin n’est défini que pour un nombre entre -1 et 1.']
	])('%s', (formula, expected) => {
		expect(message(formula)).toBe(expected);
	});
});

// =============================================================================
// C10c-N3 : ce que la grille garde
// =============================================================================

describe('C10c-N3 : la grille garde sa lecture, ses fonctions et son affichage', () => {
	it('=2/4 : 0,5 (un décimal fini s’écrit en décimal)', () => {
		expect(numberCell('=2/4').shown).toBe('0,5');
	});

	it('=1/1024 : 0,0009765625, le décimal fini de la grille (pas l’arrondi)', () => {
		expect(numberCell('=1/1024').shown).toBe('0,0009765625');
	});

	it('=1/3 : 1/3', () => {
		expect(numberCell('=1/3').shown).toBe('1/3');
	});

	it('=1e-7 : la grille lit l’écriture scientifique', () => {
		expect(numberCell('=1e-7').value).toBeCloseTo(1e-7, 12);
	});

	it('=ARRONDI(1/3;2) : 0,33', () => {
		expect(numberCell('=ARRONDI(1/3;2)').shown).toBe('0,33');
	});

	it('=60° : 60°', () => {
		expect(numberCell('=60°').shown).toBe('60°');
	});

	it('=f(2) et =f(sqrt(2))', () => {
		expect(numberCell('=f(2)').shown).toBe('-3');
		const v = numberCell('=f(sqrt(2))');
		expect(v.exact).toBe(true);
		expect(v.latex).toBe('3 - 4 \\sqrt{2}');
	});

	it('C10c-L1 : =sqrt(8) en D1, =D1^2 en D2 vaut 8, exact', () => {
		const v = withCells({ D1: '=sqrt(8)', D2: '=D1^2' }).cellValue(3, 2);
		expect(v.kind).toBe('number');
		if (v.kind === 'number') {
			expect(v.exact).toBe(true);
			expect(v.shown).toBe('8');
		}
	});
});

// =============================================================================
// Revue de C10c (Opus) : les retours
// =============================================================================

describe('Revue de C10c : le rang d’une suite pris dans une case', () => {
	function rankCell(rank: string, formula: string): CellValue {
		return withCells({ D1: rank, D2: formula }).cellValue(3, 2);
	}

	it('D1 = 3, =u(D1) : 15', () => {
		const v = rankCell('3', '=u(D1)');
		expect(v.kind === 'number' && v.shown).toBe('15');
	});

	it('D1 = 3, =u(D1+1) : 31', () => {
		const v = rankCell('3', '=u(D1+1)');
		expect(v.kind === 'number' && v.shown).toBe('31');
	});

	it('D1 = 0, =u(D1) : 1', () => {
		const v = rankCell('0', '=u(D1)');
		expect(v.kind === 'number' && v.shown).toBe('1');
	});

	it('D1 = =1+2, =u(D1) : 15', () => {
		const v = rankCell('=1+2', '=u(D1)');
		expect(v.kind === 'number' && v.shown).toBe('15');
	});

	it('D1 = 2,5 : le rang reste refusé', () => {
		const v = rankCell('2,5', '=u(D1)');
		expect(v.kind).toBe('error');
	});
});

describe('Revue de C10c : les très grands nombres, comme dans Calcul', () => {
	it('=1000! : ≈ 4,0239 × 10^2567, trop grand pour la grille', () => {
		expect(message('=1000!')).toBe(
			'Le résultat est trop grand pour être calculé par la grille (≈ 4,0239 × 10^2567).'
		);
	});

	it('=2^3000 : ≈ 1,2302 × 10^903, trop grand pour la grille', () => {
		expect(message('=2^3000')).toBe(
			'Le résultat est trop grand pour être calculé par la grille (≈ 1,2302 × 10^903).'
		);
	});

	it('=(1+1/10000)^10000 : ≈ 2,7181, la valeur approchée du registre', () => {
		const v = numberCell('=(1+1/10000)^10000');
		expect(v.exact).toBe(false);
		expect(v.shown).toBe('≈ 2,7181');
		expect(v.value).toBeCloseTo(2.7181, 4);
	});

	it('=100000! : une phrase en français', () => {
		expect(message('=100000!')).toBe('Le résultat est trop grand pour être calculé.');
	});
});

describe('Revue de C10c : unités et angles', () => {
	it('D1 = 5, =D1 km : la phrase des unités', () => {
		const v = withCells({ D1: '5', D2: '=D1 km' }).cellValue(3, 2);
		expect(v.kind === 'error' && v.message).toBe(
			'Une cellule calcule sans unités : écris le nombre seul, et l’unité (km) dans le titre de la colonne.'
		);
	});

	it('D1 = =60°, =D1+1 : un angle et un nombre ne s’ajoutent pas', () => {
		const v = withCells({ D1: '=60°', D2: '=D1+1' }).cellValue(3, 2);
		expect(v.kind === 'error' && v.message).toBe(
			'On ne peut pas ajouter un angle et un nombre sans unité.'
		);
	});
});

// =============================================================================
// Lot `atelier-grille` (2026-12-07) : V226 et V227
// =============================================================================

/** La valeur montrée de la case D2, qui cite D1. */
function citedShown(d1: string, d2: string): string {
	const v = withCells({ D1: d1, D2: d2 }).cellValue(3, 2);
	return v.kind === 'number' ? v.shown : `(${v.kind})`;
}

describe('V226 (Q-AG-1 (a)) : une valeur trop petite pour 4 décimales, écrite comme dans Calcul', () => {
	it('=ln(1+10^(-12)) : ≈ 1,0000 × 10^-12, pas ≈ 0', () => {
		expect(numberCell('=ln(1+10^(-12))').shown).toBe('≈ 1,0000 × 10^-12');
	});

	it('=e^(-20) : notation scientifique sous 10⁻⁶', () => {
		expect(numberCell('=e^(-20)').shown).toBe('≈ 2,0612 × 10^-9');
	});

	it('=e^(-10) : 4 chiffres significatifs entre 10⁻⁶ et 10⁻⁴', () => {
		expect(numberCell('=e^(-10)').shown).toBe('≈ 0,00004540');
	});

	it('une case calculée par la grille seule (D1 approchée) : D2 = D1/10^6', () => {
		expect(citedShown('=(1+1/10000)^10000', '=D1/10^6')).toBe('≈ 0,000002718');
		expect(citedShown('=(1+1/10000)^10000', '=D1/10^7')).toBe('≈ 2,7181 × 10^-7');
	});

	it('au-dessus de 10⁻⁴, rien ne change : ≈ 1,4142 et ≈ 0,0014', () => {
		expect(numberCell('=sqrt(2)').shown).toBe('≈ 1,4142');
		expect(citedShown('=sqrt(2)', '=D1/1000')).toBe('≈ 0,0014');
	});

	it('un décimal exact reste écrit tel quel : =0,00003', () => {
		expect(numberCell('=0,00003').shown).toBe('0,00003');
	});
});

describe('V227 (Q-AG-2) : trop grand pour la grille, avec la valeur du registre', () => {
	it('=-(π^5000) : la valeur approchée du registre dans le message', () => {
		expect(message('=-(π^5000)')).toBe(
			'Le résultat est trop grand pour être calculé par la grille (≈ -5,6152 × 10^2485).'
		);
	});

	it('=π^(-5000) : trop proche de zéro, jamais une case qui vaut 0 (revue)', () => {
		expect(message('=π^(-5000)')).toBe(
			'Le résultat est trop proche de zéro pour être calculé par la grille (≈ 1,7809 × 10^-2486).'
		);
		expect(citedShown('=π^(-5000)', '=1/D1')).toBe('(error)');
	});

	it('=π^5000 : de même', () => {
		expect(message('=π^5000')).toBe(
			'Le résultat est trop grand pour être calculé par la grille (≈ 5,6152 × 10^2485).'
		);
	});
});

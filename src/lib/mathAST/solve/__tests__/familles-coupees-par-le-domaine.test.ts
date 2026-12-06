/**
 * Familles périodiques coupées par le domaine (lot `ecarts-mathast-solveur`,
 * PR 2, V145 à V149 ; réponses validées par David en phase 0 le 2026-12-06).
 *
 * - V145 : `tan x + 1/tan x = 2` perdait « + kπ » (tan n'est pas définie
 *   partout : la famille du numérateur était jetée) ;
 * - V146 : `.domaine tan(2(x + 1))` sortait en valeurs approchées ;
 * - V147 : la famille d'un produit n'était pas filtrée par le domaine
 *   (`√(x − 2) cos x = 0` rendait π/2 + kπ, k ∈ ℤ) ;
 * - V148 : des membres tombaient sur les valeurs interdites de tan ;
 * - V149 : une famille privée d'un point devenait une liste finie
 *   (`sin x / x = 0` → S = {π}).
 *
 * Sonde : le chemin de l'Atelier (`runInput`), le LaTeX affiché.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { parseLatex } from '#lib/mathAST/parser/index.ts';
import { isRelation } from '#lib/mathAST/guards.ts';
import { solve } from '#lib/mathAST/solve/solve.ts';
import { hasPeriodicFamily } from '#lib/mathAST/solve/types.ts';

/** Ce que l'Atelier rend pour une ligne : le LaTeX (sans `\dfrac` ni espaces), sinon le refus. */
function answer(line: string): string {
	const result = runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, line);
	if ('latex' in result && typeof result.latex === 'string') {
		return result.latex.replaceAll('\\dfrac', '\\frac').replaceAll(' ', '');
	}
	return 'message' in result && typeof result.message === 'string' ? result.message : '';
}

/** `S = {m₁ ; m₂ ; …, k ∈ <entiers>}` dans l'écriture de `answer`. */
function family(integers: string, ...members: string[]): string {
	return `S=\\left\\{${members.join('\\,;\\,')},\\;k\\in${integers}\\right\\}`;
}

const Z = '\\mathbb{Z}';
const Z_STAR = '\\mathbb{Z}^*';
const N = '\\mathbb{N}';
const N_STAR = '\\mathbb{N}^*';

describe('V145 — quotient où tan n’est pas définie partout : la famille reste', () => {
	it.each([
		['\\tan(x)+\\frac{1}{\\tan(x)}=2', family(Z, '\\frac{\\pi}{4}+k\\pi')],
		['\\tan(x+1)+\\frac{1}{\\tan(x+1)}=2', family(Z, '\\frac{\\pi}{4}-1+k\\pi')]
	])('%s', (equation, expected) => {
		expect(answer(`.résoudre ${equation}`)).toBe(expected);
	});
});

describe('V146 — domaine de tan(2(x + 1)) : valeurs exactes', () => {
	it.each([
		['\\tan(2(x+1))', '-1+\\frac{\\pi}{4}+\\frac{k\\pi}{2}'],
		['\\frac{1}{\\cos(2(x+1))}', '-1+\\frac{\\pi}{4}+\\frac{k\\pi}{2}'],
		['\\frac{1}{\\sin(2(x+1))}', '-1+\\frac{k\\pi}{2}'],
		['\\frac{1}{\\sin(2(x))}', '\\frac{k\\pi}{2}']
	])('%s', (expression, excluded) => {
		expect(answer(`.domaine ${expression}`)).toBe(
			`D=\\mathbb{R}\\setminus\\left\\{${excluded},\\k\\in\\mathbb{Z}\\right\\}`
		);
	});

	it('même écriture que l’argument développé 2x + 2', () => {
		expect(answer('.domaine \\tan(2(x+1))')).toBe(answer('.domaine \\tan(2x+2)'));
	});
});

describe('V147 — produit nul : la famille filtrée par le domaine, rangs ℕ ou ℕ*', () => {
	it.each([
		['\\sqrt{x-2}\\cos(x)=0', family(N_STAR, '2', '\\frac{\\pi}{2}+k\\pi')],
		['\\ln(x)\\sin(x)=0', family(N_STAR, '1', 'k\\pi')],
		['\\sqrt{x}\\tan(x)=0', family(N, 'k\\pi')],
		['x\\ln(x)\\cos(x)=0', family(N, '1', '\\frac{\\pi}{2}+k\\pi')],
		['(x+1)\\sqrt{x}\\cos(x)=0', family(N, '0', '\\frac{\\pi}{2}+k\\pi')],
		// Au-delà du rang 1, la base devient le premier membre
		['\\sqrt{x+10}\\cos(x)=0', family(N, '-10', '-\\frac{5\\pi}{2}+k\\pi')]
	])('%s', (equation, expected) => {
		expect(answer(`.résoudre ${equation}`)).toBe(expected);
	});
});

describe('V148 — produit nul : les membres sur une valeur interdite retirés', () => {
	it.each([
		['\\tan(x-1)\\sin(2x-2)=0', family(Z, '1+k\\pi')],
		['(x-\\frac{\\pi}{2})\\tan(x)\\cos(x)=0', family(Z, 'k\\pi')]
	])('%s', (equation, expected) => {
		expect(answer(`.résoudre ${equation}`)).toBe(expected);
	});
});

describe('V149 — quotient : la famille privée d’un point, rangs ℤ* ou ℕ', () => {
	it.each([
		['\\frac{\\sin(x)}{x}=0', family(Z_STAR, 'k\\pi')],
		['\\frac{\\sin(2x)}{\\sin(x)(x-\\frac{\\pi}{2})}=0', family(Z_STAR, '\\frac{\\pi}{2}+k\\pi')],
		['\\frac{\\sin(2x)}{\\sqrt{x}\\sin(x)}=0', family(N, '\\frac{\\pi}{2}+k\\pi')],
		['\\frac{\\cos(x)}{\\sqrt{x}}=0', family(N, '\\frac{\\pi}{2}+k\\pi')]
	])('%s', (equation, expected) => {
		expect(answer(`.résoudre ${equation}`)).toBe(expected);
	});

	it('une famille coupée qui ne s’écrit pas : refus honnête, jamais la liste d’une période', () => {
		// kπ privé de π (rang 1, pas la base) : aucune écriture validée
		const shown = answer('.résoudre \\frac{\\sin(x)}{x-\\pi}=0');
		expect(shown).toContain('Une infinité de solutions');
		expect(shown).not.toContain('S=');
	});

	it('sur un intervalle borné, les membres s’énumèrent sans 0', () => {
		expect(answer('.résoudre \\frac{\\sin(x)}{x}=0 dans [-10;10]')).toBe(
			'S=\\left\\{-3\\pi\\,;\\,-2\\pi\\,;\\,-\\pi\\,;\\,\\pi\\,;\\,2\\pi\\,;\\,3\\pi\\right\\}'
		);
	});
});

describe('Revue de la PR : jamais une liste finie ni « pas de solution » pour une famille', () => {
	it.each([
		// Ensemble non borné : la famille coupée ne s'énumère pas
		'\\sqrt{x-2}\\cos(x)=0 dans [0;+\\infty[',
		'\\frac{\\sin(x)}{x}=0 dans [1;+\\infty[',
		// Toute la liste d'une période tombe sur des pôles (2π, −π… restent)
		'\\frac{\\sin(x)}{x(x-\\pi)}=0',
		'\\frac{\\cos(x)}{(x-\\frac{\\pi}{2})(x+\\frac{\\pi}{2})}=0'
	])('%s : refus honnête', (equation) => {
		const shown = answer(`.résoudre ${equation}`);
		expect(shown).toContain('Une infinité de solutions');
	});

	it('sin x / (x(x − π)) sur [0 ; 7] : 2π', () => {
		expect(answer('.résoudre \\frac{\\sin(x)}{x(x-\\pi)}=0 dans [0;7]')).toBe(
			'S=\\left\\{2\\pi\\right\\}'
		);
	});
});

describe('La famille coupée reste ÉCARTÉE pour les autres lecteurs du solveur', () => {
	/** Le résultat du solveur pour une équation en LaTeX. */
	function solved(latex: string) {
		const equation = parseLatex(latex);
		if (!isRelation(equation)) throw new Error(`pas une équation : ${latex}`);
		return solve(equation, { variable: 'x' });
	}

	it('√(x − 2) cos x = 0 : pas de famille entière, une famille écartée et sa forme coupée', () => {
		const result = solved('\\sqrt{x-2}\\cos(x)=0');
		expect(result.periodicSolutions).toBeUndefined();
		expect(result.droppedPeriodicSolutions).toBeDefined();
		expect(result.restrictedSolutions?.integers).toBe('ℕ*');
		expect(hasPeriodicFamily(result)).toBe(true);
		// Une infinité de solutions, même si la liste d'une période n'en a qu'une
		expect(result.status).toBe('multiple');
	});

	it('sin x / x = 0 : la liste ne contient pas 0', () => {
		const result = solved('\\frac{\\sin(x)}{x}=0');
		expect(result.restrictedSolutions?.integers).toBe('ℤ*');
		expect(result.solutions.map((s) => s.approximate)).not.toContain(0);
	});
});

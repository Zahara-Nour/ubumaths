/**
 * ADR 0047 (chantier `familles-periodiques`, PR 3), ligne « Type du solveur » :
 * une famille de solutions porte ses points isolés, et le quotient retire les
 * pôles de la famille du numérateur au lieu de la jeter.
 *
 * - V143 : `(x − 1) cos x = 0` rend 1 À CÔTÉ des π/2 + kπ (le produit nul
 *   n'affichait que la famille) ;
 * - V144 : `sin 2x / sin x = 0` rend π/2 + kπ (kπ/2 privé des kπ ; la famille
 *   entière était jetée parce que kπ annule le dénominateur).
 *
 * Points isolés d'abord, en ordre croissant, puis les bases ; un point déjà
 * dans la famille ne se redit pas.
 *
 * Sonde : le chemin de l'Atelier (`runInput`), le rendu LaTeX affiché.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';

/** Le LaTeX que l'Atelier affiche pour `.résoudre <équation>`, sans les `\dfrac` ni les espaces. */
function answer(equation: string): string {
	const result = runInput(
		{ atelier: new Atelier(), engine: new WebReplEngine() },
		`.résoudre ${equation}`
	);
	const latex = 'latex' in result && result.latex ? result.latex : '';
	return latex.replaceAll('\\dfrac', '\\frac').replaceAll(' ', '');
}

/** `S = {m₁ ; m₂ ; …, k ∈ ℤ}` dans l'écriture de `answer`. */
function family(...members: string[]): string {
	return `S=\\left\\{${members.join('\\,;\\,')},\\;k\\in\\mathbb{Z}\\right\\}`;
}

describe('Produit nul : les points isolés à côté de la famille (V143)', () => {
	it.each([
		['(x-1)\\cos(x)=0', family('1', '\\frac{\\pi}{2}+k\\pi')],
		['(x^2-1)*cos(x)=0', family('-1', '1', '\\frac{\\pi}{2}+k\\pi')],
		['(x-1)*sin(x+2)=0', family('1', '-2+k\\pi')]
	])('%s', (equation, expected) => {
		expect(answer(equation)).toBe(expected);
	});

	it.each([
		['x*sin(x)=0', family('k\\pi')],
		['(x-\\pi)\\sin(x)=0', family('k\\pi')]
	])('%s : le point isolé, déjà dans la famille, ne se redit pas', (equation, expected) => {
		expect(answer(equation)).toBe(expected);
	});
});

describe('Quotient : la famille du numérateur privée des pôles (V144)', () => {
	it.each([
		['\\frac{\\sin(2x)}{\\sin(x)}=0', family('\\frac{\\pi}{2}+k\\pi')],
		['sin(2x)/cos(x)=0', family('k\\pi')],
		['cos(x)/sin(x)=0', family('\\frac{\\pi}{2}+k\\pi')]
	])('%s', (equation, expected) => {
		expect(answer(equation)).toBe(expected);
	});

	it('sin(x)/x = 0 : kπ privé de 0, k ∈ ℤ* (V149)', () => {
		// La brique rend `null` pour une famille privée d'un de ses points ; la
		// famille coupée par le domaine s'écrit avec les rangs ℤ*
		// (`familles-coupees-par-le-domaine.test.ts`).
		expect(answer('sin(x)/x=0')).toBe('S=\\left\\{k\\pi,\\;k\\in\\mathbb{Z}^*\\right\\}');
	});
});

describe('Un point isolé hors du domaine n’est pas affiché (revue de la PR 3)', () => {
	it.each([
		// tan n'est pas définie en π/2
		['(x-\\frac{\\pi}{2})\\tan(x)=0', family('k\\pi')],
		['(2x-\\pi)\\tan(x)=0', family('k\\pi')],
		['e^{(x-\\frac{\\pi}{2})\\tan(x)}=1', family('k\\pi')],
		// 0 puis π annulent le dénominateur
		['x\\frac{\\cos(x)}{\\sin(x)}=0', family('\\frac{\\pi}{2}+k\\pi')],
		['(x-\\pi)\\frac{\\sin(2x)}{\\sin(x)}=0', family('\\frac{\\pi}{2}+k\\pi')]
	])('%s', (equation, expected) => {
		expect(answer(equation)).toBe(expected);
	});

	// La famille elle-même est filtrée par le domaine depuis V147
	// (`familles-coupees-par-le-domaine.test.ts`) : on affirme ici l'absence
	// du point isolé interdit.
	it.each([
		['x\\ln(x)\\cos(x)=0', '\\left\\{0\\,;'],
		['(x+1)\\ln(x)\\cos(x)=0', '\\left\\{-1\\,;'],
		['(x+1)\\sqrt{x}\\cos(x)=0', '\\left\\{-1\\,;']
	])('%s : pas de %s', (equation, forbidden) => {
		const shown = answer(equation);
		expect(shown).toContain('k\\pi');
		expect(shown).not.toContain(forbidden);
	});

	it('un point isolé sans mesure en degrés : toute la réponse en radians', () => {
		const shown = answer('(x-1)(\\cos(x)-\\cos(20°))=0');
		expect(shown).not.toContain('°');
		expect(shown).toContain('1\\,;');
	});
});

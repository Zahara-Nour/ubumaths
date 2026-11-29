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
import { runInput } from '#lib/atelier/calcul.ts';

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

	it('sin(x)/x = 0 : comportement d’aujourd’hui gardé (kπ privé de 0 ne s’écrit pas)', () => {
		// La brique rend `null` pour une famille privée d'un de ses points : la
		// famille reste écartée (`droppedPeriodicSolutions`), comme avant la PR.
		expect(answer('sin(x)/x=0')).toBe('S=\\left\\{\\pi\\right\\}');
	});
});

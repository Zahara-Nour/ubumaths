/**
 * ADR 0047 amendé (chantier `familles-periodiques`, PR 3) : quand une valeur
 * de la famille s'écrit sans π, c'est elle la base (`sin(x + 2) = 0` rend
 * −2 + kπ, pas π − 2 + kπ) ; les autres bases de même décalage s'écrivent de
 * part et d'autre d'elle (la réponse sans décalage, décalée).
 *
 * Validé par David le 2026-11-29 sur la sonde du journal
 * (docs/wip/familles-periodiques-progress.md, « PR 3 — sonde »).
 *
 * Sonde : le chemin de l'Atelier (`runInput`), le rendu LaTeX affiché.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/atelier/calcul.ts';

/** Les membres de `S = {…, k ∈ ℤ}` tels que l'Atelier les écrit, sans les `\dfrac` ni les espaces. */
function solutions(equation: string): string {
	const result = runInput(
		{ atelier: new Atelier(), engine: new WebReplEngine() },
		`.résoudre ${equation}`
	);
	const latex = 'latex' in result && result.latex ? result.latex : '';
	return latex
		.replaceAll('\\dfrac', '\\frac')
		.replaceAll(' ', '')
		.replace('S=\\left\\{', '')
		.replace(',\\;k\\in\\mathbb{Z}\\right\\}', '');
}

describe('La valeur sans π de la famille est la base', () => {
	it.each([
		['sin(x+1)=0', '-1+k\\pi'],
		['sin(x+2)=0', '-2+k\\pi'],
		['sin(x-2)=0', '2+k\\pi'],
		['cos(x+1)*sin(x+1)=0', '-1+\\frac{k\\pi}{2}'],
		['cos(x-1)*sin(x-1)=0', '1+\\frac{k\\pi}{2}'],
		['cos(2x+1)*sin(2x+1)=0', '-\\frac{1}{2}+\\frac{k\\pi}{4}'],
		['cos(x+2)^2=1', '-2+k\\pi'],
		['cos(2x+4)=cos(x+2)', '-2+\\frac{2k\\pi}{3}'],
		['tan(2x+2)=tan(x)', '-2+k\\pi']
	])('%s : %s', (equation, members) => {
		expect(solutions(equation)).toBe(members);
	});
});

describe('Les autres bases de part et d’autre de la base sans π', () => {
	it.each([
		[
			'sin(x+3)*cos(2x+6)=0',
			'-3-\\frac{\\pi}{4}+k\\pi\\,;\\,-3+k\\pi\\,;\\,\\frac{\\pi}{4}-3+k\\pi'
		],
		['sin(x-1)*cos(2x-2)=0', '1-\\frac{\\pi}{4}+k\\pi\\,;\\,1+k\\pi\\,;\\,1+\\frac{\\pi}{4}+k\\pi'],
		[
			'2cos(x+1)^2-cos(x+1)-1=0',
			'-1-\\frac{2\\pi}{3}+2k\\pi\\,;\\,-1+2k\\pi\\,;\\,\\frac{2\\pi}{3}-1+2k\\pi'
		]
	])('%s : %s', (equation, members) => {
		expect(solutions(equation)).toBe(members);
	});
});

describe('Ce qui ne change pas', () => {
	it.each([
		// Sans décalage : l'écriture validée
		['sin(x)*cos(2x)=0', '-\\frac{\\pi}{4}+k\\pi\\,;\\,k\\pi\\,;\\,\\frac{\\pi}{4}+k\\pi'],
		// L'écriture du manuel (`displayFamilies`)
		['sin(2x)=sin(x)', '2k\\pi\\,;\\,\\frac{\\pi}{3}+\\frac{2k\\pi}{3}'],
		// Aucune valeur sans π dans la famille
		['cos(x+2)=0', '\\frac{\\pi}{2}-2+k\\pi'],
		['cos(x+2)=-1', '\\pi-2+2k\\pi']
	])('%s : %s', (equation, members) => {
		expect(solutions(equation)).toBe(members);
	});
});

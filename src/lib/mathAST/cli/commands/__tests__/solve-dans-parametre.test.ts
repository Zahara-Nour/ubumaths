/**
 * `.solve … dans [a ; b]` avec un paramètre non posé (chantier
 * `registre-reference`, 2026-11-29) : une solution dont la valeur dépend du
 * paramètre ne se place pas dans l'intervalle. Elle était écartée en silence
 * — `x^2 = a dans [0 ; 1]` répondait `S = ∅`, faux pour a = 0,25 (x = 0,5).
 * Refus honnête, celui de V57. Et le refus d'un intervalle mal écrit cite la
 * ligne (`[-3,3]`) ; la porte (ADR 0046) rend sa virgule à `[-3.3]`.
 */

import { describe, expect, it } from 'vitest';
import { consoleSession } from '../../web/__tests__/console-session';
import { WebReplEngine } from '../../web/web-repl-engine';

const DEPENDS_ON = (letter: string) =>
	`Le résultat dépend de ${letter} : donne-lui une valeur (${letter} = 2) pour l'étudier.`;

/** `.solve` de la dernière ligne, les autres passées avant sur la mémoire des objets. */
function solved(...lines: string[]) {
	return consoleSession(...lines.slice(0, -1)).run(`.solve ${lines[lines.length - 1]}`);
}

function flat(latex: string | undefined): string {
	return (latex ?? '').replace(/\s+/g, '');
}

describe('.solve dans un intervalle : une solution qui dépend d’un paramètre est refusée', () => {
	it.each([
		['x^2=a dans [0;1]', 'a'],
		['x=a dans [0;1]', 'a'],
		['x+a=0 dans [0;1]', 'a'],
		['(x-a)(x-1)=0 dans [0;2]', 'a'],
		['ln(x)=a dans [0;5]', 'a'],
		['t^2=b dans [0;1] ; t', 'b']
	])('%s', (line, letter) => {
		const result = solved(line);
		expect(result.success).toBe(false);
		expect(result.answer).toBeUndefined();
		expect(result.error?.message).toBe(DEPENDS_ON(letter));
	});

	it.each([
		['x-1=a-a dans [0;2]', 'S = \\left\\{ 1 \\right\\}'],
		['a=a dans [0;1]', 'S = \\left[0 ; 1\\right]'],
		['x^2=1 dans [0;2]', 'S = \\left\\{ 1 \\right\\}']
	])('%s reste résolu : aucune solution ne dépend du paramètre', (line, answer) => {
		expect(flat(solved(line).answer)).toBe(flat(answer));
	});

	it('une lettre posée est une valeur : a = 0.25 puis x^2 = a dans [0 ; 1]', () => {
		expect(flat(solved('a = 0.25', 'x^2=a dans [0;1]').answer)).toBe(
			flat('S = \\left\\{ 0.5 \\right\\}')
		);
	});

	it('sans `dans`, x^2 = a reste résolu sous condition', () => {
		expect(solved('x^2=a').answer).toContain('\\text{si } a \\geqslant 0');
	});
});

describe('.solve dans un intervalle mal écrit : le refus cite la ligne tapée', () => {
	it.each([
		['x^2=4 dans [-3,3]', '[-3,3]'],
		['x^2=4 dans -3,3', '-3,3'],
		['x^2=4 dans [-3.3]', '[-3.3]']
	])('%s', (line, cited) => {
		const result = solved(line);
		expect(result.success).toBe(false);
		expect(result.error?.message).toBe(
			`Écris l'intervalle avec des crochets et « ; » : dans [0 ; 2π], pas « ${cited} ».`
		);
	});

	it('une borne décimale se lit au point ; à la virgule, par la porte (ADR 0046)', () => {
		expect(flat(solved('x^2=0.25 dans [0 ; 0.8]').answer)).toBe(
			flat('S = \\left\\{ 0.5 \\right\\}')
		);
		expect(solved('x^2=0,25 dans [0 ; 0,8]').success).toBe(false);
		expect(flat(new WebReplEngine().executeTyped('.solve x^2=0,25 dans [0 ; 0,8]').answer)).toBe(
			flat('S = \\left\\{ 0{,}5 \\right\\}')
		);
	});

	it('la porte cite la ligne tapée : dans [-3,3]', () => {
		expect(new WebReplEngine().executeTyped('.solve x^2=4 dans [-3,3]').error?.message).toBe(
			"Écris l'intervalle avec des crochets et « ; » : dans [0 ; 2π], pas « [-3,3] »."
		);
	});
});

// Revue de la PR (2026-11-29) : le refus visait aussi la virgule SUIVIE d'une
// espace, qui sépare. `dans [0, 2π]` répondait sur `main` : il doit répondre encore
describe('.solve dans un intervalle : une virgule suivie d’une espace sépare, elle est lue', () => {
	it.each([
		['sin(x)=0 dans [0, 2\\pi]', 'S=\\left\\{0\\,;\\,\\pi\\,;\\,2\\pi\\right\\}'],
		['x^2=2 dans [0, 2]', 'S=\\left\\{\\sqrt{2}\\right\\}'],
		['x^2=4 dans {1, 2}', 'S=\\left\\{2\\right\\}'],
		['x^2=2 dans [0 , 1.5]', 'S=\\left\\{\\sqrt{2}\\right\\}']
	])('%s', (line, answer) => {
		const result = solved(line);
		expect(result.success).toBe(true);
		expect(flat(result.answer)).toBe(answer);
	});
});

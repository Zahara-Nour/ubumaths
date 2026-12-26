/**
 * Atelier — le séparateur des morceaux : « ; ».
 *
 * Décision de David du 2026-12-01 (journal `docs/archive/wip/registre-reference-progress.md`,
 * « Le séparateur des morceaux ») : « ; » sépare les morceaux, comme il sépare
 * déjà les valeurs partout dans l'Atelier ; la virgule reste lue là où elle ne
 * prête pas à confusion ; une virgule entre deux chiffres reste décimale, sans
 * réessai, et le refus dit d'écrire « ; » ; le champ de la carte réaffiche les
 * morceaux avec « ; ».
 */

import { describe, it, expect } from 'vitest';
import { CalcDesk } from '../desk.svelte';
import { Atelier } from '../atelier.svelte';
import { fieldLatexOf } from '../mathfield';
import { decimalCommaBetweenPieces, piecesOf } from '../piecewise';

// =============================================================================
// Aides
// =============================================================================

function answer(d: CalcDesk, line: string): { text: string; failed: boolean } {
	d.submit(line);
	const entry = d.entries.at(-1);
	if (entry === undefined) throw new Error('aucune ligne');
	return { text: entry.text, failed: entry.failed };
}

function deskWith(...lines: string[]): CalcDesk {
	const d = new CalcDesk(new Atelier());
	for (const line of lines) {
		const read = answer(d, line);
		if (read.failed) throw new Error(`refusé : ${line} — ${read.text}`);
	}
	return d;
}

// =============================================================================
// « ; » sépare
// =============================================================================

describe('« ; » sépare les morceaux', () => {
	it('dans Calcul : deux morceaux, les images prennent leur formule', () => {
		const d = deskWith('f(x) = x pour x < 2 ; x^2 pour x ≥ 2');
		expect(answer(d, 'f(1)').text).toContain('1');
		expect(answer(d, 'f(3)').text).toContain('9');
	});

	it('un morceau qui commence par un chiffre après une borne entière', () => {
		const d = deskWith('f(x) = x+1 pour x≠1;5 pour x=1', 'g(x) = x pour x<2;3x pour x>=2');
		expect(answer(d, 'f(1)').text).toContain('5');
		expect(answer(d, 'g(4)').text).toContain('12');
	});

	it('des bornes décimales, « sinon » en dernier', () => {
		const d = deskWith('f(x) = x pour x < 2,5 ; 3 pour 2,5 ≤ x < 4 ; 0 sinon');
		expect(answer(d, 'f(3)').text).toContain('3');
		expect(answer(d, 'f(10)').text).toContain('0');
	});

	it('dans le champ de la carte (LaTeX de MathLive)', () => {
		const d = deskWith('g(x) = x');
		const updated = d.atelier.update('g', 'x+1\\text{ pour }x\\ne1;5\\text{ pour }x=1', 'keyboard');
		expect(updated.ok).toBe(true);
		expect(answer(d, 'g(1)').text).toContain('5');
	});

	it('le « ; » d’un appel ou d’un ensemble ne coupe pas', () => {
		expect(piecesOf('max(1 ; x)', 'detect')).toBeNull();
		expect(piecesOf('x^2 sur [0 ; 2]', 'detect')).toBeNull();
		const read = piecesOf('max(1 ; x) pour x < 2 ; x^2 pour x ≥ 2', 'detect');
		expect(read?.ok === true && read.pieces.map((p) => p.body)).toEqual(['max(1 ; x)', 'x^2']);
	});
});

// =============================================================================
// La virgule reste lue
// =============================================================================

describe('la virgule reste lue là où elle ne prête pas à confusion', () => {
	it('une fonction déjà rangée avec des virgules se lit toujours', () => {
		const d = deskWith('f(x) = x pour x < 2, x^2 pour x ≥ 2');
		expect(answer(d, 'f(3)').text).toContain('9');
	});

	it('virgule et « ; » mêlés', () => {
		const d = deskWith('f(x) = x pour x < 0, x^2 pour 0 ≤ x < 1 ; 1 sinon');
		expect(answer(d, 'f(5)').text).toContain('1');
	});
});

// =============================================================================
// Une virgule entre deux chiffres reste décimale
// =============================================================================

describe('une virgule entre deux chiffres reste décimale : le refus dit « ; »', () => {
	it.each([
		['f(x) = x+1 pour x≠1,5 pour x=1', '1,5'],
		['f(x) = x pour x<2,3x pour x>=2', '2,3'],
		['f(x) = x pour x<2,3 sinon', '2,3']
	])('%s', (line, number) => {
		const read = answer(new CalcDesk(new Atelier()), line);
		expect(read.failed).toBe(true);
		expect(read.text).toBe(decimalCommaBetweenPieces(number));
		expect(read.text).toContain('« ; »');
	});

	it('dans le champ de la carte, la virgule de MathLive', () => {
		const d = deskWith('g(x) = x');
		const updated = d.atelier.update(
			'g',
			'x+1\\text{ pour }x\\ne1{,}5\\text{ pour }x=1',
			'keyboard'
		);
		expect(updated.ok === false && updated.message).toBe(decimalCommaBetweenPieces('1,5'));
	});

	it('une borne décimale seule reste une fonction sur un ensemble', () => {
		const d = deskWith('f(x) = 2,5x pour x < 1,5');
		expect(answer(d, 'f(1)').text).toContain('2,5');
	});

	it('trois morceaux dont deux collés par une virgule décimale', () => {
		const read = answer(
			new CalcDesk(new Atelier()),
			'f(x) = 0 pour x < 0 ; x pour 0 ≤ x < 1,5 pour x ≥ 1'
		);
		expect(read.failed).toBe(true);
		expect(read.text).toBe(decimalCommaBetweenPieces('1,5'));
	});
});

// =============================================================================
// Le champ de la carte réaffiche « ; »
// =============================================================================

describe('le champ de la carte réaffiche les morceaux avec « ; »', () => {
	it('tapée dans Calcul avec des virgules', () => {
		const d = deskWith('f(x) = sin(x)/x pour x ≠ 0, 1 pour x = 0');
		const latex = fieldLatexOf(d.atelier.get('f')!, d.atelier.functionNames);
		expect(latex).toContain(';');
		expect(latex).not.toMatch(/0\s*,\s*1/);
		// Ce que le champ montre se relit tel quel
		expect(d.atelier.update('f', latex, 'keyboard').ok).toBe(true);
		expect(answer(d, 'f(0)').text).toContain('1');
	});

	it('tapée dans la carte avec des virgules (déjà rangée en LaTeX)', () => {
		const d = deskWith('g(x) = x');
		expect(d.atelier.update('g', 'x\\text{ pour }x<2,x^2\\text{ pour }x\\ge2', 'keyboard').ok).toBe(
			true
		);
		const latex = fieldLatexOf(d.atelier.get('g')!, d.atelier.functionNames);
		expect(latex).toContain(';');
		expect(latex).not.toContain('2,x');
		expect(d.atelier.update('g', latex, 'keyboard').ok).toBe(true);
		expect(answer(d, 'g(3)').text).toContain('9');
	});

	it('la virgule d’un nombre et celle d’un appel restent', () => {
		const d = deskWith('f(x) = max(1 ; x) pour x < 2,5, 0 sinon');
		const latex = fieldLatexOf(d.atelier.get('f')!, d.atelier.functionNames);
		expect(latex).toContain('2{,}5');
		expect(latex.match(/;/g)?.length).toBeGreaterThanOrEqual(1);
		expect(d.atelier.update('f', latex, 'keyboard').ok).toBe(true);
	});
});

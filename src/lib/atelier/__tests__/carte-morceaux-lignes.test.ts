/**
 * Atelier — la carte d'une fonction par morceaux, AU REPOS : un morceau par
 * ligne, derrière l'accolade du manuel.
 *
 * Chantier `carte-morceaux-lignes` (phase 0 validée par David le 2026-11-29,
 * journal `docs/wip/carte-morceaux-lignes-progress.md`) : `sin(x)/x pour x ≠ 0,
 * 1 pour x = 0` sur une ligne se lisait « x ≠ 0,1 ».
 */

import { describe, it, expect } from 'vitest';
import { CalcDesk } from '../desk.svelte';
import { Atelier } from '../atelier.svelte';
import { restingLinesOf } from '../piece-lines';

// =============================================================================
// Aides
// =============================================================================

function atelierWith(...definitions: string[]): Atelier {
	const d = new CalcDesk(new Atelier());
	for (const definition of definitions) {
		d.submit(definition);
		if (d.entries.at(-1)?.failed) {
			throw new Error(`définition refusée : ${definition} — ${d.entries.at(-1)?.text}`);
		}
	}
	return d.atelier;
}

function linesOf(atelier: Atelier, letter = 'x') {
	return restingLinesOf(atelier.get('f')!, atelier.functionNames, letter);
}

// =============================================================================
// Cas normal
// =============================================================================

describe('au repos, un morceau par ligne', () => {
	it('deux morceaux : une accolade, « pour » devant chaque condition', () => {
		const lines = linesOf(atelierWith('f(x) = sin(x)/x pour x ≠ 0, 1 pour x = 0'));
		expect(lines?.latex).toMatch(/^\\begin\{cases\}.*\\end\{cases\}$/);
		// Deux lignes : un seul saut
		expect(lines?.latex.split('\\\\')).toHaveLength(2);
		expect(lines?.latex).toContain('\\text{pour }');
		expect(lines?.latex).toContain('frac{');
	});

	it('« sinon » sur la dernière ligne', () => {
		const lines = linesOf(atelierWith('f(x) = x pour x < 0, x^2 pour 0 ≤ x < 1, 1 sinon'));
		const rows = lines?.latex.split('\\\\') ?? [];
		expect(rows).toHaveLength(3);
		expect(rows[2]).toContain('\\text{sinon}');
	});

	it('le lecteur d’écran lit les morceaux un par un', () => {
		const lines = linesOf(atelierWith('f(x) = x pour x < 0, x^2 sinon'));
		expect(lines?.spoken.split(' ; ')).toHaveLength(2);
		expect(lines?.spoken).toContain('pour');
		expect(lines?.spoken).toContain('sinon');
	});

	it('la virgule de l’élève, pas le point de toLatex', () => {
		const lines = linesOf(atelierWith('f(x) = 2,5x pour x < 1,5, x sinon'));
		expect(lines?.latex).toContain('2{,}5');
		expect(lines?.latex).toContain('1{,}5');
		expect(lines?.latex).not.toMatch(/\d\.\d/);
	});

	it('lettre de l’élève : les lignes sont en t', () => {
		const lines = linesOf(atelierWith('f(t) = t pour t < 0, t^2 pour t ≥ 0'), 't');
		expect(lines?.latex).toContain('t');
		expect(lines?.latex).not.toMatch(/(?<!\\[a-z]*)x/);
	});
});

// =============================================================================
// Limites
// =============================================================================

describe('une seule ligne : rien ne change', () => {
	it.each([['f(x) = x^2'], ['f(x) = x pour x > 2'], ['f(x) = x^2 sur [0;1]']])(
		'%s',
		(definition) => {
			expect(linesOf(atelierWith(definition))).toBeNull();
		}
	);

	it('carte neuve (vide)', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'function', name: 'f', definition: '' }, 'keyboard');
		expect(linesOf(atelier)).toBeNull();
	});
});

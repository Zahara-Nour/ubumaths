/**
 * L'ensemble d'une fonction écrit en français : virgule décimale.
 *
 * Chantier `carte-morceaux-lignes`, PR 2 (phase 0 validée par David le
 * 2026-11-29) : `f(x) = 2x pour x > 1,5` affichait `]1.5 ; +∞[`, dans la carte
 * et dans la console.
 */

import { describe, it, expect } from 'vitest';
import { CalcDesk } from '../desk.svelte';
import { Atelier } from '../atelier.svelte';
import { intervalLabelOf } from '../interval';
import { functionsListing } from '../listing';

// =============================================================================
// Aides
// =============================================================================

function desk(...definitions: string[]): CalcDesk {
	const d = new CalcDesk(new Atelier());
	for (const definition of definitions) {
		d.submit(definition);
		if (d.entries.at(-1)?.failed) {
			throw new Error(`définition refusée : ${definition} — ${d.entries.at(-1)?.text}`);
		}
	}
	return d;
}

function labelOf(definition: string): string | null {
	return intervalLabelOf(desk(definition).atelier.get('f')!);
}

// =============================================================================
// Cas normal
// =============================================================================

describe('le nombre décimal s’écrit avec une virgule', () => {
	it.each([
		['f(x) = 2x pour x > 1,5', ']1,5 ; +∞['],
		['f(x) = 2x sur [-2,5 ; 3]', '[−2,5 ; 3]'],
		['f(x) = 2x pour x ≠ 0,5', 'ℝ \\ {0,5}']
	])('%s → %s', (definition, label) => {
		expect(labelOf(definition)).toBe(label);
	});

	it('la console (`.fonctions`) écrit la même virgule', () => {
		const text = functionsListing(desk('f(x) = 2x pour x > 1,5').atelier);
		expect(text).toContain(']1,5 ; +∞[');
		expect(text).not.toContain('1.5');
	});
});

// =============================================================================
// Cas limites
// =============================================================================

describe('le reste ne change pas', () => {
	it.each([
		['f(x) = 2x pour x > 2', ']2 ; +∞['],
		['f(x) = 2x sur [0 ; π]', '[0 ; π]']
	])('%s → %s', (definition, label) => {
		expect(labelOf(definition)).toBe(label);
	});
});

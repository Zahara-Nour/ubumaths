/**
 * V248, V249 (lot `ecarts-mathast-commandes-3`, décisions de David du 2026-12-08) :
 * `.évaluer` après une expression. Tapé seul, il dit la valeur qui manque, comme
 * `.évaluer x^2` ; `.évaluer en x=2` calcule avec la dernière expression. Par la
 * conduite de l'Atelier (`pnpm math`), qui fait foi.
 */

import { describe, it, expect } from 'vitest';
import { createSession, runLine } from '../session';

// =============================================================================
// Functions
// =============================================================================

/** Jouer les lignes dans `pnpm math` ; le texte de la dernière. */
function last(...lines: string[]): string {
	const session = createSession();
	return lines.map((line) => runLine(session, line).text).at(-1) ?? '';
}

// =============================================================================
// Tests
// =============================================================================

describe('V248 — `.évaluer` seul après une expression avec une lettre', () => {
	it('`x^2` puis `.évaluer` : la valeur qui manque, comme `.évaluer x^2`', () => {
		expect(last('x^2', '.évaluer')).toBe('Il manque la valeur : .évaluer x^2 en x=3, par exemple.');
	});

	it('une fraction s’écrit comme on la tape, sans `:/`', () => {
		expect(last('(x+1)/(x-2)', '.évaluer')).toBe(
			'Il manque la valeur : .évaluer (x+1)/(x-2) en x=3, par exemple.'
		);
	});

	it('`(x+1)/(x-2)` puis `.évaluer en x=3` → 4', () => {
		expect(last('(x+1)/(x-2)', '.évaluer en x=3')).toBe('4');
	});

	it('témoin : `.évaluer x^2` garde sa phrase', () => {
		expect(last('.évaluer x^2')).toBe('Il manque la valeur : .évaluer x^2 en x=3, par exemple.');
	});

	it('témoin : `3+4` puis `.évaluer` → 7', () => {
		expect(last('3+4', '.évaluer')).toBe('7');
	});
});

describe('V249 — `.évaluer en x=2` calcule avec la dernière expression', () => {
	it('`x+1` puis `.évaluer en x=2` → 3', () => {
		expect(last('x+1', '.évaluer en x=2')).toBe('3');
	});

	it('`3x^2-1` puis `.évaluer pour x=-2` → 11', () => {
		expect(last('3x^2-1', '.évaluer pour x=-2')).toBe('11');
	});

	it('une lettre absente de la dernière expression : le refus habituel', () => {
		expect(last('x+1', '.évaluer en y=2')).toContain('« y » n');
	});

	it('sans expression avant : rien à évaluer', () => {
		expect(last('.évaluer en x=2')).toBe(
			'Rien à évaluer : écris une expression avant « en », comme évaluer x^2 en x=3.'
		);
	});

	it('témoin : `.évaluer x+1 en x=2` → 3', () => {
		expect(last('.évaluer x+1 en x=2')).toBe('3');
	});
});

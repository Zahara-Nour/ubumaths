/**
 * Où écrire le nom d'un sommet dans une figure à coder (`verifier: codes`, chantier
 * `etiquettes-codes`, phase 0 validée par David le 2026-11-29,
 * `docs/wip/etiquettes-codes-progress.md`).
 *
 * Le nom va au milieu du plus grand vide entre les côtés du sommet, jamais dans un coin que
 * l'élève doit coder quand il reste un autre vide : il ne touche ni le carré ni les arcs.
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionShapes } from '../positions';
import { codesNamePositions } from '../codes';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';
import type { CodesCheck } from '#lib/ubumark/types/construction.ts';

// ============================================================================
// Constantes
// ============================================================================

/** Losange (carré posé sur une pointe) : B en bas, D en haut */
const LOSANGE = [
	'A = point(2, 4)',
	'B = point(5, 1)',
	'C = point(8, 4)',
	'D = point(5, 7)',
	'polygone(A, B, C, D)'
];

/** Triangle ABC et sa hauteur [AH] : H sur [BC] */
const HAUTEUR = [
	'A = point(3, 6)',
	'B = point(0, 1)',
	'C = point(9, 1)',
	'H = point(3, 1)',
	'polygone(A, B, C)',
	'segment(A, H)'
];

/** Deux segments perpendiculaires qui se croisent en O */
const CROIX = [
	'A = point(1, 3)',
	'B = point(9, 3)',
	'C = point(5, 6)',
	'D = point(5, 0)',
	'O = point(5, 3)',
	'segment(A, B)',
	'segment(O, C)',
	'segment(O, D)'
];

// ============================================================================
// Functions
// ============================================================================

function figure(verifier: string, body: string[]): string {
	return ['fenetre: 0 ; 10 ; 0 ; 8', 'outils: codes', `verifier: ${verifier}`, '---', ...body].join(
		'\n'
	);
}

function positionsOf(verifier: string, body: string[]) {
	const source = figure(verifier, body);
	const { spec, errors } = readConstructionHeader(source);
	expect(errors).toEqual([]);
	const check = spec.checks.find((c) => c.kind === 'codes') as CodesCheck;
	return codesNamePositions(check, constructionShapes(source));
}

// ============================================================================
// Tests
// ============================================================================

describe('codesNamePositions : le nom d’un sommet hors des coins', () => {
	it('losange : chaque nom à l’extérieur, B en bas, D en haut', () => {
		const at = positionsOf('codes AB = BC = CD = DA ; angle droit B', LOSANGE);
		expect(Object.fromEntries(at)).toEqual({
			A: 'left',
			B: 'bottom',
			C: 'right',
			D: 'top'
		});
	});

	it('triangle : B en bas à gauche ; C, angle aigu ouvert vers la gauche, à droite', () => {
		const at = positionsOf('codes angle droit AHB', HAUTEUR);
		expect(at.get('B')).toBe('bottom-left');
		expect(at.get('C')).toBe('right');
	});

	it('pied d’une hauteur : H en dessous, là où il n’y a aucun côté ; A au-dessus', () => {
		const at = positionsOf('codes angle droit AHB', HAUTEUR);
		expect(at.get('H')).toBe('bottom');
		expect(at.get('A')).toBe('top');
	});

	it('point où se croisent deux segments : jamais dans le coin à coder', () => {
		// Le coin AOC est en haut à gauche, BOC en haut à droite
		expect(positionsOf('codes angle droit AOC', CROIX).get('O')).not.toBe('top-left');
		expect(positionsOf('codes angle droit BOC', CROIX).get('O')).not.toBe('top-right');
		expect(['top-left', 'top-right', 'bottom-left', 'bottom-right']).toContain(
			positionsOf('codes angle droit BOC', CROIX).get('O')
		);
	});

	it('bout d’un seul côté : le nom dans son prolongement', () => {
		const at = positionsOf('codes angle droit AOC', CROIX);
		expect(at.get('A')).toBe('left');
		expect(at.get('B')).toBe('right');
		expect(at.get('C')).toBe('top');
		expect(at.get('D')).toBe('bottom');
	});

	it('sans vérification de codes : la même règle, sans coin à éviter', () => {
		const source = figure('codes AB = BC', LOSANGE);
		expect(Object.fromEntries(codesNamePositions(null, constructionShapes(source)))).toEqual({
			A: 'left',
			B: 'bottom',
			C: 'right',
			D: 'top'
		});
	});
});

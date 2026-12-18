/**
 * Vecteur à tracer d'extrémité imposée (`tracer: vecteur u = (3 ; -2) vers B`,
 * outil 93, chantier `docs/archive/wip/outil-courbe-gestes-progress.md`) : lecture du
 * bloc, refus, réponse attendue, juge, phrases, flèche de la correction.
 */
import { describe, it, expect } from 'vitest';
import { parseCourbeContent } from '../../parser/courbe-parser';
import { isCourbeAnswerCorrect } from '../../utils/courbe-tracer';
import {
	isTracedVectorCorrect,
	readVectorExpected,
	solutionVector,
	tracedVectorMistake,
	vectorExpected
} from '../../utils/courbe-vecteur';
import {
	isCombinationVectorValue,
	isMaskedVectorValue,
	maskVectorValue
} from '../../utils/masked-value';
import { solvedOverlay } from '../../utils/courbe-solution';
import type { CourbeNode } from '../../types/courbe';

const WINDOW = ['x: -5 ; 5', 'y: -5 ; 5', 'grille: 1'];
const GRID = {
	window: { xMin: -5, xMax: 5, yMin: -5, yMax: 5 },
	grid: { x: 1, y: 1 },
	size: 'moyenne' as const
};
const block = (...lines: string[]) => parseCourbeContent(lines.join('\n'));

function spec(node: CourbeNode) {
	expect(node.errors).toEqual([]);
	expect(node.spec).not.toBeNull();
	return node.spec!;
}

function errorsOf(node: CourbeNode): string {
	expect(node.spec).toBeNull();
	return node.errors.map((e) => e.message).join(' | ');
}

describe('tracer: vecteur … vers B — lecture du bloc', () => {
	it('extrémité imposée : B pris dans points:, quel que soit l’ordre des lignes', () => {
		const s = spec(block(...WINDOW, 'tracer: vecteur u = (3 ; -2) vers B', 'points: B(2;0)'));
		expect(s.vecteur).toMatchObject({ name: 'u', coords: { x: 3, y: -2 }, to: 'B' });
		expect(s.vecteur?.end).toEqual({ x: 2, y: 0 });
		expect(s.vecteur?.origin).toBeUndefined();
	});

	it('masqué : les coordonnées seules disparaissent, `vers B` reste', () => {
		const s = spec(block(...WINDOW, 'points: B(2;0)', 'tracer: vecteur u = ? vers B'));
		expect(s.vecteur).toMatchObject({ name: 'u', coords: null, to: 'B', end: { x: 2, y: 0 } });
	});

	it('refusé : `vers B` sans B dans points:', () => {
		expect(errorsOf(block(...WINDOW, 'tracer: vecteur (3 ; 1) vers B'))).toMatch(/B.*points:/);
	});

	it('refusé : B hors d’un nœud, ou origine hors de la fenêtre', () => {
		expect(
			errorsOf(block(...WINDOW, 'points: B(0.5;2)', 'tracer: vecteur (3 ; 1) vers B'))
		).toMatch(/nœud/);
		expect(errorsOf(block(...WINDOW, 'points: B(-4;2)', 'tracer: vecteur (3 ; 1) vers B'))).toMatch(
			/vers B, l’origine sort de la fenêtre/
		);
	});

	it('refusé : `depuis` et `vers` ensemble (il ne resterait rien à poser)', () => {
		expect(
			errorsOf(
				block(...WINDOW, 'points: A(-1;2), B(2;0)', 'tracer: vecteur (3 ; -2) depuis A vers B')
			)
		).toMatch(/depuis.*vers/);
	});

	it('refusé : une combinaison avec `vers` (pas encore)', () => {
		expect(
			errorsOf(
				block(
					...WINDOW,
					'points: A(-2;-1), B(1;0), C(-1;2), D(3;3)',
					'vecteurs: u = AB, v = AC',
					'tracer: vecteur u + v vers D'
				)
			)
		).toMatch(/vers.*coordonnées/);
	});
});

describe('vers B — réponse attendue et juge', () => {
	it('réponse attendue écrite et relue', () => {
		expect(vectorExpected({ x: 3, y: -2 }, undefined, { x: 2, y: 0 })).toBe(
			'vecteur 3;-2 vers 2;0'
		);
		expect(readVectorExpected('vecteur 3;-2 vers 2;0')).toEqual({
			u: { x: 3, y: -2 },
			end: { x: 2, y: 0 }
		});
	});

	it('juste seulement si la flèche arrive en B', () => {
		expect(isTracedVectorCorrect('-1;2/2;0', 'vecteur 3;-2 vers 2;0')).toBe(true);
		expect(isTracedVectorCorrect('0;0/3;-2', 'vecteur 3;-2 vers 2;0')).toBe(false);
		expect(isTracedVectorCorrect('5;-2/2;0', 'vecteur 3;-2 vers 2;0')).toBe(false);
		expect(isCourbeAnswerCorrect('-1;2/2;0', 'vecteur 3;-2 vers 2;0')).toBe(true);
	});
});

describe('vers B — phrases de la correction', () => {
	const V = { u: { x: 3, y: -2 }, name: '', end: { x: 2, y: 0 } };

	it('juste : aucune', () => {
		expect(tracedVectorMistake('-1;2/2;0', V)).toBeNull();
	});

	it('origine manquante', () => {
		expect(tracedVectorMistake('/2;0', V)).toEqual({ text: 'Il faut placer l’origine.' });
	});

	it('origine posée sur B', () => {
		expect(tracedVectorMistake('2;0/2;0', V)).toEqual({
			text: 'Ton origine et ton extrémité sont au même endroit.'
		});
	});

	it('u compté depuis B : mauvais sens', () => {
		expect(tracedVectorMistake('5;-2/2;0', V)).toEqual({
			text: 'Ta flèche va dans le mauvais sens : elle représente le vecteur (-3 ; 2).'
		});
	});

	it('bon vecteur qui n’arrive pas en B (réponse que l’écran ne produit pas)', () => {
		expect(tracedVectorMistake('0;0/3;-2', V)).toEqual({
			text: 'Ta flèche n’arrive pas à l’extrémité imposée.'
		});
	});
});

describe('vers B — flèche de la correction', () => {
	it('arrive en B, quelle que soit l’origine de l’élève', () => {
		expect(
			solutionVector(GRID, { x: 3, y: -2 }, { x: 0, y: 0 }, undefined, { x: 2, y: 0 })
		).toEqual({ from: { x: -1, y: 2 }, to: { x: 2, y: 0 } });
	});
});

describe('vers B — corrigé (`solution: oui`, PDF de série)', () => {
	it('la flèche juste arrive en B', () => {
		const s = spec(block(...WINDOW, 'points: B(2;0)', 'tracer: vecteur u = (3 ; -2) vers B'));
		expect(solvedOverlay(s).traces).toEqual([
			{ from: { x: -1, y: 2 }, to: { x: 2, y: 0 }, arrow: true, dashed: false }
		]);
	});
});

describe('vers B — masquage d’une évaluation notée', () => {
	it('les coordonnées seules deviennent `?`, `vers B` reste', () => {
		expect(maskVectorValue('vecteur u = (3 ; -2) vers B')).toBe('vecteur u = ? vers B');
		expect(isMaskedVectorValue('vecteur u = ? vers B')).toBe(true);
		expect(isCombinationVectorValue('vecteur u = (3 ; -2) vers B')).toBe(false);
	});
});

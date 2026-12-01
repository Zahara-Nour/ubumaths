/**
 * Figure à compléter sur papier pointé triangulaire et hexagonal (outil 111, 2026-12-01)
 * =====================================================================================
 *
 * Phase 0 suivie par David (« je te suis », journal
 * `docs/wip/outil-papier-triangulaire-progress.md`) : les points attendus sont sur un
 * point du réseau ; symétrie par un axe du réseau (0°, 30°, 60°… ), symétrie centrale,
 * rotation de 60° ou 120° ; un symétrique hors du réseau est refusé à la publication ;
 * « l'axe est oblique » ne se dit pas sur ce papier ; les autres vérifications sont
 * refusées (« pas encore sur papier triangulaire »).
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { assertConstructionChecks, judgeConstruction } from '../judge';
import { SYMMETRY_FLIPPED_LATTICE_FEEDBACK, SYMMETRY_OBLIQUE_FEEDBACK } from '../symmetry';
import { rotationSenseFeedback } from '../point';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';

const H = Math.sqrt(3) / 2;

function checksOf(source: string) {
	const { spec, errors } = readConstructionHeader(source);
	expect(errors).toEqual([]);
	return spec.checks;
}

function judge(source: string, answer: string) {
	return judgeConstruction(
		checksOf(source),
		constructionPositions(source),
		answer,
		constructionShapes(source),
		constructionExpected(source)
	);
}

function assertAuthor(source: string) {
	assertConstructionChecks(
		checksOf(source),
		constructionPositions(source),
		constructionShapes(source),
		constructionExpected(source)
	);
}

const figure = (paper: string, tools: string, verifier: string[], body: string[]) =>
	[
		'fenetre: 0 ; 8 ; 0 ; 6',
		'grille: 1',
		`papier: ${paper}`,
		`outils: ${tools}`,
		...verifier.map((v) => `verifier: ${v}`),
		'---',
		...body
	].join('\n');

/** Axe d à 60° par P (2 ; 0) : une ligne du réseau */
const AXIS_60 = ['P = point(2, 0)', 'Q = point(2.5, sqrt(3)/2)', 'd = droite(P, Q)'];
const pt = (x: number, y: number) => `point(${x};${y})`;
const seg = (x1: number, y1: number, x2: number, y2: number) => `segment(${x1};${y1};${x2};${y2})`;

describe('points à placer sur papier triangulaire', () => {
	const SYM = figure(
		'triangulaire',
		'point',
		["point A' = symetrie(A, axe=d)"],
		[...AXIS_60, 'A = point(4, 0)']
	);

	it('symétrique par un axe à 60° : (1 ; √3) attendu, publiable', () => {
		expect(() => assertAuthor(SYM)).not.toThrow();
	});

	it('point du réseau touché au bon endroit : juste', () => {
		expect(judge(SYM, pt(1, 2 * H)).status).toBe('correct');
	});

	it('point voisin : faux', () => {
		expect(judge(SYM, pt(1.5, H)).status).toBe('incorrect');
	});

	it('axe à 45° : le symétrique tombe hors du réseau → refus à la publication', () => {
		const source = figure(
			'triangulaire',
			'point',
			["point A' = symetrie(A, axe=d)"],
			['P = point(2, 0)', 'Q = point(3, 1)', 'd = droite(P, Q)', 'A = point(4, 0)']
		);
		expect(() => assertAuthor(source)).toThrow(/n’est pas sur un point du papier/);
	});

	it('rotation de 60° autour d’un point du réseau : publiable et jugée', () => {
		const source = figure(
			'triangulaire',
			'point',
			["point A' = rotation(A, centre=O, angle=60)"],
			['O = point(2, 0)', 'A = point(4, 0)']
		);
		expect(() => assertAuthor(source)).not.toThrow();
		expect(judge(source, pt(3, 2 * H)).status).toBe('correct');
		expect(judge(source, pt(4, 2 * H)).status).toBe('incorrect');
	});

	it('rotation dans le mauvais sens : le message du sens (pas « pas à sa place »)', () => {
		// O (4 ; √3), A (6 ; √3) : +60° → (5 ; 2√3), −60° → (5 ; 0)
		const source = figure(
			'triangulaire',
			'point',
			["point A' = rotation(A, centre=O, angle=60)"],
			['O = point(4, sqrt(3))', 'A = point(6, sqrt(3))']
		);
		expect(() => assertAuthor(source)).not.toThrow();
		expect(judge(source, pt(5, 4 * H)).status).toBe('correct');
		const verdict = judge(source, pt(5, 0));
		expect(verdict.status).toBe('incorrect');
		expect(verdict.feedback).toBe(rotationSenseFeedback(60));
	});

	it('symétrie centrale : publiable', () => {
		const source = figure(
			'triangulaire',
			'point',
			["point A' = symetrie(A, centre=O)"],
			['O = point(3.5, sqrt(3)/2)', 'A = point(2, 0)']
		);
		expect(() => assertAuthor(source)).not.toThrow();
		expect(judge(source, pt(5, 2 * H)).status).toBe('correct');
	});
});

describe('points à placer sur papier hexagonal', () => {
	it('symétrique au centre d’un hexagone (pas de point) → refus à la publication', () => {
		const source = figure(
			'hexagonal',
			'point',
			["point A' = symetrie(A, centre=O)"],
			['O = point(3, 0)', 'A = point(2, 0)']
		);
		expect(() => assertAuthor(source)).toThrow(/n’est pas sur un point du papier/);
	});

	it('symétrique sur un point du nid d’abeille : publiable et jugé', () => {
		// (0 ; 0) et (2 ; 0) sont des points, (1 ; 0) un centre
		const source = figure(
			'hexagonal',
			'point',
			["point A' = symetrie(A, centre=O)"],
			['O = point(1, 0)', 'A = point(0, 0)']
		);
		expect(() => assertAuthor(source)).not.toThrow();
		expect(judge(source, pt(2, 0)).status).toBe('correct');
	});
});

describe('symétrique d’une figure sur papier triangulaire', () => {
	// Axe à 60° par (4 ; 0) ; ligne brisée A (5 ; 0), B (7 ; 0), C (6,5 ; √3/2) →
	// A' (3,5 ; √3/2), B' (2,5 ; 3√3/2), C' (3,5 ; 3√3/2)
	const SOURCE = figure(
		'triangulaire',
		'segment',
		['symetrique par d'],
		[
			'P = point(4, 0)',
			'Q = point(4.5, sqrt(3)/2)',
			'd = droite(P, Q)',
			'A = point(5, 0)',
			'B = point(7, 0)',
			'C = point(6.5, sqrt(3)/2)',
			's = segment(A, B)',
			't = segment(B, C)'
		]
	);

	it('publiable', () => {
		expect(() => assertAuthor(SOURCE)).not.toThrow();
	});

	it('image juste : juste', () => {
		const answer = [seg(3.5, H, 2.5, 3 * H), seg(2.5, 3 * H, 3.5, 3 * H)].join('|');
		expect(judge(SOURCE, answer).status).toBe('correct');
	});

	it('retournée par la verticale de P : pas « l’axe est oblique », le message du réseau', () => {
		const verdict = judge(SOURCE, [seg(3, 0, 1, 0), seg(1, 0, 1.5, H)].join('|'));
		expect(verdict.status).toBe('incorrect');
		expect(verdict.feedback).not.toBe(SYMMETRY_OBLIQUE_FEEDBACK);
		expect(verdict.feedback).toBe(SYMMETRY_FLIPPED_LATTICE_FEEDBACK);
	});
});

describe('vérifications pas encore permises sur papier triangulaire', () => {
	it('carré, translation, droite : refus à la publication', () => {
		const body = ['A = point(2, 0)', 'B = point(3, 0)'];
		for (const [verifier, tools] of [
			['carre A ; B', 'segment'],
			['translation de A vers B', 'segment'],
			['droite_par A ; B', 'droite']
		]) {
			const source = figure('triangulaire', tools, [verifier], [...body, 's = segment(A, B)']);
			expect(() => assertAuthor(source), verifier).toThrow(/pas encore sur papier triangulaire/);
		}
	});

	it('papier hexagonal : le message nomme l’hexagonal', () => {
		const source = figure(
			'hexagonal',
			'segment',
			['carre A ; B'],
			['A = point(0, 0)', 'B = point(-1, 0)']
		);
		expect(() => assertAuthor(source)).toThrow(/pas encore sur papier hexagonal/);
	});
});

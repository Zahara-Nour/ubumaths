/**
 * Juge d'une case « figure » : symétrique d'une droite, d'une demi-droite, d'un
 * cercle (`verifier: symetrique par d`, outil n° 1, chantier `outil-figure-controles`,
 * phase 0 validée par David le 2026-11-30, `docs/archive/wip/outil-figure-controles/outil-figure-controles-progress.md`
 * § 1a).
 *
 * `symetrique par d` transforme aussi les droites, demi-droites et cercles visibles de
 * la figure (sauf l'axe) : l'élève trace la droite image à l'outil Droite, la
 * demi-droite à l'outil Demi-droite, le cercle au compas. Figures écrites comme le prof
 * les écrit, positions par le vrai registre.
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionPositions, constructionShapes } from '../positions';
import { assertConstructionChecks, judgeConstruction } from '../judge';
import {
	SYMMETRY_CIRCLE_CENTER_FEEDBACK,
	SYMMETRY_CIRCLE_RADIUS_FEEDBACK,
	SYMMETRY_LINE_NOT_SEGMENT_FEEDBACK,
	SYMMETRY_MISSING_FEEDBACK,
	SYMMETRY_NOT_IN_PLACE_FEEDBACK,
	SYMMETRY_RAY_WRONG_SIDE_FEEDBACK,
	SYMMETRY_SLID_CENTRAL_FEEDBACK,
	SYMMETRY_SLID_FEEDBACK
} from '../symmetry';
import { solutionCircles, solutionLines } from '../drawing';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';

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
		constructionShapes(source)
	);
}

function assertChecks(source: string) {
	assertConstructionChecks(
		checksOf(source),
		constructionPositions(source),
		constructionShapes(source)
	);
}

function figure(body: string[], header: string[] = []): string {
	return [
		'fenetre: 0 ; 12 ; 0 ; 8',
		'grille: 1',
		...header,
		'verifier: symetrique par d',
		'---',
		'P = point(6, 0)',
		'Q = point(6, 8)',
		'd = droite(P, Q)',
		...body
	].join('\n');
}

const seg = (x1: number, y1: number, x2: number, y2: number) => `segment(${x1};${y1};${x2};${y2})`;
const line = (x1: number, y1: number, x2: number, y2: number) => `droite(${x1};${y1};${x2};${y2})`;
const ray = (x1: number, y1: number, x2: number, y2: number) =>
	`demidroite(${x1};${y1};${x2};${y2})`;
const circle = (cx: number, cy: number, x: number, y: number) => `cercle(${cx};${cy};${x};${y})`;

// Droite (AB), A(2 ; 1), B(4 ; 5), axe x = 6 : image par (10 ; 1) et (8 ; 5)
const LINE = figure(
	['A = point(2, 1)', 'B = point(4, 5)', 'm = droite(A, B)'],
	['outils: segment, droite']
);

// Demi-droite [CE), C(2 ; 2), E(4 ; 3) : image d'origine (10 ; 2), par (8 ; 3)
const RAY = figure(
	['C = point(2, 2)', 'E = point(4, 3)', 'demidroite(C, E)'],
	['outils: segment, demidroite']
);

// Cercle de centre O(3 ; 4) passant par M(3 ; 6) : image de centre (9 ; 4), rayon 2
const CIRCLE = figure(
	['O = point(3, 4)', 'M = point(3, 6)', 'cercle(O, passant=M)'],
	['outils: segment, compas']
);

describe('symétrique d’une droite', () => {
	it('la droite image, par deux de ses points : juste', () => {
		expect(judge(LINE, line(10, 1, 8, 5))).toEqual({ status: 'correct' });
		expect(judge(LINE, line(9, 3, 8, 5))).toEqual({ status: 'correct' });
	});

	it('un segment posé sur la droite image : « une droite ne s’arrête pas »', () => {
		expect(judge(LINE, seg(10, 1, 8, 5))).toEqual({
			status: 'incorrect',
			feedback: SYMMETRY_LINE_NOT_SEGMENT_FEEDBACK
		});
	});

	it('la droite glissée (parallèle à la droite de départ) : « ta figure a glissé »', () => {
		expect(judge(LINE, line(8, 1, 10, 5))).toEqual({
			status: 'incorrect',
			feedback: SYMMETRY_SLID_FEEDBACK
		});
	});

	it('une autre droite : il manque le symétrique ; rien : vide', () => {
		expect(judge(LINE, line(0, 0, 1, 1))).toEqual({
			status: 'incorrect',
			feedback: SYMMETRY_MISSING_FEEDBACK
		});
		expect(judge(LINE, '')).toEqual({ status: 'empty' });
	});

	it('droite repassée sur la droite de départ : sans effet', () => {
		expect(judge(LINE, [line(2, 1, 4, 5), line(10, 1, 8, 5)].join('|'))).toEqual({
			status: 'correct'
		});
	});

	it('la correction trace la droite image', () => {
		const lines = solutionLines(
			checksOf(LINE),
			constructionPositions(LINE),
			[],
			constructionShapes(LINE)
		);
		expect(lines).toHaveLength(1);
		expect(lines[0].kind).toBe('droite');
		expect(judge(LINE, line(lines[0].x1, lines[0].y1, lines[0].x2, lines[0].y2))).toEqual({
			status: 'correct'
		});
	});
});

describe('symétrique d’une demi-droite', () => {
	it('d’origine l’image de l’origine, du bon côté : juste', () => {
		expect(judge(RAY, ray(10, 2, 8, 3))).toEqual({ status: 'correct' });
		expect(judge(RAY, ray(10, 2, 6, 4))).toEqual({ status: 'correct' });
	});

	it('du bon point, mauvais côté : message', () => {
		expect(judge(RAY, ray(10, 2, 12, 1))).toEqual({
			status: 'incorrect',
			feedback: SYMMETRY_RAY_WRONG_SIDE_FEEDBACK
		});
	});

	it('ailleurs : pas à sa place', () => {
		expect(judge(RAY, ray(9, 2, 7, 3))).toEqual({
			status: 'incorrect',
			feedback: SYMMETRY_NOT_IN_PLACE_FEEDBACK
		});
	});

	it('rien : vide ; un segment de l’image seulement : il manque le symétrique', () => {
		expect(judge(RAY, '')).toEqual({ status: 'empty' });
		expect(judge(RAY, seg(10, 2, 8, 3))).toEqual({
			status: 'incorrect',
			feedback: SYMMETRY_NOT_IN_PLACE_FEEDBACK
		});
	});

	it('la correction trace la demi-droite image', () => {
		const lines = solutionLines(
			checksOf(RAY),
			constructionPositions(RAY),
			[],
			constructionShapes(RAY)
		);
		expect(lines).toEqual([{ kind: 'demidroite', x1: 10, y1: 2, x2: 8, y2: 3 }]);
	});
});

describe('symétrique d’un cercle', () => {
	it('même rayon, centre image : juste', () => {
		expect(judge(CIRCLE, circle(9, 4, 9, 6))).toEqual({ status: 'correct' });
		expect(judge(CIRCLE, circle(9, 4, 11, 4))).toEqual({ status: 'correct' });
	});

	it('bon centre, autre rayon : « même rayon »', () => {
		expect(judge(CIRCLE, circle(9, 4, 9, 7))).toEqual({
			status: 'incorrect',
			feedback: SYMMETRY_CIRCLE_RADIUS_FEEDBACK
		});
	});

	it('même rayon, centre ailleurs : le message nomme le centre de départ', () => {
		expect(judge(CIRCLE, circle(8, 4, 8, 6))).toEqual({
			status: 'incorrect',
			feedback: SYMMETRY_CIRCLE_CENTER_FEEDBACK('O')
		});
	});

	it('cercle repassé sur le cercle de départ : sans effet ; seul, il manque', () => {
		expect(judge(CIRCLE, circle(3, 4, 3, 6))).toEqual({
			status: 'incorrect',
			feedback: SYMMETRY_MISSING_FEEDBACK
		});
		expect(judge(CIRCLE, [circle(3, 4, 3, 6), circle(9, 4, 9, 6)].join('|'))).toEqual({
			status: 'correct'
		});
	});

	it('la correction trace le cercle image', () => {
		const circles = solutionCircles(
			checksOf(CIRCLE),
			undefined,
			constructionPositions(CIRCLE),
			constructionShapes(CIRCLE)
		);
		expect(circles).toHaveLength(1);
		expect(circles[0].center.x).toBeCloseTo(9);
		expect(circles[0].center.y).toBeCloseTo(4);
		expect(circles[0].radius).toBeCloseTo(2);
	});
});

describe('figure mêlée : triangle, droite et cercle', () => {
	const MIXED = figure(
		[
			'A = point(2, 1)',
			'B = point(4, 5)',
			'm = droite(A, B)',
			'O = point(3, 4)',
			'M = point(3, 6)',
			'cercle(O, passant=M)',
			'segment(A, M)'
		],
		['outils: segment, droite, compas']
	);
	const ALL = [line(10, 1, 8, 5), circle(9, 4, 9, 6), seg(10, 1, 9, 6)];

	it('tout tracé : juste ; une pièce qui manque : faux', () => {
		expect(judge(MIXED, ALL.join('|'))).toEqual({ status: 'correct' });
		expect(judge(MIXED, ALL.slice(1).join('|')).status).toBe('incorrect');
		expect(judge(MIXED, [ALL[0], ALL[2]].join('|')).status).toBe('incorrect');
		expect(judge(MIXED, ALL.slice(0, 2).join('|')).status).toBe('incorrect');
	});
});

describe('symétrie centrale d’une droite', () => {
	const CENTRAL = [
		'fenetre: 0 ; 12 ; 0 ; 8',
		'grille: 1',
		'outils: segment, droite',
		'verifier: symetrique par O',
		'---',
		'O = point(6, 4)',
		'A = point(2, 1)',
		'B = point(4, 5)',
		'droite(A, B)'
	].join('\n');

	it('la droite image : juste ; une parallèle ailleurs : glissée', () => {
		// Image : par (10 ; 7) et (8 ; 3)
		expect(judge(CENTRAL, line(10, 7, 8, 3))).toEqual({ status: 'correct' });
		expect(judge(CENTRAL, line(9, 7, 7, 3))).toEqual({
			status: 'incorrect',
			feedback: SYMMETRY_SLID_CENTRAL_FEEDBACK
		});
	});
});

describe('erreurs d’auteur', () => {
	it('une droite seule, sans autre trait : admise (il y a quelque chose à transformer)', () => {
		expect(() => assertChecks(LINE)).not.toThrow();
		expect(() => assertChecks(RAY)).not.toThrow();
		expect(() => assertChecks(CIRCLE)).not.toThrow();
	});

	it('la palette n’a pas l’outil de l’image', () => {
		const noDroite = figure(['A = point(2, 1)', 'B = point(4, 5)', 'droite(A, B)']);
		expect(() => assertChecks(noDroite)).toThrow('outils:');
		const noRay = figure(['C = point(2, 2)', 'E = point(4, 3)', 'demidroite(C, E)']);
		expect(() => assertChecks(noRay)).toThrow('demidroite');
		const noCompas = figure(['O = point(3, 4)', 'M = point(3, 6)', 'cercle(O, passant=M)']);
		expect(() => assertChecks(noCompas)).toThrow('compas');
	});

	it('une droite perpendiculaire à l’axe est sa propre image : déjà symétrique', () => {
		const self = figure(
			['A = point(2, 3)', 'B = point(4, 3)', 'droite(A, B)'],
			['outils: segment, droite']
		);
		expect(() => assertChecks(self)).toThrow('déjà symétrique');
	});

	it('le centre de l’image hors du quadrillage ou de la fenêtre : refusé', () => {
		const away = figure(
			['O = point(0.5, 4)', 'M = point(0.5, 6)', 'cercle(O, passant=M)'],
			['outils: segment, compas']
		);
		expect(() => assertChecks(away)).toThrow('nœud du quadrillage');
	});
});

describe('revue : image invariante, déjà tracée par la figure', () => {
	// Le segment [CE], C(2 ; 6), E(4 ; 7) : image (10 ; 6)–(8 ; 7)
	const withSegment = (body: string[], header: string[], by = 'd') =>
		figure([...body, 'C = point(2, 6)', 'E = point(4, 7)', 'segment(C, E)'], header).replace(
			'symetrique par d',
			`symetrique par ${by}`
		);
	const SEGMENT_IMAGE = seg(10, 6, 8, 7);

	it('droite perpendiculaire à l’axe : seule l’image du segment, juste', () => {
		const source = withSegment(
			['A = point(2, 3)', 'B = point(4, 3)', 'droite(A, B)'],
			['outils: segment, droite']
		);
		expect(judge(source, SEGMENT_IMAGE)).toEqual({ status: 'correct' });
	});

	it('cercle centré sur l’axe : juste', () => {
		const source = withSegment(
			['O = point(6, 4)', 'M = point(6, 5)', 'cercle(O, passant=M)'],
			['outils: segment, compas']
		);
		expect(judge(source, SEGMENT_IMAGE)).toEqual({ status: 'correct' });
	});

	it('demi-droite portée par l’axe, vers le haut… son image va vers le haut aussi : juste', () => {
		const source = withSegment(
			['R = point(6, 2)', 'S = point(6, 3)', 'demidroite(R, S)'],
			['outils: segment, demidroite']
		);
		expect(judge(source, SEGMENT_IMAGE)).toEqual({ status: 'correct' });
	});

	it('symétrie centrale, droite par le centre : juste', () => {
		const source = [
			'fenetre: 0 ; 12 ; 0 ; 8',
			'grille: 1',
			'outils: segment, droite',
			'verifier: symetrique par O',
			'---',
			'O = point(6, 4)',
			'A = point(4, 3)',
			'droite(A, O)',
			'C = point(2, 6)',
			'E = point(4, 7)',
			'segment(C, E)'
		].join('\n');
		// Image de [CE] par le demi-tour autour de O : (10 ; 2)–(8 ; 1)
		expect(judge(source, seg(10, 2, 8, 1))).toEqual({ status: 'correct' });
	});
});

describe('revue : image intraçable sur quadrillage (erreur d’auteur)', () => {
	it('cercle dont le rayon ne mène à aucun nœud', () => {
		const source = figure(['O = point(3, 4)', 'cercle(O, rayon=1.5)'], ['outils: segment, compas']);
		expect(() => assertChecks(source)).toThrow('nœud');
	});

	it('droite image qui ne passe pas par deux nœuds', () => {
		const source = figure(
			['A = point(2, 1)', 'B = point(2.5, 3.7)', 'droite(A, B)'],
			['outils: segment, droite']
		);
		expect(() => assertChecks(source)).toThrow('nœud');
	});
});

describe('revue : traits de trop et noms', () => {
	it('un segment posé sur la droite image, en plus de la droite : pas à sa place', () => {
		expect(judge(LINE, [line(10, 1, 8, 5), seg(10, 1, 9, 3)].join('|'))).toEqual({
			status: 'incorrect',
			feedback: SYMMETRY_NOT_IN_PLACE_FEEDBACK
		});
	});

	it('centre du cercle sur un point caché : le message ne le nomme pas', () => {
		const source = figure(
			['O = point(3, 4, visible=faux)', 'M = point(3, 6)', 'cercle(O, passant=M)'],
			['outils: segment, compas']
		);
		expect(judge(source, circle(8, 4, 8, 6))).toEqual({
			status: 'incorrect',
			feedback: SYMMETRY_CIRCLE_CENTER_FEEDBACK(null)
		});
	});
});

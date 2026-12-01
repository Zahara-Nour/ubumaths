/**
 * Juge d'une case « figure » : image par une translation, tracée
 * (`verifier: translation de A vers B`, outil n° 1, chantier `outil-figure-controles`,
 * phase 0 validée par David le 2026-11-30, `docs/archive/wip/outil-figure-controles/outil-figure-controles-progress.md`
 * § 1b).
 *
 * L'élève trace au segment, sur quadrillage seulement, l'image de tout ce qui est tracé
 * (sauf le vecteur) par la translation qui transforme A en B. Figures écrites comme le
 * prof les écrit, positions par le vrai registre.
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionPositions, constructionShapes } from '../positions';
import { assertConstructionChecks, judgeConstruction } from '../judge';
import {
	TRANSLATION_ARROW_MOVED_FEEDBACK,
	TRANSLATION_FLIPPED_FEEDBACK,
	TRANSLATION_MISSING_FEEDBACK,
	TRANSLATION_NOT_IN_PLACE_FEEDBACK,
	TRANSLATION_OTHER_VECTOR_FEEDBACK,
	TRANSLATION_REVERSED_FEEDBACK
} from '../symmetry';
import { OVERSHOOT_FEEDBACK } from '../polygon';
import { solutionLines } from '../drawing';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';

function checksOf(source: string) {
	const { spec, errors } = readConstructionHeader(source);
	expect(errors).toEqual([]);
	return spec.checks;
}

function headerErrors(source: string): string[] {
	return readConstructionHeader(source).errors.map((e) => e.message);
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

const seg = (x1: number, y1: number, x2: number, y2: number) => `segment(${x1};${y1};${x2};${y2})`;
const answer = (...segments: string[]) => segments.join('|');

/**
 * Triangle EFG, E(4 ; 3), F(7 ; 3), G(4 ; 5) ; flèche de A(1 ; 6) vers B(4 ; 7) :
 * 3 carreaux à droite, 1 en haut. Image E'(7 ; 4), F'(10 ; 4), G'(4+3 ; 6).
 */
function figure(check = 'translation de A vers B', extra: string[] = [], header: string[] = []) {
	return [
		'fenetre: 0 ; 12 ; 0 ; 8',
		'grille: 1',
		...header,
		`verifier: ${check}`,
		'---',
		'E = point(4, 3)',
		'F = point(7, 3)',
		'G = point(4, 5)',
		'polygone(E, F, G)',
		'A = point(1, 6)',
		'B = point(4, 7)',
		'u = vecteur(A, B)',
		...extra
	].join('\n');
}

const TRIANGLE = figure();
const IMAGE = [seg(7, 4, 10, 4), seg(10, 4, 7, 6), seg(7, 6, 7, 4)];

describe('translation : lecture de la ligne verifier:', () => {
	it('translation de A vers B, et avec une liste de points', () => {
		expect(checksOf(TRIANGLE)).toEqual([
			{ kind: 'translation', from: 'A', to: 'B', line: expect.any(Number) }
		]);
		expect(checksOf(figure('translation E ; F de A vers B'))).toEqual([
			{ kind: 'translation', from: 'A', to: 'B', points: ['E', 'F'], line: expect.any(Number) }
		]);
	});

	it('mal écrite : message qui donne la forme', () => {
		expect(headerErrors(figure('translation par AB')).join(' ')).toContain(
			'translation de A vers B'
		);
		expect(headerErrors(figure('translation de A vers A')).join(' ')).toContain('différents');
	});

	it('sur papier uni : erreur d’auteur (quadrillage seulement)', () => {
		const plain = TRIANGLE.replace('grille: 1\n', '');
		expect(headerErrors(plain).join(' ')).toContain('quadrillage');
	});

	it('avec un autre outil que le segment : erreur d’auteur', () => {
		expect(headerErrors(figure(undefined, [], ['outils: segment, compas'])).join(' ')).toContain(
			'outil'
		);
	});
});

describe('translation : juste', () => {
	it('l’image au segment, à sa place', () => {
		expect(judge(TRIANGLE, answer(...IMAGE))).toEqual({ status: 'correct' });
	});

	it('l’image en morceaux : juste', () => {
		expect(judge(TRIANGLE, answer(seg(7, 4, 8, 4), seg(8, 4, 10, 4), IMAGE[1], IMAGE[2]))).toEqual({
			status: 'correct'
		});
	});

	it('traits repassés sur la figure ou sur la flèche : sans effet', () => {
		expect(judge(TRIANGLE, answer(...IMAGE, seg(4, 3, 7, 3), seg(1, 6, 4, 7)))).toEqual({
			status: 'correct'
		});
	});

	it('la flèche tracée en segment [AB] par l’auteur : pas à transformer', () => {
		const withSegment = figure(undefined, ['segment(A, B)']);
		expect(judge(withSegment, answer(...IMAGE))).toEqual({ status: 'correct' });
	});

	it('revue : triangle ABC par la translation de A vers B, le côté [AB] se transforme aussi', () => {
		const abc = [
			'fenetre: 0 ; 12 ; 0 ; 8',
			'grille: 1',
			'verifier: translation de A vers B',
			'---',
			'A = point(1, 1)',
			'B = point(4, 2)',
			'C = point(2, 4)',
			'polygone(A, B, C)'
		].join('\n');
		// Image : B(4 ; 2), B'(7 ; 3), C'(5 ; 5)
		expect(judge(abc, answer(seg(4, 2, 7, 3), seg(7, 3, 5, 5), seg(5, 5, 4, 2)))).toEqual({
			status: 'correct'
		});
		expect(judge(abc, answer(seg(7, 3, 5, 5), seg(5, 5, 4, 2)))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_MISSING_FEEDBACK
		});
	});

	it('liste de points : seulement les traits entre ces points', () => {
		expect(judge(figure('translation E ; F de A vers B'), seg(7, 4, 10, 4))).toEqual({
			status: 'correct'
		});
	});
});

describe('translation : erreurs', () => {
	it('glissée dans l’autre sens : « mauvais sens »', () => {
		// −(3 ; 1) : E(1 ; 2), F(4 ; 2), G(1 ; 4)
		expect(judge(TRIANGLE, answer(seg(1, 2, 4, 2), seg(4, 2, 1, 4), seg(1, 4, 1, 2)))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_REVERSED_FEEDBACK('A', 'B')
		});
	});

	it('glissée d’un autre vecteur : « pas de A vers B »', () => {
		// (3 ; 0) : E(7 ; 3), F(10 ; 3), G(7 ; 5)
		expect(judge(TRIANGLE, answer(seg(7, 3, 10, 3), seg(10, 3, 7, 5), seg(7, 5, 7, 3)))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_OTHER_VECTOR_FEEDBACK('A', 'B')
		});
	});

	it('retournée par une verticale : « sans la retourner »', () => {
		// Par x = 7 : E(10 ; 3), F(7 ; 3), G(10 ; 5)
		expect(judge(TRIANGLE, answer(seg(10, 3, 7, 3), seg(7, 3, 10, 5), seg(10, 5, 10, 3)))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_FLIPPED_FEEDBACK
		});
	});

	it('retournée puis glissée : « sans la retourner »', () => {
		// Par x = 7, puis un carreau vers le haut : E(10 ; 4), F(7 ; 4), G(10 ; 6)
		expect(judge(TRIANGLE, answer(seg(10, 4, 7, 4), seg(7, 4, 10, 6), seg(10, 6, 10, 4)))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_FLIPPED_FEEDBACK
		});
	});

	it('retournée par une oblique, ou par un demi-tour : « sans la retourner »', () => {
		// Par la droite y = x : E(3 ; 4), F(3 ; 7), G(5 ; 4)
		expect(judge(TRIANGLE, answer(seg(3, 4, 3, 7), seg(3, 7, 5, 4), seg(5, 4, 3, 4)))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_FLIPPED_FEEDBACK
		});
		// Demi-tour autour de (8 ; 4) : E(12 ; 5), F(9 ; 5), G(12 ; 3)
		expect(judge(TRIANGLE, answer(seg(12, 5, 9, 5), seg(9, 5, 12, 3), seg(12, 3, 12, 5)))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_FLIPPED_FEEDBACK
		});
	});

	it('un trait ailleurs : « pas à sa place »', () => {
		expect(judge(TRIANGLE, answer(...IMAGE, seg(0, 0, 2, 0)))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_NOT_IN_PLACE_FEEDBACK
		});
	});

	it('incomplète : « il manque » ; qui dépasse : message d’aujourd’hui', () => {
		expect(judge(TRIANGLE, answer(IMAGE[0], IMAGE[1]))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_MISSING_FEEDBACK
		});
		expect(judge(TRIANGLE, answer(seg(7, 4, 11, 4), IMAGE[1], IMAGE[2]))).toEqual({
			status: 'incorrect',
			feedback: OVERSHOOT_FEEDBACK
		});
	});

	it('rien de tracé : vide', () => {
		expect(judge(TRIANGLE, '')).toEqual({ status: 'empty' });
	});

	it('messages : les noms de l’auteur', () => {
		expect(TRANSLATION_REVERSED_FEEDBACK('A', 'B')).toBe(
			'Tu as fait glisser dans le mauvais sens : la translation va de A vers B.'
		);
		expect(TRANSLATION_OTHER_VECTOR_FEEDBACK('A', 'B')).toBe(
			'Ta figure a bien glissé, mais pas de A vers B : compte les carreaux.'
		);
		expect(TRANSLATION_MISSING_FEEDBACK).toBe('Il manque une partie de l’image.');
		expect(TRANSLATION_FLIPPED_FEEDBACK).toBe(
			'Une translation fait glisser la figure sans la retourner.'
		);
	});
});

describe('translation : erreurs d’auteur', () => {
	it('figure bien écrite : aucune', () => {
		expect(() => assertChecks(TRIANGLE)).not.toThrow();
	});

	it('A ou B inconnu', () => {
		expect(() => assertChecks(figure('translation de A vers C'))).toThrow('C');
	});

	it('image hors de la fenêtre', () => {
		const far = figure(undefined, [], []).replace('B = point(4, 7)', 'B = point(9, 7)');
		expect(() => assertChecks(far)).toThrow('fenêtre');
	});

	it('vecteur qui ne va pas de nœud à nœud : image hors des nœuds', () => {
		const half = figure(undefined, [], []).replace('B = point(4, 7)', 'B = point(3.5, 7)');
		expect(() => assertChecks(half)).toThrow('nœud');
	});

	it('une droite ou un cercle dans la figure : seulement des segments et des polygones', () => {
		const withLine = figure(undefined, ['droite(E, G)']);
		expect(() => assertChecks(withLine)).toThrow('segments');
		// Avec une liste de points, la droite n'est pas à transformer : rien à redire
		expect(() =>
			assertChecks(figure('translation E ; F ; G de A vers B', ['droite(E, G)']))
		).not.toThrow();
	});
});

describe('translation : correction', () => {
	it('la bonne figure : l’image, jugée juste', () => {
		const lines = solutionLines(
			checksOf(TRIANGLE),
			constructionPositions(TRIANGLE),
			[],
			constructionShapes(TRIANGLE)
		);
		expect(lines).toHaveLength(3);
		expect(lines.every((l) => l.kind === 'segment')).toBe(true);
		expect(judge(TRIANGLE, answer(...lines.map((l) => seg(l.x1, l.y1, l.x2, l.y2))))).toEqual({
			status: 'correct'
		});
	});
});

/**
 * Décision de David (2026-11-30, § 3, décision 1) : l'image de la flèche tracée en plus
 * a son message, réponse fausse. La flèche A(1 ; 6) → B(4 ; 7) a pour image [B ; (7 ; 8)].
 */
describe('translation : la flèche déplacée', () => {
	it('image juste et image de la flèche en plus : « elle ne se déplace pas »', () => {
		expect(judge(TRIANGLE, answer(...IMAGE, seg(4, 7, 7, 8)))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_ARROW_MOVED_FEEDBACK
		});
	});

	it('tracée dans l’autre sens, ou seule : même message', () => {
		expect(judge(TRIANGLE, answer(...IMAGE, seg(7, 8, 4, 7)))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_ARROW_MOVED_FEEDBACK
		});
		expect(judge(TRIANGLE, answer(seg(4, 7, 7, 8)))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_ARROW_MOVED_FEEDBACK
		});
	});

	it('avec un autre trait faux : le message de ce trait', () => {
		expect(judge(TRIANGLE, answer(...IMAGE, seg(4, 7, 7, 8), seg(0, 0, 2, 0)))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_NOT_IN_PLACE_FEEDBACK
		});
	});

	it('revue : la flèche n’est pas tracée (A et B seuls) : pas de message de flèche', () => {
		const sansFleche = figure().replace('u = vecteur(A, B)', '');
		expect(judge(sansFleche, answer(...IMAGE, seg(4, 7, 7, 8)))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_NOT_IN_PLACE_FEEDBACK
		});
	});

	it('la flèche tracée en segment [AB] par l’auteur : même message', () => {
		const withSegment = figure().replace('u = vecteur(A, B)', 'segment(A, B)');
		expect(judge(withSegment, answer(...IMAGE, seg(4, 7, 7, 8)))).toEqual({
			status: 'incorrect',
			feedback: TRANSLATION_ARROW_MOVED_FEEDBACK
		});
	});

	it('le message', () => {
		expect(TRANSLATION_ARROW_MOVED_FEEDBACK).toBe(
			'La flèche montre le glissement : elle ne se déplace pas.'
		);
	});
});

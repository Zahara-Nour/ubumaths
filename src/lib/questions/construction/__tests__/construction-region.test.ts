/**
 * Case « figure » : colorier une région (`verifier: colorier disque(O, passant=A)`,
 * outil n° 82, chantier `outil-colorier-region`, phase 0 validée par David le
 * 2026-11-29, `docs/wip/outil-colorier-region-progress.md`).
 *
 * L'élève trace le cercle au compas, puis colorie au pot de peinture : un toucher colore
 * la zone fermée qui l'entoure ; retoucher la décolore. Variantes : la couronne (`sauf
 * disque(…)`) et la partie commune avec un polygone de la figure (`dans polygone(…)`).
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { ConstructionAuthorError, assertConstructionChecks, judgeConstruction } from '../judge';
import {
	COLOR_REGION_FEEDBACK,
	EXTERIOR_ONLY_FEEDBACK,
	EXTERIOR_TOO_FEEDBACK,
	HOLE_ONLY_FEEDBACK,
	HOLE_TOO_FEEDBACK,
	MISSING_PART_FEEDBACK,
	OPEN_REGION_FEEDBACK,
	beyondSidesFeedback,
	coloredRuns
} from '../region';
import { goodCenterThroughFeedback, wrongCenterFeedback } from '../circle';
import { addTap, type Drawing } from '../drawing';
import { parseConstructionAnswer, serializeConstructionAnswer, type DrawnObject } from '../answer';
import type { Position } from '../judge';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';

function checksOf(source: string) {
	const { spec, errors } = readConstructionHeader(source);
	expect(errors).toEqual([]);
	return spec.checks;
}

function judge(source: string, objects: DrawnObject[]) {
	return judgeConstruction(
		checksOf(source),
		constructionPositions(source),
		serializeConstructionAnswer(objects),
		constructionShapes(source),
		constructionExpected(source)
	);
}

function assertChecks(source: string) {
	assertConstructionChecks(
		checksOf(source),
		constructionPositions(source),
		constructionShapes(source),
		constructionExpected(source)
	);
}

function figure(
	verifier: string,
	body: string[],
	tools = 'compas, colorier',
	window = '0 ; 12 ; 0 ; 10'
): string {
	return [`fenetre: ${window}`, `outils: ${tools}`, `verifier: ${verifier}`, '---', ...body].join(
		'\n'
	);
}

const O = { x: 5, y: 5 };
const A = { x: 8, y: 5 };
const B = { x: 7, y: 5 };
const BODY = ['O = point(5, 5)', 'A = point(8, 5)', 'B = point(7, 5)'];

const cercle = (center: Position, through: Position): DrawnObject => ({
	kind: 'cercle',
	cx: center.x,
	cy: center.y,
	x: through.x,
	y: through.y
});
const colorier = (x: number, y: number): DrawnObject => ({ kind: 'colorier', x, y });

const DISC = figure('colorier disque(O, passant=A)', BODY);
const RING = figure('colorier disque(O, passant=A) sauf disque(O, passant=B)', BODY);

/** Enclos carré PQRS de 4 cm, la chèvre attachée en P par une corde de 3 cm */
const PEN_BODY = [
	'P = point(2, 2)',
	'Q = point(6, 2)',
	'R = point(6, 6)',
	'S = point(2, 6)',
	'E = point(5, 2)',
	'polygone(P, Q, R, S)'
];
/** Le cercle entier se voit dans la fenêtre (l'élève le trace au compas) */
const PEN_WINDOW = '-2 ; 10 ; -2 ; 10';
const pen = (verifier: string, body = PEN_BODY) => figure(verifier, body, undefined, PEN_WINDOW);
const PEN = pen('colorier disque(P, passant=E) dans polygone(P, Q, R, S)');
const P = { x: 2, y: 2 };
const E = { x: 5, y: 2 };

describe('colorier : lecture', () => {
	it('disque de centre donné : palette du cercle, puis le pot de peinture', () => {
		const { spec, errors } = readConstructionHeader(
			['fenetre: 0 ; 12 ; 0 ; 10', 'verifier: colorier disque(O, rayon=3 cm)', '---', ...BODY].join(
				'\n'
			)
		);
		expect(errors).toEqual([]);
		expect(spec.checks).toEqual([
			{
				kind: 'colorier',
				disc: { kind: 'cercle', name: '__disque', expression: 'cercle(O, rayon=3 cm)', line: 2 },
				line: 2
			}
		]);
		expect(spec.tools).toEqual(['regle', 'compas', 'colorier']);
	});

	it('couronne : le petit disque retiré', () => {
		const [check] = checksOf(RING);
		expect(check).toMatchObject({
			kind: 'colorier',
			disc: { expression: 'cercle(O, passant=A)' },
			hole: { name: '__trou', expression: 'cercle(O, passant=B)' }
		});
	});

	it('partie commune avec un polygone', () => {
		const [check] = checksOf(PEN);
		expect(check).toMatchObject({ kind: 'colorier', within: ['P', 'Q', 'R', 'S'] });
	});

	it('couronne dans un polygone : les deux à la fois', () => {
		const source = pen(
			'colorier disque(P, passant=E) sauf disque(P, passant=Q) dans polygone(P, Q, R, S)'
		);
		expect(checksOf(source)[0]).toMatchObject({ hole: {}, within: ['P', 'Q', 'R', 'S'] });
	});

	it.each([
		['colorier cercle(O, passant=A)', 'attend un disque'],
		['colorier disque(A, B, O)', 'centre donné'],
		['colorier disque(O, passant=A) sauf disque(A, passant=O)', 'même centre'],
		['colorier disque(O, rayon=3 cm) sauf disque(O, passant=B)', 'de la même façon'],
		['colorier disque(O, rayon=3 cm) sauf disque(O, rayon=3 cm)', 'plus petit'],
		['colorier disque(O, passant=A) dans polygone(A, B)', '3 à 12 sommets'],
		['colorier disque(O, passant=A) dans polygone(A, B, A)', 'sommets différents']
	])('« %s » refusé', (verifier, message) => {
		const { errors } = readConstructionHeader(figure(verifier, BODY, 'regle, compas, colorier'));
		expect(errors.map((e) => e.message).join(' ')).toContain(message);
	});

	it('refusé : avec une autre vérification', () => {
		const source = [
			'fenetre: 0 ; 12 ; 0 ; 10',
			'verifier: colorier disque(O, passant=A)',
			'verifier: cercle c = cercle(O, passant=B)',
			'---',
			...BODY
		].join('\n');
		expect(
			readConstructionHeader(source)
				.errors.map((e) => e.message)
				.join(' ')
		).toContain('ne se mêle pas');
	});

	it('refusé : palette sans le pot de peinture', () => {
		const { errors } = readConstructionHeader(
			figure('colorier disque(O, passant=A)', BODY, 'compas')
		);
		expect(errors.map((e) => e.message).join(' ')).toContain('il faut l’outil colorier');
	});
});

describe('colorier : réponse de l’élève', () => {
	it('colorier(x;y) se lit et s’écrit à l’identique', () => {
		const answer = 'cercle(5;5;8;5)|colorier(5;5.5)';
		expect(serializeConstructionAnswer(parseConstructionAnswer(answer) ?? [])).toBe(answer);
	});

	it('le pot de peinture : un toucher, un objet', () => {
		const drawing: Drawing = { objects: [], start: null };
		expect(addTap(drawing, { x: 1, y: 2 }, 'colorier').objects).toEqual([colorier(1, 2)]);
	});

	it('hors d’une région à colorier : réponse forgée', () => {
		const source = figure('cercle c = cercle(O, passant=A)', BODY, 'compas');
		expect(judge(source, [cercle(O, A), colorier(5, 5)])).toEqual({ status: 'incorrect' });
	});
});

describe('colorier : juste', () => {
	it('nominal : le cercle, puis un toucher dedans', () => {
		expect(judge(DISC, [cercle(O, A), colorier(5, 5)])).toEqual({ status: 'correct' });
	});

	it('limite : le toucher avant le cercle (les zones sont celles de la fin)', () => {
		expect(judge(DISC, [colorier(6, 6), cercle(O, A)])).toEqual({ status: 'correct' });
	});

	it('limite : trois touchers dans la même zone (le dernier la recolore)', () => {
		const taps = [colorier(5, 5), colorier(6, 5), colorier(4, 4)];
		expect(judge(DISC, [cercle(O, A), ...taps])).toEqual({ status: 'correct' });
	});

	it('limite : rayon en cm, la règle posée et le compas ouvert sur 3 cm', () => {
		const source = [
			'fenetre: 0 ; 12 ; 0 ; 10',
			'verifier: colorier disque(O, rayon=3 cm)',
			'---',
			...BODY
		].join('\n');
		const ruler: DrawnObject = { kind: 'regle', ox: 5, oy: 5, bx: 11, by: 5, sens: 1 };
		expect(judge(source, [ruler, cercle(O, A), colorier(5, 6)])).toEqual({ status: 'correct' });
	});

	it('couronne : un toucher entre les deux cercles', () => {
		expect(judge(RING, [cercle(O, A), cercle(O, B), colorier(7.5, 5)])).toEqual({
			status: 'correct'
		});
	});

	it('enclos : le quart de disque dans le carré', () => {
		expect(judge(PEN, [cercle(P, E), colorier(3, 3)])).toEqual({ status: 'correct' });
	});

	it('enclos coupé par un trait de la figure : les deux morceaux coloriés', () => {
		const source = pen('colorier disque(P, passant=E) dans polygone(P, Q, R, S)', [
			...PEN_BODY,
			'segment(P, R)'
		]);
		expect(judge(source, [cercle(P, E), colorier(3, 2.5), colorier(2.5, 3)])).toEqual({
			status: 'correct'
		});
		expect(judge(source, [cercle(P, E), colorier(3, 2.5)])).toEqual({
			status: 'incorrect',
			feedback: MISSING_PART_FEEDBACK
		});
	});
});

describe('colorier : messages, dans l’ordre', () => {
	it('rien : vide', () => {
		expect(judge(DISC, [])).toEqual({ status: 'empty' });
	});

	it('colorié sans le cercle : la zone est ouverte', () => {
		expect(judge(DISC, [colorier(5, 5)])).toEqual({
			status: 'incorrect',
			feedback: OPEN_REGION_FEEDBACK
		});
	});

	it('le cercle d’abord : ses messages (mauvais centre, mauvais rayon)', () => {
		expect(judge(DISC, [cercle(B, A), colorier(7, 5)])).toEqual({
			status: 'incorrect',
			feedback: wrongCenterFeedback('O')
		});
		expect(judge(DISC, [cercle(O, B), colorier(5, 5)])).toEqual({
			status: 'incorrect',
			feedback: goodCenterThroughFeedback('O', 'A')
		});
	});

	it('cercle faux qui sort de la fenêtre, intérieur colorié : le message du cercle, pas « trace le bord »', () => {
		// Rayon et diamètre confondus : rayon 6, le cercle sort de la fenêtre, la zone coloriée est ouverte
		expect(judge(DISC, [cercle(O, { x: 11, y: 5 }), colorier(5, 5)])).toEqual({
			status: 'incorrect',
			feedback: goodCenterThroughFeedback('O', 'A')
		});
		// Mauvais centre près du bord : le cercle sort aussi
		expect(judge(DISC, [cercle({ x: 9, y: 5 }, { x: 9, y: 0.5 }), colorier(9, 5)])).toEqual({
			status: 'incorrect',
			feedback: wrongCenterFeedback('O')
		});
	});

	it('le cercle sans rien colorier', () => {
		expect(judge(DISC, [cercle(O, A)])).toEqual({
			status: 'incorrect',
			feedback: COLOR_REGION_FEEDBACK
		});
	});

	it('retoucher décolore : deux touchers dans le disque, rien de colorié', () => {
		expect(judge(DISC, [cercle(O, A), colorier(5, 5), colorier(6, 6)])).toEqual({
			status: 'incorrect',
			feedback: COLOR_REGION_FEEDBACK
		});
	});

	it('l’extérieur seul, puis l’extérieur en plus', () => {
		expect(judge(DISC, [cercle(O, A), colorier(1, 1)])).toEqual({
			status: 'incorrect',
			feedback: EXTERIOR_ONLY_FEEDBACK
		});
		expect(judge(DISC, [cercle(O, A), colorier(1, 1), colorier(5, 5)])).toEqual({
			status: 'incorrect',
			feedback: EXTERIOR_TOO_FEEDBACK
		});
	});

	it('un toucher sur le trait ne colorie rien', () => {
		expect(judge(DISC, [cercle(O, A), colorier(8, 5)])).toEqual({
			status: 'incorrect',
			feedback: COLOR_REGION_FEEDBACK
		});
	});

	it('couronne : le petit disque seul, puis en plus', () => {
		const circles = [cercle(O, A), cercle(O, B)];
		expect(judge(RING, [...circles, colorier(5, 5)])).toEqual({
			status: 'incorrect',
			feedback: HOLE_ONLY_FEEDBACK
		});
		expect(judge(RING, [...circles, colorier(5, 5), colorier(7.5, 5)])).toEqual({
			status: 'incorrect',
			feedback: HOLE_TOO_FEEDBACK
		});
	});

	it('couronne : le disque entier colorié, petit cercle oublié → le juge des cercles', () => {
		const verdict = judge(RING, [cercle(O, A), colorier(5, 5)]);
		expect(verdict.status).toBe('incorrect');
		expect(verdict.feedback).toBeDefined();
		expect(verdict.feedback).not.toBe(HOLE_TOO_FEEDBACK);
	});

	it('enclos : au-delà des côtés seul, puis en plus', () => {
		expect(judge(PEN, [cercle(P, E), colorier(1.5, 1.5)])).toEqual({
			status: 'incorrect',
			feedback: beyondSidesFeedback(['P', 'Q', 'R', 'S'], false)
		});
		expect(judge(PEN, [cercle(P, E), colorier(1.5, 1.5), colorier(3, 3)])).toEqual({
			status: 'incorrect',
			feedback: beyondSidesFeedback(['P', 'Q', 'R', 'S'], true)
		});
	});

	it('enclos : la partie du carré hors du disque', () => {
		expect(judge(PEN, [cercle(P, E), colorier(5.5, 5.5)])).toEqual({
			status: 'incorrect',
			feedback: EXTERIOR_ONLY_FEEDBACK
		});
	});
});

describe('colorier : erreurs de l’auteur', () => {
	it('les figures des tests sont faisables', () => {
		for (const source of [DISC, RING, PEN]) expect(() => assertChecks(source)).not.toThrow();
	});

	it('un côté du polygone n’est pas tracé', () => {
		const source = pen(
			'colorier disque(P, passant=E) dans polygone(P, Q, R, S)',
			PEN_BODY.slice(0, -1)
		);
		expect(() => assertChecks(source)).toThrow(ConstructionAuthorError);
		expect(() => assertChecks(source)).toThrow('le côté [PQ] n’est pas tracé');
	});

	it('un sommet inconnu', () => {
		const source = pen('colorier disque(P, passant=E) dans polygone(P, Q, R, T)');
		expect(() => assertChecks(source)).toThrow('le point T n’existe pas');
	});

	it('le petit disque n’est pas plus petit', () => {
		const source = figure('colorier disque(O, passant=B) sauf disque(O, passant=A)', BODY);
		expect(() => assertChecks(source)).toThrow('plus petit');
	});

	it('le cercle sort de la fenêtre : message du cercle, dit avec la région', () => {
		const source = figure('colorier disque(O, passant=A)', BODY, undefined, '0 ; 7.5 ; 0 ; 10');
		expect(() => assertChecks(source)).toThrow(
			'verifier: colorier disque(O, passant=A) (disque) : le cercle sort de la fenêtre'
		);
	});
});

describe('colorier : ce que l’écran colorie', () => {
	const shapes = () => {
		const s = constructionShapes(DISC);
		if (!s?.window) throw new Error('fenêtre');
		return { shapes: s, window: s.window };
	};

	it('rien sans toucher', () => {
		const { shapes: s, window } = shapes();
		expect(coloredRuns(window, s, [cercle(O, A)])).toEqual([]);
	});

	it('le disque : l’aire des rectangles ≈ π r², jusqu’au milieu du trait', () => {
		const { shapes: s, window } = shapes();
		const runs = coloredRuns(window, s, [cercle(O, A), colorier(5, 5)]);
		const area = runs.reduce((sum, r) => sum + r.width * r.height, 0);
		expect(area).toBeGreaterThan(Math.PI * 9 * 0.97);
		expect(area).toBeLessThan(Math.PI * 9 * 1.03);
	});
});

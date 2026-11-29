/**
 * Juge d'une case « figure » : tracer des arcs de cercle (`verifier: arc(A, O, B)`,
 * outil n° 84, chantier `outil-compas-arcs`, phase 0 validée par David le 2026-11-29,
 * `docs/wip/outil-compas-arcs-progress.md` § 1 et § 1 bis).
 *
 * `arc(A, O, B)` : centre O, de A à B dans le sens trigonométrique (comme le langage des
 * figures). L'élève trace au Compas : le centre, le départ, il tourne, l'arrivée. Tout-ou-
 * rien ; messages, pour le premier arc attendu qui échoue : cercle entier, mauvais centre,
 * mauvais côté, il manque ; puis un arc de trop. Deux morceaux qui se suivent = un arc.
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { ConstructionAuthorError, assertConstructionChecks, judgeConstruction } from '../judge';
import {
	EXTRA_ARC_FEEDBACK,
	arcFullCircleFeedback,
	arcMissingFeedback,
	arcWrongCenterFeedback,
	arcWrongSideFeedback
} from '../arc';
import {
	addTap,
	canErase,
	eraseLast,
	resumeArcStart,
	snapArcEnd,
	solutionArcs,
	trackArc,
	turnArc,
	type Drawing
} from '../drawing';
import {
	arcEndOf,
	parseConstructionAnswer,
	serializeConstructionAnswer,
	type DrawnArc,
	type DrawnObject
} from '../answer';
import type { Position } from '../judge';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';

function checksOf(source: string) {
	const { spec, errors } = readConstructionHeader(source);
	expect(errors).toEqual([]);
	return spec.checks;
}

function judge(source: string, objects: DrawnObject[] | string) {
	return judgeConstruction(
		checksOf(source),
		constructionPositions(source),
		typeof objects === 'string' ? objects : serializeConstructionAnswer(objects),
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
	verifiers: string[],
	body: string[],
	header: string[] = ['grille: 1'],
	window = '0 ; 12 ; 0 ; 10'
) {
	return [
		`fenetre: ${window}`,
		...header,
		...verifiers.map((v) => `verifier: ${v}`),
		'---',
		...body
	].join('\n');
}

/** Arc de centre `center`, de `from`, balayé de `deg` degrés (positif : sens trigonométrique) */
const arc = (center: Position, from: Position, deg: number): DrawnArc => ({
	kind: 'arc',
	cx: center.x,
	cy: center.y,
	sx: from.x,
	sy: from.y,
	deg
});
const cercle = (center: Position, through: Position): DrawnObject => ({
	kind: 'cercle',
	cx: center.x,
	cy: center.y,
	x: through.x,
	y: through.y
});

// Centre O(4 ; 4), rayon 2 : A à droite, B au-dessus, C à gauche
const O = { x: 4, y: 4 };
const A = { x: 6, y: 4 };
const B = { x: 4, y: 6 };
// Second cercle : centre P(9 ; 4), D à droite, E au-dessus
const P = { x: 9, y: 4 };
const D = { x: 11, y: 4 };
const BODY = [
	'O = point(4, 4)',
	'A = point(6, 4)',
	'B = point(4, 6)',
	'C = point(2, 4)',
	'P = point(9, 4)',
	'D = point(11, 4)',
	'E = point(9, 6)'
];
/** Le quart de cercle de centre O, de A à B */
const QUARTER = figure(['arc(A, O, B)'], BODY);
/** Deux arcs sur deux cercles */
const TWO = figure(['arc(A, O, B)', 'arc(D, P, E)'], BODY);

describe('arc : réponse de l’élève (bornes)', () => {
	it('arc(cx;cy;sx;sy;deg) se lit et s’écrit à l’identique', () => {
		const text = 'arc(4;4;6;4;90)';
		const objects = parseConstructionAnswer(text);
		expect(objects).toEqual([arc(O, A, 90)]);
		expect(serializeConstructionAnswer(objects ?? [])).toBe(text);
	});

	it('angle négatif : le sens des aiguilles d’une montre', () => {
		expect(parseConstructionAnswer('arc(4;4;4;6;-90)')).toEqual([arc(O, B, -90)]);
	});

	it('son arrivée : le départ tourné de deg degrés autour du centre (figure, y vers le haut)', () => {
		const end = arcEndOf(arc(O, A, 90));
		expect(end.x).toBeCloseTo(4, 12);
		expect(end.y).toBeCloseTo(6, 12);
		const back = arcEndOf(arc(O, A, -90));
		expect(back.y).toBeCloseTo(2, 12);
	});

	it.each([
		['angle nul', 'arc(4;4;6;4;0)'],
		['un tour complet', 'arc(4;4;6;4;360)'],
		['un tour complet à rebours', 'arc(4;4;6;4;-360)'],
		['plus d’un tour', 'arc(4;4;6;4;400)'],
		['départ au centre', 'arc(4;4;4;4;90)'],
		['coordonnée démesurée', 'arc(4;4;6000000;4;90)'],
		['quatre nombres', 'arc(4;4;6;4)'],
		['un mot', 'arc(4;4;6;4;droite)']
	])('illisible : %s', (_, text) => {
		expect(parseConstructionAnswer(text)).toBeNull();
	});
});

describe('arc : juste', () => {
	it('nominal : le quart de cercle de A à B', () => {
		expect(judge(QUARTER, [arc(O, A, 90)])).toEqual({ status: 'correct' });
	});

	it('limite : tracé dans l’autre sens, de B vers A', () => {
		expect(judge(QUARTER, [arc(O, B, -90)])).toEqual({ status: 'correct' });
	});

	it('limite : en deux morceaux qui se suivent (le compas levé)', () => {
		const first = arc(O, A, 45);
		const second = arc(O, arcEndOf(first), 45);
		expect(judge(QUARTER, [first, second])).toEqual({ status: 'correct' });
	});

	it('limite : deux morceaux qui se chevauchent', () => {
		const first = arc(O, A, 60);
		const second = arc(O, B, -50);
		expect(judge(QUARTER, [first, second])).toEqual({ status: 'correct' });
	});

	it('limite : deux arcs attendus, dans n’importe quel ordre', () => {
		const second = arc(P, D, 90);
		expect(judge(TWO, [second, arc(O, A, 90)])).toEqual({ status: 'correct' });
	});

	it('limite : deux arcs attendus qui se suivent, tracés d’un seul geste', () => {
		const source = figure(['arc(A, O, B)', 'arc(B, O, C)'], BODY);
		expect(judge(source, [arc(O, A, 180)])).toEqual({ status: 'correct' });
	});

	it('limite : le départ au calcul flottant près (tolérance)', () => {
		expect(judge(QUARTER, [arc(O, { x: 6 + 1e-12, y: 4 }, 90)])).toEqual({ status: 'correct' });
	});

	it('papier uni : le même juge', () => {
		const plain = figure(['arc(A, O, B)'], BODY, []);
		expect(judge(plain, [arc(O, A, 90)])).toEqual({ status: 'correct' });
	});

	it('papier uni : points hors des nœuds', () => {
		const body = ['O = point(4.3, 4.1)', 'A = point(6.3, 4.1)', 'B = point(4.3, 6.1)'];
		const plain = figure(['arc(A, O, B)'], body, []);
		const o = { x: 4.3, y: 4.1 };
		expect(judge(plain, [arc(o, { x: 6.3, y: 4.1 }, 90)])).toEqual({ status: 'correct' });
	});
});

describe('arc : messages, dans l’ordre', () => {
	it('rien tracé : vide', () => {
		expect(judge(QUARTER, '')).toEqual({ status: 'empty' });
	});

	it('le cercle entier', () => {
		expect(judge(QUARTER, [cercle(O, A)])).toEqual({
			status: 'incorrect',
			feedback: arcFullCircleFeedback('A', 'B')
		});
		expect(arcFullCircleFeedback('A', 'B')).toBe(
			'Trace seulement l’arc de A à B, pas le cercle entier.'
		);
	});

	it('le cercle entier en morceaux (quatre quarts)', () => {
		const pieces = [arc(O, A, 90)];
		for (let k = 1; k < 4; k++) pieces.push(arc(O, arcEndOf(pieces[k - 1]), 90));
		expect(judge(QUARTER, pieces).feedback).toBe(arcFullCircleFeedback('A', 'B'));
	});

	it('mêmes bouts, autre centre', () => {
		// Centre (6 ; 6) : à 2 de A et de B
		expect(judge(QUARTER, [arc({ x: 6, y: 6 }, A, -90)])).toEqual({
			status: 'incorrect',
			feedback: arcWrongCenterFeedback('A', 'B')
		});
		expect(arcWrongCenterFeedback('A', 'B')).toBe('Ton arc de A à B n’a pas le bon centre.');
	});

	it('bon cercle, l’autre côté (le grand arc)', () => {
		expect(judge(QUARTER, [arc(O, A, -270)])).toEqual({
			status: 'incorrect',
			feedback: arcWrongSideFeedback('A', 'B')
		});
		expect(arcWrongSideFeedback('A', 'B')).toBe('Ton arc de A à B passe du mauvais côté.');
	});

	it('cercle entier avant mauvais côté', () => {
		expect(judge(QUARTER, [arc(O, A, -270), cercle(O, A)]).feedback).toBe(
			arcFullCircleFeedback('A', 'B')
		);
	});

	it('il manque le second arc', () => {
		expect(judge(TWO, [arc(O, A, 90)])).toEqual({
			status: 'incorrect',
			feedback: arcMissingFeedback('D', 'E')
		});
		expect(arcMissingFeedback('D', 'E')).toBe('Il manque l’arc de D à E.');
	});

	it('le premier arc attendu qui échoue, dans l’ordre des verifier:', () => {
		expect(judge(TWO, [arc(P, D, -270)]).feedback).toBe(arcMissingFeedback('A', 'B'));
	});

	it('un arc qui s’arrête avant B : il manque', () => {
		expect(judge(QUARTER, [arc(O, A, 89.9)]).feedback).toBe(arcMissingFeedback('A', 'B'));
	});

	it('deux morceaux avec un trou : il manque', () => {
		const first = arc(O, A, 40);
		const second = arc(O, B, -40);
		expect(judge(QUARTER, [first, second]).feedback).toBe(arcMissingFeedback('A', 'B'));
	});

	it('un arc de trop (ailleurs)', () => {
		expect(judge(QUARTER, [arc(O, A, 90), arc(P, D, 90)])).toEqual({
			status: 'incorrect',
			feedback: EXTRA_ARC_FEEDBACK
		});
		expect(EXTRA_ARC_FEEDBACK).toBe('Ta forme a un arc de trop.');
	});

	it('un cercle de trop', () => {
		expect(judge(QUARTER, [arc(O, A, 90), cercle(P, D)]).feedback).toBe(EXTRA_ARC_FEEDBACK);
	});

	it('l’arc juste prolongé au-delà de B : un arc de trop', () => {
		expect(judge(QUARTER, [arc(O, A, 90), arc(O, B, 30)]).feedback).toBe(EXTRA_ARC_FEEDBACK);
	});

	it('un trait d’un autre outil : réponse forgée', () => {
		const droite: DrawnObject = { kind: 'droite', x1: 0, y1: 0, x2: 1, y2: 1 };
		expect(judge(QUARTER, [arc(O, A, 90), droite])).toEqual({ status: 'incorrect' });
	});

	it('un arc dans une question sans arc : réponse forgée', () => {
		const source = figure(['cercle c = cercle(O, passant=A)'], BODY);
		expect(judge(source, [arc(O, A, 90)])).toEqual({ status: 'incorrect' });
	});
});

describe('arc : erreurs de l’auteur', () => {
	it('A et B pas sur le même cercle de centre O', () => {
		const source = figure(['arc(A, O, E)'], BODY);
		expect(() => assertChecks(source)).toThrow(ConstructionAuthorError);
		expect(() => assertChecks(source)).toThrow(/pas sur le même cercle de centre O/);
	});

	it('le centre au même endroit qu’une extrémité', () => {
		const source = figure(
			['arc(A, O, B)'],
			['O = point(4, 4)', 'A = point(4, 4)', 'B = point(4, 6)']
		);
		expect(() => assertChecks(source)).toThrow(/O et A sont au même endroit/);
	});

	it('les deux extrémités au même endroit', () => {
		const source = figure(
			['arc(A, O, B)'],
			['O = point(4, 4)', 'A = point(6, 4)', 'B = point(6, 4)']
		);
		expect(() => assertChecks(source)).toThrow(/A et B sont au même endroit/);
	});

	it('un point qui n’existe pas', () => {
		const checks = checksOf(figure(['arc(A, O, Z)'], BODY));
		const source = figure(['arc(A, O, B)'], BODY);
		expect(() =>
			assertConstructionChecks(
				checks,
				constructionPositions(source),
				constructionShapes(source),
				constructionExpected(source)
			)
		).toThrow(/Z n’existe pas/);
	});

	it('quadrillage : un point hors d’un nœud', () => {
		const source = figure(
			['arc(A, O, B)'],
			['O = point(4.5, 4)', 'A = point(6.5, 4)', 'B = point(4.5, 6)']
		);
		expect(() => assertChecks(source)).toThrow(/A n’est pas sur un nœud du quadrillage/);
	});

	it('l’arc sort de la fenêtre', () => {
		// Le grand arc de A à B passe par (4 ; 2) et (2 ; 4) : sous y = 3, hors de la fenêtre
		const source = figure(['arc(B, O, A)'], BODY, ['grille: 1'], '0 ; 12 ; 3 ; 10');
		expect(() => assertChecks(source)).toThrow(/l’arc sort de la fenêtre/);
	});

	it('le même arc deux fois', () => {
		const source = figure(['arc(A, O, B)', 'arc(A, O, B)'], BODY);
		const { errors } = readConstructionHeader(source);
		expect(errors.map((e) => e.message).join(' ')).toMatch(/deux fois le même arc/);
	});

	it('nominal : la figure faisable passe', () => {
		expect(() => assertChecks(TWO)).not.toThrow();
	});
});

describe('arc : génération d’une question', () => {
	it('un point de l’arc non nommé dans la figure : refusé', async () => {
		const { generateInstance } = await import('#lib/questions/generator/instance-generator.ts');
		const { templateMarkdown } = await import('#lib/ubumark/index.ts');
		const block = ['```figure-a-completer', figure(['arc(A, O, Z)'], BODY), '```'].join('\n');
		const template = {
			id: 'test-arc',
			title: 'Arcs',
			status: 'draft',
			type: 'fill_in_blanks',
			variations: [{ statement: templateMarkdown(`Trace l’arc.\n\n${block}`) }],
			grades: ['CM1'],
			level: 1
		} as unknown as import('#lib/questions/types.ts').QuestionTemplate;
		const result = generateInstance(template, 42);
		expect(result.success ? [] : result.errors.join(' ')).toMatch(/le point Z n’est pas nommé/);
	});

	it('nominal : la question se génère', async () => {
		const { generateInstance } = await import('#lib/questions/generator/instance-generator.ts');
		const { templateMarkdown } = await import('#lib/ubumark/index.ts');
		const block = ['```figure-a-completer', TWO, '```'].join('\n');
		const template = {
			id: 'test-arc',
			title: 'Arcs',
			status: 'draft',
			type: 'fill_in_blanks',
			variations: [{ statement: templateMarkdown(`Trace les arcs.\n\n${block}`) }],
			grades: ['CM1'],
			level: 1
		} as unknown as import('#lib/questions/types.ts').QuestionTemplate;
		const result = generateInstance(template, 42);
		expect(result.success ? [] : result.errors).toEqual([]);
	});
});

describe('arc : correction', () => {
	it('les arcs attendus : centre, départ, angle balayé (sens trigonométrique)', () => {
		const solutions = solutionArcs(checksOf(TWO), constructionPositions(TWO));
		expect(solutions).toHaveLength(2);
		expect(solutions[0].center).toEqual(O);
		expect(solutions[0].from).toEqual(A);
		expect(solutions[0].sweep).toBeCloseTo(90, 9);
		expect(solutions[1].center).toEqual(P);
	});

	it('arc(B, O, A) : le grand arc, 270°', () => {
		const source = figure(['arc(B, O, A)'], BODY);
		const [solution] = solutionArcs(checksOf(source), constructionPositions(source));
		expect(solution.from).toEqual(B);
		expect(solution.sweep).toBeCloseTo(270, 9);
	});
});

describe('arc : le geste du Compas (centre, départ, il tourne, arrivée)', () => {
	const EMPTY: Drawing = { objects: [], start: null };
	const ARCS = { arcs: true };
	/** Centre puis départ : l'arc en attente */
	const opened = () => addTap(addTap(EMPTY, O, 'compas', ARCS), A, 'compas', ARCS);

	it('centre puis départ : un arc en attente, rien dans la réponse', () => {
		const d = opened();
		expect(d.objects).toEqual([]);
		expect(d.arc).toEqual({ center: O, from: A, sweep: 0 });
		expect(canErase(d)).toBe(true);
	});

	it('toucher l’arrivée sans tourner : l’arc le plus court', () => {
		const d = addTap(opened(), B, 'compas', ARCS);
		expect(d.arc ?? null).toBeNull();
		expect(d.objects).toHaveLength(1);
		const [drawn] = d.objects as DrawnArc[];
		expect(drawn.kind).toBe('arc');
		expect(drawn.deg).toBeCloseTo(90, 9);
		expect(judge(QUARTER, d.objects)).toEqual({ status: 'correct' });
	});

	it('tourner dans le sens des aiguilles d’une montre, puis toucher B : le grand arc', () => {
		let d = opened();
		for (const p of [
			{ x: 5.4, y: 2.6 },
			{ x: 4, y: 1.5 },
			{ x: 2.5, y: 2.5 },
			{ x: 1.5, y: 4 },
			{ x: 2.6, y: 5.4 }
		]) {
			d = trackArc(d, p);
		}
		expect(d.arc?.sweep).toBeLessThan(-180);
		d = addTap(d, B, 'compas', ARCS);
		const [drawn] = d.objects as DrawnArc[];
		expect(drawn.deg).toBeCloseTo(-270, 9);
		expect(judge(QUARTER, d.objects).feedback).toBe(arcWrongSideFeedback('A', 'B'));
	});

	it('un tour complet : le cercle entier', () => {
		let d = opened();
		for (let k = 1; k <= 12; k++) {
			const t = (k * 30 * Math.PI) / 180;
			d = trackArc(d, { x: 4 + 2 * Math.cos(t), y: 4 + 2 * Math.sin(t) });
		}
		expect(d.arc?.sweep).toBeCloseTo(360, 9);
		// Il continue : le tour reste un tour
		d = trackArc(d, { x: 4 + 2 * Math.cos(0.5), y: 4 + 2 * Math.sin(0.5) });
		expect(d.arc?.sweep).toBe(360);
		d = addTap(d, B, 'compas', ARCS);
		expect(d.objects).toEqual([cercle(O, A)]);
	});

	it('toucher le départ sans tourner : rien', () => {
		const d = addTap(opened(), A, 'compas', ARCS);
		expect(d.objects).toEqual([]);
		expect(d.arc).toEqual({ center: O, from: A, sweep: 0 });
	});

	it('Effacer : l’arc en attente', () => {
		const d = eraseLast(opened());
		expect(d).toEqual({ objects: [], start: null });
	});

	it('hors d’une question d’arcs : le Compas trace toujours le cercle', () => {
		const d = addTap(addTap(EMPTY, O, 'compas'), A, 'compas');
		expect(d.objects).toEqual([cercle(O, A)]);
	});

	it('arrivée aimantée sur un nœud du cercle proche du toucher', () => {
		const end = snapArcEnd({ center: O, from: A, sweep: 80 }, { x: 4.2, y: 5.8 }, [B, D], 0.5);
		expect(end).toEqual(B);
	});

	it('arrivée sans point proche : le toucher ramené sur le cercle', () => {
		const end = snapArcEnd({ center: O, from: A, sweep: 40 }, { x: 7, y: 7 }, [B], 0.5);
		expect(Math.hypot(end.x - O.x, end.y - O.y)).toBeCloseTo(2, 12);
		expect(end.x).toBeCloseTo(4 + Math.SQRT2, 12);
	});

	it('un point proche du toucher mais hors du cercle : pas aimanté', () => {
		const off = { x: 5.5, y: 5.5 };
		const end = snapArcEnd({ center: O, from: A, sweep: 40 }, { x: 5.4, y: 5.4 }, [off], 0.5);
		expect(end).not.toEqual(off);
		expect(Math.hypot(end.x - O.x, end.y - O.y)).toBeCloseTo(2, 12);
	});
});

describe('arc : le cas réel (un carré de 9 carreaux, un modèle à reproduire)', () => {
	// Le modèle à gauche (points cachés, arcs dessinés), le carré vide à droite avec ses points
	const REAL = figure(
		['arc(C, B, A)', 'arc(G, F, C)'],
		[
			'M1 = point(0, 0, visible=faux)',
			'M2 = point(3, 0, visible=faux)',
			'M3 = point(6, 0, visible=faux)',
			'M4 = point(9, 0, visible=faux)',
			'M5 = point(9, 3, visible=faux)',
			'polygone(M1, M4, point(9, 9, visible=faux), point(0, 9, visible=faux))',
			'arc(M3, M2, M1)',
			'arc(M5, M4, M3)',
			'A = point(11, 0)',
			'B = point(14, 0)',
			'C = point(17, 0)',
			'F = point(20, 0)',
			'G = point(20, 3)',
			'polygone(A, F, point(20, 9, visible=faux), point(11, 9, visible=faux))'
		],
		['grille: 1'],
		'-1 ; 21 ; -1 ; 10'
	);

	it('faisable, et juste : le demi-cercle de C vers A, le quart de C vers G', () => {
		expect(() => assertChecks(REAL)).not.toThrow();
		const answer = 'arc(14;0;11;0;-180)|arc(20;0;17;0;-90)';
		expect(judge(REAL, answer)).toEqual({ status: 'correct' });
	});

	it('le quart oublié : il manque l’arc de G à C', () => {
		expect(judge(REAL, 'arc(14;0;17;0;180)').feedback).toBe(arcMissingFeedback('G', 'C'));
	});
});

describe('arc : reprendre un arc levé en chemin (revue)', () => {
	const EMPTY: Drawing = { objects: [], start: null };
	const ARCS = { arcs: true };
	// Le compas levé à 45° : la fin, hors de tout nœud
	const first = arc(O, A, 45);
	const stop = arcEndOf(first);

	it('le départ touché près de la fin d’un arc de même centre : cette fin exacte', () => {
		const near = { x: stop.x - 0.1, y: stop.y + 0.05 };
		expect(resumeArcStart(O, near, [first], 0.5)).toEqual(stop);
	});

	it('près du cercle d’un arc de même centre, loin de ses bouts : ramené sur ce cercle', () => {
		const p = resumeArcStart(O, { x: 4.1, y: 1.8 }, [first], 0.5);
		expect(p).not.toBeNull();
		expect(Math.hypot((p?.x ?? 0) - O.x, (p?.y ?? 0) - O.y)).toBeCloseTo(2, 12);
	});

	it('loin du cercle, ou autre centre : rien (l’aimantation habituelle)', () => {
		expect(resumeArcStart(O, { x: 4, y: 5 }, [first], 0.5)).toBeNull();
		expect(resumeArcStart(P, { x: stop.x, y: stop.y }, [first], 0.5)).toBeNull();
	});

	it('les deux morceaux ainsi tracés : juste', () => {
		let d = addTap(addTap(EMPTY, O, 'compas', ARCS), A, 'compas', ARCS);
		d = addTap(d, stop, 'compas', ARCS);
		d = addTap(d, O, 'compas', ARCS);
		const resumed = resumeArcStart(O, { x: 5.3, y: 5.5 }, d.objects, 0.5);
		expect(resumed).toEqual(stop);
		d = addTap(d, resumed ?? stop, 'compas', ARCS);
		d = addTap(d, B, 'compas', ARCS);
		expect(judge(QUARTER, d.objects)).toEqual({ status: 'correct' });
	});
});

describe('arc : tourner la mine sans pointeur (clavier, boutons ↺ ↻)', () => {
	const EMPTY: Drawing = { objects: [], start: null };
	const ARCS = { arcs: true };
	const opened = () => addTap(addTap(EMPTY, O, 'compas', ARCS), A, 'compas', ARCS);

	it('± degrés, bornés à un tour', () => {
		expect(turnArc(opened(), -15).arc?.sweep).toBe(-15);
		let d = opened();
		for (let k = 0; k < 30; k++) d = turnArc(d, 15);
		expect(d.arc?.sweep).toBe(360);
	});

	it('tourné de -270°, puis B touché : le grand arc (plus de 180° sans pointeur)', () => {
		let d = opened();
		for (let k = 0; k < 18; k++) d = turnArc(d, -15);
		d = addTap(d, B, 'compas', ARCS);
		const [drawn] = d.objects as DrawnArc[];
		expect(drawn.deg).toBeCloseTo(-270, 9);
	});

	it('sans arc en cours : rien', () => {
		expect(turnArc(EMPTY, 15)).toBe(EMPTY);
	});
});

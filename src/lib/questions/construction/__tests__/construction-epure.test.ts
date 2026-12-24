/**
 * Épure : figure à compléter à budget de gestes (chantier `epures-achras`, étape 1, découpage
 * validé par David le 2026-12-22, `docs/wip/epures-achras-progress.md`).
 *
 * `gestes: 3` et la solution de l'auteur (`tracer: …`, un trait par ligne) : règle et
 * compas seuls, solution passée au juge, message quand la construction est juste mais
 * trop longue.
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { assertConstructionChecks, judgeConstruction, ConstructionAuthorError } from '../judge';
import { countGestures, tooManyGesturesFeedback } from '../epure';
import { correctionPoints, correctionSteps } from '../correction-steps';
import {
	constructionOf,
	intersectTraits,
	perpendicularThrough,
	snapInstrument,
	traitOf,
	type Trait
} from '../instruments';
import { serializeConstructionAnswer, type DrawnObject } from '../answer';
import type { Position } from '../judge';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';

type P = Position;
const cercle = (c: P, p: P): DrawnObject => ({ kind: 'cercle', cx: c.x, cy: c.y, x: p.x, y: p.y });
const droite = (p: P, q: P): DrawnObject => ({
	kind: 'droite',
	x1: p.x,
	y1: p.y,
	x2: q.x,
	y2: q.y
});
const segment = (p: P, q: P): DrawnObject => ({
	kind: 'segment',
	x1: p.x,
	y1: p.y,
	x2: q.x,
	y2: q.y
});
const cross = (a: DrawnObject | Trait, b: DrawnObject | Trait): P[] => {
	const trait = (o: DrawnObject | Trait) =>
		'a' in o || 'center' in o ? (o as Trait) : traitOf(o as DrawnObject)!;
	return intersectTraits(trait(a), trait(b));
};

interface Epure {
	verifier: string;
	body: string[];
	tracer?: string[];
	header?: string[];
	gestes?: string | null;
}
function epure({ verifier, body, tracer = [], header = [], gestes }: Epure): string {
	const traits = tracer.filter((t) => !t.includes('intersection(')).length;
	const budget = gestes === undefined ? String(traits) : gestes;
	return [
		'fenetre: 0 ; 10 ; 0 ; 8',
		...header,
		`verifier: ${verifier}`,
		...(budget === null ? [] : [`gestes: ${budget}`]),
		...tracer.map((t) => `tracer: ${t}`),
		'---',
		...body
	].join('\n');
}

const errorsOf = (source: string) =>
	readConstructionHeader(source)
		.errors.map((e) => e.message)
		.join('\n');

function checksOf(source: string) {
	const { spec, errors } = readConstructionHeader(source);
	expect(errors).toEqual([]);
	return spec.checks;
}
const judge = (source: string, objects: DrawnObject[]) =>
	judgeConstruction(
		checksOf(source),
		constructionPositions(source),
		serializeConstructionAnswer(objects),
		constructionShapes(source),
		constructionExpected(source),
		source
	);
const assertEpure = (source: string) =>
	assertConstructionChecks(
		checksOf(source),
		constructionPositions(source),
		constructionShapes(source),
		constructionExpected(source),
		source
	);

// ---------------------------------------------------------------------------
// Lot 1 : les classiques, avec leur solution
// ---------------------------------------------------------------------------
const AB = ['A = point(3, 3)', 'B = point(7, 4)'];
const CROISEMENTS = [
	'c1 = cercle(A, passant=B)',
	'c2 = cercle(B, passant=A)',
	'P = intersection(c1, c2, 1)',
	'Q = intersection(c1, c2, 2)'
];
const MEDIATRICE: Epure = {
	verifier: 'droite m = mediatrice(A, B)',
	body: AB,
	tracer: [...CROISEMENTS, 'm = droite(P, Q)']
};
const MILIEU: Epure = {
	verifier: 'point M = milieu(A, B)',
	body: [...AB, 's = segment(A, B)'],
	tracer: [...CROISEMENTS, 'm = droite(P, Q)', 'M = intersection(m, s)']
};
const BISSECTRICE: Epure = {
	verifier: 'droite d = bissectrice(A, O, B)',
	body: [
		'O = point(1, 1)',
		'A = point(6, 1)',
		'B = point(4, 7)',
		'u = demidroite(O, A)',
		'v = demidroite(O, B)'
	],
	tracer: [
		'c = cercle(O, passant=A)',
		'P = intersection(c, v, 2)',
		'c1 = cercle(A, passant=O)',
		'c2 = cercle(P, passant=O)',
		'Q = intersection(c1, c2, 1)',
		'R = intersection(c1, c2, 2)',
		'd = droite(Q, R)'
	]
};
const DROITE = ['K = point(1, 2)', 'L = point(8, 4)', 'd = droite(K, L)', 'A = point(3, 5)'];
const PERPENDICULAIRE: Epure = {
	verifier: 'droite p = perpendiculaire(A, d)',
	body: DROITE,
	tracer: [
		'c1 = cercle(K, passant=A)',
		'c2 = cercle(L, passant=A)',
		'P = intersection(c1, c2, 1)',
		'Q = intersection(c1, c2, 2)',
		'p = droite(P, Q)'
	]
};
const PARALLELE: Epure = {
	verifier: 'droite q = parallele(A, d)',
	header: ['outils: droite, compas, report'],
	body: ['K = point(2, 2)', 'L = point(6, 3)', 'd = droite(K, L)', 'A = point(3, 5)'],
	tracer: [
		'c1 = cercle(A, rayon=distance(K, L))',
		'c2 = cercle(L, rayon=distance(K, A))',
		'P = intersection(c1, c2, 1)',
		'q = droite(A, P)'
	]
};
const EQUILATERAL: Epure = {
	verifier: 'triangle ABC : AC = AB ; BC = AB',
	body: [...AB, 's = segment(A, B)'],
	tracer: [
		'c1 = cercle(A, passant=B)',
		'c2 = cercle(B, passant=A)',
		'C = intersection(c1, c2, 1)',
		'a = segment(A, C)',
		'b = segment(B, C)'
	]
};
const CLASSIQUES: [string, Epure, number][] = [
	['médiatrice', MEDIATRICE, 3],
	['milieu', MILIEU, 3],
	['bissectrice', BISSECTRICE, 4],
	['perpendiculaire', PERPENDICULAIRE, 3],
	['parallèle', PARALLELE, 3],
	['triangle équilatéral', EQUILATERAL, 4]
];

const [A, B] = [
	{ x: 3, y: 3 },
	{ x: 7, y: 4 }
];
const c1 = cercle(A, B);
const c2 = cercle(B, A);
const [P1, P2] = cross(c1, c2);
const M_LINE = droite(P1, P2);

describe('épure : les classiques du lot 1', () => {
	it.each(CLASSIQUES)('%s : la solution de l’auteur passe la garde', (_, e, gestes) => {
		const source = epure(e);
		expect(errorsOf(source)).toBe('');
		expect(readConstructionHeader(source).spec.epure?.budget).toBe(gestes);
		expect(() => assertEpure(source)).not.toThrow();
		const { epure: resolved } = constructionShapes(source);
		expect(countGestures(resolved!.solution)).toBe(gestes);
		// Milieu : l'élève place aussi le point, ce n'est pas un geste
		const marks: DrawnObject[] = [...constructionExpected(source).positions.values()].map((p) => ({
			kind: 'point',
			...p
		}));
		expect(judge(source, [...resolved!.solution, ...marks])).toEqual({ status: 'correct' });
	});

	it('la palette déduite n’a pas l’équerre', () => {
		for (const [, e] of CLASSIQUES) {
			const { tools } = readConstructionHeader(epure(e)).spec;
			expect(tools).not.toContain('equerre');
			expect(tools).toContain('compas');
		}
	});

	it('sans gestes:, la perpendiculaire exige toujours l’équerre', () => {
		const source = epure({
			...PERPENDICULAIRE,
			tracer: [],
			gestes: null,
			header: ['outils: droite, compas']
		});
		expect(errorsOf(source)).toContain('se trace à l’équerre');
	});
});

describe('épure : le compte des gestes', () => {
	const source = epure(MEDIATRICE);

	it('juste mais trop longue : juste, avec le message', () => {
		expect(judge(source, [c1, c2, M_LINE, droite(A, B)])).toEqual({
			status: 'correct',
			feedback: 'Construite en 4 gestes, on peut en 3.'
		});
		expect(tooManyGesturesFeedback(5, 4)).toBe('Construite en 5 gestes, on peut en 4.');
	});

	it('mieux que l’auteur : juste, sans message', () => {
		const long = epure({ ...MEDIATRICE, tracer: [...MEDIATRICE.tracer!, 'x = droite(A, B)'] });
		expect(judge(long, [c1, c2, M_LINE])).toEqual({ status: 'correct' });
	});

	it('un point placé ne compte pas', () => {
		const milieu = epure(MILIEU);
		const [m] = cross(M_LINE, segment(A, B));
		expect(judge(milieu, [c1, c2, M_LINE, { kind: 'point', x: m.x, y: m.y }])).toEqual({
			status: 'correct'
		});
	});

	it('segment et report comptent', () => {
		const report: DrawnObject = { kind: 'report', cx: 0, cy: 0, ax: 1, ay: 1, bx: 2, by: 2 };
		expect(countGestures([c1, M_LINE, segment(A, B), report, { kind: 'point', x: 1, y: 1 }])).toBe(
			4
		);
	});

	it('fausse : le message habituel, rien sur les gestes', () => {
		const verdict = judge(source, [c1, c2, droite(A, B), droite(A, P1)]);
		expect(verdict.status).toBe('incorrect');
		expect(verdict.feedback).toBeTruthy();
		expect(verdict.feedback).not.toContain('gestes');
	});

	it('rien tracé : vide', () => {
		expect(judge(source, [])).toEqual({ status: 'empty' });
	});

	it('à l’œil : faux', () => {
		expect(judge(source, [droite({ x: 5, y: 3.5 }, { x: 4, y: 7.5 })]).status).toBe('incorrect');
	});

	it('sans budget, aucun message de gestes', () => {
		const plain = epure({ ...MEDIATRICE, tracer: [], gestes: null });
		expect(judge(plain, [c1, c2, M_LINE, droite(A, B)])).toEqual({ status: 'correct' });
	});
});

describe('épure : ce qui ne sert pas de départ', () => {
	const hidden = [
		'K = point(1, 2, visible=faux)',
		'L = point(8, 4, visible=faux)',
		...DROITE.slice(2)
	];
	const [K, L, H] = [
		{ x: 1, y: 2 },
		{ x: 8, y: 4 },
		{ x: 3, y: 5 }
	];

	it('un point caché', () => {
		// G (= K) est caché : ni centre, ni point de passage
		const equal = [cercle(H, K), cercle(K, H)];
		const [U, V] = cross(equal[0], equal[1]);
		const objects = [...equal, droite(U, V)];
		const verifier = 'droite m = mediatrice(H, G)';
		const body = ['H = point(3, 5)', 'G = point(1, 2, visible=faux)'];
		const source = epure({ verifier, body, gestes: null });
		expect(judge(source, objects).status).toBe('correct');
		const own = epure({
			verifier,
			body,
			tracer: [
				'a = cercle(H, passant=G)',
				'b = cercle(G, passant=H)',
				'U = intersection(a, b, 1)',
				'V = intersection(a, b, 2)',
				'm = droite(U, V)'
			]
		});
		expect(judge(own, objects).status).toBe('incorrect');
		expect(() => assertEpure(own)).toThrow(ConstructionAuthorError);
	});

	it('une droite visible par deux points cachés reste un trait de départ', () => {
		// Cercles centrés n'importe où SUR (d), passant par A : permis au compas
		const source = epure({
			...PERPENDICULAIRE,
			body: hidden,
			tracer: ['x = cercle(A, passant=K)']
		});
		const on = (t: number) => ({ x: K.x + t * (L.x - K.x), y: K.y + t * (L.y - K.y) });
		const arcs = [cercle(on(0.3), H), cercle(on(0.7), H)];
		const [U, V] = cross(arcs[0], arcs[1]);
		expect(judge(source, [...arcs, droite(U, V)]).status).toBe('correct');
	});

	it('la perpendiculaire de l’équerre (réponse forgée) est à l’œil', () => {
		const square = perpendicularThrough({ kind: 'line', a: K, b: L }, H);
		expect(judge(epure(PERPENDICULAIRE), [square]).status).toBe('incorrect');
	});
});

describe('épure : compas ouvert au hasard (D4 de David)', () => {
	const K = { x: 1, y: 4 };
	const L = { x: 8, y: 4 };
	const D = droite(K, L);
	const body = (a: P) => [
		'K = point(1, 4)',
		'L = point(8, 4)',
		'd = droite(K, L)',
		`A = point(${a.x}, ${a.y})`
	];
	const tracer = ['x = cercle(A, passant=K)'];
	const perpendiculaire = (a: P) => epure({ ...PERPENDICULAIRE, body: body(a), tracer });
	const parallele = (a: P) => epure({ ...PARALLELE, header: [], body: body(a), tracer });
	/** Cercle de centre `c`, de rayon `r` pris à l'œil */
	const ouvert = (c: P, r: number) => cercle(c, { x: c.x + r * 0.6, y: c.y + r * 0.8 });
	const autre = (points: P[], from: P) =>
		points.reduce((p, q) =>
			Math.hypot(p.x - from.x, p.y - from.y) > Math.hypot(q.x - from.x, q.y - from.y) ? p : q
		);

	it.each([
		['A hors de (d)', { x: 3, y: 6 }],
		['A sur (d)', { x: 4, y: 4 }]
	])('perpendiculaire de l’école, %s', (_, a) => {
		const arc = ouvert(a, 2.7);
		const [U, V] = cross(D, arc);
		const [u, v] = [ouvert(U, 3.1), ouvert(V, 3.1)];
		const p = autre(cross(u, v), a);
		expect(judge(perpendiculaire(a), [arc, u, v, droite(a, p)]).status).toBe('correct');
		// De U à V : les cercles passent par des points devenus construits
		const [u2, v2] = [cercle(U, V), cercle(V, U)];
		const q = autre(cross(u2, v2), a);
		expect(judge(perpendiculaire(a), [arc, u2, v2, droite(a, q)]).status).toBe('correct');
	});

	it('parallèle par le losange, en commençant par A', () => {
		const a = { x: 3, y: 6 };
		const arc = ouvert(a, 2.7);
		const U = cross(D, arc)[1];
		const second = cercle(U, a);
		const W = cross(D, second)[1];
		const third = cercle(W, U);
		const fourth = autre(cross(arc, third), U);
		expect(judge(parallele(a), [arc, second, third, droite(a, fourth)]).status).toBe('correct');
	});

	it('le pied placé à l’œil, même pile dessous, reste à l’œil', () => {
		const a = { x: 3, y: 6 };
		const foot = { x: 3, y: 4 };
		for (const center of [a, K]) {
			const verdict = judge(perpendiculaire(a), [cercle(center, foot), droite(a, foot)]);
			expect(verdict.status).toBe('incorrect');
		}
	});

	it('deux cercles libres qui se croisent pile sous A ne construisent rien', () => {
		const a = { x: 3, y: 6 };
		const under = { x: 3, y: 1 };
		const objects = [cercle(K, under), cercle(L, under), droite(a, under)];
		expect(judge(perpendiculaire(a), objects).status).toBe('incorrect');
	});

	it('le triangle ne l’admet pas : une longueur prise au hasard reste à l’œil', () => {
		const C = cross(cercle(A, { x: 7.1, y: 4 }), c2)[0];
		const objects = [cercle(A, { x: 7.1, y: 4 }), c2, segment(A, C), segment(B, C)];
		expect(judge(epure(EQUILATERAL), objects).status).toBe('incorrect');
	});
});

describe('épure : refusée à l’écriture', () => {
	const refus = (change: Partial<Epure>) => errorsOf(epure({ ...MEDIATRICE, ...change }));

	it('sans solution, ou solution sans budget', () => {
		expect(refus({ tracer: [], gestes: '3' })).toContain('tracer:');
		expect(refus({ gestes: null })).toContain('gestes:');
	});

	it('nombre de traits différent du budget', () => {
		expect(refus({ gestes: '4' })).toContain('3 traits');
	});

	it.each(['0', '21', '-1', '2.5', 'trois'])('budget « %s »', (gestes) => {
		expect(refus({ gestes })).toContain('de 1 à 20');
	});

	it.each(['equerre', 'rapporteur', 'regle'])('outil %s', (tool) => {
		expect(refus({ header: [`outils: droite, compas, ${tool}`] })).toContain('règle et compas');
	});

	it('un outil de la solution absent de la palette', () => {
		const source = epure({ ...PARALLELE, header: ['outils: droite, compas'] });
		expect(errorsOf(source)).toContain('report');
	});

	it('quadrillage', () => {
		expect(refus({ header: ['grille: 1'] })).toContain('papier uni');
	});

	it('figure de travail', () => {
		const { errors } = readConstructionHeader('gestes: 3\n---\nA = point(1, 1)', { work: true });
		expect(errors.map((e) => e.message).join()).toContain('figure de travail');
	});

	it('un trait qui n’est ni droite, ni segment, ni cercle', () => {
		expect(refus({ tracer: ['m = mediatrice(A, B)'], gestes: '1' })).toContain('mediatrice(A, B)');
	});

	it('plusieurs constructions, ou une vérification hors du lot', () => {
		expect(errorsOf(epure({ ...MEDIATRICE, verifier: 'droite_par A ; B' }))).toContain(
			'droite_par'
		);
	});

	it('solution fausse, ou qui ne se calcule pas : la garde la refuse', () => {
		const wrong = epure({
			...MEDIATRICE,
			tracer: [...CROISEMENTS, 'm = droite(A, B)']
		});
		expect(() => assertEpure(wrong)).toThrow(/solution/);
		const unknown = epure({ ...MEDIATRICE, tracer: ['m = droite(A, Z)'] });
		expect(() => assertEpure(unknown)).toThrow(/Z/);
		// La ligne de l'auteur (4), pas celle du calcul ; `e` est le nombre d'Euler
		const euler = epure({ ...MEDIATRICE, tracer: ['e = cercle(A, passant=B)'] });
		expect(() => assertEpure(euler)).toThrow(/Ligne 4 : .*constante réservée/);
	});

	it('un croisement de la solution hors de la fenêtre', () => {
		const source = epure({
			...MEDIATRICE,
			body: ['A = point(1, 4)', 'B = point(9, 4)']
		});
		expect(() => assertEpure(source)).toThrow(/fenêtre/);
	});
});

describe('épure : bornes et réponses forgées (revue)', () => {
	it('un repère de rapporteur : faux, même bien placé', () => {
		const at = { x: 1 + 3 * Math.cos(Math.PI / 4), y: 1 + 3 * Math.sin(Math.PI / 4) };
		const forged: DrawnObject[] = [
			{ kind: 'repere', vx: 1, vy: 1, ax: 6, ay: 1, r: 3, deg: 45, sens: 1 },
			droite({ x: 1, y: 1 }, at)
		];
		const body = BISSECTRICE.body.map((l) => (l.startsWith('B =') ? 'B = point(1, 7)' : l));
		expect(judge(epure({ ...BISSECTRICE, body }), forged)).toEqual({ status: 'incorrect' });
	});

	it('20 gestes et un point à placer : refusé, avec la raison', () => {
		const tracer = Array.from({ length: 20 }, (_, i) => `t${i} = droite(A, B)`);
		expect(errorsOf(epure({ ...MILIEU, tracer }))).toContain('19 gestes au plus');
		expect(errorsOf(epure({ ...MILIEU, tracer: tracer.slice(1) }))).toBe('');
	});

	it('un nom déjà pris, dans la figure ou dans la solution', () => {
		const pris = epure({ ...MEDIATRICE, tracer: ['A = droite(A, B)'] });
		expect(() => assertEpure(pris)).toThrow('Ligne 4 : le nom A est déjà pris');
		const double = epure({ ...MEDIATRICE, tracer: ['x = droite(A, B)', 'x = droite(B, A)'] });
		expect(() => assertEpure(double)).toThrow('Ligne 5 : le nom x est déjà pris');
	});
});

describe('épure : corrigé', () => {
	it('triangle : les cercles de l’auteur, pas ses côtés (C peut être de l’autre côté)', () => {
		const source = epure(EQUILATERAL);
		const [step] = correctionSteps(
			{ source, construction: readConstructionHeader(source).spec, grid: false },
			null,
			constructionPositions(source),
			constructionShapes(source)
		);
		expect(step.epure?.map((o) => o.kind)).toEqual(['cercle', 'cercle']);
	});

	it('le corrigé porte la solution de l’auteur', () => {
		const source = epure(MEDIATRICE);
		const [step] = correctionSteps(
			{ source, construction: readConstructionHeader(source).spec, grid: false },
			null,
			constructionPositions(source),
			constructionShapes(source)
		);
		expect(step.epure).toHaveLength(3);
	});
});

describe('épure : expression imbriquée (lot 2)', () => {
	const O = { x: 4, y: 4 };
	const T = { x: 6, y: 5 };
	const CERCLE = ['O = point(4, 4)', 'A = point(6, 5)', 'c = cercle(O, passant=A)'];
	// (OA), puis O' symétrique de O par rapport à A, puis la médiatrice de [OO']
	const TANGENTE: Epure = {
		verifier: 'droite t = perpendiculaire(A, droite(O, A))',
		body: CERCLE,
		tracer: [
			'r = droite(O, A)',
			'c1 = cercle(A, passant=O)',
			'S = intersection(r, c1, 2)',
			'c2 = cercle(O, passant=S)',
			'c3 = cercle(S, passant=O)',
			'P = intersection(c2, c3, 2)',
			't = droite(A, P)'
		]
	};
	const source = epure(TANGENTE);

	it('la droite attendue est celle de l’appel extérieur', () => {
		const { a, b } = constructionExpected(source).lines!.get('t')!;
		// Direction (-1, 2), perpendiculaire à (OA), et passe par A
		expect((b.x - a.x) * 2 + (b.y - a.y) * 1).toBeCloseTo(0, 9);
		expect((T.x - a.x) * 2 + (T.y - a.y) * 1).toBeCloseTo(0, 9);
	});

	it('la solution passe la garde, le rayon (OA) seul est faux', () => {
		expect(errorsOf(source)).toBe('');
		expect(() => assertEpure(source)).not.toThrow();
		expect(judge(source, [...constructionShapes(source).epure!.solution])).toEqual({
			status: 'correct'
		});
		expect(judge(source, [droite(O, T)]).status).toBe('incorrect');
	});

	it('tangente bien placée, à l’œil : fausse', () => {
		expect(judge(source, [droite(T, { x: 5, y: 7 })]).status).toBe('incorrect');
	});

	it('compas ouvert au hasard (D4) : admis aussi quand la droite est imbriquée', () => {
		const r = droite(O, T);
		const arc = open(T, 1.3);
		const [U, V] = cross(r, arc);
		const [u, v] = [open(U, 2.1), open(V, 2.1)];
		const [p, q] = cross(u, v);
		expect(judge(source, [r, arc, u, v, droite(p, q)]).status).toBe('correct');
	});

	it('une solution fausse reste refusée à l’écriture', () => {
		const wrong = epure({ ...TANGENTE, tracer: ['r = droite(O, A)'] });
		expect(() => assertEpure(wrong)).toThrow(/la solution n’est pas juste/);
	});

	it('sans gestes:, l’expression libre reste refusée sur papier uni', () => {
		const plain = epure({
			...TANGENTE,
			tracer: [],
			gestes: null,
			header: ['outils: droite, equerre, compas']
		});
		expect(() => assertEpure(plain)).toThrow(/sans quadrillage, seulement/);
	});

	it('point : le croisement de deux constructions, prouvé par la solution', () => {
		const point = epure({
			verifier: 'point M = intersection(mediatrice(A, B), droite(A, B))',
			body: AB,
			tracer: [...CROISEMENTS, 'm = droite(P, Q)', 's = droite(A, B)']
		});
		expect(errorsOf(point)).toBe('');
		expect(() => assertEpure(point)).not.toThrow();
		expect(constructionExpected(point).positions.get('M')!.x).toBeCloseTo(5, 9);
	});

	it.each([
		['droite t = distance(A, droite(O, A))', 'droite'],
		['point M = droite(milieu(O, A), A)', 'point']
	])('« %s » : l’objet intérieur n’est pas pris pour l’attendu', (verifier, kind) => {
		const wrong = constructionExpected(epure({ ...TANGENTE, verifier }));
		expect(kind === 'droite' ? wrong.lines!.size : wrong.positions.size).toBe(0);
	});

	// Revue : un arc ouvert au hasard, puis deux arcs égaux piqués sur ses croisements
	const open = (c: P, size: number) => cercle(c, { x: c.x + size * 0.6, y: c.y + size * 0.8 });

	it.each(['hauteur(A, B, C)', 'perpendiculaire(A, droite(B, C))'])(
		'%s : compas ouvert au hasard admis',
		(expression) => {
			const [a, b, c] = [
				{ x: 4, y: 7 },
				{ x: 1, y: 2 },
				{ x: 9, y: 3 }
			];
			const figure = epure({
				verifier: `droite h = ${expression}`,
				body: ['A = point(4, 7)', 'B = point(1, 2)', 'C = point(9, 3)', 's = droite(B, C)'],
				tracer: ['x = cercle(A, passant=B)']
			});
			const base = droite(b, c);
			const first = open(a, 5);
			const [U, V] = cross(base, first);
			const [u, v] = [open(U, 4), open(V, 4)];
			const [p, q] = cross(u, v);
			expect(judge(figure, [first, u, v, droite(p, q)]).status).toBe('correct');
		}
	);

	it('bissectrice imbriquée : l’arc piqué au sommet, ouvert au hasard, est admis', () => {
		const [o, a, b] = [
			{ x: 1, y: 1 },
			{ x: 6, y: 1 },
			{ x: 4, y: 7 }
		];
		const figure = epure({
			...BISSECTRICE,
			verifier: 'droite d = bissectrice(A, O, milieu(O, B))'
		});
		const first = open(o, 3);
		const U = cross(segment(o, a), first)[0];
		const V = cross(segment(o, b), first)[0];
		const [p, q] = cross(open(U, 2.5), open(V, 2.5));
		const objects = [first, open(U, 2.5), open(V, 2.5), droite(p, q)];
		expect(judge(figure, objects)).toEqual({ status: 'correct' });
	});

	it('un point de la figure hors de la fenêtre ne sert pas à la solution', () => {
		const outside = source.replace('fenetre: 0 ; 10 ; 0 ; 8', 'fenetre: 4.5 ; 12 ; 0 ; 8');
		expect(outside).not.toBe(source);
		expect(() => assertEpure(outside)).toThrow(/hors de la fenêtre/);
	});

	it('droite attendue déjà tracée : rien à construire', () => {
		const drawn = epure({
			verifier: 'droite t = droite(O, A)',
			body: [...CERCLE, 'u = droite(O, A)'],
			tracer: ['r = droite(O, A)']
		});
		expect(() => assertEpure(drawn)).toThrow(/déjà tracée/);
	});
});

describe('épure : point pris au hasard sur un cercle déjà tracé (L1 de David, 2026-12-24)', () => {
	const O = { x: 5, y: 4 };
	const A = { x: 7, y: 5 };
	const R = Math.hypot(2, 1);
	const C = cercle(O, A);
	/** Point du cercle C, choisi à l'œil : le toucher s'aimante sur le trait */
	const sur = (t: number): P =>
		snapInstrument(
			{ x: O.x + (R + 0.05) * Math.cos(t), y: O.y + (R + 0.05) * Math.sin(t) },
			{ points: [], intersections: [], traits: [traitOf(C)!] },
			0.3
		) as P;
	const traitPoint = (o: DrawnObject, t: number): P => {
		const trait = traitOf(o) as Extract<Trait, { kind: 'circle' }>;
		return {
			x: trait.center.x + trait.radius * Math.cos(t),
			y: trait.center.y + trait.radius * Math.sin(t)
		};
	};
	const mediatriceDe = (p: P, q: P) => {
		const circles = [cercle(p, q), cercle(q, p)];
		const [u, v] = cross(circles[0], circles[1]);
		return [...circles, droite(u, v)];
	};
	const centre = epure({
		verifier: 'point I = intersection(mediatrice(A, B), mediatrice(A, D))',
		body: [
			'A = point(7, 5)',
			'B = point(6, 6)',
			'D = point(3, 5, visible=faux)',
			'c = cercle_circonscrit(A, B, D)'
		],
		tracer: [
			'c1 = cercle(A, passant=B)',
			'c2 = cercle(B, passant=A)',
			'P = intersection(c1, c2, 1)',
			'Q = intersection(c1, c2, 2)',
			'E = intersection(c2, c, 2)',
			'c3 = cercle(E, passant=B)',
			'S = intersection(c2, c3, 1)',
			'T = intersection(c2, c3, 2)',
			'm = droite(P, Q)',
			'n = droite(S, T)'
		]
	});
	const tangente = (gestes: string | null) =>
		epure({
			verifier: 'droite t = perpendiculaire(A, droite(O, A))',
			body: ['O = point(5, 4, visible=faux)', 'A = point(7, 5)', 'c = cercle(O, passant=A)'],
			tracer: gestes === null ? [] : ['x = cercle(A, passant=O)'],
			gestes
		});

	it('centre d’un cercle par trois points quelconques', () => {
		const [p, q, r] = [sur(0.3), sur(1.9), sur(4)];
		const first = mediatriceDe(p, q);
		const second = mediatriceDe(q, r);
		const [i] = cross(first[2], second[2]);
		const traits = [...first, ...second];
		expect(judge(centre, [...traits, { kind: 'point', x: i.x, y: i.y }]).status).toBe('correct');
	});

	it('centre posé à l’œil, même pile à sa place : faux', () => {
		expect(judge(centre, [{ kind: 'point', x: O.x, y: O.y }]).status).toBe('incorrect');
	});

	it('tangente en 3 gestes, centre inconnu, par un point quelconque du cercle', () => {
		const p = sur(1.4);
		const first = cercle(p, A);
		const far = (points: P[], from: P) =>
			points.reduce((u, v) =>
				Math.hypot(u.x - from.x, u.y - from.y) > Math.hypot(v.x - from.x, v.y - from.y) ? u : v
			);
		const b = far(cross(C, first), A);
		const second = cercle(A, b);
		const s = far(cross(first, second), b);
		expect(judge(tangente('1'), [first, second, droite(A, s)]).status).toBe('correct');
	});

	it('tangente à l’œil par un point d’un cercle construit, pile dessus : fausse', () => {
		const p = sur(1.4);
		const first = cercle(p, A);
		// Croisement de la tangente et du cercle construit, visé à l'œil
		const seen = cross(droite(A, { x: A.x - 1, y: A.y + 2 }), first);
		const aim = seen.find((q) => Math.hypot(q.x - A.x, q.y - A.y) > 0.1)!;
		expect(judge(tangente('1'), [first, droite(A, aim)]).status).toBe('incorrect');
	});

	it('un cercle tracé à l’œil ne donne aucun point', () => {
		const eye = cercle({ x: 1.23, y: 6.1 }, { x: 2.4, y: 6.6 });
		const [p, q] = [traitPoint(eye, 0.4), traitPoint(eye, 2)];
		const objects = [eye, ...mediatriceDe(p, q)];
		const { built } = constructionOf(objects, [A], [], {
			freeOnCircles: { isTarget: () => false }
		});
		expect(built.size).toBe(0);
	});

	it('sans gestes:, un point quelconque du cercle reste à l’œil', () => {
		const [p, q] = [sur(0.3), sur(1.9)];
		const objects = mediatriceDe(p, q);
		expect(constructionOf(objects, [A], [traitOf(C)!]).built.size).toBe(0);
	});

	// Revue du 2026-12-24 : la position d'un trait à l'œil ne passe pas par ses croisements
	const autreQue = (points: P[], from: P) =>
		points.find((q) => Math.hypot(q.x - from.x, q.y - from.y) > 1e-6)!;
	const B2 = { x: 6, y: 6 };
	const I: DrawnObject = { kind: 'point', x: O.x, y: O.y };

	it('centre à l’œil, diamètres refaits sur leurs croisements : faux', () => {
		const eye = [droite(A, O), droite(B2, O)];
		const again = [A, B2].map((p, k) => droite(p, autreQue(cross(eye[k], C), p)));
		expect(judge(centre, [...eye, ...again, I]).status).toBe('incorrect');
	});

	it('centre à l’œil, rayon reporté du bord : faux', () => {
		const eye = cercle(A, O);
		const p = cross(eye, C)[0];
		expect(judge(centre, [eye, cercle(A, p), cercle(p, A), I]).status).toBe('incorrect');
	});

	it('centre à l’œil, deux cercles de même rayon passant par lui : faux', () => {
		expect(judge(centre, [cercle(A, O), cercle(B2, O), I]).status).toBe('incorrect');
	});

	it.each([0.7, 1.4, 2.6, 4])('tangente par un cercle à l’œil centré dessus (%s) : fausse', (t) => {
		const k = cercle(A, sur(t));
		const eye = cercle({ x: 8, y: 3 }, { x: 8.4, y: 5.3 });
		const points = cross(eye, k);
		expect(points.length).toBe(2);
		const objects = [k, eye, ...mediatriceDe(points[0], points[1])];
		expect(judge(tangente('1'), objects).status).toBe('incorrect');
	});

	it('perpendiculaire, même détour sans cercle dans la figure : fausse', () => {
		const a = { x: 3, y: 6 };
		const figure = epure({
			...PERPENDICULAIRE,
			body: ['K = point(1, 4)', 'L = point(8, 4)', 'd = droite(K, L)', 'A = point(3, 6)'],
			tracer: ['x = cercle(A, passant=K)']
		});
		const k = cercle(a, { x: 1, y: 4 });
		const eye = cercle({ x: 3, y: 2 }, { x: 5, y: 3.9 });
		const points = cross(eye, k);
		expect(points.length).toBe(2);
		const objects = [k, eye, ...mediatriceDe(points[0], points[1])];
		expect(judge(figure, objects).status).toBe('incorrect');
	});

	it('deux cordes quelconques, leurs médiatrices : juste, cordes tracées ou non', () => {
		const [p, q, r] = [sur(0.3), sur(1.9), sur(4)];
		const [first, second] = [mediatriceDe(p, q), mediatriceDe(q, r)];
		const objects = [droite(p, q), droite(q, r), ...first, ...second];
		expect(judge(centre, [...objects, I]).status).toBe('correct');
	});

	it('arc piqué en A, ouvert au hasard : ses croisements avec le cercle servent', () => {
		const arc = cercle(A, { x: 8.3, y: 6.1 });
		const [p, q] = cross(arc, C);
		const objects = [arc, ...mediatriceDe(A, p), ...mediatriceDe(A, q)];
		expect(judge(centre, [...objects, I]).status).toBe('correct');
	});

	it('médiatrice à écartement gardé, un seul des cercles sur un point du cercle : juste', () => {
		const [a, b] = [
			{ x: 3, y: 3 },
			{ x: 7, y: 3 }
		];
		const figure = epure({
			verifier: 'droite m = mediatrice(A, B)',
			body: ['A = point(3, 3)', 'B = point(7, 3)', 'k = cercle(point(3, 8), rayon=2)'],
			tracer: ['x = cercle(A, passant=B)']
		});
		const circles = [cercle(a, { x: 3, y: 6 }), cercle(b, { x: 7, y: 6 })];
		const [u, v] = cross(circles[0], circles[1]);
		expect(judge(figure, [...circles, droite(u, v)]).status).toBe('correct');
	});
});

// ---------------------------------------------------------------------------
// `nommer:` : les points que le texte de la correction cite (V366)
// ---------------------------------------------------------------------------
describe('épure : les points nommés au corrigé (`nommer:`)', () => {
	const named = (e: Epure, names: string) =>
		epure({ ...e, header: [...(e.header ?? []), `nommer: ${names}`] });
	const shown = (source: string, drawn: DrawnObject[] = []) =>
		correctionPoints(
			{ source, construction: readConstructionHeader(source).spec, grid: false },
			null,
			drawn
		);

	it('un croisement de la solution, à sa place ; les autres restent sans nom', () => {
		const source = named(PARALLELE, 'P');
		expect(errorsOf(source)).toBe('');
		expect(() => assertEpure(source)).not.toThrow();
		const points = shown(source);
		expect(points.map((p) => p.name)).toEqual(['P']);
		// ABCP parallélogramme : A + (L - K)
		expect(points[0].at.x).toBeCloseTo(7, 9);
		expect(points[0].at.y).toBeCloseTo(6, 9);
		expect(points[0].step).toBe(true);
	});

	it('un point caché de la figure, avec un croisement', () => {
		const source = named(
			{
				...MEDIATRICE,
				body: [...AB, 'G = point(1, 7, visible=faux)']
			},
			'G, Q'
		);
		expect(() => assertEpure(source)).not.toThrow();
		expect(shown(source).map((p) => p.name)).toEqual(['G', 'Q']);
		expect(shown(source)[0].at).toEqual({ x: 1, y: 7 });
	});

	it('sans nommer: : rien de plus qu’avant', () => {
		expect(shown(epure(PARALLELE))).toEqual([]);
		expect(shown(epure(MILIEU)).map((p) => p.name)).toEqual(['M']);
	});

	it('avec un point à placer : la réponse, et les points nommés', () => {
		const points = shown(named(MILIEU, 'P'));
		expect(points.map((p) => [p.name, p.step ?? false])).toEqual([
			['P', true],
			['M', false]
		]);
	});

	it('sommet d’un triangle : du côté où l’élève a tracé', () => {
		const source = named(EQUILATERAL, 'C');
		expect(() => assertEpure(source)).not.toThrow();
		for (const c of [P1, P2]) {
			const [point] = shown(source, [c1, c2, segment(A, c), segment(B, c)]);
			expect(point.name).toBe('C');
			expect(point.at.x).toBeCloseTo(c.x, 6);
			expect(point.at.y).toBeCloseTo(c.y, 6);
		}
	});

	it('erreurs de l’auteur : inconnu, déjà visible, posé sur un point visible, un trait, la réponse', () => {
		const refusal = (e: Epure, names: string) => () => assertEpure(named(e, names));
		expect(refusal(MEDIATRICE, 'Z')).toThrow('nommer: le point Z n’existe pas');
		expect(refusal(MEDIATRICE, 'c1')).toThrow('nommer: le point c1 n’existe pas');
		expect(refusal(MEDIATRICE, 'A')).toThrow('nommer: A est déjà visible sur la figure');
		expect(refusal(MILIEU, 'M')).toThrow('nommer: M est la réponse');
		// Les deux cercles passent par A : l'un des croisements EST A
		const refused = ['P', 'Q'].filter((name) => {
			try {
				assertEpure(named(PERPENDICULAIRE, name));
				return false;
			} catch (error) {
				expect(String(error)).toContain(`nommer: ${name} tombe sur A`);
				return true;
			}
		});
		expect(refused).toHaveLength(1);
	});

	it('point caché hors de la fenêtre, ou deux noms au même endroit : refusés', () => {
		const hidden = (point: string) => ({ ...MEDIATRICE, body: [...AB, point] });
		expect(() => assertEpure(named(hidden('G = point(14, 12, visible=faux)'), 'G'))).toThrow(
			'nommer: G est hors de la fenêtre'
		);
		const twins = 'G = intersection(cercle(A, passant=B), cercle(B, passant=A), 1, visible=faux)';
		expect(() => assertEpure(named(hidden(twins), 'G, P'))).toThrow('nommer: P tombe sur G');
	});

	it('brouillon qui nomme la réponse : montrée une seule fois', () => {
		expect(shown(named(MILIEU, 'M')).map((p) => p.name)).toEqual(['M']);
	});

	it('erreurs d’écriture : sans gestes:, deux fois, vide, un nom en double', () => {
		expect(
			errorsOf(epure({ ...MEDIATRICE, tracer: [], gestes: null, header: ['nommer: P'] }))
		).toContain('nommer: sert au corrigé d’une épure');
		expect(errorsOf(epure({ ...MEDIATRICE, header: ['nommer: P', 'nommer: Q'] }))).toContain(
			'nommer: écrit deux fois'
		);
		expect(errorsOf(named(MEDIATRICE, ''))).toContain('nommer: attend des noms de points');
		expect(errorsOf(named(MEDIATRICE, 'P, P'))).toContain('P est écrit deux fois');
	});
});

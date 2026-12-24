/**
 * Épure : polygone régulier à construire (chantier `epures-achras`, lot 3, phase 0 validée par
 * David le 2026-12-24, `docs/wip/epures-achras-progress.md`).
 *
 * `verifier: regulier 4 sur A ; B` (de côté [AB], des deux côtés de (AB)) et
 * `verifier: regulier 6 dans O ; A` (inscrit dans le cercle de centre O, de sommet A).
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { assertConstructionChecks, judgeConstruction } from '../judge';
import { correctionPoints, correctionSteps } from '../correction-steps';
import { solutionLines } from '../drawing';
import { intersectTraits, traitOf } from '../instruments';
import { serializeConstructionAnswer, type DrawnObject } from '../answer';
import type { Position as P } from '../judge';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';

const cercle = (c: P, p: P): DrawnObject => ({ kind: 'cercle', cx: c.x, cy: c.y, x: p.x, y: p.y });
const trait =
	(kind: 'droite' | 'segment') =>
	(p: P, q: P): DrawnObject => ({ kind, x1: p.x, y1: p.y, x2: q.x, y2: q.y });
const droite = trait('droite');
const segment = trait('segment');
const cross = (a: DrawnObject, b: DrawnObject): P[] => intersectTraits(traitOf(a)!, traitOf(b)!);
/** Le croisement le plus proche de `near` */
const croisement = (a: DrawnObject, b: DrawnObject, near: P): P =>
	cross(a, b).reduce((p, q) =>
		Math.hypot(p.x - near.x, p.y - near.y) <= Math.hypot(q.x - near.x, q.y - near.y) ? p : q
	);
const cotes = (sommets: P[], outil = segment) =>
	sommets.map((p, i) => outil(p, sommets[(i + 1) % sommets.length]));

const bloc = (verifier: string, gestes: number, tracer: string[], corps: string[]) =>
	[
		'fenetre: 0 ; 10 ; 0 ; 8',
		`verifier: ${verifier}`,
		`gestes: ${gestes}`,
		...tracer.map((t) => `tracer: ${t}`),
		'---',
		...corps
	].join('\n');

const errorsOf = (source: string) =>
	readConstructionHeader(source)
		.errors.map((e) => e.message)
		.join('\n');
const lire = (source: string) => {
	const { spec, errors } = readConstructionHeader(source);
	expect(errors).toEqual([]);
	return spec;
};
const judge = (source: string, objects: DrawnObject[]) =>
	judgeConstruction(
		lire(source).checks,
		constructionPositions(source),
		serializeConstructionAnswer(objects),
		constructionShapes(source),
		constructionExpected(source),
		source
	);
const garde = (source: string) => () =>
	assertConstructionChecks(
		lire(source).checks,
		constructionPositions(source),
		constructionShapes(source),
		constructionExpected(source),
		source
	);

// ---------------------------------------------------------------------------
// Les quatre figures du lot 3, avec la solution de l'auteur
// ---------------------------------------------------------------------------
const CERCLE = ['O = point(5.13, 4.07)', 'A = point(7.1, 4.6)', 'c = cercle(O, passant=A)'];
const AB = ['A = point(3.5, 3)', 'B = point(6, 3.4)', 's = segment(A, B)'];

const TRIANGLE = bloc(
	'regulier 3 dans O ; A',
	5,
	[
		'd = droite(O, A)',
		'D = intersection(d, c, 1)',
		'c1 = cercle(D, passant=O)',
		'B = intersection(c, c1, 1)',
		'C = intersection(c, c1, 2)',
		'x = segment(A, B)',
		'y = segment(B, C)',
		'z = segment(C, A)'
	],
	CERCLE
);
const CARRE = bloc(
	'regulier 4 dans O ; A',
	8,
	[
		'd = droite(O, A)',
		'C = intersection(d, c, 1)',
		'c1 = cercle(A, passant=C)',
		'c2 = cercle(C, passant=A)',
		'P = intersection(c1, c2, 1)',
		'Q = intersection(c1, c2, 2)',
		'm = droite(P, Q)',
		'B = intersection(m, c, 1)',
		'D = intersection(m, c, 2)',
		'x = segment(A, B)',
		'y = segment(B, C)',
		'z = segment(C, D)',
		't = segment(D, A)'
	],
	CERCLE
);
const HEXAGONE = bloc(
	'regulier 6 dans O ; A',
	9,
	[
		'd = droite(O, A)',
		'D = intersection(d, c, 1)',
		'c1 = cercle(A, passant=O)',
		'c2 = cercle(D, passant=O)',
		'B = intersection(c, c1, 1)',
		'F = intersection(c, c1, 2)',
		'C = intersection(c, c2, 2)',
		'E = intersection(c, c2, 1)',
		'x = segment(A, B)',
		'y = segment(B, C)',
		'z = segment(C, D)',
		't = segment(D, E)',
		'u = segment(E, F)',
		'v = segment(F, A)'
	],
	CERCLE
);
const CARRE_SUR = bloc(
	'regulier 4 sur A ; B',
	8,
	[
		'c1 = cercle(A, passant=B)',
		'c2 = cercle(B, passant=A)',
		'P = intersection(c1, c2, 1)',
		'Q = intersection(c1, c2, 2)',
		'm = droite(P, Q)',
		'c3 = cercle(Q, passant=A)',
		'K = intersection(m, c3, 1)',
		'c4 = cercle(K, passant=Q)',
		'D = intersection(c1, c4, 1)',
		'C = intersection(c2, c4, 2)',
		'x = segment(B, C)',
		'y = segment(C, D)',
		'z = segment(D, A)'
	],
	AB
);
const FIGURES: [string, string, number][] = [
	['triangle équilatéral inscrit', TRIANGLE, 5],
	['carré inscrit', CARRE, 8],
	['hexagone inscrit', HEXAGONE, 9],
	['carré de côté [AB]', CARRE_SUR, 8]
];
const solution = (source: string) => [...constructionShapes(source).epure!.solution];

// ---------------------------------------------------------------------------
// Constructions de l'élève
// ---------------------------------------------------------------------------
const O = { x: 5.13, y: 4.07 };
const A = { x: 7.1, y: 4.6 };
const CC = cercle(O, A);
/** Le sommet n° k du polygone régulier à n côtés inscrit, de sommet A */
const sommet = (n: number, k: number): P => {
	const [u, v] = [A.x - O.x, A.y - O.y];
	const t = (2 * Math.PI * k) / n;
	return {
		x: O.x + u * Math.cos(t) - v * Math.sin(t),
		y: O.y + u * Math.sin(t) + v * Math.cos(t)
	};
};
const inscrit = (n: number) => Array.from({ length: n }, (_, k) => sommet(n, k));

/** Les sommets du carré inscrit, construits : diamètre, puis médiatrice de [AC] */
function carreConstruit() {
	const d = droite(O, A);
	const C = croisement(d, CC, sommet(4, 2));
	const [c1, c2] = [cercle(A, C), cercle(C, A)];
	const [U, V] = cross(c1, c2);
	const m = droite(U, V);
	const [B, D] = [croisement(m, CC, sommet(4, 1)), croisement(m, CC, sommet(4, 3))];
	return { traits: [d, c1, c2, m], sommets: [A, B, C, D] };
}

describe('polygone régulier : la solution de l’auteur', () => {
	it.each(FIGURES)('%s : passe la garde, juste, dans le budget', (_, source, gestes) => {
		expect(errorsOf(source)).toBe('');
		expect(garde(source)).not.toThrow();
		expect(solution(source)).toHaveLength(gestes);
		expect(judge(source, solution(source))).toEqual({ status: 'correct' });
	});

	it('la palette : segment, compas, report, droite', () => {
		expect([...lire(CARRE).tools].sort()).toEqual(['compas', 'droite', 'report', 'segment']);
	});

	it.each(FIGURES)('%s : un côté de moins, pas fermée', (_, source) => {
		expect(judge(source, solution(source).slice(0, -1))).toEqual({
			status: 'incorrect',
			feedback: 'Ta figure n’est pas fermée.'
		});
	});

	it.each(FIGURES)('%s : un trait de trop, juste mais plus longue', (_, source, gestes) => {
		const traits = solution(source);
		expect(judge(source, [...traits, traits.find((t) => t.kind === 'cercle')!])).toEqual({
			status: 'correct',
			feedback: `Construite en ${gestes + 1} gestes, on peut en ${gestes}.`
		});
	});

	it('une solution fausse est refusée', () => {
		expect(garde(CARRE.replace('regulier 4', 'regulier 3'))).toThrow('la solution n’est pas juste');
	});
});

describe('polygone régulier : juste', () => {
	it('carré de côté [AB], de l’autre côté', () => {
		const [a, b] = [
			{ x: 3.5, y: 3 },
			{ x: 6, y: 3.4 }
		];
		// La construction de l'auteur, retournée par la symétrie d'axe (AB)
		const u = { x: b.x - a.x, y: b.y - a.y };
		const flip = (p: P): P => {
			const t = ((p.x - a.x) * u.x + (p.y - a.y) * u.y) / (u.x * u.x + u.y * u.y);
			return { x: 2 * (a.x + t * u.x) - p.x, y: 2 * (a.y + t * u.y) - p.y };
		};
		const autre = solution(CARRE_SUR).map((o): DrawnObject => {
			if (o.kind === 'cercle') return cercle(flip({ x: o.cx, y: o.cy }), flip({ x: o.x, y: o.y }));
			if (o.kind !== 'droite' && o.kind !== 'segment') throw new Error(o.kind);
			return trait(o.kind)(flip({ x: o.x1, y: o.y1 }), flip({ x: o.x2, y: o.y2 }));
		});
		expect(judge(CARRE_SUR, autre)).toEqual({ status: 'correct' });
	});

	it('hexagone en reportant le rayon de proche en proche, plus long', () => {
		const traits: DrawnObject[] = [];
		const sommets = [A];
		for (let k = 1; k < 6; k++) {
			const arc = cercle(sommets[k - 1], O);
			traits.push(arc);
			sommets.push(croisement(arc, CC, sommet(6, k)));
		}
		expect(judge(HEXAGONE, [...traits, ...cotes(sommets)])).toEqual({
			status: 'correct',
			feedback: 'Construite en 11 gestes, on peut en 9.'
		});
	});

	it('compas ouvert au hasard, de même rayon, pour la médiatrice du diamètre', () => {
		const { traits, sommets } = carreConstruit();
		const C = sommets[2];
		const [c1, c2] = [cercle(A, { x: A.x - 3, y: A.y }), cercle(C, { x: C.x + 3, y: C.y })];
		const [U, V] = cross(c1, c2);
		expect(judge(CARRE, [traits[0], c1, c2, droite(U, V), ...cotes(sommets)])).toEqual({
			status: 'correct'
		});
	});

	/** Médiatrice de [UV], arcs ouverts à `r` : la perpendiculaire de l'école */
	const perpendiculaire = (U: P, V: P, r: number) => {
		const arcs = [cercle(U, { x: U.x + r, y: U.y }), cercle(V, { x: V.x + r, y: V.y })];
		const [S, T] = cross(arcs[0], arcs[1]);
		return [...arcs, droite(S, T)];
	};

	it('carré de côté [AB] : perpendiculaires, compas ouvert au hasard', () => {
		const [a, b] = [
			{ x: 3.5, y: 3 },
			{ x: 6, y: 3.4 }
		];
		const ab = droite(a, b);
		const [ca, cb] = [cercle(a, b), cercle(b, a)];
		const montant = (p: P) => {
			const arc = cercle(p, { x: p.x + 1.1, y: p.y + 0.3 });
			const [U, V] = cross(ab, arc);
			return [arc, ...perpendiculaire(U, V, 1.9)];
		};
		const [da, db] = [montant(a), montant(b)];
		const D = croisement(da[3], ca, { x: 3.1, y: 5.5 });
		const C = croisement(db[3], cb, { x: 5.6, y: 5.9 });
		const objets = [ab, ca, cb, ...da, ...db, segment(b, C), segment(C, D), segment(D, a)];
		expect(judge(CARRE_SUR, objets)).toEqual({
			status: 'correct',
			feedback: 'Construite en 14 gestes, on peut en 8.'
		});
	});

	it('carré inscrit : arc au hasard centré en O', () => {
		const d = droite(O, A);
		const arc = cercle(O, { x: O.x + 1.2, y: O.y });
		const [U, V] = cross(d, arc);
		const [r1, r2, m] = perpendiculaire(U, V, 1.7);
		const s = [
			A,
			croisement(m, CC, sommet(4, 1)),
			croisement(d, CC, sommet(4, 2)),
			croisement(m, CC, sommet(4, 3))
		];
		expect(judge(CARRE, [d, arc, r1, r2, m, ...cotes(s)]).status).toBe('correct');
	});

	it('un essai à l’œil ou en droites de l’autre côté de [AB] ne gâche pas le bon carré', () => {
		const [a, b] = [
			{ x: 3.5, y: 3 },
			{ x: 6, y: 3.4 }
		];
		const autour = (n: { x: number; y: number }) => [
			{ x: b.x + n.x, y: b.y + n.y },
			{ x: a.x + n.x, y: a.y + n.y }
		];
		for (const n of [
			{ x: -0.4, y: 2.5 },
			{ x: 0.4, y: -2.5 }
		]) {
			const [c, d] = autour(n);
			for (const outil of [segment, droite]) {
				const essai = [outil(b, c), outil(c, d), outil(d, a)];
				expect(judge(CARRE_SUR, [...solution(CARRE_SUR), ...essai]).status).toBe('correct');
			}
		}
	});

	it('un côté en deux morceaux, un côté repassé', () => {
		const { traits, sommets } = carreConstruit();
		const [p, q] = sommets;
		const milieu = { x: (p.x + q.x) / 2, y: (p.y + q.y) / 2 };
		const morceaux = [segment(p, milieu), segment(milieu, q), ...cotes(sommets).slice(1)];
		expect(judge(CARRE, [...traits, ...morceaux]).status).toBe('correct');
		expect(judge(CARRE, [...traits, ...cotes(sommets), segment(q, p)]).status).toBe('correct');
	});

	it('le diamètre tracé en segment reste un trait de construction', () => {
		const { traits, sommets } = carreConstruit();
		// Le diamètre [AC] ne se trace en segment qu'une fois C construit : en plus de la droite
		const verdict = judge(CARRE, [...traits, segment(A, sommets[2]), ...cotes(sommets)]);
		expect(verdict.status).toBe('correct');
	});
});

describe('polygone régulier : faux', () => {
	it('rien tracé : vide', () => {
		expect(judge(CARRE, [])).toEqual({ status: 'empty' });
	});

	it('la construction sans les côtés', () => {
		expect(judge(CARRE, carreConstruit().traits)).toEqual({
			status: 'incorrect',
			feedback: 'Trace les côtés du carré avec l’outil Segment.'
		});
		expect(judge(CARRE_SUR, solution(CARRE_SUR).slice(0, 5)).feedback).toBe(
			'Trace les côtés du carré avec l’outil Segment.'
		);
	});

	it('des côtés en droites', () => {
		const { traits, sommets } = carreConstruit();
		const attendu = {
			status: 'incorrect',
			feedback: 'Tes côtés dépassent : trace-les avec l’outil Segment.'
		};
		expect(judge(CARRE, [...traits, ...cotes(sommets, droite)])).toEqual(attendu);
		const melange = [...cotes(sommets).slice(0, 3), droite(sommets[3], A)];
		expect(judge(CARRE, [...traits, ...melange])).toEqual(attendu);
	});

	it('sommets bien placés, mais à l’œil', () => {
		const { status, feedback } = judge(CARRE, cotes(inscrit(4)));
		expect(status).toBe('incorrect');
		expect(feedback).toContain('à l’œil');
	});

	it('le diamètre perpendiculaire à l’œil, refait sur ses bouts', () => {
		const { traits, sommets } = carreConstruit();
		const [, B, , D] = sommets;
		const loin = { x: O.x + 1.5 * (B.x - O.x), y: O.y + 1.5 * (B.y - O.y) };
		const objets = [traits[0], droite(O, loin), droite(B, D), ...cotes(sommets)];
		expect(judge(CARRE, objets).feedback).toContain('à l’œil');
	});

	it('compas ouvert jusqu’à un sommet deviné : rien n’est construit', () => {
		// Centre A, ouvert jusqu'à B deviné : ses croisements avec (OA) transmettraient le côté
		const { sommets } = carreConstruit();
		const [, B, C, D] = sommets;
		const d = droite(O, A);
		const arc = cercle(A, B);
		const [U] = cross(d, arc);
		const reprise = cercle(A, U);
		expect(judge(CARRE, [d, arc, reprise, ...cotes([A, B, C, D])]).feedback).toContain('à l’œil');
	});

	it('un rectangle inscrit, bien construit', () => {
		// Les croisements des cercles de centres A et C passant par O : un rectangle, pas un carré
		const d = droite(O, A);
		const C = croisement(d, CC, sommet(4, 2));
		const [c1, c2] = [cercle(A, O), cercle(C, O)];
		const s = [sommet(6, 1), sommet(6, 5)].map((p) => croisement(c1, CC, p));
		const t = [sommet(6, 4), sommet(6, 2)].map((p) => croisement(c2, CC, p));
		const attendu = {
			status: 'incorrect',
			feedback: 'Ta figure n’est pas un carré, ou n’a pas les points donnés pour sommets.'
		};
		expect(judge(CARRE, [d, c1, c2, ...cotes([...s, ...t])])).toEqual(attendu);
		// Un rayon tracé en segment n'ouvre pas la figure
		expect(judge(CARRE, [d, c1, c2, segment(O, A), ...cotes([...s, ...t])])).toEqual(attendu);
	});

	it('un hexagone pour un triangle', () => {
		const juste = solution(HEXAGONE);
		expect(judge(TRIANGLE, juste).status).toBe('incorrect');
	});

	it('réponses forgées : point, demi-droite, équerre', () => {
		const juste = solution(CARRE);
		expect(judge(CARRE, [...juste, { kind: 'point', x: 1, y: 1 }]).status).toBe('incorrect');
		const rayon: DrawnObject = { kind: 'demidroite', x1: 1, y1: 1, x2: 2, y2: 2 };
		expect(judge(CARRE, [...juste, rayon]).status).toBe('incorrect');
	});
});

describe('polygone régulier : refusé à l’écriture', () => {
	const refus = (verifier: string, gestes = true) =>
		errorsOf(
			gestes
				? CARRE.replace('regulier 4 dans O ; A', verifier)
				: `fenetre: 0 ; 10 ; 0 ; 8\nverifier: ${verifier}\n---\n${CERCLE.join('\n')}`
		);

	it.each([
		'regulier',
		'regulier A ; B',
		'regulier 4 A ; B',
		'regulier 4 sur A',
		'regulier 4 sur A ; B ; C'
	])('« %s » : la forme', (verifier) => {
		expect(refus(verifier)).toContain('regulier 4 sur A ; B');
	});

	it.each(['regulier 5 dans O ; A', 'regulier 12 dans O ; A'])('« %s » : 3, 4 ou 6 côtés', (v) => {
		expect(refus(v)).toContain('3, 4 ou 6');
	});

	it('deux fois le même point', () => {
		expect(refus('regulier 4 dans A ; A')).toContain('différents');
	});

	it('hors d’une épure', () => {
		expect(refus('regulier 4 dans O ; A', false)).toContain('gestes:');
	});

	it('point absent de la figure, points confondus, côté pas tracé', () => {
		expect(garde(CARRE.replace('dans O ; A', 'dans Z ; A'))).toThrow('Z');
		const confondus = CARRE_SUR.replace('B = point(6, 3.4)', 'B = point(3.5, 3)');
		expect(garde(confondus)).toThrow('au même endroit');
		const sansCote = CARRE_SUR.replace('\ns = segment(A, B)', '');
		expect(garde(sansCote)).toThrow('[AB]');
		const cache = CARRE.replace('A = point(7.1, 4.6)', 'A = point(7.1, 4.6, visible=faux)');
		expect(garde(cache)).toThrow('A est caché');
		// Centre caché : il se devinerait par deux cercles de même rayon
		const centre = CARRE.replace('point(5.13, 4.07)', 'point(5.13, 4.07, visible=faux)');
		expect(garde(centre)).toThrow('O est caché');
	});
});

describe('polygone régulier : la correction', () => {
	it.each(FIGURES)('%s : les côtés de l’auteur, une seule fois', (_, source) => {
		const spec = lire(source);
		const points = constructionPositions(source);
		const shapes = constructionShapes(source);
		const figure = {
			source,
			construction: { ...spec },
			grid: false
		} as unknown as Parameters<typeof correctionSteps>[0];
		const segments = solution(source).filter((o) => o.kind === 'segment');
		// L'écran et le PDF donnent les traits de leur scène, sans la solution de l'épure
		const { epure: _solution, ...scene } = shapes;
		const [etape] = correctionSteps(figure, null, points, scene);
		expect(solutionLines(etape.checks, etape.points, [], etape.shapes, etape.expected)).toEqual(
			segments
		);
		expect(etape.epure).toEqual(solution(source).filter((o) => o.kind !== 'segment'));
	});

	it('les sommets nommés au corrigé', () => {
		const source = CARRE.replace('gestes: 8', 'gestes: 8\nnommer: B, C, D');
		const spec = lire(source);
		const figure = { source, construction: { ...spec }, grid: false } as unknown as Parameters<
			typeof correctionPoints
		>[0];
		expect(garde(source)).not.toThrow();
		expect(correctionPoints(figure, null).map((p) => p.name)).toEqual(['B', 'C', 'D']);
	});
});

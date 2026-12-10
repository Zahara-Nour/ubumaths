/**
 * Lot 4 de la bibliothèque : chaque figure, jouée jusqu'au bout, est juste. On lit
 * les coordonnées des points nommés et les arcs tracés (par trois points, ou par
 * centre, rayon et angles), et on
 * vérifie la propriété que la construction annonce (√ construite, rapport doré,
 * largeur constante, droite d'Euler, cercle des neuf points, point de Fermat…),
 * indépendamment du script.
 */
import { describe, expect, it } from 'vitest';
import { ConstructionExecutor } from '#lib/constructions-v2/core/executor.ts';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';
import { resolveScalarParam } from '#lib/geometry-core/graph/compute-position.ts';
import { isArcByAngles, isArcByPoints } from '#lib/geometry-core/types/elements.ts';
import { LOT_4_CONSTRUCTIONS } from '../classiques-lot4.ts';

// ===== Types =====

interface Pt {
	x: number;
	y: number;
}

type Points = (label: string) => Pt;

/** Arc tracé par `arc(début, centre, fin)`, dans le sens trigonométrique. */
interface Arc {
	start: Pt;
	centre: Pt;
	end: Pt;
}

/** Arc tracé par `arc(X, rayon=r, debut=…, fin=…)` : angles en radians, de `from` à `to`. */
interface HardArc {
	centre: Pt;
	r: number;
	from: number;
	to: number;
}

interface Played {
	p: Points;
	arcs: Arc[];
	hardArcs: HardArc[];
}

// ===== Constantes =====

const EPS = 1e-3;

const PHI = (1 + Math.sqrt(5)) / 2;

// ===== Functions =====

/** Joue la construction de ce titre ; rend la lecture de ses points par étiquette et ses arcs. */
function play(title: string): Played {
	const c = LOT_4_CONSTRUCTIONS.find((x) => x.title === title);
	if (!c) throw new Error(`Construction absente : ${title}`);
	const exec = new ConstructionExecutor();
	exec.load(c.dsl);
	while (exec.step()) {
		// jouer jusqu'au bout
	}
	expect(exec.loadError).toBeNull();
	const at = (id: string): Pt => {
		const pos = exec.figure.getPosition(id);
		if (!pos) throw new Error(`${title} : position absente`);
		return { x: geoToNumber(pos.x), y: geoToNumber(pos.y) };
	};
	const byLabel = new Map<string, Pt>();
	const arcs: Arc[] = [];
	const hardArcs: HardArc[] = [];
	for (const el of exec.figure.getAllElements()) {
		if (isArcByPoints(el) && el.visible) {
			arcs.push({ start: at(el.startId), centre: at(el.centerId), end: at(el.endId) });
		}
		if (isArcByAngles(el) && el.visible) {
			hardArcs.push({
				centre: at(el.centerId),
				r: resolveScalarParam(el.radius),
				from: resolveScalarParam(el.startAngle),
				to: resolveScalarParam(el.endAngle)
			});
		}
		const pos = exec.figure.getPosition(el.id);
		if (!el.label || !pos) continue;
		// Un nom réaffecté (`_r`) garde la dernière position : seule la dernière compte.
		byLabel.set(el.label, { x: geoToNumber(pos.x), y: geoToNumber(pos.y) });
	}
	const p: Points = (label) => {
		const pt = byLabel.get(label);
		if (!pt) throw new Error(`${title} : point ${label} absent`);
		return pt;
	};
	return { p, arcs, hardArcs };
}

function figure(title: string): Points {
	return play(title).p;
}

/** Point de l'arc à l'angle `t` (radians). */
function arcAt(arc: HardArc, t: number): Pt {
	return { x: arc.centre.x + arc.r * Math.cos(t), y: arc.centre.y + arc.r * Math.sin(t) };
}

/** Le point q est sur l'arc tracé : à la distance r du centre, entre ses deux angles. */
function onHardArc(arc: HardArc, q: Pt): boolean {
	if (Math.abs(dist(arc.centre, q) - arc.r) > EPS) return false;
	const a = Math.atan2(q.y - arc.centre.y, q.x - arc.centre.x);
	return [a - 2 * Math.PI, a, a + 2 * Math.PI].some(
		(b) => b >= arc.from - 1e-6 && b <= arc.to + 1e-6
	);
}

/** Les arcs tracés centrés en c. */
function hardArcsAt(arcs: HardArc[], c: Pt): HardArc[] {
	return arcs.filter((a) => dist(a.centre, c) < EPS);
}

/** Un seul arc tracé centré en c ; ses extrémités sont, dans l'ordre, sur from et to (si donnés). */
function expectHardArc(arcs: HardArc[], c: Pt, through: Pt[], what: string): HardArc {
	const found = hardArcsAt(arcs, c);
	expect(found, `${what} : un arc centré`).toHaveLength(1);
	for (const q of through)
		expect(onHardArc(found[0], q), `${what} : passe par le point`).toBe(true);
	return found[0];
}

function dist(a: Pt, b: Pt): number {
	return Math.hypot(a.x - b.x, a.y - b.y);
}

function sub(a: Pt, b: Pt): Pt {
	return { x: a.x - b.x, y: a.y - b.y };
}

function dot(u: Pt, v: Pt): number {
	return u.x * v.x + u.y * v.y;
}

function cross(u: Pt, v: Pt): number {
	return u.x * v.y - u.y * v.x;
}

function mid(a: Pt, b: Pt): Pt {
	return { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
}

/** Angle AVB en degrés, dans [0, 180]. */
function angleDeg(a: Pt, v: Pt, b: Pt): number {
	const u = sub(a, v);
	const w = sub(b, v);
	return (Math.acos(dot(u, w) / (Math.hypot(u.x, u.y) * Math.hypot(w.x, w.y))) * 180) / Math.PI;
}

/** Distance de P à la droite (AB). */
function distToLine(p: Pt, a: Pt, b: Pt): number {
	const u = sub(b, a);
	return Math.abs(cross(u, sub(p, a))) / Math.hypot(u.x, u.y);
}

function expectClose(actual: number, expected: number, what: string): void {
	expect(Math.abs(actual - expected), `${what} : ${actual} au lieu de ${expected}`).toBeLessThan(
		EPS
	);
}

function expectSame(a: Pt, b: Pt, what: string): void {
	expectClose(dist(a, b), 0, what);
}

function expectAligned(a: Pt, b: Pt, c: Pt, what: string): void {
	expectClose(distToLine(c, a, b), 0, what);
}

/** Polygone régulier : sommets dans l'ordre sur le cercle (centre, r), côtés égaux, même sens. */
function expectRegular(vertices: Pt[], centre: Pt, r: number, what: string): void {
	const n = vertices.length;
	const side = 2 * r * Math.sin(Math.PI / n);
	for (let i = 0; i < n; i++) {
		const a = vertices[i];
		const b = vertices[(i + 1) % n];
		expectClose(dist(a, centre), r, `${what} : sommet ${i + 1} sur le cercle`);
		expectClose(dist(a, b), side, `${what} : côté ${i + 1}`);
		expect(
			cross(sub(a, centre), sub(b, centre)),
			`${what} : sens du côté ${i + 1}`
		).toBeGreaterThan(0);
	}
}

/** Points d'un arc, du début à la fin dans le sens trigonométrique. */
function sampleArc(arc: Arc, n: number): Pt[] {
	const r = dist(arc.start, arc.centre);
	const a0 = Math.atan2(arc.start.y - arc.centre.y, arc.start.x - arc.centre.x);
	let a1 = Math.atan2(arc.end.y - arc.centre.y, arc.end.x - arc.centre.x);
	while (a1 <= a0) a1 += 2 * Math.PI;
	return Array.from({ length: n + 1 }, (_, i) => {
		const a = a0 + ((a1 - a0) * i) / n;
		return { x: arc.centre.x + r * Math.cos(a), y: arc.centre.y + r * Math.sin(a) };
	});
}

/** Arcs mis bout à bout : chaque arc part de la fin du précédent, sans cassure (centres et raccord alignés). */
function expectSmoothChain(arcs: Arc[], closed: boolean, what: string): void {
	const last = closed ? arcs.length : arcs.length - 1;
	for (let i = 0; i < last; i++) {
		const a = arcs[i];
		const b = arcs[(i + 1) % arcs.length];
		expectSame(a.end, b.start, `${what} : raccord ${i + 1}`);
		expectAligned(a.centre, b.centre, a.end, `${what} : tangente commune au raccord ${i + 1}`);
	}
}

// ===== Tests =====

describe('lot 4 : figures justes', () => {
	it('rosace à six pétales : les pointes forment un hexagone régulier de côté OA', () => {
		const { p, hardArcs } = play('Rosace à six pétales');
		const names = ['A', 'B', 'C', 'D', 'E', 'F'];
		const tips = names.map(p);
		expectRegular(tips, p('O'), 3, 'hexagone ABCDEF');
		// Chaque arc tracé : centré sur une pointe, de rayon OA, passe par O, et ses deux
		// extrémités tombent sur les pointes voisines (lues sur l'arc, pas sur le script).
		expect(hardArcs).toHaveLength(6);
		names.forEach((name, i) => {
			const arc = expectHardArc(hardArcs, p(name), [p('O')], `arc de centre ${name}`);
			expectClose(arc.r, dist(p('O'), p('A')), `rayon de l’arc ${name}`);
			expectSame(arcAt(arc, arc.from), tips[(i + 1) % 6], `début de l’arc ${name}`);
			expectSame(arcAt(arc, arc.to), tips[(i + 5) % 6], `fin de l’arc ${name}`);
			// Extrémités sur le cercle de centre O : c'est le compas qui les trouve.
			expectClose(dist(arcAt(arc, arc.from), p('O')), 3, `début de ${name} sur le cercle`);
		});
	});

	it('ogive : AC = BC = AB, la clé C est sur l’axe de l’ouverture', () => {
		const { p, hardArcs } = play('Ogive (arc brisé équilatéral)');
		const [A, B, C] = [p('A'), p('B'), p('C')];
		expect(hardArcs).toHaveLength(2);
		const left = expectHardArc(hardArcs, A, [B], 'arc de centre A');
		const right = expectHardArc(hardArcs, B, [A], 'arc de centre B');
		expectClose(left.r, dist(A, B), 'rayon AB');
		expectClose(right.r, dist(A, B), 'rayon AB');
		expectSame(arcAt(left, left.from), B, 'l’arc de centre A part de B');
		expectSame(arcAt(right, right.to), A, 'l’arc de centre B finit en A');
		// Les deux arcs se rejoignent en un même point, la clé C.
		const apex = arcAt(left, left.to);
		expectSame(apex, arcAt(right, right.from), 'les arcs se rejoignent');
		expectSame(apex, C, 'clé C');
		// C sur l'axe de l'ouverture : la médiatrice de [AB], perpendiculaire à (AB) en son milieu.
		expectClose(dot(sub(C, mid(A, B)), sub(B, A)), 0, 'C sur la médiatrice de [AB]');
		expectClose(dist(A, C), dist(A, B), 'AC');
		expectClose(dist(B, C), dist(A, B), 'BC');
	});

	it('rosace trilobée : trois lobes tangents deux à deux, cercle extérieur tangent aux trois', () => {
		const { p, arcs } = play('Rosace trilobée');
		const [A, B, C] = [p('A'), p('B'), p('C')];
		expectSame(p('K'), mid(A, B), 'K milieu de [AB]');
		expectSame(p('I'), mid(B, C), 'I milieu de [BC]');
		expectSame(p('J'), mid(C, A), 'J milieu de [CA]');
		expect(arcs).toHaveLength(3);
		const r = dist(A, B) / 2;
		for (const arc of arcs) {
			expectClose(dist(arc.start, arc.centre), r, 'rayon du lobe');
			// Le lobe est à l'extérieur du triangle : son milieu est plus loin de O que son centre.
			const pts = sampleArc(arc, 2);
			expect(dist(pts[1], p('O'))).toBeGreaterThan(dist(arc.centre, p('O')));
		}
		const R = dist(p('O'), p('T'));
		for (const v of [A, B, C]) expectClose(dist(p('O'), v) + r, R, 'cercle extérieur tangent');
	});

	it('triangle de Reuleaux : largeur constante, égale au côté', () => {
		const { p, arcs } = play('Triangle de Reuleaux');
		const side = dist(p('A'), p('B'));
		expect(arcs).toHaveLength(3);
		const outline = arcs.flatMap((a) => sampleArc(a, 200));
		for (let k = 0; k < 36; k++) {
			const t = (k * Math.PI) / 36;
			const u = { x: Math.cos(t), y: Math.sin(t) };
			const proj = outline.map((q) => dot(q, u));
			expect(Math.abs(Math.max(...proj) - Math.min(...proj) - side)).toBeLessThan(1e-3);
		}
		expectClose(dist(p('C'), p('L')), side, 'largeur verticale CL');
	});

	it('entrelacs : les rosaces voisines ont le même rayon et se touchent en A, C, E', () => {
		const { p, hardArcs } = play('Entrelacs de rosaces hexagonales');
		const r = dist(p('O'), p('A'));
		// 6 arcs par rosace ; chacun passe par le centre de sa rosace et ses extrémités sont
		// sur le cercle de cette rosace.
		const centres = ['O', 'P', 'R', 'T'].map(p);
		expect(hardArcs).toHaveLength(24);
		for (const arc of hardArcs) {
			expectClose(arc.r, r, 'rayon des arcs');
			const own = centres.filter((c) => onHardArc(arc, c));
			expect(own, 'chaque arc passe par un seul centre de rosace').toHaveLength(1);
			for (const end of [arcAt(arc, arc.from), arcAt(arc, arc.to)]) {
				expectClose(dist(end, own[0]), r, 'extrémité sur le cercle de la rosace');
			}
		}
		for (const c of centres) expect(hardArcs.filter((a) => onHardArc(a, c))).toHaveLength(6);
		for (const [centre, tip] of [
			['P', 'A'],
			['R', 'C'],
			['T', 'E']
		] as const) {
			expectClose(dist(p('O'), p(centre)), 2 * r, `O${centre}`);
			expectSame(p(tip), mid(p('O'), p(centre)), `${tip} point de contact`);
		}
	});

	it('racine carrée : BD = √6 et (BD) ⟂ (AC)', () => {
		const p = figure('Racine carrée d’une longueur');
		expectClose(dist(p('A'), p('B')), 6, 'AB');
		expectClose(dist(p('B'), p('C')), 1, 'BC');
		expectClose(dist(p('B'), p('D')), Math.sqrt(6), 'BD');
		expectClose(dot(sub(p('D'), p('B')), sub(p('C'), p('A'))), 0, '(BD) ⟂ (AC)');
		expectClose(dist(p('O'), p('D')), dist(p('O'), p('A')), 'D sur le demi-cercle');
	});

	it('spirale de Théodore : OPₖ = √k de 2 à 17, triangles rectangles de côté 1', () => {
		const p = figure('Spirale de Théodore');
		const O = p('O');
		const vertex = (k: number): Pt => (k === 1 ? p('A') : p(`_p${k}`));
		for (let k = 1; k <= 17; k++) expectClose(dist(O, vertex(k)), Math.sqrt(k), `O → √${k}`);
		for (let k = 1; k < 17; k++) {
			expectClose(dist(vertex(k), vertex(k + 1)), 1, `côté ${k}`);
			expectClose(angleDeg(O, vertex(k), vertex(k + 1)), 90, `angle droit ${k}`);
			// Toujours dans le même sens de rotation.
			expect(cross(sub(vertex(k), O), sub(vertex(k + 1), O))).toBeGreaterThan(0);
		}
	});

	it('spirale à quatre centres : quarts de cercle raccordés, rayon augmenté d’un côté à chaque fois', () => {
		const { p, arcs } = play('Spirale à quatre centres');
		const a = dist(p('A'), p('B'));
		expect(arcs).toHaveLength(8);
		expectSame(arcs[0].start, p('D'), 'départ en D');
		expectSmoothChain(arcs, false, 'spirale');
		arcs.forEach((arc, i) => {
			expectClose(dist(arc.start, arc.centre), (i + 1) * a, `rayon de l’arc ${i + 1}`);
			expectClose(angleDeg(arc.start, arc.centre, arc.end), 90, `quart de cercle ${i + 1}`);
		});
	});

	it('ovale à quatre centres : quatre arcs raccordés en une courbe fermée, symétrique', () => {
		const { p, arcs } = play('Ovale à quatre centres');
		expect(arcs).toHaveLength(4);
		const ordered = [
			arcs.find((a) => dist(a.centre, p('A')) < EPS),
			arcs.find((a) => dist(a.centre, p('C')) < EPS),
			arcs.find((a) => dist(a.centre, p('B')) < EPS),
			arcs.find((a) => dist(a.centre, p('D')) < EPS)
		];
		const chain = ordered.filter((a): a is Arc => a !== undefined);
		expect(chain).toHaveLength(4);
		expectSmoothChain(chain, true, 'ovale');
		expectClose(dist(p('C'), p('E')), 2 * dist(p('A'), p('B')), 'grand rayon CE = 2 AB');
	});

	it('section dorée : AB/AS = AS/SB = φ, ABFE rectangle d’or', () => {
		const { p, hardArcs } = play('Section dorée d’un segment et rectangle d’or');
		const [A, B, S, E, F] = [p('A'), p('B'), p('S'), p('E'), p('F')];
		// L'arc de centre C part de B et coupe [AC] en D.
		const arc = expectHardArc(hardArcs, p('C'), [B, p('D')], 'arc de centre C');
		expectClose(arc.r, dist(p('C'), B), 'rayon CB');
		expectAligned(A, p('C'), p('D'), 'D sur (AC)');
		expectClose(dist(A, B) / dist(A, S), PHI, 'AB/AS');
		expectClose(dist(A, S) / dist(S, B), PHI, 'AS/SB');
		expectAligned(A, B, S, 'S sur [AB]');
		expectClose(angleDeg(B, A, E), 90, 'angle en A');
		expectClose(angleDeg(A, B, F), 90, 'angle en B');
		expectClose(dist(E, F), dist(A, B), 'EF = AB');
		expectClose(dist(A, B) / dist(A, E), PHI, 'AB/AE');
	});

	it('spirale d’or : carrés découpés dans le rectangle d’or, quarts de cercle raccordés', () => {
		const { p, arcs } = play('Spirale d’or');
		expectClose(dist(p('A'), p('E')) / dist(p('A'), p('D')), PHI, 'AE/AD');
		const squares = [
			['A', 'B', 'C', 'D'],
			['C', 'F', 'G', 'H'],
			['G', 'E', 'I', 'J'],
			['I', 'K', 'L', 'B'],
			['H', 'L', 'M', 'N']
		];
		for (const sq of squares) {
			const v = sq.map(p);
			for (let i = 0; i < 4; i++) {
				expectClose(
					dist(v[i], v[(i + 1) % 4]),
					dist(v[0], v[1]),
					`carré ${sq.join('')} : côté ${i + 1}`
				);
				expectClose(
					angleDeg(v[(i + 3) % 4], v[i], v[(i + 1) % 4]),
					90,
					`carré ${sq.join('')} : angle ${i + 1}`
				);
			}
		}
		expect(arcs).toHaveLength(5);
		// Dans l'ordre de la spirale : du petit carré vers le grand.
		const chain = [...arcs].reverse();
		expectSmoothChain(chain, false, 'spirale d’or');
		for (let i = 1; i < chain.length; i++) {
			const ratio =
				dist(chain[i].start, chain[i].centre) / dist(chain[i - 1].start, chain[i - 1].centre);
			expectClose(ratio, PHI, `rapport des rayons ${i}`);
		}
	});

	it('heptagone de Dürer : six côtés égaux à BM, à 0,2 % du côté régulier', () => {
		const { p, hardArcs } = play('Heptagone approché de Dürer');
		const O = p('O');
		const R = 3.5;
		// L'arc de centre A et de rayon AO passe par O ; ses extrémités B et C sont sur le cercle.
		const arc = expectHardArc(hardArcs, p('A'), [O, p('B'), p('C')], 'arc de centre A');
		expectClose(arc.r, dist(p('A'), O), 'rayon AO');
		for (const end of [arcAt(arc, arc.from), arcAt(arc, arc.to)]) {
			expectClose(dist(end, O), R, 'extrémité de l’arc sur le cercle');
		}
		const vertices = ['D', 'E', 'F', 'G', 'H', 'I', 'J'].map(p);
		for (const v of vertices) expectClose(dist(O, v), R, 'sommet sur le cercle');
		const bm = dist(p('B'), p('M'));
		expectClose(bm, (R * Math.sqrt(3)) / 2, 'BM = moitié du côté du triangle');
		for (let i = 0; i < 6; i++)
			expectClose(dist(vertices[i], vertices[i + 1]), bm, `côté ${i + 1}`);
		const exact = 2 * R * Math.sin(Math.PI / 7);
		expect(Math.abs(bm - exact) / exact).toBeLessThan(0.003);
		const closing = dist(vertices[6], vertices[0]);
		expect(closing).toBeGreaterThan(bm);
		expect(Math.abs(closing - exact) / exact).toBeLessThan(0.02);
	});

	it('pentagone de Ptolémée : pentagone régulier exact, ON côté du décagone', () => {
		const { p, hardArcs } = play('Pentagone dans un cercle (Ptolémée)');
		const O = p('O');
		// L'arc de centre M, d'écartement MA, passe par A et coupe [OJ] en N.
		const arc = expectHardArc(hardArcs, p('M'), [p('A'), p('N')], 'arc de centre M');
		expectClose(arc.r, dist(p('M'), p('A')), 'rayon MA');
		expectAligned(O, p('J'), p('N'), 'N sur (OJ)');
		expectRegular(['A', 'B', 'C', 'D', 'E'].map(p), O, 3, 'pentagone ABCDE');
		const decagonSide = 2 * 3 * Math.sin(Math.PI / 10);
		expectClose(dist(O, p('N')), decagonSide, 'ON');
		expectClose(dist(p('A'), p('N')) ** 2, 9 + dist(O, p('N')) ** 2, 'AN² = OA² + ON²');
		expectClose(dist(O, p('K')), 3, 'K sur le cercle');
		expectClose(dist(p('A'), p('K')), dist(p('K'), p('B')), 'K milieu de l’arc AB');
	});

	it('Euclide I.2 : AL = BC, L sur la demi-droite [DA) au-delà de A', () => {
		const { p, hardArcs } = play('Reporter une longueur avec un compas qui se ferme');
		// L'arc de centre D passe par G (compas qui se ferme : centre D, point G) et par L.
		const arc = expectHardArc(hardArcs, p('D'), [p('G'), p('L')], 'arc de centre D');
		expectClose(arc.r, dist(p('D'), p('G')), 'rayon DG');
		expectClose(dist(p('B'), p('G')), dist(p('B'), p('C')), 'BG = BC');
		expectAligned(p('D'), p('B'), p('G'), 'G sur (DB)');
		expectClose(dist(p('A'), p('L')), dist(p('B'), p('C')), 'AL = BC');
		expectAligned(p('D'), p('A'), p('L'), 'L sur (DA)');
		expectClose(
			dist(p('D'), p('L')),
			dist(p('D'), p('A')) + dist(p('A'), p('L')),
			'A entre D et L'
		);
	});

	it('milieu au compas seul : M milieu de [AB], AC = 2 AB', () => {
		const { p, hardArcs } = play('Milieu d’un segment au compas seul');
		// Arc de centre C (écartement CA) par F, A, G ; arcs de centres F et G par A et M.
		const big = expectHardArc(hardArcs, p('C'), [p('F'), p('A'), p('G')], 'arc de centre C');
		expectClose(big.r, dist(p('C'), p('A')), 'rayon CA');
		for (const c of ['F', 'G']) {
			const arc = expectHardArc(hardArcs, p(c), [p('A'), p('M')], `arc de centre ${c}`);
			expectClose(arc.r, dist(p(c), p('A')), `rayon ${c}A`);
		}
		expectSame(p('M'), mid(p('A'), p('B')), 'M');
		expectClose(dist(p('A'), p('C')), 2 * dist(p('A'), p('B')), 'AC');
		for (const q of ['D', 'E', 'C'])
			expectClose(dist(p('B'), p(q)), dist(p('A'), p('B')), `${q} sur le cercle de centre B`);
		for (const q of ['F', 'G']) {
			expectClose(dist(p('A'), p(q)), dist(p('A'), p('B')), `${q} sur le cercle de centre A`);
			expectClose(dist(p('C'), p(q)), dist(p('C'), p('A')), `${q} sur l’arc de centre C`);
		}
	});

	it('droite d’Euler : O, G, H alignés et HG = 2 × GO', () => {
		const p = figure('Droite d’Euler');
		const [A, B, C, O, G, H] = ['A', 'B', 'C', 'O', 'G', 'H'].map(p);
		expectClose(dist(O, A), dist(O, B), 'OA = OB');
		expectClose(dist(O, A), dist(O, C), 'OA = OC');
		expectSame(G, { x: (A.x + B.x + C.x) / 3, y: (A.y + B.y + C.y) / 3 }, 'G');
		expectClose(dot(sub(H, A), sub(C, B)), 0, '(AH) ⟂ (BC)');
		expectClose(dot(sub(H, B), sub(A, C)), 0, '(BH) ⟂ (CA)');
		expectClose(dot(sub(H, C), sub(B, A)), 0, '(CH) ⟂ (AB)');
		expectAligned(O, H, G, 'O, G, H alignés');
		expectClose(dist(H, G), 2 * dist(G, O), 'HG = 2 GO');
	});

	it('cercle des neuf points : les neuf points sur le cercle de centre N, rayon R/2', () => {
		const p = figure('Cercle des neuf points');
		const [A, B, C, H, N] = ['A', 'B', 'C', 'H', 'N'].map(p);
		expectSame(p('I'), mid(B, C), 'I');
		expectSame(p('J'), mid(C, A), 'J');
		expectSame(p('K'), mid(A, B), 'K');
		expectClose(dot(sub(p('D'), A), sub(C, B)), 0, 'D pied de la hauteur issue de A');
		expectAligned(B, C, p('D'), 'D sur (BC)');
		expectClose(dot(sub(p('E'), B), sub(A, C)), 0, 'E pied de la hauteur issue de B');
		expectAligned(C, A, p('E'), 'E sur (CA)');
		expectClose(dot(sub(p('F'), C), sub(B, A)), 0, 'F pied de la hauteur issue de C');
		expectAligned(A, B, p('F'), 'F sur (AB)');
		expectSame(p('P'), mid(A, H), 'P');
		expectSame(p('Q'), mid(B, H), 'Q');
		expectSame(p('R'), mid(C, H), 'R');
		// Rayon du cercle circonscrit : abc / (4 × aire).
		const a = dist(B, C);
		const b = dist(C, A);
		const c = dist(A, B);
		const area = Math.abs(cross(sub(B, A), sub(C, A))) / 2;
		const r = (a * b * c) / (4 * area) / 2;
		for (const q of ['I', 'J', 'K', 'D', 'E', 'F', 'P', 'Q', 'R']) {
			expectClose(dist(N, p(q)), r, `${q} sur le cercle des neuf points`);
		}
	});

	it('arc capable : AMB = ANB = 50°, tangente à 50° de [AB]', () => {
		const p = figure('Arc capable');
		const [A, B, O, M, N] = ['A', 'B', 'O', 'M', 'N'].map(p);
		expectClose(dist(O, A), dist(O, B), 'OA = OB');
		expectClose(dist(O, M), dist(O, A), 'M sur le cercle');
		expectClose(dist(O, N), dist(O, A), 'N sur le cercle');
		expectClose(angleDeg(A, M, B), 50, 'AMB');
		expectClose(angleDeg(A, N, B), 50, 'ANB');
		// M et N du côté de l'arc tracé (au-dessus de [AB]).
		expect(M.y).toBeGreaterThan(A.y);
		expect(N.y).toBeGreaterThan(A.y);
	});

	it('cercle d’Apollonius : MA = 2 × MB pour M, I et J', () => {
		const p = figure('Cercle d’Apollonius');
		const [A, B] = [p('A'), p('B')];
		for (const q of ['I', 'J', 'M']) expectClose(dist(p(q), A) / dist(p(q), B), 2, `${q}A / ${q}B`);
		expectSame(p('K'), mid(p('I'), p('J')), 'K milieu de [IJ]');
		expectClose(dist(p('K'), p('M')), dist(p('K'), p('I')), 'M sur le cercle');
	});

	it('tangentes communes : à 2,5 de O et à 1 de O′, deux extérieures et deux intérieures', () => {
		const p = figure('Tangentes communes à deux cercles');
		const O = p('O');
		const O2 = p('_o');
		for (const [a, b, inner] of [
			['E', 'K', false],
			['F', 'L', false],
			['G', 'M', true],
			['H', 'N', true]
		] as const) {
			const [P, Q] = [p(a), p(b)];
			expectClose(distToLine(O, P, Q), 2.5, `(${a}${b}) tangente au grand cercle`);
			expectClose(distToLine(O2, P, Q), 1, `(${a}${b}) tangente au petit cercle`);
			expectClose(dist(O, P), 2.5, `${a} point de contact`);
			expectClose(dist(O2, Q), 1, `${b} point de contact`);
			const side = cross(sub(Q, P), sub(O, P)) * cross(sub(Q, P), sub(O2, P));
			// Extérieure : les deux centres du même côté ; intérieure : de part et d'autre.
			expect(inner ? side < 0 : side > 0, `(${a}${b})`).toBe(true);
		}
	});

	it('Fermat et Napoléon : angles de 120° en F, triangle UVW équilatéral', () => {
		const p = figure('Point de Fermat et triangle de Napoléon');
		const [A, B, C, F] = ['A', 'B', 'C', 'F'].map(p);
		for (const [x, y, apex] of [
			['B', 'C', 'P'],
			['C', 'A', 'Q'],
			['A', 'B', 'R']
		] as const) {
			expectClose(dist(p(x), p(apex)), dist(p(x), p(y)), `${x}${apex}`);
			expectClose(dist(p(y), p(apex)), dist(p(x), p(y)), `${y}${apex}`);
		}
		// Triangles à l'extérieur : le sommet ajouté et le troisième sommet de part et d'autre du côté.
		expect(cross(sub(C, B), sub(p('P'), B)) * cross(sub(C, B), sub(A, B))).toBeLessThan(0);
		expectAligned(A, p('P'), F, 'F sur (AP)');
		expectAligned(B, p('Q'), F, 'F sur (BQ)');
		expectAligned(C, p('R'), F, 'F sur (CR)');
		expectClose(angleDeg(A, F, B), 120, 'AFB');
		expectClose(angleDeg(B, F, C), 120, 'BFC');
		expectClose(angleDeg(C, F, A), 120, 'CFA');
		const [U, V, W] = ['U', 'V', 'W'].map(p);
		expectClose(dist(U, V), dist(V, W), 'UV = VW');
		expectClose(dist(V, W), dist(W, U), 'VW = WU');
	});
});

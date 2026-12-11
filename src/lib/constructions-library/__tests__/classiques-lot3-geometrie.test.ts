/**
 * Lot 3 de la bibliothèque : chaque figure, jouée jusqu'au bout, est juste. On lit
 * les coordonnées des points nommés et on vérifie la propriété que la construction
 * annonce (côtés égaux, angle droit, rapport de Thalès…), indépendamment du script.
 */
import { describe, expect, it } from 'vitest';
import { ConstructionExecutor } from '#lib/constructions-v2/core/executor.ts';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';
import { LOT_3_CONSTRUCTIONS } from '../classiques-lot3.ts';

// ===== Types =====

interface Pt {
	x: number;
	y: number;
}

type Points = (label: string) => Pt;

// ===== Constantes =====

const EPS = 1e-3;

// ===== Functions =====

/** Joue la construction de ce titre et rend la lecture de ses points par étiquette. */
function figure(title: string): Points {
	const c = LOT_3_CONSTRUCTIONS.find((x) => x.title === title);
	if (!c) throw new Error(`Construction absente : ${title}`);
	const exec = new ConstructionExecutor();
	exec.load(c.dsl);
	while (exec.step()) {
		// jouer jusqu'au bout
	}
	expect(exec.loadError).toBeNull();
	const byLabel = new Map<string, Pt>();
	for (const el of exec.figure.getAllElements()) {
		const p = exec.figure.getPosition(el.id);
		if (!el.label || !p) continue;
		// Un nom réaffecté (`_r`) garde la dernière position : seule la dernière compte.
		byLabel.set(el.label, { x: geoToNumber(p.x), y: geoToNumber(p.y) });
	}
	return (label) => {
		const p = byLabel.get(label);
		if (!p) throw new Error(`${title} : point ${label} absent`);
		return p;
	};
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

/** Angle AVB en degrés, dans [0, 180]. */
function angleDeg(a: Pt, v: Pt, b: Pt): number {
	const u = sub(a, v);
	const w = sub(b, v);
	return (Math.acos(dot(u, w) / (Math.hypot(u.x, u.y) * Math.hypot(w.x, w.y))) * 180) / Math.PI;
}

/** Distance de P à la droite (AB). */
function distToLine(p: Pt, a: Pt, b: Pt): number {
	const u = sub(b, a);
	return Math.abs(u.x * (p.y - a.y) - u.y * (p.x - a.x)) / Math.hypot(u.x, u.y);
}

function expectClose(actual: number, expected: number, what: string): void {
	expect(Math.abs(actual - expected), `${what} : ${actual} au lieu de ${expected}`).toBeLessThan(
		EPS
	);
}

function expectSame(a: Pt, b: Pt, what: string): void {
	expectClose(dist(a, b), 0, what);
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
		const turn = sub(a, centre).x * sub(b, centre).y - sub(a, centre).y * sub(b, centre).x;
		expect(turn, `${what} : sens du côté ${i + 1}`).toBeGreaterThan(0);
	}
}

// ===== Tests =====

describe('lot 3 : figures justes', () => {
	it('distance d’un point à une droite : MH = 3 et (MH) ⟂ (d)', () => {
		const p = figure('Distance d’un point à une droite');
		expectClose(dist(p('M'), p('H')), 3, 'MH');
		expectClose(dot(sub(p('V'), p('U')), sub(p('M'), p('H'))), 0, '(MH) ⟂ (d)');
	});

	it('milieu au compas : I milieu de [AB]', () => {
		const p = figure('Milieu d’un segment au compas');
		expectSame(p('I'), { x: (p('A').x + p('B').x) / 2, y: (p('A').y + p('B').y) / 2 }, 'I');
	});

	it('symétrique d’un triangle : chaque image est à la même distance de N et de P', () => {
		const p = figure('Symétrique d’un triangle par rapport à une droite');
		for (const [m, image] of [
			['A', '_a'],
			['B', '_b'],
			['C', '_c']
		] as const) {
			expectClose(dist(p('N'), p(image)), dist(p('N'), p(m)), `N${m}`);
			expectClose(dist(p('P'), p(image)), dist(p('P'), p(m)), `P${m}`);
			expect(dist(p(m), p(image)), `${image} ≠ ${m}`).toBeGreaterThan(1);
		}
	});

	it('parallélogramme : O milieu de [AC] et de [BD], AC = 7, BD = 5', () => {
		const p = figure('Parallélogramme par ses diagonales');
		const mid = (a: Pt, b: Pt) => ({ x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 });
		expectSame(mid(p('A'), p('C')), p('O'), 'milieu de [AC]');
		expectSame(mid(p('B'), p('D')), p('O'), 'milieu de [BD]');
		expectClose(dist(p('A'), p('C')), 7, 'AC');
		expectClose(dist(p('B'), p('D')), 5, 'BD');
	});

	it('losange par un côté et une diagonale : quatre côtés de 4, AC = 6', () => {
		const p = figure('Losange par un côté et une diagonale');
		for (const [a, b] of ['AB', 'BC', 'CD', 'DA']) expectClose(dist(p(a), p(b)), 4, `${a}${b}`);
		expectClose(dist(p('A'), p('C')), 6, 'AC');
	});

	it('losange par ses diagonales : même milieu, perpendiculaires, 7 et 4', () => {
		const p = figure('Losange par ses deux diagonales');
		expectClose(dot(sub(p('C'), p('A')), sub(p('D'), p('B'))), 0, '(AC) ⟂ (BD)');
		expectClose(dist(p('A'), p('C')), 7, 'AC');
		expectClose(dist(p('B'), p('D')), 4, 'BD');
		expectClose(dist(p('O'), p('A')), dist(p('O'), p('C')), 'OA = OC');
		expectClose(dist(p('O'), p('B')), dist(p('O'), p('D')), 'OB = OD');
		for (const [a, b] of ['AB', 'BC', 'CD']) {
			expectClose(dist(p(a), p(b)), dist(p('D'), p('A')), `${a}${b} = DA`);
		}
	});

	it('somme de deux angles : XSK = EOF + GPH, XSY = EOF', () => {
		const p = figure('Somme de deux angles au compas');
		const sum = angleDeg(p('E'), p('O'), p('F')) + angleDeg(p('G'), p('P'), p('H'));
		expectClose(angleDeg(p('X'), p('S'), p('U')), 0, 'U sur [SX)');
		expectClose(angleDeg(p('X'), p('S'), p('K')), sum, 'XSK');
		expectClose(sum, 75, 'EOF + GPH');
	});

	it('angles sans rapporteur : 60°, 30°, 90° et 45°', () => {
		const p = figure('Angles de 60°, 30°, 90° et 45° sans rapporteur');
		expectClose(angleDeg(p('A'), p('O'), p('J')), 60, 'AOJ');
		expectClose(angleDeg(p('A'), p('O'), p('_k')), 30, 'bissectrice de AOJ');
		expectClose(angleDeg(p('A'), p('O'), p('M')), 90, 'AOM');
		expectClose(angleDeg(p('A'), p('O'), p('_n')), 45, 'bissectrice de AOM');
		// Le grand arc (rayon 3) passe par I, J, M et L.
		for (const q of ['I', 'J', 'M', 'L']) expectClose(dist(p('O'), p(q)), 3, `O${q}`);
	});

	it('hexagone, carré, pentagone, octogone et dodécagone sont réguliers', () => {
		let p = figure('Hexagone régulier inscrit dans un cercle');
		expectRegular(['A', 'B', 'C', 'D', 'E', 'F'].map(p), p('O'), 3, 'hexagone');
		p = figure('Carré inscrit dans un cercle');
		expectRegular(['A', 'B', 'C', 'D'].map(p), p('O'), 3, 'carré');
		p = figure('Pentagone régulier à la règle et au compas');
		expectRegular(['A', 'B', 'C', 'D', 'E'].map(p), p('O'), 3, 'pentagone');
		// Le côté construit AN est bien celui du pentagone.
		expectClose(dist(p('A'), p('N')), 6 * Math.sin(Math.PI / 5), 'AN');
		p = figure('Octogone régulier');
		expectRegular(['A', 'E', 'B', 'F', 'C', 'G', 'D', 'H'].map(p), p('O'), 3, 'octogone');
		p = figure('Dodécagone régulier et triangle équilatéral à partir de l’hexagone');
		const twelve = ['A', 'G', 'B', 'H', 'C', 'I', 'D', 'J', 'E', 'K', 'F', 'L'];
		expectRegular(twelve.map(p), p('O'), 3, 'dodécagone');
		expectRegular(['A', 'C', 'E'].map(p), p('O'), 3, 'triangle équilatéral');
	});

	it('orthocentre et centre de gravité', () => {
		let p = figure('Orthocentre d’un triangle');
		expectClose(dot(sub(p('H'), p('A')), sub(p('C'), p('B'))), 0, '(AH) ⟂ (BC)');
		expectClose(dot(sub(p('H'), p('B')), sub(p('C'), p('A'))), 0, '(BH) ⟂ (AC)');
		expectClose(dot(sub(p('H'), p('C')), sub(p('B'), p('A'))), 0, '(CH) ⟂ (AB)');
		p = figure('Centre de gravité d’un triangle');
		const g = {
			x: (p('A').x + p('B').x + p('C').x) / 3,
			y: (p('A').y + p('B').y + p('C').y) / 3
		};
		expectSame(p('G'), g, 'G');
		expectClose(distToLine(p('G'), p('C'), p('K')), 0, 'G sur [CK]');
	});

	it('rectangle sans équerre : quatre angles droits, AB = 4, AC = BD = 7', () => {
		const p = figure('Rectangle sans équerre');
		const v = ['A', 'B', 'C', 'D'].map(p);
		for (let i = 0; i < 4; i++) {
			expectClose(angleDeg(v[(i + 3) % 4], v[i], v[(i + 1) % 4]), 90, `angle ${i + 1}`);
		}
		expectClose(dist(p('A'), p('B')), 4, 'AB');
		expectClose(dist(p('A'), p('C')), 7, 'AC');
		expectClose(dist(p('B'), p('D')), 7, 'BD');
	});

	it('√5 : BC = EG = √5, angle droit en A', () => {
		const p = figure('Segment de longueur √5 cm (Pythagore)');
		expectClose(dist(p('B'), p('C')), Math.sqrt(5), 'BC');
		expectClose(dist(p('E'), p('G')), Math.sqrt(5), 'EG');
		expectClose(angleDeg(p('B'), p('A'), p('C')), 90, 'BAC');
	});

	it('demi-cercle : C sur le cercle de diamètre [AB], angle droit en C', () => {
		const p = figure('Triangle rectangle inscrit dans un demi-cercle');
		expectClose(dist(p('O'), p('C')), 3, 'OC');
		expect(p('C').y).toBeGreaterThan(p('O').y);
		expectClose(angleDeg(p('A'), p('C'), p('B')), 90, 'ACB');
	});

	it('cercle inscrit : I à la même distance IH des trois côtés', () => {
		const p = figure('Cercle inscrit dans un triangle');
		const r = dist(p('I'), p('H'));
		expectClose(distToLine(p('I'), p('A'), p('B')), r, 'distance à (AB)');
		expectClose(distToLine(p('I'), p('B'), p('C')), r, 'distance à (BC)');
		expectClose(distToLine(p('I'), p('C'), p('A')), r, 'distance à (CA)');
	});

	it('tangentes : en A ⟂ [OA] ; depuis M, contacts sur le cercle et angles droits', () => {
		let p = figure('Tangente à un cercle en un point');
		expectClose(dist(p('O'), p('A')), 3, 'OA');
		expectClose(dot(sub(p('_w'), p('A')), sub(p('A'), p('O'))), 0, 'tangente ⟂ (OA)');
		p = figure('Tangentes à un cercle depuis un point extérieur');
		for (const t of ['T', '_t']) {
			expectClose(dist(p('O'), p(t)), 2.5, `O${t}`);
			expectClose(dot(sub(p('O'), p(t)), sub(p('M'), p(t))), 0, `(O${t}) ⟂ (M${t})`);
		}
	});

	it('translation, somme de vecteurs et agrandissement', () => {
		let p = figure('Image d’un point par une translation');
		expectSame(sub(p('_m'), p('M')), sub(p('B'), p('A')), 'MM′ = AB');
		p = figure('Somme de deux vecteurs');
		const u = sub(p('B'), p('A'));
		const v = sub(p('D'), p('C'));
		expectSame(sub(p('N'), p('O')), { x: u.x + v.x, y: u.y + v.y }, 'ON = u + v');
		p = figure('Agrandissement d’un triangle (homothétie)');
		for (const [m, image] of [
			['A', '_a'],
			['B', '_b'],
			['C', '_c']
		] as const) {
			const o = p('O');
			expectSame(p(image), { x: o.x + 2 * (p(m).x - o.x), y: o.y + 2 * (p(m).y - o.y) }, image);
		}
	});

	it('Thalès : partage en trois, rapport 2/5, quatrième proportionnelle', () => {
		let p = figure('Partager un segment en parts égales (Thalès)');
		const ab = dist(p('A'), p('B'));
		expectClose(dist(p('A'), p('M')), ab / 3, 'AM');
		expectClose(dist(p('M'), p('N')), ab / 3, 'MN');
		expectClose(dist(p('N'), p('B')), ab / 3, 'NB');
		expectClose(distToLine(p('M'), p('A'), p('B')), 0, 'M sur (AB)');
		p = figure('Placer un point qui partage un segment dans un rapport donné');
		expectClose(dist(p('A'), p('M')) / dist(p('A'), p('B')), 2 / 5, 'AM/AB');
		expectClose(distToLine(p('M'), p('A'), p('B')), 0, 'M sur (AB)');
		p = figure('Quatrième proportionnelle');
		expectClose(dist(p('O'), p('D')), 3.75, 'OD');
	});
});

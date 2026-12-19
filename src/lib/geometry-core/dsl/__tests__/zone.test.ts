/**
 * `zone(...)` : surface remplie dont le tour est fait de segments et de
 * morceaux d'arcs (outil n° 120, journal `outil-remplir-arcs-progress.md` § 2).
 *
 * Le tour : des coins dans l'ordre ; entre deux coins, rien (tout droit) ou un
 * arc / un cercle qu'on suit d'un coin à l'autre ; il se referme seul.
 */
import { describe, it, expect } from 'vitest';
import { runDsl } from '../index';
import { numeric } from '../../types/geo-value';
import { sampleZoneContour, type ZoneContour } from '../../graph/zone-contour';
import type { Figure } from '../../graph/figure';
import type { SymbolTable } from '../symbol-table';

function idOf(symbols: SymbolTable, name: string): string {
	const entry = symbols.get(name);
	if (!entry?.figureId) throw new Error(`Symbol "${name}" not found or has no figureId`);
	return entry.figureId;
}

function contourOf(figure: Figure, symbols: SymbolTable, name: string): ZoneContour {
	const contour = figure.getZoneContour(idOf(symbols, name));
	if (!contour) throw new Error(`zone "${name}" indéfinie`);
	return contour;
}

/** Aire (valeur absolue, formule du lacet) du tour échantillonné. */
function areaOf(contour: ZoneContour): number {
	const pts = sampleZoneContour(contour, Math.PI / 3600);
	let s = 0;
	for (let i = 0; i < pts.length; i++) {
		const p = pts[i];
		const q = pts[(i + 1) % pts.length];
		s += p.x * q.y - q.x * p.y;
	}
	return Math.abs(s) / 2;
}

const SQRT3 = Math.sqrt(3);

const OGIVE = [
	'A = point(-3, 0)',
	'B = point(3, 0)',
	`C = point(0, ${3 * SQRT3})`,
	'gauche = arc(A, rayon=6, debut=0, fin=60)',
	'adroite = arc(B, rayon=6, debut=120, fin=180)'
].join('\n');

const REULEAUX = [
	'A = point(0, 0)',
	'B = point(4, 0)',
	`C = point(2, ${2 * SQRT3})`,
	'arcA = arc(B, A, C)',
	'arcB = arc(C, B, A)',
	'arcC = arc(A, C, B)'
].join('\n');

/** Rosace de rayon 3 : pétale entre O et B, bordé par les arcs de centres A et C. */
const ROSACE = [
	'O = point(0, 0)',
	'A = point(3, 0)',
	'B = rotation(A, centre=O, angle=60)',
	'C = rotation(A, centre=O, angle=120)',
	'arcA = arc(A, rayon=3, debut=120, fin=240)',
	'arcC = arc(C, rayon=3, debut=240, fin=360)'
].join('\n');

// =============================================================================
// Nominal
// =============================================================================

describe('zone() — création', () => {
	it('crée un élément zone, rangé sous le nom de l’auteur', () => {
		const { figure, symbols } = runDsl(`${OGIVE}\nz = zone(A, B, gauche, C, adroite)`);
		expect(symbols.get('z')!.type).toBe('zone');
		const el = figure.getElementById(idOf(symbols, 'z'))!;
		expect(el.type).toBe('zone');
	});

	it('dépend des coins et des arcs (réactive)', () => {
		const { figure, symbols } = runDsl(`${OGIVE}\nz = zone(A, B, gauche, C, adroite)`);
		const el = figure.getElementById(idOf(symbols, 'z'))!;
		for (const name of ['A', 'B', 'C', 'gauche', 'adroite']) {
			expect(el.dependsOn).toContain(idOf(symbols, name));
		}
	});

	it('remplissage par défaut : la couleur des aires, opacité 0,3', () => {
		const { figure, symbols } = runDsl(`${OGIVE}\nz = zone(A, B, gauche, C, adroite)`);
		const el = figure.getElementById(idOf(symbols, 'z'))!;
		expect(el.color).toBe('bleu');
		expect(el.style?.fillOpacity).toBe(0.3);
	});

	it('remplissage= et opacite_fond= s’appliquent', () => {
		const { figure, symbols } = runDsl(
			`${OGIVE}\nz = zone(A, B, gauche, C, adroite, remplissage="rouge", opacite_fond=0.6)`
		);
		const el = figure.getElementById(idOf(symbols, 'z'))!;
		expect(el.style?.fillColor).toBe('rouge');
		expect(el.style?.fillOpacity).toBe(0.6);
	});

	it('remplissage= seul garde l’opacité 0,3 par défaut', () => {
		const { figure, symbols } = runDsl(
			`${OGIVE}\nz = zone(A, B, gauche, C, adroite, remplissage="bleu")`
		);
		const el = figure.getElementById(idOf(symbols, 'z'))!;
		expect(el.style?.fillOpacity).toBe(0.3);
	});
});

// =============================================================================
// Géométrie du tour
// =============================================================================

describe('zone() — géométrie du tour', () => {
	it('ogive : A→B tout droit, B→C sur gauche, C→A sur droite (sens trigo)', () => {
		const { figure, symbols } = runDsl(`${OGIVE}\nz = zone(A, B, gauche, C, adroite)`);
		const c = contourOf(figure, symbols, 'z');
		expect(c.start.x).toBeCloseTo(-3);
		expect(c.start.y).toBeCloseTo(0);
		expect(c.pieces).toHaveLength(3);
		const [p0, p1, p2] = c.pieces;
		expect(p0.kind).toBe('line');
		expect(p0.to.x).toBeCloseTo(3);
		expect(p1.kind).toBe('arc');
		if (p1.kind !== 'arc') return;
		expect(p1.cx).toBeCloseTo(-3);
		expect(p1.r).toBeCloseTo(6);
		expect(p1.sweep).toBeCloseTo(Math.PI / 3);
		expect(p1.to.y).toBeCloseTo(3 * SQRT3);
		expect(p2.kind).toBe('arc');
		if (p2.kind !== 'arc') return;
		expect(p2.cx).toBeCloseTo(3);
		expect(p2.sweep).toBeCloseTo(Math.PI / 3);
		expect(p2.to.x).toBeCloseTo(-3);
	});

	it('ogive : aire 12π − 9√3', () => {
		const { figure, symbols } = runDsl(`${OGIVE}\nz = zone(A, B, gauche, C, adroite)`);
		expect(areaOf(contourOf(figure, symbols, 'z'))).toBeCloseTo(12 * Math.PI - 9 * SQRT3, 2);
	});

	it('tour parcouru à l’envers : l’arc est suivi en sens horaire, même surface', () => {
		const { figure, symbols } = runDsl(`${OGIVE}\nz = zone(A, adroite, C, gauche, B)`);
		const c = contourOf(figure, symbols, 'z');
		const [p0, p1, p2] = c.pieces;
		expect(p0.kind).toBe('arc');
		expect(p1.kind).toBe('arc');
		expect(p2.kind).toBe('line');
		if (p0.kind !== 'arc' || p1.kind !== 'arc') return;
		expect(p0.sweep).toBeCloseTo(-Math.PI / 3);
		expect(p1.sweep).toBeCloseTo(-Math.PI / 3);
		expect(areaOf(c)).toBeCloseTo(12 * Math.PI - 9 * SQRT3, 2);
	});

	it('triangle de Reuleaux : trois arcs, aire (π − √3)/2 · a²', () => {
		const { figure, symbols } = runDsl(`${REULEAUX}\nz = zone(A, arcC, B, arcA, C, arcB)`);
		const c = contourOf(figure, symbols, 'z');
		expect(c.pieces.every((p) => p.kind === 'arc')).toBe(true);
		expect(areaOf(c)).toBeCloseTo(((Math.PI - SQRT3) / 2) * 16, 2);
	});

	it('pétale : deux coins, deux arcs (dont un coin en bout d’arc)', () => {
		const { figure, symbols } = runDsl(`${ROSACE}\nz = zone(O, arcA, B, arcC, remplissage="rose")`);
		const c = contourOf(figure, symbols, 'z');
		expect(c.pieces).toHaveLength(2);
		expect(areaOf(c)).toBeCloseTo(3 * Math.PI - 4.5 * SQRT3, 2);
	});

	it('cercle : le PETIT arc entre les deux coins', () => {
		const { figure, symbols } = runDsl(
			[
				'O = point(0, 0)',
				'A = point(3, 0)',
				'C = point(-1.5, ' + (1.5 * SQRT3).toString() + ')',
				'B = rotation(A, centre=O, angle=60)',
				'cA = cercle(A, rayon=3)',
				'cC = cercle(C, rayon=3)',
				'z = zone(O, cA, B, cC)'
			].join('\n')
		);
		const c = contourOf(figure, symbols, 'z');
		for (const p of c.pieces) {
			expect(p.kind).toBe('arc');
			if (p.kind === 'arc') expect(Math.abs(p.sweep)).toBeCloseTo(Math.PI / 3);
		}
		expect(areaOf(c)).toBeCloseTo(3 * Math.PI - 4.5 * SQRT3, 2);
	});

	it('un arc et une corde : segment circulaire', () => {
		const { figure, symbols } = runDsl(`${OGIVE}\nz = zone(B, gauche, C)`);
		const c = contourOf(figure, symbols, 'z');
		expect(c.pieces.map((p) => p.kind)).toEqual(['arc', 'line']);
		// Secteur de 60° (6π) moins le triangle équilatéral de côté 6 (9√3)
		expect(areaOf(c)).toBeCloseTo(6 * Math.PI - 9 * SQRT3, 2);
	});

	it('suit la figure quand un point bouge', () => {
		const { figure, symbols } = runDsl(
			[
				'A = point(0, 0)',
				'B = point(2, 0)',
				'c1 = cercle(A, passant=B)',
				'c2 = cercle(B, passant=A)',
				'P = intersection(c1, c2, 1)',
				'Q = intersection(c1, c2, 2)',
				'z = zone(P, c1, Q, c2)'
			].join('\n')
		);
		const before = areaOf(contourOf(figure, symbols, 'z'));
		figure.movePoint(idOf(symbols, 'B'), numeric(3), numeric(0));
		figure.recompute();
		const after = areaOf(contourOf(figure, symbols, 'z'));
		// Lentille de deux cercles de rayon r à distance r : r²(2π/3 − √3/2)
		expect(before).toBeCloseTo(4 * ((2 * Math.PI) / 3 - SQRT3 / 2), 2);
		expect(after).toBeCloseTo(9 * ((2 * Math.PI) / 3 - SQRT3 / 2), 2);
	});

	it('un coin qui quitte l’arc en bougeant : zone indéfinie, sans erreur', () => {
		const { figure, symbols } = runDsl(`${OGIVE}\nz = zone(A, B, gauche, C, adroite)`);
		figure.movePoint(idOf(symbols, 'C'), numeric(0), numeric(2));
		expect(() => figure.recompute()).not.toThrow();
		expect(figure.getZoneContour(idOf(symbols, 'z'))).toBeNull();
	});
});

// =============================================================================
// Erreurs
// =============================================================================

describe('zone() — erreurs', () => {
	function errorOf(script: string): string {
		try {
			runDsl(script);
		} catch (e) {
			return e instanceof Error ? e.message : String(e);
		}
		throw new Error('aucune erreur levée');
	}

	it('moins de deux coins', () => {
		const msg = errorOf(`${OGIVE}\nz = zone(A, gauche)`);
		expect(msg).toMatch(/^Ligne 6/);
		expect(msg).toMatch(/au moins deux coins/);
	});

	it('deux coins sans arc', () => {
		expect(errorOf(`${OGIVE}\nz = zone(A, B)`)).toMatch(/au moins un arc/);
	});

	it('un coin qui n’est pas sur l’arc cité à côté de lui (nom de l’auteur)', () => {
		const msg = errorOf(`${OGIVE}\nD = point(1, 1)\nz = zone(A, B, gauche, D, adroite)`);
		expect(msg).toMatch(/^Ligne 7/);
		expect(msg).toMatch(/le point D n’est pas sur l’arc gauche/);
	});

	it('un coin qui n’est pas sur le cercle cité', () => {
		const msg = errorOf(
			'A = point(0, 0)\nB = point(3, 0)\nD = point(0, 1)\nc = cercle(A, rayon=3)\nz = zone(B, c, D)'
		);
		expect(msg).toMatch(/le point D n’est pas sur le cercle c/);
	});

	it('deux arcs de suite', () => {
		expect(errorOf(`${OGIVE}\nz = zone(A, B, gauche, adroite, C)`)).toMatch(/deux arcs de suite/);
	});

	it('le tour commence par un arc', () => {
		expect(errorOf(`${OGIVE}\nz = zone(gauche, B, C)`)).toMatch(/commence par un coin/);
	});

	it('argument qui n’est ni un point ni un arc', () => {
		expect(errorOf(`${OGIVE}\ns = segment(A, B)\nz = zone(A, s, B, C)`)).toMatch(
			/ni un point ni un arc/
		);
		expect(errorOf(`${OGIVE}\nz = zone(A, B, 3, C)`)).toMatch(/ni un point ni un arc/);
	});
});

// =============================================================================
// Angles d'arc : passage par 0°, négatifs, > 360°, arc par points, arc plein
// =============================================================================

/** Balayage signé du morceau d'arc n° `k` du tour de `z`. */
function sweepOf(contour: ZoneContour, k: number): number {
	const piece = contour.pieces[k];
	if (piece.kind !== 'arc') throw new Error(`morceau ${k} : pas un arc`);
	return piece.sweep;
}

/** Points du cercle de centre O, rayon 2, à 60° et à 300° (= −60°). */
const P60 = `point(1, ${SQRT3})`;
const P300 = `point(1, ${-SQRT3})`;

describe('zone() — angles des arcs', () => {
	it('arc qui passe par 0° (debut=300, fin=60), dans les deux sens', () => {
		const base = `O = point(0, 0)\nP = ${P300}\nQ = ${P60}\nar = arc(O, rayon=2, debut=300, fin=60)`;
		const aller = runDsl(`${base}\nz = zone(P, ar, Q)`);
		const c1 = contourOf(aller.figure, aller.symbols, 'z');
		expect(sweepOf(c1, 0)).toBeCloseTo((2 * Math.PI) / 3);
		// Segment circulaire d'angle 120° : r²/2 (θ − sin θ)
		expect(areaOf(c1)).toBeCloseTo((4 * Math.PI) / 3 - SQRT3, 3);
		const retour = runDsl(`${base}\nz = zone(Q, ar, P)`);
		const c2 = contourOf(retour.figure, retour.symbols, 'z');
		expect(sweepOf(c2, 0)).toBeCloseTo((-2 * Math.PI) / 3);
		expect(areaOf(c2)).toBeCloseTo((4 * Math.PI) / 3 - SQRT3, 3);
	});

	it('angle négatif (debut=-60, fin=60) : même arc', () => {
		const { figure, symbols } = runDsl(
			`O = point(0, 0)\nP = ${P300}\nQ = ${P60}\nar = arc(O, rayon=2, debut=-60, fin=60)\nz = zone(O, P, ar, Q)`
		);
		const c = contourOf(figure, symbols, 'z');
		expect(sweepOf(c, 1)).toBeCloseTo((2 * Math.PI) / 3);
		// Secteur de 120° : r² θ / 2
		expect(areaOf(c)).toBeCloseTo((4 * Math.PI) / 3, 3);
	});

	it('angles > 360° (debut=420, fin=300) : balayage 240°, dans les deux sens', () => {
		const base = `O = point(0, 0)\nP = ${P60}\nQ = ${P300}\nar = arc(O, rayon=2, debut=420, fin=300)`;
		const aller = runDsl(`${base}\nz = zone(O, P, ar, Q)`);
		const c1 = contourOf(aller.figure, aller.symbols, 'z');
		expect(sweepOf(c1, 1)).toBeCloseTo((4 * Math.PI) / 3);
		expect(areaOf(c1)).toBeCloseTo((8 * Math.PI) / 3, 3);
		const retour = runDsl(`${base}\nz = zone(O, Q, ar, P)`);
		const c2 = contourOf(retour.figure, retour.symbols, 'z');
		expect(sweepOf(c2, 1)).toBeCloseTo((-4 * Math.PI) / 3);
		expect(areaOf(c2)).toBeCloseTo((8 * Math.PI) / 3, 3);
	});

	it('arc par points arc(A, O, B) : quart de cercle, secteur d’aire π', () => {
		const { figure, symbols } = runDsl(
			'O = point(0, 0)\nA = point(2, 0)\nB = point(0, 2)\nar = arc(A, O, B)\nz = zone(O, A, ar, B)'
		);
		const c = contourOf(figure, symbols, 'z');
		expect(sweepOf(c, 1)).toBeCloseTo(Math.PI / 2);
		expect(areaOf(c)).toBeCloseTo(Math.PI, 3);
	});

	it('arc plein arc(O, rayon=2) : lu comme un cercle (petit arc), dans les deux sens', () => {
		const base = 'O = point(0, 0)\nP = point(2, 0)\nQ = point(0, 2)\nar = arc(O, rayon=2)';
		const aller = runDsl(`${base}\nz = zone(P, ar, Q)`);
		expect(sweepOf(contourOf(aller.figure, aller.symbols, 'z'), 0)).toBeCloseTo(Math.PI / 2);
		const retour = runDsl(`${base}\nz = zone(Q, ar, P)`);
		expect(sweepOf(contourOf(retour.figure, retour.symbols, 'z'), 0)).toBeCloseTo(-Math.PI / 2);
	});

	it('coin juste avant le début de l’arc (dans la tolérance) : pris au début', () => {
		const t = ((30 - 0.01) * Math.PI) / 180;
		const { figure, symbols } = runDsl(
			`O = point(0, 0)\nP = point(${2 * Math.cos(t)}, ${2 * Math.sin(t)})\nQ = point(0, 2)\nar = arc(O, rayon=2, debut=30, fin=90)\nz = zone(O, P, ar, Q)`
		);
		// u ramené à 0 : balayage = toute l'ouverture de l'arc (60°), pas ≈ 360°
		expect(sweepOf(contourOf(figure, symbols, 'z'), 1)).toBeCloseTo(Math.PI / 3, 4);
	});

	it('coin nettement avant le début de l’arc : refusé', () => {
		const t = (29 * Math.PI) / 180;
		expect(() =>
			runDsl(
				`O = point(0, 0)\nP = point(${2 * Math.cos(t)}, ${2 * Math.sin(t)})\nQ = point(0, 2)\nar = arc(O, rayon=2, debut=30, fin=90)\nz = zone(O, P, ar, Q)`
			)
		).toThrow(/le point P n’est pas sur l’arc ar/);
	});
});

// =============================================================================
// Tolérance, coins confondus, arc par points mal bouclé
// =============================================================================

describe('zone() — tolérance et erreurs fines', () => {
	it('tolérance relative au rayon : petit cercle, coin à 5 % du rayon refusé', () => {
		const base = 'O = point(0, 0)\nP = point(0.01, 0)\nc = cercle(O, rayon=0.01)';
		expect(() => runDsl(`${base}\nQ = point(0, 0.0105)\nz = zone(P, c, Q)`)).toThrow(
			/le point Q n’est pas sur le cercle c/
		);
		expect(() => runDsl(`${base}\nQ = point(0, 0.01)\nz = zone(P, c, Q)`)).not.toThrow();
	});

	it('un coin tapé avec 3 décimales sur un rayon 6 reste accepté', () => {
		const script = OGIVE.replace(`C = point(0, ${3 * SQRT3})`, 'C = point(0, 5.196)');
		expect(script).toContain('point(0, 5.196)');
		const { figure, symbols } = runDsl(`${script}\nz = zone(A, B, gauche, C, adroite)`);
		expect(figure.getZoneContour(idOf(symbols, 'z'))).not.toBeNull();
	});

	it('deux coins confondus : même point répété, ou même position', () => {
		expect(() =>
			runDsl('A = point(2, 0)\nO = point(0, 0)\nc = cercle(O, rayon=2)\nz = zone(A, c, A)')
		).toThrow(/deux coins confondus/);
		expect(() => runDsl(`${OGIVE}\nz = zone(A, B, gauche, C, C)`)).toThrow(/deux coins confondus/);
		// Le dernier coin au même endroit que le premier (le tour se referme seul)
		expect(() =>
			runDsl(`${OGIVE}\nD = point(-3, 0)\nz = zone(A, B, gauche, C, adroite, D)`)
		).toThrow(/deux coins confondus \(D et A\)/);
	});

	it('arc(A, O, B) avec OB ≠ OA : B refusé, avec l’indice de la demi-droite [OB)', () => {
		let message = '';
		try {
			runDsl(
				'O = point(0, 0)\nA = point(2, 0)\nB = point(0, 3)\nar = arc(A, O, B)\nz = zone(O, A, ar, B)'
			);
		} catch (e) {
			message = e instanceof Error ? e.message : '';
		}
		expect(message).toMatch(/le point B n’est pas sur l’arc ar/);
		expect(message).toMatch(/demi-droite \[OB\), pas en B/);
	});
});

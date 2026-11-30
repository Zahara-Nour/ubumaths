/**
 * Bloc ```solide : repère de l'espace sans solide (`forme: repere 4 4 4`) —
 * outil n° 73 d'`outils-manquants.md`, lot `solide-repere` (phase 0 du journal
 * `docs/wip/outil-solide-repere-progress.md`, comportements 1 à 14)
 */
import { describe, expect, it } from 'vitest';
import { generateEspaceTypst } from '#lib/ubumark/generators/espace-typst.ts';
import { parseEspaceContent } from '#lib/ubumark/parser/espace-parser.ts';
import type { EspaceNode, SolideSpec } from '#lib/ubumark/types/espace.ts';
import type { EspacePoint } from '#lib/ubumark/utils/espace-scene.ts';
import {
	buildSolideScene,
	labelBox,
	solideLabel,
	solidePoints3,
	type Point3
} from '#lib/ubumark/utils/espace-solides.ts';
import { turnVue, VUE_DE_DEPART, type EspaceVue } from '#lib/ubumark/utils/espace-vue.ts';

const REPERE = 'forme: repere 4 4 4';
const ABC = 'points: A (2 ; 0 ; 0), B (0 ; 3 ; 0), C (0 ; 0 ; 2), M (1 ; 1 ; 1)';

const read = (...lines: string[]) => parseEspaceContent(lines.join('\n'), 'solide');
const spec = (...lines: string[]) => {
	const node = read(...lines);
	expect(node.errors).toEqual([]);
	return node.spec as SolideSpec;
};
const errors = (...lines: string[]) => read(...lines).errors;
const scene = (...lines: string[]) => buildSolideScene(spec(...lines));
/** Les points nommables du bloc, en 3D : O, I, J, K, puis points déclarés */
const at3 = (s: SolideSpec) => solidePoints3(s.form, s.dims, s.points);

const close = (p: EspacePoint, q: EspacePoint) => Math.hypot(p.x - q.x, p.y - q.y) < 1e-6;
const close3 = (p: Point3, q: Point3) => Math.hypot(p.x - q.x, p.y - q.y, p.z - q.z) < 1e-9;
/** O + x OI + y OJ + z OK, dans le plan du dessin ou dans l'espace */
function combine(o: Point3, axes: Point3[], values: number[]): Point3;
function combine(o: EspacePoint, axes: EspacePoint[], values: number[]): EspacePoint;
function combine(
	o: EspacePoint & { z?: number },
	axes: (EspacePoint & { z?: number })[],
	values: number[]
): EspacePoint & { z?: number } {
	const along = (pick: (p: EspacePoint & { z?: number }) => number) =>
		pick(o) + axes.reduce((sum, axis, i) => sum + values[i] * (pick(axis) - pick(o)), 0);
	return {
		x: along((p) => p.x),
		y: along((p) => p.y),
		...(o.z !== undefined && { z: along((p) => p.z ?? 0) })
	};
}
/** Le point du dessin de coordonnées (x ; y ; z) : O + x OI + y OJ + z OK */
const placed = (v: EspacePoint[], values: number[]) => combine(v[0], [v[1], v[2], v[3]], values);
/** Un point sur le segment [a b] (à 1e-6 près) */
const onSegment = (p: EspacePoint, a: EspacePoint, b: EspacePoint) => {
	const length = Math.hypot(b.x - a.x, b.y - a.y);
	const cross = ((b.x - a.x) * (p.y - a.y) - (b.y - a.y) * (p.x - a.x)) / length;
	const t = ((p.x - a.x) * (b.x - a.x) + (p.y - a.y) * (b.y - a.y)) / (length * length);
	return Math.abs(cross) < 1e-6 && t > -1e-6 && t < 1 + 1e-6;
};

/** Une vue droite tournée (hors du passage depuis la cavalière) */
const turned = (dyaw: number, dpitch: number): EspaceVue =>
	turnVue({ ...VUE_DE_DEPART, oblique: 0 }, dyaw, dpitch);

const GRID: EspaceVue[] = [VUE_DE_DEPART, { ...VUE_DE_DEPART, oblique: 0.5 }];
for (let yaw = -180; yaw < 180; yaw += 30) {
	for (let pitch = -100; pitch <= 100; pitch += 25) {
		GRID.push(turned((yaw * Math.PI) / 180, (pitch * Math.PI) / 180));
	}
}

describe('```solide — forme: repere (lecture)', () => {
	it('trois graduations : la forme repere, O, I, J, K nommés, tout en trait plein', () => {
		const s = spec(REPERE);
		expect(s.form).toBe('repere');
		expect(s.dims).toEqual([4, 4, 4]);
		expect(s.names).toEqual(['O', 'I', 'J', 'K']);
		expect(s.hidden).toBe(false);
		expect(s.repere).toBeUndefined();
		expect(spec('forme: repere 3 5 2').dims).toEqual([3, 5, 2]);
		expect(spec('forme: Repère 1 10 1').dims).toEqual([1, 10, 1]);
	});

	it('O, I, J, K : l’origine et les trois points unité, deux à deux orthogonaux et de même longueur', () => {
		const [o, i, j, k] = at3(spec(REPERE));
		const minus = (p: Point3, q: Point3) => ({ x: p.x - q.x, y: p.y - q.y, z: p.z - q.z });
		const dot = (u: Point3, v: Point3) => u.x * v.x + u.y * v.y + u.z * v.z;
		const [u, v, w] = [minus(i, o), minus(j, o), minus(k, o)];
		expect(dot(u, v)).toBeCloseTo(0);
		expect(dot(u, w)).toBeCloseTo(0);
		expect(dot(v, w)).toBeCloseTo(0);
		expect(dot(u, u)).toBeCloseTo(dot(v, v));
		expect(dot(v, v)).toBeCloseTo(dot(w, w));
	});

	it('points par coordonnées dans le repère (O ; I, J, K) (comportement 3)', () => {
		const s = spec(REPERE, ABC);
		const all = at3(s);
		const [o, i, j, k] = all;
		expect(close3(all[4], combine(o, [i, j, k], [2, 0, 0]))).toBe(true);
		expect(close3(all[5], combine(o, [i, j, k], [0, 3, 0]))).toBe(true);
		expect(close3(all[6], combine(o, [i, j, k], [0, 0, 2]))).toBe(true);
		expect(close3(all[7], combine(o, [i, j, k], [1, 1, 1]))).toBe(true);
		expect(s.points[3].label).toBe('de coordonnées (1 ; 1 ; 1)');
	});

	it('un point sur le bord de la boîte est accepté (comportement 7)', () => {
		expect(errors(REPERE, 'points: A (4 ; 0 ; 0), B (4 ; 4 ; 4), C (0 ; 0 ; 0,5)')).toEqual([]);
	});

	it('milieu, intersection, droites, plans, vecteurs, segments ; O, I, J, K servent comme des points', () => {
		const s = spec(
			REPERE,
			`${ABC}, N milieu AB, P intersection (OM) (ABC)`,
			'droites: (OM), d = (IJ)',
			'plans: (ABC)',
			'vecteurs: OI, u = OM',
			'segments: [AK]'
		);
		expect(s.points.map((p) => p.name)).toEqual(['A', 'B', 'C', 'M', 'N', 'P']);
		expect(s.droites).toHaveLength(2);
		expect(s.plans).toHaveLength(1);
		expect(s.vectors).toHaveLength(2);
		expect(s.segments).toHaveLength(1);
		const all = at3(s);
		// P = (OM) ∩ (ABC) : sur la droite (OM), x/2 + y/3 + z/2 = 1
		const [o, i, j, k] = all;
		const p = all[9];
		const t = 1 / (1 / 2 + 1 / 3 + 1 / 2);
		expect(close3(p, combine(o, [i, j, k], [t, t, t]))).toBe(true);
	});

	it('un segment sur un axe se donne comme un autre ; centre : par les coordonnées (revue)', () => {
		expect(spec(REPERE, 'segments: [OI], [OK]').segments).toHaveLength(2);
		const found = errors(REPERE, 'points: G centre OIJ');
		expect(found).toHaveLength(1);
		expect(found[0]).toContain('coordonnées');
	});

	it('erreurs : graduations (comportement 11)', () => {
		for (const bad of [
			'forme: repere 4 4',
			'forme: repere 4 4 4 4',
			'forme: repere 4 2,5 4',
			'forme: repere 0 4 4',
			'forme: repere 4 11 4',
			'forme: repere',
			'forme: repere a b c'
		]) {
			expect(errors(bad), bad).toHaveLength(1);
		}
		expect(errors('forme: repere 4 2,5 4')[0]).toContain('entier de 1 à 10');
		expect(errors('forme: repere 4 4')[0]).toContain('trois');
	});

	it('erreurs : point hors de la boîte, coordonnée négative (comportement 12)', () => {
		expect(errors(REPERE, 'points: A (5 ; 0 ; 0)')[0]).toContain('hors du repère');
		expect(errors(REPERE, 'points: A (0 ; 4,001 ; 0)')[0]).toContain('hors du repère');
		expect(errors('forme: repere 3 5 2', 'points: A (0 ; 0 ; 3)')[0]).toContain('hors du repère');
		expect(errors(REPERE, 'points: A (-1 ; 0 ; 0)')[0]).toContain('positive');
		expect(errors(REPERE, 'points: A (−0,5 ; 0 ; 0)')[0]).toContain('positive');
	});

	it('erreurs : un point intersection hors de la boîte', () => {
		const lines = [
			REPERE,
			'points: A (1 ; 0 ; 0), B (1 ; 1 ; 0), C (0 ; 0 ; 1), D (0 ; 1 ; 1), P intersection (AB) (CD)'
		];
		// (AB) et (CD) : parallèles (toutes deux selon OJ), refusées comme sur un solide
		expect(errors(...lines)).toHaveLength(1);
		const far = [
			REPERE,
			'points: A (1 ; 0 ; 0), B (2 ; 0 ; 1), C (0 ; 0 ; 1), D (1 ; 0 ; 1), P intersection (AB) (CD)'
		];
		// (AB) et (CD) se coupent en (2 ; 0 ; 1) : dans la boîte
		expect(errors(...far)).toEqual([]);
		const out = [
			REPERE,
			'points: A (0 ; 0 ; 0), B (1 ; 0 ; 0,5), C (0 ; 0 ; 4), D (1 ; 0 ; 4), P intersection (AB) (CD)'
		];
		// (AB) et (CD) se coupent en (8 ; 0 ; 4) : hors de la boîte
		expect(errors(...out)[0]).toContain('hors du repère');
	});

	it('erreurs : O, I, J ou K pris par un point (comportement 13)', () => {
		expect(errors(REPERE, 'points: I (1 ; 1 ; 1)')[0]).toContain('point du repère');
		expect(errors(REPERE, 'points: O milieu IJ')[0]).toContain('point du repère');
	});

	it('erreurs : lignes sans objet sur un repère (comportement 14)', () => {
		for (const line of [
			'sommets: A B C D',
			'repere: O ; OI, OJ, OK',
			'marquer: sommet O',
			'cotes: cm',
			'section: parallele dessus 2',
			'cachees: non',
			'graduer: OI 2',
			'pose: debout',
			'etages: prisme 2',
			'tracer: vecteur OI'
		]) {
			const found = errors(REPERE, line);
			expect(found, line).toHaveLength(1);
			expect(found[0], line).toContain('repère');
		}
	});
});

describe('```solide — forme: repere (scène)', () => {
	it('les axes à la vue de départ : abscisses en fuyante vers le bas à gauche, ordonnées à droite, cotes en haut', () => {
		const v = scene(REPERE).vertices;
		const [o, i, j, k] = v;
		expect(i.x).toBeLessThan(o.x);
		expect(i.y).toBeGreaterThan(o.y);
		expect(j.x).toBeGreaterThan(o.x);
		expect(j.y).toBeCloseTo(o.y);
		expect(k.x).toBeCloseTo(o.x);
		expect(k.y).toBeLessThan(o.y);
		// Fuyante réduite : OI plus court que OJ sur le dessin
		expect(Math.hypot(i.x - o.x, i.y - o.y)).toBeLessThan(Math.hypot(j.x - o.x, j.y - o.y));
	});

	it('trois axes en trait plein, de O au-delà de la dernière graduation (comportement 1)', () => {
		const s = scene(REPERE);
		const v = s.vertices;
		expect(s.lines).toHaveLength(3);
		expect(s.lines.every((l) => !l.dashed && !l.thick)).toBe(true);
		[1, 2, 3].forEach((axis, n) => {
			const [from, to] = s.lines[n].points;
			expect(close(from, v[0])).toBe(true);
			const end = placed(
				v,
				[0, 1, 2].map((m) => (m === axis - 1 ? 4 : 0))
			);
			// L'axe passe par la dernière graduation et la dépasse un peu
			expect(onSegment(end, from, to)).toBe(true);
			expect(close(end, to)).toBe(false);
		});
	});

	it('une graduation à chaque unité, jusqu’au bout de chaque axe (comportement 1)', () => {
		expect(scene(REPERE).ticks).toHaveLength(12);
		const s = scene('forme: repere 3 5 2');
		expect(s.ticks).toHaveLength(10);
		const v = s.vertices;
		// Chaque petit trait passe par une graduation (milieu du trait)
		const marks = [
			...[1, 2, 3].map((n) => placed(v, [n, 0, 0])),
			...[1, 2, 3, 4, 5].map((n) => placed(v, [0, n, 0])),
			...[1, 2].map((n) => placed(v, [0, 0, n]))
		];
		for (const mark of marks) {
			expect(
				s.ticks!.some(([a, b]) => close({ x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 }, mark))
			).toBe(true);
		}
	});

	it('O, I, J, K nommés ; aucun autre nombre écrit (comportement 2, question (d))', () => {
		const s = scene(REPERE);
		expect(s.labels.map((l) => l.text).sort()).toEqual(['I', 'J', 'K', 'O']);
		for (const label of s.labels) {
			for (const other of s.labels.filter((l) => l !== label)) {
				const [lo, hi] = labelBox(label);
				const [olo, ohi] = labelBox(other);
				expect(lo.x < ohi.x && olo.x < hi.x && lo.y < ohi.y && olo.y < hi.y).toBe(false);
			}
		}
	});

	it('les points par coordonnées : un disque et un nom, à leur place', () => {
		const s = scene(REPERE, ABC);
		const v = s.vertices;
		expect(close(s.points[0], placed(v, [2, 0, 0]))).toBe(true);
		expect(close(s.points[3], placed(v, [1, 1, 1]))).toBe(true);
		expect(s.dots.some((d) => close(d, placed(v, [1, 1, 1])))).toBe(true);
		expect(s.labels.some((l) => l.text === 'M')).toBe(true);
	});

	it('un plan : sa partie dans la boîte du repère, bord en trait plein (comportement 4)', () => {
		const s = scene(REPERE, ABC, 'plans: (ABC)');
		const v = s.vertices;
		const fill = s.plans![0].fill;
		expect(fill).toHaveLength(3);
		for (const corner of [
			[2, 0, 0],
			[0, 3, 0],
			[0, 0, 2]
		]) {
			expect(fill.some((p) => close(p, placed(v, corner)))).toBe(true);
		}
		expect(s.plans![0].border.every((l) => !l.dashed)).toBe(true);

		// Le plan z = 1 : le carré de la boîte à la hauteur 1
		const flat = scene(
			REPERE,
			'points: A (0 ; 0 ; 1), B (1 ; 0 ; 1), C (0 ; 1 ; 1)',
			'plans: (ABC)'
		);
		const square = flat.plans![0].fill;
		expect(square).toHaveLength(4);
		for (const corner of [
			[0, 0, 1],
			[4, 0, 1],
			[4, 4, 1],
			[0, 4, 1]
		]) {
			expect(square.some((p) => close(p, placed(flat.vertices, corner)))).toBe(true);
		}
	});

	it('une droite s’arrête au bord de la boîte, en trait plein (comportement 4)', () => {
		const s = scene(REPERE, ABC, 'droites: (OM)');
		const v = s.vertices;
		const pieces = s.droites![0];
		expect(pieces.every((l) => !l.dashed)).toBe(true);
		const ends = [pieces[0].points[0], pieces[pieces.length - 1].points[1]];
		const expected = [placed(v, [0, 0, 0]), placed(v, [4, 4, 4])];
		expect(
			(close(ends[0], expected[0]) && close(ends[1], expected[1])) ||
				(close(ends[0], expected[1]) && close(ends[1], expected[0]))
		).toBe(true);
	});

	it('rien en tirets, même un segment qui passe « derrière » un plan (comportement 6)', () => {
		const s = scene(REPERE, ABC, 'plans: (ABC)', 'segments: [OM]', 'droites: (AM)');
		expect(s.lines.every((l) => !l.dashed)).toBe(true);
		expect(s.segments!.every((l) => !l.dashed)).toBe(true);
		expect(s.droites!.flat().every((l) => !l.dashed)).toBe(true);
	});

	it('tourner: oui — sous tous les angles, tout suit et reste dans un cadre fixe (comportement 5)', () => {
		const s = spec(REPERE, ABC, 'plans: (ABC)', 'droites: (OM)', 'tourner: oui');
		const sizes = new Set<string>();
		for (const vue of GRID) {
			const at = buildSolideScene(s, vue);
			const v = at.vertices;
			expect(close(at.points[3], placed(v, [1, 1, 1]))).toBe(true);
			for (const p of [
				...at.points,
				...at.lines.flatMap((l) => l.points),
				...at.labels.flatMap(labelBox)
			]) {
				expect(p.x).toBeGreaterThanOrEqual(-1e-9);
				expect(p.y).toBeGreaterThanOrEqual(-1e-9);
				expect(p.x).toBeLessThanOrEqual(at.width + 1e-9);
				expect(p.y).toBeLessThanOrEqual(at.height + 1e-9);
			}
			if (vue !== VUE_DE_DEPART) sizes.add(`${at.width.toFixed(6)} ${at.height.toFixed(6)}`);
		}
		expect(sizes.size).toBe(1);
	});
});

describe('```solide — forme: repere (nom accessible, PDF)', () => {
	it('lecteur d’écran : le repère, ses graduations, les points ; jamais la réponse (comportement 9)', () => {
		const label = solideLabel(
			spec('forme: repere 3 5 2', ABC.replace('3 ; 0', '2 ; 0'), 'plans: (ABC)')
		);
		expect(label).toContain('Repère de l’espace (O ; I, J, K)');
		expect(label).toContain('axes gradués jusqu’à 3, 5 et 2');
		expect(label).toContain('point M de coordonnées (1 ; 1 ; 1)');
		expect(label).toContain('plan (ABC)');
		expect(label).not.toContain('Solide');
	});

	it('PDF : la figure se dessine, axes et graduations compris', () => {
		const empty = generateEspaceTypst(read(REPERE) as EspaceNode);
		const full = generateEspaceTypst(read(REPERE, ABC, 'plans: (ABC)') as EspaceNode);
		expect(empty).not.toContain('indisponible');
		expect(full).not.toBe(empty);
	});
});

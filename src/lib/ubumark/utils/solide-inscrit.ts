/**
 * Un solide dans une boule (`dedans:` d'un bloc ```solide, outil n° 128)
 * =======================================================================
 *
 * Cylindre, cône ou cube dont le bord touche la sphère : seule la hauteur est
 * donnée, le reste se calcule. Géométrie pure, en unités de l'auteur (y vers le
 * haut, centre de la boule à l'origine) ; l'échelle, les noms et le cadre sont
 * dans `espace-solides.ts`.
 *
 * Tout est vu d'un même œil, sans fuyantes : le contour d'une boule est alors un
 * cercle, et un point de la sphère n'en sort jamais. En cavalière (cube seul) ou
 * avec les hauteurs non raccourcies du cylindre seul, le solide en sortirait.
 *
 * @module ubumark/utils/solide-inscrit
 */

import type { SolideInside } from '../types/espace';
import type { EspacePoint } from './espace-scene';
import { VUE_DROITE_PITCH, hiddenEdges, vueProjection, type Point3 } from './espace-vue';

// ============================================================================
// TYPES
// ============================================================================

/** Un trait du dessin, en unités de l'auteur */
export interface InsideLine {
	points: EspacePoint[];
	dashed: boolean;
}

export interface InsideDrawing {
	/** L'équateur de la boule : moitié arrière, puis moitié avant */
	equator: InsideLine[];
	/** Les traits du solide */
	lines: InsideLine[];
	/** Position de chaque point que `sommets:` peut nommer, dans son ordre */
	vertices: EspacePoint[];
	/** Ceux qui reçoivent un point quand ils sont nommés (centres, bord d'une base) */
	dotted: number[];
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Sinus de l'inclinaison du regard : l'aplatissement des ovales du bloc */
const SIN = 0.3;
const COS = Math.sqrt(1 - SIN ** 2);

/** Cylindre le plus bas, rayon de base le plus petit : en parts du rayon de la boule */
const MIN_HEIGHT = 0.2;
const MIN_BASE = 0.2;

/** Segments d'un cercle complet */
const STEPS = 72;

/** O, H, A dans l'ordre de `sommets:`, pour chaque solide rond */
export const INSIDE_TRIANGLE = {
	cylindre: [0, 1, 2],
	cone: [1, 2, 3]
} as const;

const EDGES: [number, number][] = [
	[0, 1],
	[1, 2],
	[2, 3],
	[3, 0],
	[4, 5],
	[5, 6],
	[6, 7],
	[7, 4],
	[0, 4],
	[1, 5],
	[2, 6],
	[3, 7]
];

const FACES = [
	[0, 1, 2, 3],
	[4, 5, 6, 7],
	[0, 1, 5, 4],
	[1, 2, 6, 5],
	[2, 3, 7, 6],
	[3, 0, 4, 7]
];

// ============================================================================
// FONCTIONS
// ============================================================================

/** Rayon de la base : r² = R² − (h/2)² (cylindre), r² = h(2R − h) (cône) */
export function insideBaseRadius(
	solid: 'cylindre' | 'cone',
	radius: number,
	height: number
): number {
	const square =
		solid === 'cylindre' ? radius ** 2 - (height / 2) ** 2 : height * (2 * radius - height);
	return Math.sqrt(Math.max(0, square));
}

/** Pourquoi le solide serait illisible dans cette boule ; null : il se dessine */
export function insideUnreadable(
	solid: 'cylindre' | 'cone',
	radius: number,
	height: number,
	/** Cône : hauteur / rayon de base au-dessous de quoi il est trop plat */
	flatCone: number
): 'plat' | 'fin' | null {
	const base = insideBaseRadius(solid, radius, height);
	if (solid === 'cone' ? height <= flatCone * base : height < MIN_HEIGHT * radius) return 'plat';
	return base < MIN_BASE * radius ? 'fin' : null;
}

/** Un cercle horizontal de rayon `r` à la hauteur `y`, de l'angle `from` à `to` (0 à π : au fond) */
function ring(r: number, y: number, from: number, to: number): EspacePoint[] {
	const steps = Math.max(8, Math.ceil((STEPS * (to - from)) / (2 * Math.PI)));
	return Array.from({ length: steps + 1 }, (_, i) => {
		const t = from + ((to - from) * i) / steps;
		return { x: r * Math.cos(t), y: y * COS + r * SIN * Math.sin(t) };
	});
}

function cylinder(radius: number, height: number, hidden: boolean): Omit<InsideDrawing, 'equator'> {
	const r = insideBaseRadius('cylindre', radius, height);
	const top = height / 2;
	const side = (x: number): InsideLine => ({
		points: [
			{ x, y: -top * COS },
			{ x, y: top * COS }
		],
		dashed: false
	});
	return {
		lines: [
			{ points: ring(r, -top, 0, Math.PI), dashed: hidden },
			{ points: ring(r, -top, Math.PI, 2 * Math.PI), dashed: false },
			{ points: ring(r, top, 0, 2 * Math.PI), dashed: false },
			side(-r),
			side(r)
		],
		vertices: [
			{ x: 0, y: 0 },
			{ x: 0, y: top * COS },
			{ x: r, y: top * COS }
		],
		dotted: [0, 1, 2]
	};
}

function cone(radius: number, height: number, hidden: boolean): Omit<InsideDrawing, 'equator'> {
	const r = insideBaseRadius('cone', radius, height);
	const base = radius - height;
	const apex = { x: 0, y: radius * COS };
	// Points de tangence depuis le sommet (cône trop plat refusé au lecteur)
	const t = Math.asin((r * SIN) / (height * COS));
	const front = ring(r, base, Math.PI - t, 2 * Math.PI + t);
	return {
		lines: [
			{ points: ring(r, base, t, Math.PI - t), dashed: hidden },
			{ points: front, dashed: false },
			{ points: [front[0], apex], dashed: false },
			{ points: [front[front.length - 1], apex], dashed: false }
		],
		vertices: [apex, { x: 0, y: 0 }, { x: 0, y: base * COS }, { x: r, y: base * COS }],
		dotted: [1, 2, 3]
	};
}

function cube(radius: number, hidden: boolean): Omit<InsideDrawing, 'equator'> {
	// La diagonale du cube est un diamètre
	const s = radius / Math.sqrt(3);
	const corners: Point3[] = [-s, s].flatMap((y) => [
		{ x: -s, y, z: -s },
		{ x: s, y, z: -s },
		{ x: s, y, z: s },
		{ x: -s, y, z: s }
	]);
	// Tourné comme dans la vue droite du bloc, regardé de l'inclinaison de la boule
	const view = vueProjection(
		{ yaw: 0, pitch: Math.asin(SIN) - VUE_DROITE_PITCH, oblique: 0 },
		{ x: 0, y: 0, z: 0 }
	);
	const vertices = corners.map(view.project);
	const behind = hiddenEdges(corners, FACES, EDGES, view);
	return {
		lines: EDGES.map(([a, b], i) => ({
			points: [vertices[a], vertices[b]],
			dashed: hidden && behind[i]
		})),
		vertices: [...vertices, { x: 0, y: 0 }],
		dotted: [8]
	};
}

/** Le dessin du solide dans une boule de rayon `radius` ; `hidden` : traits cachés en tirets */
export function insideDrawing(
	inside: SolideInside,
	radius: number,
	hidden: boolean
): InsideDrawing {
	const solid =
		inside.solid === 'cube'
			? cube(radius, hidden)
			: (inside.solid === 'cylindre' ? cylinder : cone)(radius, inside.height, hidden);
	return {
		equator: [
			{ points: ring(radius, 0, 0, Math.PI), dashed: hidden },
			{ points: ring(radius, 0, Math.PI, 2 * Math.PI), dashed: false }
		],
		...solid
	};
}

/**
 * Réponse d'une case « figure » (bloc ```figure-a-completer)
 * ====================================================
 *
 * Ce que l'élève a tracé, écrit en coordonnées : `droite(x1;y1;x2;y2)` ou
 * `segment(x1;y1;x2;y2)` (par ses deux bouts ; `segment(x1;y1;x2;y2;tirets)` en tirets, outil
 * n° 102), `point(x;y)` (outil point,
 * chantier `controles-figure` lot 2a), `cercle(cx;cy;x;y)` (compas : le centre
 * et un point du cercle, lot 2b), `report(cx;cy;ax;ay;bx;by)` (report de
 * longueur : le centre, puis les deux points de l'écartement, lot 4),
 * `repere(vx;vy;ax;ay;r;deg;sens)` (repère du rapporteur : centre, point de la
 * base, rayon, graduation entière 0..180, côté ±1, lot 5), `regle(ox;oy;bx;by;sens)`
 * (règle graduée posée : son 0, un point de sa direction, son bord ±1 ; chantier
 * `regle-graduee`, ADR 0036), `arc(cx;cy;sx;sy;deg)` (arc de cercle au compas : le
 * centre, le départ, l'angle balayé en degrés, outil n° 84), `demidroite(ox;oy;x;y)`
 * (demi-droite : son origine, puis un point de passage, outil n° 85), `colorier(x;y)` (toucher du
 * pot de peinture, outil n° 82), les objets séparés par `|`. Entrée de l'élève : bornée (longueur, nombre
 * d'objets, valeurs finies et modérées) avant toute lecture ; illisible → null.
 * Angle à mesurer (lot 6) : la mesure tapée en dernier, `mesure(50)`, à part des
 * objets tracés (`splitMeasuredAnswer`).
 *
 * @module questions/construction/answer
 */

import { z } from 'zod';

/**
 * Plafonds : au-delà, la réponse est illisible (jamais jugée). 2 000 caractères :
 * ceux de l'envoi (`MAX_ANSWER_LENGTH`, `submission.ts`) ; les traits des
 * instruments sont en pleine précision (~90 caractères chacun).
 */
export const CONSTRUCTION_ANSWER_LIMITS = {
	chars: 2_000,
	objects: 20,
	coordinate: 1e6
} as const;

/** Deux points plus proches que ça : la même position (droite indéfinie) */
const SAME_POINT_EPSILON = 1e-9;

const NUMBER = String.raw`-?\d+(?:\.\d+)?(?:e[+-]?\d+)?`;
const LINE_REGEX = new RegExp(
	`^(droite|segment)\\(\\s*(${NUMBER})\\s*;\\s*(${NUMBER})\\s*;\\s*(${NUMBER})\\s*;\\s*(${NUMBER})\\s*(;\\s*tirets\\s*)?\\)$`
);
const RAY_REGEX = new RegExp(
	`^demidroite\\(\\s*(${NUMBER})\\s*;\\s*(${NUMBER})\\s*;\\s*(${NUMBER})\\s*;\\s*(${NUMBER})\\s*\\)$`
);
const POINT_REGEX = new RegExp(`^point\\(\\s*(${NUMBER})\\s*;\\s*(${NUMBER})\\s*\\)$`);
const FILL_REGEX = new RegExp(`^colorier\\(\\s*(${NUMBER})\\s*;\\s*(${NUMBER})\\s*\\)$`);
const CIRCLE_REGEX = new RegExp(
	`^cercle\\(\\s*(${NUMBER})\\s*;\\s*(${NUMBER})\\s*;\\s*(${NUMBER})\\s*;\\s*(${NUMBER})\\s*\\)$`
);

const REPORT_REGEX = new RegExp(
	`^report\\(${Array.from({ length: 6 }, () => `\\s*(${NUMBER})\\s*`).join(';')}\\)$`
);

const REPERE_REGEX = new RegExp(
	`^repere\\(${Array.from({ length: 7 }, () => `\\s*(${NUMBER})\\s*`).join(';')}\\)$`
);

const REGLE_REGEX = new RegExp(
	`^regle\\(${Array.from({ length: 5 }, () => `\\s*(${NUMBER})\\s*`).join(';')}\\)$`
);

const ARC_REGEX = new RegExp(
	`^arc\\(${Array.from({ length: 5 }, () => `\\s*(${NUMBER})\\s*`).join(';')}\\)$`
);

/** Un tour : un arc balaie moins (le tour complet est le cercle, `cercle(…)`) */
export const FULL_TURN_DEG = 360;

const coordinate = z
	.number()
	.finite()
	.min(-CONSTRUCTION_ANSWER_LIMITS.coordinate)
	.max(CONSTRUCTION_ANSWER_LIMITS.coordinate);

const drawnLineSchema = z
	.object({
		kind: z.enum(['droite', 'segment']),
		x1: coordinate,
		y1: coordinate,
		x2: coordinate,
		y2: coordinate,
		/** Segment en tirets (outil n° 102 : arête cachée d'une perspective), `;tirets` */
		dashed: z.literal(true).optional()
	})
	.refine((l) => Math.hypot(l.x2 - l.x1, l.y2 - l.y1) > SAME_POINT_EPSILON)
	.refine((l) => !l.dashed || l.kind === 'segment');

/** Droite (par deux de ses points) ou segment (par ses deux bouts) tracé par l'élève */
export type DrawnLine = z.infer<typeof drawnLineSchema>;

const drawnRaySchema = z
	.object({
		kind: z.literal('demidroite'),
		x1: coordinate,
		y1: coordinate,
		x2: coordinate,
		y2: coordinate
	})
	.refine((l) => Math.hypot(l.x2 - l.x1, l.y2 - l.y1) > SAME_POINT_EPSILON);

/** Demi-droite tracée par l'élève (outil n° 85) : son origine (x1 ; y1), puis un point de passage */
export type DrawnRay = z.infer<typeof drawnRaySchema>;

const drawnPointSchema = z.object({ kind: z.literal('point'), x: coordinate, y: coordinate });

/** Point placé par l'élève (outil point) */
export type DrawnPoint = z.infer<typeof drawnPointSchema>;

const drawnFillSchema = z.object({ kind: z.literal('colorier'), x: coordinate, y: coordinate });

/**
 * Toucher du pot de peinture (outil n° 82, chantier `outil-colorier-region`) : la zone
 * fermée qui entoure (x ; y) change de couleur (coloriée ↔ blanche) ; les zones sont
 * calculées sur les traits de la fin (`region.ts`)
 */
export type DrawnFill = z.infer<typeof drawnFillSchema>;

const drawnCircleSchema = z
	.object({
		kind: z.literal('cercle'),
		cx: coordinate,
		cy: coordinate,
		x: coordinate,
		y: coordinate
	})
	.refine((c) => Math.hypot(c.x - c.cx, c.y - c.cy) > SAME_POINT_EPSILON);

/** Cercle tracé au compas : son centre et un de ses points */
export type DrawnCircle = z.infer<typeof drawnCircleSchema>;

const drawnReportSchema = z
	.object({
		kind: z.literal('report'),
		cx: coordinate,
		cy: coordinate,
		ax: coordinate,
		ay: coordinate,
		bx: coordinate,
		by: coordinate
	})
	.refine((r) => Math.hypot(r.bx - r.ax, r.by - r.ay) > SAME_POINT_EPSILON);

/**
 * Report de longueur : cercle centré en (cx ; cy), de rayon l'écartement entre
 * (ax ; ay) et (bx ; by) — gardé pour juger si l'écartement est construit
 */
export type DrawnReport = z.infer<typeof drawnReportSchema>;

const drawnRepereSchema = z
	.object({
		kind: z.literal('repere'),
		vx: coordinate,
		vy: coordinate,
		ax: coordinate,
		ay: coordinate,
		r: coordinate.positive(),
		deg: z.number().int().min(0).max(180),
		sens: z.union([z.literal(1), z.literal(-1)])
	})
	.refine((m) => Math.hypot(m.ax - m.vx, m.ay - m.vy) > SAME_POINT_EPSILON);

/**
 * Repère du rapporteur (lot 5) : rapporteur centré en (vx ; vy), base le long de
 * la demi-droite vers (ax ; ay), repère à la graduation `deg` (degrés comptés
 * depuis la base, dans le sens trigonométrique si `sens` = 1), à `r` du centre.
 * Un point, pas un trait (position : `repereAt`, `instruments.ts`).
 */
export type DrawnRepere = z.infer<typeof drawnRepereSchema>;

const drawnRegleSchema = z
	.object({
		kind: z.literal('regle'),
		ox: coordinate,
		oy: coordinate,
		bx: coordinate,
		by: coordinate,
		sens: z.union([z.literal(1), z.literal(-1)])
	})
	.refine((r) => Math.hypot(r.bx - r.ox, r.by - r.oy) > SAME_POINT_EPSILON);

/**
 * Règle graduée posée (chantier `regle-graduee`, ADR 0036) : son 0 en (ox ; oy),
 * graduée vers (bx ; by) ; `sens` : le côté de son corps (1 : à droite de la
 * direction, -1 : retournée). Ni un point ni un trait : la preuve qu'un bout de
 * segment est sur une graduation (`rulerGraduation`, `instruments.ts`).
 */
export type DrawnRegle = z.infer<typeof drawnRegleSchema>;

const drawnArcSchema = z
	.object({
		kind: z.literal('arc'),
		cx: coordinate,
		cy: coordinate,
		sx: coordinate,
		sy: coordinate,
		deg: z.number().finite().gt(-FULL_TURN_DEG).lt(FULL_TURN_DEG)
	})
	.refine((a) => a.deg !== 0 && Math.hypot(a.sx - a.cx, a.sy - a.cy) > SAME_POINT_EPSILON);

/**
 * Arc de cercle tracé au compas (outil n° 84, chantier `outil-compas-arcs`) : centre en
 * (cx ; cy), départ en (sx ; sy), angle balayé `deg` en degrés, 0 < |deg| < 360, compté
 * en coordonnées de la FIGURE (y vers le haut) : positif = sens trigonométrique (sens
 * inverse des aiguilles d'une montre), comme `arc(A, O, B)` du langage des figures ;
 * négatif = sens des aiguilles d'une montre. L'arrivée : `arcEndOf`.
 */
export type DrawnArc = z.infer<typeof drawnArcSchema>;

/** Ce que l'élève a tracé ou placé */
export type DrawnObject =
	| DrawnLine
	| DrawnRay
	| DrawnPoint
	| DrawnCircle
	| DrawnReport
	| DrawnRepere
	| DrawnRegle
	| DrawnArc
	| DrawnFill;

export function isDrawnLine(object: DrawnObject): object is DrawnLine {
	return object.kind === 'droite' || object.kind === 'segment';
}

export function isDrawnRay(object: DrawnObject): object is DrawnRay {
	return object.kind === 'demidroite';
}

export function isDrawnCircle(object: DrawnObject): object is DrawnCircle {
	return object.kind === 'cercle';
}

export function isDrawnReport(object: DrawnObject): object is DrawnReport {
	return object.kind === 'report';
}

export function isDrawnRepere(object: DrawnObject): object is DrawnRepere {
	return object.kind === 'repere';
}

export function isDrawnRegle(object: DrawnObject): object is DrawnRegle {
	return object.kind === 'regle';
}

export function isDrawnPoint(object: DrawnObject): object is DrawnPoint {
	return object.kind === 'point';
}

export function isDrawnFill(object: DrawnObject): object is DrawnFill {
	return object.kind === 'colorier';
}

export function isDrawnArc(object: DrawnObject): object is DrawnArc {
	return object.kind === 'arc';
}

/** Où finit un arc : son départ tourné de `deg` degrés autour du centre (repère de la figure) */
export function arcEndOf(arc: DrawnArc): { x: number; y: number } {
	const t = (arc.deg * Math.PI) / 180;
	const dx = arc.sx - arc.cx;
	const dy = arc.sy - arc.cy;
	return {
		x: arc.cx + dx * Math.cos(t) - dy * Math.sin(t) + 0,
		y: arc.cy + dx * Math.sin(t) + dy * Math.cos(t) + 0
	};
}

/** Un objet de la réponse ; null s'il est illisible */
function parseObject(part: string): DrawnObject | null {
	const fill = FILL_REGEX.exec(part);
	if (fill) {
		const parsed = drawnFillSchema.safeParse({
			kind: 'colorier',
			x: Number(fill[1]),
			y: Number(fill[2])
		});
		return parsed.success ? parsed.data : null;
	}
	const point = POINT_REGEX.exec(part);
	if (point) {
		const parsed = drawnPointSchema.safeParse({
			kind: 'point',
			x: Number(point[1]),
			y: Number(point[2])
		});
		return parsed.success ? parsed.data : null;
	}
	const mark = REPERE_REGEX.exec(part);
	if (mark) {
		const [vx, vy, ax, ay, r, deg, sens] = mark.slice(1).map(Number);
		const parsed = drawnRepereSchema.safeParse({ kind: 'repere', vx, vy, ax, ay, r, deg, sens });
		return parsed.success ? parsed.data : null;
	}
	const ruler = REGLE_REGEX.exec(part);
	if (ruler) {
		const [ox, oy, bx, by, sens] = ruler.slice(1).map(Number);
		const parsed = drawnRegleSchema.safeParse({ kind: 'regle', ox, oy, bx, by, sens });
		return parsed.success ? parsed.data : null;
	}
	const drawnArc = ARC_REGEX.exec(part);
	if (drawnArc) {
		const [cx, cy, sx, sy, deg] = drawnArc.slice(1).map(Number);
		const parsed = drawnArcSchema.safeParse({ kind: 'arc', cx, cy, sx, sy, deg });
		return parsed.success ? parsed.data : null;
	}
	const ray = RAY_REGEX.exec(part);
	if (ray) {
		const [x1, y1, x2, y2] = ray.slice(1).map(Number);
		const parsed = drawnRaySchema.safeParse({ kind: 'demidroite', x1, y1, x2, y2 });
		return parsed.success ? parsed.data : null;
	}
	const report = REPORT_REGEX.exec(part);
	if (report) {
		const [cx, cy, ax, ay, bx, by] = report.slice(1).map(Number);
		const parsed = drawnReportSchema.safeParse({ kind: 'report', cx, cy, ax, ay, bx, by });
		return parsed.success ? parsed.data : null;
	}
	const circle = CIRCLE_REGEX.exec(part);
	if (circle) {
		const parsed = drawnCircleSchema.safeParse({
			kind: 'cercle',
			cx: Number(circle[1]),
			cy: Number(circle[2]),
			x: Number(circle[3]),
			y: Number(circle[4])
		});
		return parsed.success ? parsed.data : null;
	}
	const match = LINE_REGEX.exec(part);
	if (!match) return null;
	const parsed = drawnLineSchema.safeParse({
		kind: match[1],
		x1: Number(match[2]),
		y1: Number(match[3]),
		x2: Number(match[4]),
		y2: Number(match[5]),
		...(match[6] !== undefined && { dashed: true })
	});
	return parsed.success ? parsed.data : null;
}

/** Objets tracés ; `[]` si rien ; null si la réponse est illisible */
export function parseConstructionAnswer(answer: string): DrawnObject[] | null {
	if (answer.length > CONSTRUCTION_ANSWER_LIMITS.chars) return null;
	const trimmed = answer.trim();
	if (trimmed === '') return [];
	const parts = trimmed.split('|');
	if (parts.length > CONSTRUCTION_ANSWER_LIMITS.objects) return null;
	const objects: DrawnObject[] = [];
	for (const part of parts) {
		const object = parseObject(part.trim());
		if (!object) return null;
		objects.push(object);
	}
	return objects;
}

/** Écrire ce que l'élève a tracé (écran de l'élève, tests) */
export function serializeConstructionAnswer(objects: readonly DrawnObject[]): string {
	return objects
		.map((o) => {
			if (isDrawnLine(o) && o.dashed) return `segment(${o.x1};${o.y1};${o.x2};${o.y2};tirets)`;
			if (isDrawnLine(o) || isDrawnRay(o)) return `${o.kind}(${o.x1};${o.y1};${o.x2};${o.y2})`;
			if (isDrawnCircle(o)) return `cercle(${o.cx};${o.cy};${o.x};${o.y})`;
			if (isDrawnReport(o)) return `report(${o.cx};${o.cy};${o.ax};${o.ay};${o.bx};${o.by})`;
			if (isDrawnRepere(o))
				return `repere(${o.vx};${o.vy};${o.ax};${o.ay};${o.r};${o.deg};${o.sens})`;
			if (isDrawnRegle(o)) return `regle(${o.ox};${o.oy};${o.bx};${o.by};${o.sens})`;
			if (isDrawnArc(o)) return `arc(${o.cx};${o.cy};${o.sx};${o.sy};${o.deg})`;
			if (isDrawnFill(o)) return `colorier(${o.x};${o.y})`;
			return `point(${o.x};${o.y})`;
		})
		.join('|');
}

/** La mesure tapée (lot 6) : un entier, trois chiffres au plus */
const MEASURE_PART_REGEX = /^mesure\(\s*(\d{1,3})\s*\)$/;

/**
 * Réponse d'un angle à mesurer (lot 6) : les objets tracés (repères du
 * rapporteur, jamais notés) et la mesure tapée, en dernier ; `measure` null si
 * rien n'est tapé ; null si la réponse est illisible (mesure ailleurs qu'en
 * dernier, ou deux fois)
 */
export function splitMeasuredAnswer(
	answer: string
): { drawn: string; measure: number | null } | null {
	const parts = answer.trim() === '' ? [] : answer.split('|').map((part) => part.trim());
	const last = parts.length > 0 ? MEASURE_PART_REGEX.exec(parts[parts.length - 1]) : null;
	const drawnParts = last ? parts.slice(0, -1) : parts;
	if (drawnParts.some((part) => part.startsWith('mesure'))) return null;
	return { drawn: drawnParts.join('|'), measure: last ? Number(last[1]) : null };
}

/** Écrire les objets tracés suivis de la mesure tapée (écran de l'élève, tests) */
export function serializeMeasuredAnswer(
	objects: readonly DrawnObject[],
	measure: number | null
): string {
	const drawn = serializeConstructionAnswer(objects);
	if (measure === null) return drawn;
	return drawn === '' ? `mesure(${measure})` : `${drawn}|mesure(${measure})`;
}

/** Outil n° 97 : une mesure tapée, décimale permise (point), ou vide (`mesure()`) */
const MEASURES_PART_REGEX = /^mesure\(\s*(\d{1,3}(?:\.\d{1,3})?)?\s*\)$/;

/**
 * Réponse d'un triangle suivi de mesures (outil n° 97) : les objets tracés, puis une
 * part `mesure(…)` par case, dans l'ordre des mesures (`mesure()` : case vide) ; rien
 * de tapé : aucune part. Lit aussi la réponse d'une seule mesure (`mesure(6)`, lot 6
 * et n° 26). null si la réponse est illisible (une mesure ailleurs qu'à la fin, ou pas
 * autant de parts que de cases).
 */
export function splitMeasuredAnswers(
	answer: string,
	count: number
): { drawn: string; measures: (number | null)[] } | null {
	const parts = answer.trim() === '' ? [] : answer.split('|').map((part) => part.trim());
	let first = parts.length;
	while (first > 0 && MEASURES_PART_REGEX.test(parts[first - 1])) first--;
	const drawnParts = parts.slice(0, first);
	if (drawnParts.some((part) => part.startsWith('mesure'))) return null;
	const typed = parts.slice(first).map((part) => {
		const value = MEASURES_PART_REGEX.exec(part)?.[1];
		return value === undefined ? null : Number(value);
	});
	if (typed.length !== 0 && typed.length !== count) return null;
	return {
		drawn: drawnParts.join('|'),
		measures: typed.length === 0 ? Array.from({ length: count }, () => null) : typed
	};
}

/** Écrire les objets tracés suivis des mesures tapées (outil n° 97) */
export function serializeMeasuredAnswers(
	objects: readonly DrawnObject[],
	measures: readonly (number | null)[]
): string {
	const drawn = serializeConstructionAnswer(objects);
	if (measures.every((m) => m === null)) return drawn;
	const typed = measures.map((m) => `mesure(${m === null ? '' : m})`);
	return [...(drawn === '' ? [] : [drawn]), ...typed].join('|');
}

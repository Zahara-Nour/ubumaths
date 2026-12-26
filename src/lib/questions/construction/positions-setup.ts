/**
 * Inscrit le calcul réel des positions d'un bloc ```figure-a-completer (effet de
 * bord voulu, cf. `positions.ts`) : interprète la figure avec geometry-core
 * et rend la position de chaque point NOMMÉ, et les traits de la figure.
 *
 * @module questions/construction/positions-setup
 */

import { parseFigureContent } from '#lib/ubumark/parser/figure-parser.ts';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';
import { buildFigureScene, type FigureScene } from '#lib/ubumark/utils/figure-scene.ts';
import { isCircle, isPointElement, type GeoElement } from '#lib/geometry-core/types/elements.ts';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';
import { circleToSVG } from '#lib/geometry-core/rendering/svg-primitives.ts';
import { createTransformer } from '#lib/geometry-core/viewport/viewport.ts';
import type { DrawnObject } from './answer';
import type { ResolvedEpure } from './epure';
import type { Trait } from './instruments';
import { ConstructionAuthorError, type Position } from './judge';
import { registerConstructionPositions, type ConstructionGeometry } from './positions';
import type { ExpectedCircle, SimpleCorrectionLine, ExpectedPoints } from './point';
import type { FigureCircle, FigureLine, FigureSegment, FigureShapes } from './symmetry';
import type { Segment } from './polygon';
import type { FigureHeader } from '#lib/ubumark/types/figure.ts';
import {
	centeredCircleOf,
	regionCircles,
	type ConstructionCheck,
	type EpureSpec
} from '#lib/ubumark/types/construction.ts';

/** Position de chaque point NOMMÉ d'une scène (le nom affiché : A, B…) */
export function namedPointPositions(scene: FigureScene): Map<string, Position> {
	const points = new Map<string, Position>();
	for (const element of scene.elements) {
		const position = scene.positions.get(element.id);
		if (position && element.label) points.set(element.label, position);
	}
	return points;
}

/**
 * Position de chaque point NOMMÉ, visibles ou non : les sommets d'un côté
 * donné sont invisibles au CP (aucune lettre, CP-060), le juge les connaît.
 */
export function allNamedPointPositions(scene: FigureScene): Map<string, Position> {
	const points = new Map<string, Position>();
	for (const element of scene.figure.getAllElements()) {
		if (!isPointElement(element) || !element.label) continue;
		const position = numericPosition(scene, element.id);
		if (position) points.set(element.label, position);
	}
	return points;
}

/** Bouts d'un objet droit (segment, droite, demi-droite) ; null pour le reste */
function straightEnds(element: GeoElement): [string, string] | null {
	if (element.type === 'segment') return [element.startId, element.endId];
	if (element.type === 'line') return [element.point1Id, element.point2Id];
	if (element.type === 'ray') return [element.originId, element.throughId];
	return null;
}

/**
 * Centre et rayon d'un cercle de la figure, relus du rendu (même calcul que le
 * dessin), à l'échelle 1 ; null pour un autre objet
 */
function circleOf(element: GeoElement, scene: FigureScene): ExpectedCircle | null {
	if (!isCircle(element)) return null;
	const { xMin, xMax, yMin, yMax } = scene.viewport;
	const transformer = createTransformer(scene.viewport, xMax - xMin, yMax - yMin);
	const svg = circleToSVG(element.id, scene.figure, transformer);
	if (!svg) return null;
	const center = transformer.svgToMath(svg.cx, svg.cy);
	const radius = svg.r;
	if (!Number.isFinite(center.x) || !Number.isFinite(center.y) || !(radius > 0)) return null;
	return { center, radius };
}

/**
 * Traits de la figure de départ (vérification `symetrique`) : segments et côtés
 * des polygones VISIBLES ; objets droits nommés (axes possibles), visibles ou
 * non ; quadrillage et fenêtre de l'en-tête.
 */
export function figureShapes(scene: FigureScene, header: FigureHeader): FigureShapes {
	const position = (id: string) => numericPosition(scene, id);
	const label = (id: string) => scene.figure.getElementById(id)?.label || null;
	const segments: FigureSegment[] = [];
	const addSegment = (owner: string, from: string, to: string, dashed: boolean) => {
		const a = position(from);
		const b = position(to);
		if (a && b)
			segments.push({ a, b, ends: [label(from), label(to)], owner, ...(dashed && { dashed }) });
	};
	for (const element of scene.elements) {
		// Outil n° 102 : un trait en tirets (arête cachée d'une perspective)
		const dashed = element.style?.dash === 'dashed' || element.style?.dash === 'dotted';
		if (element.type === 'segment') addSegment(element.id, element.startId, element.endId, dashed);
		if (element.type === 'polygon') {
			const ids = element.dependsOn;
			ids.forEach((id, i) => addSegment(element.id, id, ids[(i + 1) % ids.length], dashed));
		}
	}
	const traits: Trait[] = segments.map(({ a, b }) => ({ kind: 'segment', a, b }));
	// Outil n° 1 : cercles visibles (leur image se trace au compas)
	const circles: FigureCircle[] = [];
	for (const element of scene.elements) {
		if (element.type === 'line' || element.type === 'ray') {
			const [from, to] = straightEnds(element) as [string, string];
			const a = position(from);
			const b = position(to);
			if (a && b) traits.push({ kind: element.type, a, b });
			continue;
		}
		const circle = circleOf(element, scene);
		if (circle) {
			traits.push({ kind: 'circle', ...circle });
			circles.push({ ...circle, owner: element.id });
		}
	}
	// Outil n° 1 : la flèche d'une translation (`vecteur(A, B)`)
	const vectors: Segment[] = [];
	for (const element of scene.elements) {
		if (element.type !== 'vectorByPoints') continue;
		const a = position(element.startId);
		const b = position(element.endId);
		if (a && b) vectors.push({ a, b });
	}
	const lines = new Map<string, FigureLine>();
	for (const element of scene.figure.getAllElements()) {
		const ends = straightEnds(element);
		if (!ends) continue;
		const a = position(ends[0]);
		const b = position(ends[1]);
		if (!a || !b) continue;
		const line: FigureLine = {
			kind: element.type === 'ray' ? 'ray' : element.type === 'line' ? 'line' : 'segment',
			a,
			b,
			owner: element.id,
			visible: scene.elements.some((e) => e.id === element.id)
		};
		lines.set(element.id, line);
		if (element.label) lines.set(element.label, line);
	}
	const visiblePoints = new Set(namedPointPositions(scene).keys());
	return {
		segments,
		lines,
		traits,
		visiblePoints,
		circles,
		vectors,
		grid: header.grid,
		paper: header.paper,
		window: header.window
	};
}

/**
 * Nom interne du point attendu dans la figure calculée à part : le nom écrit
 * (A') n'est pas un nom du langage des figures, qui n'a pas de prime
 */
const EXPECTED_NAME = 'zzPointAttendu';

/**
 * Points des vérifications `point A' = <expression>` et droites des
 * vérifications `droite m = <expression>` (lot 3), cercles des vérifications
 * `cercle c = <expression>` (lot 3b) : chaque expression est
 * ajoutée à la fin du script, sous un nom interne, dans une figure calculée à
 * part (jamais celle que voit l'élève, ni ses points d'aimantation).
 */
export function expectedPoints(
	figureSource: string,
	checks: readonly ConstructionCheck[]
): ExpectedPoints {
	const positions = new Map<string, Position>();
	const lines = new Map<string, SimpleCorrectionLine>();
	const circles = new Map<string, ExpectedCircle>();
	const errors = new Map<string, string>();
	// Région à colorier (outil n° 82) : ses cercles, sous leurs noms internes
	const expanded = checks.flatMap((c) => (c.kind === 'colorier' ? regionCircles(c) : [c]));
	for (const check of expanded) {
		if (check.kind !== 'point' && check.kind !== 'droite' && check.kind !== 'cercle') continue;
		// `cercle(O, rayon=4 cm)` (chantier `regle-graduee`, PR 3) : le langage des figures
		// n'a pas d'unité ; 1 unité = 1 cm (ADR 0036), le centre est un point de la figure
		const ruled = check.kind === 'cercle' ? centeredCircleOf(check.expression) : null;
		if (ruled?.kind === 'longueur') {
			const { scene } = buildFigureScene(parseFigureContent(figureSource));
			const center = scene ? allNamedPointPositions(scene).get(ruled.center) : undefined;
			if (center) circles.set(check.name, { center, radius: ruled.length / 10 });
			else errors.set(check.name, `le point ${ruled.center} n’existe pas dans la figure`);
			continue;
		}
		const node = parseFigureContent(`${figureSource}\n${EXPECTED_NAME} = ${check.expression}`);
		const { scene, errors: sceneErrors } = buildFigureScene(node);
		if (check.kind === 'point') {
			const element = scene ? expectedElement(scene) : null;
			const position =
				scene && element && isPointElement(element) ? numericPosition(scene, element.id) : null;
			if (position) {
				positions.set(check.name, position);
				continue;
			}
		} else if (scene && check.kind === 'droite') {
			const line = expectedLine(scene);
			if (line) {
				lines.set(check.name, line);
				continue;
			}
		} else if (scene) {
			const element = expectedElement(scene);
			const circle = element && circleOf(element, scene);
			if (circle) {
				circles.set(check.name, circle);
				continue;
			}
		}
		const messages = [...node.errors, ...sceneErrors].map((e) => e.message);
		// Sans erreur : l'expression se calcule, mais ce n'est pas un point / une droite / un cercle (le juge le dit)
		if (messages.length > 0) {
			errors.set(check.name, `l’expression ne se calcule pas (${messages.join(' ; ')})`);
		}
	}
	return { positions, lines, circles, errors };
}

/**
 * L'objet que vaut l'expression attendue, lu par la valeur du nom interne et pas par son
 * étiquette seule : les objets intérieurs la portent aussi (`perpendiculaire(A, droite(O, A))`,
 * `cercle(O, rayon=distance(D, E))`). Un objet de la figure repris tel quel garde son propre
 * nom : il n'y a rien à construire, null.
 */
function expectedElement(scene: FigureScene): GeoElement | null {
	const id = scene.elementIdOf(EXPECTED_NAME);
	const element = id ? scene.figure.getElementById(id) : undefined;
	return element?.label === EXPECTED_NAME ? element : null;
}

/** Position numérique d'un point ; null si elle ne se calcule pas */
function numericPosition(scene: FigureScene, id: string): Position | null {
	const p = scene.figure.getPosition(id);
	if (!p) return null;
	const x = geoToNumber(p.x);
	const y = geoToNumber(p.y);
	return Number.isFinite(x) && Number.isFinite(y) ? { x, y } : null;
}

/** La droite (entière) que donne l'expression, par deux de ses points ; null sinon */
function expectedLine(scene: FigureScene): SimpleCorrectionLine | null {
	const element = expectedElement(scene);
	if (!element || element.type !== 'line') return null;
	const a = numericPosition(scene, element.point1Id);
	const b = numericPosition(scene, element.point2Id);
	return a && b ? { a, b } : null;
}

/**
 * La solution d'une épure (`tracer: …`), calculée dans une figure à part : chaque trait
 * comme l'élève le tracerait, par les points nommés qui le portent
 */
export function resolveEpure(
	figureSource: string,
	{ budget, steps, named }: EpureSpec
): ResolvedEpure {
	// Un nom repris redéfinirait un objet de la figure en silence
	const taken = new Set(
		figureSource.split('\n').flatMap((l) => /^\s*([A-Za-z][A-Za-z0-9_]*)\s*=/.exec(l)?.[1] ?? [])
	);
	for (const { name, line } of steps) {
		if (taken.has(name)) {
			const error = `Ligne ${line} : le nom ${name} est déjà pris`;
			return { budget, solution: [], crossings: [], named: [], error };
		}
		taken.add(name);
	}
	const script = steps.map((s) => `${s.name} = ${s.expression}`);
	const node = parseFigureContent([figureSource, ...script].join('\n'));
	const { scene, errors } = buildFigureScene(node);
	// Les lignes `tracer:` sont calculées après la figure : une erreur dit la ligne de l'auteur
	const figureLines = figureSource.split('\n').length;
	const messages = [...node.errors, ...errors].map((e) =>
		e.message.replace(/^Ligne (\d+)/, (text, line: string) => {
			const step = steps[Number(line) - figureLines - 1];
			return step ? `Ligne ${step.line}` : text;
		})
	);
	const positions = scene ? allNamedPointPositions(scene) : new Map<string, Position>();
	let missing: string | null = null;
	const at = (name: string): Position => {
		const position = positions.get(name);
		if (!position) missing ??= name;
		return position ?? { x: 0, y: 0 };
	};
	const crossings = steps.flatMap((s) => (s.trace ? [] : [{ name: s.name, at: at(s.name) }]));
	const solution = steps.flatMap(({ trace }): DrawnObject[] => {
		if (!trace) return [];
		if (trace.kind === 'cercle') {
			const [c, p] = [at(trace.center), at(trace.through)];
			return [{ kind: 'cercle', cx: c.x, cy: c.y, x: p.x, y: p.y }];
		}
		if (trace.kind === 'report') {
			const [c, a, b] = [at(trace.center), at(trace.from), at(trace.to)];
			return [{ kind: 'report', cx: c.x, cy: c.y, ax: a.x, ay: a.y, bx: b.x, by: b.y }];
		}
		const [p, q] = trace.points.map(at);
		return [{ kind: trace.kind, x1: p.x, y1: p.y, x2: q.x, y2: q.y }];
	});
	const error =
		messages.length > 0
			? `la solution ne se calcule pas (${messages.join(' ; ')})`
			: missing
				? `le point ${missing} n’existe pas`
				: null;
	return {
		budget,
		solution: error ? [] : solution,
		crossings,
		named: named.map((name) => ({ name, at: positions.get(name) ?? null })),
		error
	};
}

function resolveGeometry(source: string): ConstructionGeometry {
	const { figureSource, spec } = readConstructionHeader(source);
	const node = parseFigureContent(figureSource);
	const { scene, errors } = buildFigureScene(node);
	if (!scene) {
		throw new ConstructionAuthorError(
			`Case « figure » : la figure ne se construit pas (${errors.map((e) => e.message).join(' ; ')})`
		);
	}
	return {
		points: allNamedPointPositions(scene),
		shapes: {
			...figureShapes(scene, node.header),
			tools: spec.tools,
			...(spec.epure && { epure: resolveEpure(figureSource, spec.epure) })
		},
		expected: expectedPoints(figureSource, spec.checks)
	};
}

/** Dernière figure calculée : le juge lit points et traits du même bloc à la suite */
let last: { source: string; geometry: ConstructionGeometry } | null = null;

function resolveCached(source: string): ConstructionGeometry {
	if (last?.source !== source) last = { source, geometry: resolveGeometry(source) };
	return last.geometry;
}

registerConstructionPositions(resolveCached);

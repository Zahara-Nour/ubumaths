/**
 * Courbe à tracer point par point — nœuds, réponse, juge, phrases, correction
 * ==========================================================================
 *
 * L'élève trace la courbe d'une fonction dans un bloc ```courbe
 * (`tracer: courbe y = x^2 - 1 sur [-3 ; 3]`, outil 60, chantier
 * `docs/archive/wip/outil-courbe-gestes-progress.md`) en posant ses points sur les nœuds de
 * la grille ; ils se relient de gauche à droite par une ligne brisée. Un point par
 * abscisse : poser un point sur la verticale d'un autre le remplace.
 *
 * Réponse de la case (une seule) : `x1;y1/x2;y2/…`, abscisses croissantes
 * (`pointAnswer` pour chaque point). Réponse attendue :
 * `courbe <expression> sur <a>;<b> points <N>` (nom de la fonction après `nom` s'il
 * y en a un) ; juste si au moins N points, tous sur la courbe et dans [a ; b], le
 * premier en x = a et le dernier en x = b, un seul par abscisse (décisions de David, 2026-11-30 : une
 * case, points exacts, N = les abscisses entières par défaut).
 *
 * Calcul pur, sans Svelte.
 *
 * @module ubumark/utils/courbe-tracee
 */

import { parseCustom } from '#lib/mathAST/parser/custom/index.ts';
import { createSafeEvaluator } from '#lib/mathAST/eval/compile.ts';
import {
	clean,
	courbeGridSteps,
	gridNodeValues,
	isGridNode,
	pointAnswer,
	pointText,
	readPointAnswer,
	type CourbeGridSpec,
	type CourbePlacedPoint
} from './courbe-placer';
import { decimalString } from './number-line-placer';

// Types

/** Ce que le juge sait de la courbe attendue */
export interface ExpectedCurve {
	/** Expression en x (syntaxe maison mathAST) */
	expression: string;
	/** Nom de la fonction (`f`), '' quand l'auteur a écrit `y = …` */
	name: string;
	from: number;
	to: number;
	/** Nombre de points minimal */
	minPoints: number;
}

// Constantes

/** Écart relatif toléré (calculs en virgule flottante) */
const RELATIVE_TOLERANCE = 1e-9;

/** Nombre de points minimal qu'un auteur peut demander */
export const CURVE_MIN_POINTS = 3;

/** Points posés au plus (taille de la réponse, budget du dessin) */
export const CURVE_MAX_POINTS = 41;

const NUMBER = '-?\\d+(?:\\.\\d+)?';
const EXPECTED_REGEX = new RegExp(
	`^courbe(?: nom ([a-z]))? (.+) sur (${NUMBER});(${NUMBER}) points (\\d+)$`
);

const NOTHING_PLACED = 'Tu n’as placé aucun point.';

// Functions

function sameNumber(a: number, b: number): boolean {
	return Math.abs(a - b) <= RELATIVE_TOLERANCE * Math.max(1, Math.abs(a), Math.abs(b));
}

/** Décimal écrit pour l'élève : virgule (`-1,5`) */
function french(value: number): string {
	return decimalString(value).replace('.', ',');
}

/** `x²` → `x^2`, `x³` → `x^3` : la syntaxe maison ne lit pas les exposants Unicode */
export function curveExpressionText(raw: string): string {
	return raw.replace(/²/g, '^2').replace(/³/g, '^3');
}

/** La fonction d'une expression en x ; null si elle ne se lit pas */
export function curveEvaluator(expression: string): ((x: number) => number | null) | null {
	try {
		return createSafeEvaluator(parseCustom(curveExpressionText(expression)), 'x');
	} catch {
		return null;
	}
}

/** Réponse attendue d'une case */
export function curveExpected(curve: ExpectedCurve): string {
	const name = curve.name === '' ? '' : ` nom ${curve.name}`;
	return `courbe${name} ${curve.expression} sur ${decimalString(curve.from)};${decimalString(curve.to)} points ${curve.minPoints}`;
}

/** La courbe d'une réponse attendue écrite par `curveExpected` ; null sinon */
export function readCurveExpected(expected: string): ExpectedCurve | null {
	const match = EXPECTED_REGEX.exec(expected.trim());
	if (!match) return null;
	return {
		name: match[1] ?? '',
		expression: match[2],
		from: Number(match[3]),
		to: Number(match[4]),
		minPoints: Number(match[5])
	};
}

/** Les points d'une réponse `x1;y1/x2;y2/…`, triés par abscisse, illisibles écartés */
export function readCurveAnswer(answer: string): CourbePlacedPoint[] {
	return answer
		.split('/')
		.map(readPointAnswer)
		.filter((p): p is CourbePlacedPoint => p !== null)
		.sort((p, q) => p.x - q.x);
}

/** Réponse d'une case : les points triés par abscisse */
export function curveAnswer(points: CourbePlacedPoint[]): string {
	return [...points]
		.sort((p, q) => p.x - q.x)
		.map((p) => pointAnswer(p.x, p.y))
		.join('/');
}

/**
 * Poser un point : il remplace celui de même abscisse ; poser un point déjà posé
 * le retire (toucher pour reprendre). Les points restent triés par abscisse.
 */
export function withCurvePoint(
	points: CourbePlacedPoint[],
	p: CourbePlacedPoint
): CourbePlacedPoint[] {
	const others = points.filter((q) => !sameNumber(q.x, p.x));
	return [...others, p].sort((a, b) => a.x - b.x);
}

/** f(x) écrit pour l'élève : `f(-2) = 3`, ou `pour x = -2, y = 3` sans nom */
function valueText(name: string, x: number, y: number): string {
	return name === ''
		? `pour x = ${french(x)}, y = ${french(y)}`
		: `${name}(${french(x)}) = ${french(y)}`;
}

/** Intervalle écrit pour l'élève : `[-3 ; 3]` */
function intervalText(from: number, to: number): string {
	return `[${french(from)} ; ${french(to)}]`;
}

/**
 * Les phrases de la correction, dans l'ordre : chaque point faux (hors de
 * l'intervalle, puis pas sur la courbe), l'étendue, le nombre de points. Vide :
 * la courbe est juste.
 */
export function tracedCurveMistakes(answer: string, curve: ExpectedCurve): string[] {
	const f = curveEvaluator(curve.expression);
	const points = readCurveAnswer(answer);
	if (f === null) return ['La courbe attendue ne se lit pas.'];
	if (points.length === 0) return [NOTHING_PLACED];
	const sentences: string[] = [];
	for (const p of points) {
		const shown = pointText(p.x, p.y);
		if (p.x < curve.from - RELATIVE_TOLERANCE || p.x > curve.to + RELATIVE_TOLERANCE) {
			sentences.push(`Le point ${shown} est en dehors de ${intervalText(curve.from, curve.to)}.`);
			continue;
		}
		const y = f(p.x);
		if (y === null) {
			sentences.push(
				`Le point ${shown} n’est pas sur la courbe : la fonction n’existe pas en x = ${french(p.x)}.`
			);
		} else if (!sameNumber(clean(y), p.y)) {
			sentences.push(
				`Le point ${shown} n’est pas sur la courbe : ${valueText(curve.name, p.x, clean(y))}.`
			);
		}
	}
	// Un seul point par abscisse : le geste n'en pose jamais deux, une réponse
	// forgée (`-3;8/-3;8/…`) ne compte pas plusieurs fois le même
	const shared = points.filter((p, i) => i > 0 && sameNumber(p.x, points[i - 1].x));
	const sharedXs = shared.filter((p, i) => i === 0 || !sameNumber(p.x, shared[i - 1].x));
	for (const p of sharedXs) {
		sentences.push(`Un seul point par verticale : x = ${french(p.x)} en a plusieurs.`);
	}
	const first = points[0].x;
	const last = points[points.length - 1].x;
	if (!sameNumber(first, curve.from) || !sameNumber(last, curve.to)) {
		sentences.push(`La courbe doit aller de x = ${french(curve.from)} à x = ${french(curve.to)}.`);
	}
	if (points.length - shared.length < curve.minPoints) {
		sentences.push(`Il faut au moins ${curve.minPoints} points.`);
	}
	return sentences;
}

/** La courbe de l'élève (`x1;y1/x2;y2/…`) est-elle juste ? */
export function isTracedCurveCorrect(answer: string, expected: string): boolean {
	const curve = readCurveExpected(expected);
	return curve !== null && tracedCurveMistakes(answer, curve).length === 0;
}

/**
 * Les nœuds de la grille sur la courbe, d'abscisse dans [from ; to] : là où
 * l'élève peut poser un point juste
 */
export function curveNodes(
	spec: CourbeGridSpec,
	f: (x: number) => number | null,
	from: number,
	to: number
): CourbePlacedPoint[] {
	const { xs } = gridNodeValues(spec);
	return xs.flatMap((x) => {
		if (x < from - RELATIVE_TOLERANCE || x > to + RELATIVE_TOLERANCE) return [];
		const y = f(x);
		if (y === null) return [];
		const node = { x: clean(x), y: clean(y) };
		return isGridNode(spec, node.x, node.y) ? [node] : [];
	});
}

/** Les nœuds de la courbe d'abscisse entière : les points de la correction, et N par défaut */
export function integerCurveNodes(
	spec: CourbeGridSpec,
	f: (x: number) => number | null,
	from: number,
	to: number
): CourbePlacedPoint[] {
	return curveNodes(spec, f, from, to).filter((p) => Number.isInteger(p.x));
}

/**
 * Ce qui empêche l'élève de tracer la courbe (message sans « tracer : ») ; null
 * s'il peut la tracer. `minPoints` : demandé par l'auteur (`avec N points`), ou
 * undefined pour le défaut (les abscisses entières)
 */
export function curveProblem(
	spec: CourbeGridSpec,
	f: (x: number) => number | null,
	from: number,
	to: number,
	minPoints: number | undefined
): string | null {
	const w = spec.window;
	if (from < w.xMin - RELATIVE_TOLERANCE || to > w.xMax + RELATIVE_TOLERANCE) {
		return `l’intervalle ${intervalText(from, to)} sort de la fenêtre (x de ${french(w.xMin)} à ${french(w.xMax)})`;
	}
	const steps = courbeGridSteps(spec);
	const nodes = curveNodes(spec, f, from, to);
	for (const x of [from, to]) {
		if (nodes.some((p) => sameNumber(p.x, x))) continue;
		const y = f(x);
		const where =
			y === null
				? `la fonction n’existe pas en x = ${french(x)}`
				: `le point (${french(x)} ; ${french(clean(y))}) n’est pas un nœud de la grille dans la fenêtre (pas ${french(steps.x)} ; ${french(steps.y)})`;
		return `la courbe doit commencer et finir sur un nœud : ${where} (régler y:, grille: ou sur)`;
	}
	const integers = nodes.filter((p) => Number.isInteger(p.x)).length;
	const wanted = minPoints ?? integers;
	if (minPoints !== undefined && minPoints < CURVE_MIN_POINTS) {
		return `au moins ${CURVE_MIN_POINTS} points (avec ${minPoints} points)`;
	}
	if (minPoints === undefined && integers < CURVE_MIN_POINTS) {
		return `la courbe passe par ${integers} nœud(s) d’abscisse entière seulement : il en faut ${CURVE_MIN_POINTS} (régler y:, grille: ou sur, ou écrire avec N points)`;
	}
	if (wanted > nodes.length) {
		return `${wanted} points demandés, la courbe ne passe que par ${nodes.length} nœuds de la grille dans ${intervalText(from, to)}`;
	}
	if (wanted > CURVE_MAX_POINTS) {
		return `${wanted} points demandés : ${CURVE_MAX_POINTS} au plus (écrire avec N points, ou réduire l’intervalle)`;
	}
	return null;
}

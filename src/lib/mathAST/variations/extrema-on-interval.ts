/**
 * Les extremums d'une fonction sur UN intervalle borné : l'étude exacte
 * (`computeVariations`) contrôlée par un balayage de f, et le repli approché
 * quand l'étude ne conclut pas (PR C10b-2 du chantier `registre-reference`).
 *
 * Réponses de David du 2026-12-04 (« je te suis ») :
 * - **Q-C10b2-1 (a)** : un extremum trouvé par le balayage et absent de l'étude
 *   → pas de tableau faux, réponse en extremums APPROCHÉS ; ceux de l'étude
 *   restent exacts (`sin(x²)` : l'étude rend 0 et ±√(2π)/2, le balayage les
 *   quatre autres sur ]-3 ; 3[).
 * - **Q-C10b2-2 (a)** : dérivée non calculable (`|x − 2|`) → extremums approchés.
 * - **Q-C10b2-3 (a)** : même repli quand f'(x) = 0 n'est pas résolue
 *   (`cos(x²) + x`).
 *
 * Le balayage lit f, pas f' : il voit le minimum anguleux de |x − 2|. Un
 * changement de sens entre deux échantillons est affiné par la section dorée,
 * puis gardé seulement si f est CONTINUE au point trouvé (un pôle, un saut de
 * `floor` font changer de sens les échantillons sans être des extremums).
 *
 * Une seule méthode pour le registre (`.variations f dans I`, que la vue Graphe
 * pose aussi) et pour le DSL de géométrie (`extrema(f)`, Q-C10b-4 (a)).
 *
 * @module mathAST/variations/extrema-on-interval
 */

import type { MathNode } from '../types';
import type { Domain } from '../domain/types';
import type { ExtremumInfo, ExtremumType, VariationResult } from './types';
import { compile, type CompiledFn } from '../eval/compile';
import { getDomainBounds } from '../sign/helpers/zeros';
import { computeVariations } from './compute';
import { intervalSet } from '../domain/factory';
import { interval, openEndpoint } from '#lib/math/intervals/factory.ts';
import { numericNode } from '../common/numeric';

// =============================================================================
// Types
// =============================================================================

/** Un extremum de la réponse : exact quand l'étude l'a trouvé, sinon approché. */
export interface IntervalExtremum {
	/** L'abscisse exacte (l'étude), absente pour un extremum approché. */
	readonly x?: MathNode;
	readonly xValue: number;
	/** L'ordonnée exacte (l'étude), absente pour un extremum approché. */
	readonly y?: MathNode;
	readonly yValue: number;
	/** `true` : `x` et `y` disent la valeur exacte. */
	readonly exact: boolean;
	readonly type: ExtremumType;
}

/** Pourquoi la réponse est approchée. */
export type ApproachReason =
	/** L'étude a conclu, mais le balayage a trouvé un extremum qu'elle n'a pas (`sin(x²)`). */
	| 'missed'
	/** La dérivée ne se calcule pas (`|x − 2|`, `floor(x)`). */
	| 'derivative'
	/** f'(x) = 0 n'est pas résolue (`cos(x²) + x`). */
	| 'unresolved'
	/**
	 * Trop d'extremums pour l'étude exacte (`1/cos(x)` sur ]-580 ; 600[ : 376,
	 * 6 s de calcul) : elle n'est pas lancée.
	 */
	| 'crowded';

/** Ce que l'étude n'a pas pu faire, quand il n'y a pas d'étude à contrôler. */
export type MissingStudy = 'derivative' | 'unresolved';

export type ExtremaOnInterval =
	/** L'étude fait foi : le balayage n'y ajoute rien, ou ne peut pas balayer. */
	| { readonly status: 'study' }
	| {
			readonly status: 'approached';
			readonly reason: ApproachReason;
			/** Triés par abscisse ; vide : le balayage n'a rien trouvé. */
			readonly extrema: readonly IntervalExtremum[];
	  };

/** Un changement de sens trouvé par le balayage, affiné. */
interface SweptExtremum {
	readonly x: number;
	readonly y: number;
	readonly kind: 'min' | 'max';
	/** L'encadrement par les échantillons (le palier compris) */
	readonly left: number;
	readonly right: number;
}

/** Un intervalle borné, ses bornes en nombres. */
interface Bounds {
	readonly lower: number;
	readonly upper: number;
}

// =============================================================================
// Constantes
// =============================================================================

/**
 * Échantillons du balayage. sin(x²) sur ]-10 ; 10[ a deux extremums tous les
 * 0,16 près des bornes : 2 000 pas de 0,01 les séparent tous, en moins d'une
 * milliseconde (f compilée).
 */
const SWEEP_SAMPLES = 2000;

/** Écart relatif à la plus grande |f| sous lequel deux échantillons sont égaux (bruit de calcul). */
const NOISE_RELATIVE = 1e-11;

/** Itérations de la section dorée : l'encadrement se réduit de 0,618 à chaque pas. */
const GOLDEN_ITERATIONS = 80;

const GOLDEN_RATIO = (Math.sqrt(5) - 1) / 2;

/** Pas relatif du contrôle de continuité au point trouvé. */
const CONTINUITY_STEP = 1e-8;

/**
 * Saut relatif toléré entre f(x*) et f(x* ± h) : une pente jusqu'à 10⁵ passe,
 * un pôle ou un saut (`floor`) non.
 */
const CONTINUITY_JUMP = 1e-3;

/**
 * Au-delà de ce nombre d'extremums trouvés par le balayage, l'étude exacte n'est
 * pas lancée : elle coûte ~16 ms par extremum (valeur exacte, nature), et la vue
 * Graphe pose sa question à chaque fenêtre, dans l'interface.
 */
const EXACT_STUDY_LIMIT = 40;

/** Écart relatif à la largeur sous lequel un extremum trouvé tombe sur une borne. */
const BOUND_RELATIVE_GAP = 1e-9;

// =============================================================================
// Fonctions
// =============================================================================

/** Les bornes d'UN intervalle borné (points exclus permis : 1/x sur ]-10 ; 10[), ou `null`. */
function boundedInterval(domain: Domain): Bounds | null {
	if (domain.kind !== 'interval_set' || domain.intervals.length !== 1) return null;
	const bounds = getDomainBounds(domain);
	if (bounds === null || bounds.lower === null || bounds.upper === null) return null;
	const { lower, upper } = bounds;
	if (!Number.isFinite(lower) || !Number.isFinite(upper) || !(lower < upper)) return null;
	return { lower, upper };
}

/** f en un point, `NaN` quand elle n'y a pas de valeur (ou lève). */
function valueAt(compiled: CompiledFn, variable: string, x: number): number {
	try {
		const y = compiled({ [variable]: x });
		return Number.isFinite(y) ? y : NaN;
	} catch {
		return NaN;
	}
}

/**
 * Le point de [a ; b] où `g` est la plus petite, par la section dorée ; `null`
 * si g n'a pas de valeur en un point essayé.
 */
function goldenMinimum(g: (x: number) => number, a: number, b: number): number | null {
	let lo = a;
	let hi = b;
	let x1 = hi - GOLDEN_RATIO * (hi - lo);
	let x2 = lo + GOLDEN_RATIO * (hi - lo);
	let g1 = g(x1);
	let g2 = g(x2);
	for (let i = 0; i < GOLDEN_ITERATIONS; i++) {
		if (Number.isNaN(g1) || Number.isNaN(g2)) return null;
		if (g1 <= g2) {
			hi = x2;
			x2 = x1;
			g2 = g1;
			x1 = hi - GOLDEN_RATIO * (hi - lo);
			g1 = g(x1);
		} else {
			lo = x1;
			x1 = x2;
			g1 = g2;
			x2 = lo + GOLDEN_RATIO * (hi - lo);
			g2 = g(x2);
		}
	}
	return (lo + hi) / 2;
}

/**
 * Un vrai extremum en `x` : f y est continue (ni pôle, ni saut) et ses deux
 * voisines sont du bon côté.
 */
function isGenuineExtremum(
	f: (x: number) => number,
	x: number,
	kind: 'min' | 'max',
	noise: number
): boolean {
	const y = f(x);
	const h = CONTINUITY_STEP * Math.max(1, Math.abs(x));
	const [left, right] = [f(x - h), f(x + h)];
	if (Number.isNaN(y) || Number.isNaN(left) || Number.isNaN(right)) return false;
	const jump = CONTINUITY_JUMP * Math.max(1, Math.abs(y));
	if (Math.abs(left - y) > jump || Math.abs(right - y) > jump) return false;
	return kind === 'min'
		? left >= y - noise && right >= y - noise
		: left <= y + noise && right <= y + noise;
}

/**
 * Les extremums locaux de f sur ]lower ; upper[, par balayage de f (pas de f').
 * Les paliers (écarts sous le bruit de calcul) ne comptent pas : `floor(x)` n'a
 * aucun changement de sens, une racine plate en garde un seul.
 */
function sweepExtrema(compiled: CompiledFn, variable: string, bounds: Bounds): SweptExtremum[] {
	const { lower, upper } = bounds;
	const step = (upper - lower) / SWEEP_SAMPLES;
	const f = (x: number) => valueAt(compiled, variable, x);
	const xs: number[] = [];
	const ys: number[] = [];
	let largest = 0;
	for (let i = 0; i <= SWEEP_SAMPLES; i++) {
		const x = lower + i * step;
		const y = f(x);
		xs.push(x);
		ys.push(y);
		if (!Number.isNaN(y)) largest = Math.max(largest, Math.abs(y));
	}
	const noise = NOISE_RELATIVE * Math.max(1, largest);
	const gap = BOUND_RELATIVE_GAP * Math.max(1, upper - lower);

	const found: SweptExtremum[] = [];
	// Le dernier sens (+1 monte, −1 descend, 0 inconnu) et le début du palier en cours
	let direction = 0;
	let plateauStart = 0;
	for (let i = 1; i <= SWEEP_SAMPLES; i++) {
		if (Number.isNaN(ys[i - 1]) || Number.isNaN(ys[i])) {
			// Un trou (hors du domaine, un pôle) : le sens repart de zéro
			direction = 0;
			plateauStart = i;
			continue;
		}
		const difference = ys[i] - ys[i - 1];
		const sense = Math.abs(difference) <= noise ? 0 : Math.sign(difference);
		if (sense === 0) continue;
		if (direction !== 0 && sense !== direction && plateauStart >= 1) {
			const kind = direction > 0 ? 'max' : 'min';
			const left = xs[plateauStart - 1];
			const right = xs[i];
			const g = kind === 'min' ? f : (x: number) => -f(x);
			const x = goldenMinimum(g, left, right);
			if (
				x !== null &&
				x - lower > gap &&
				upper - x > gap &&
				isGenuineExtremum(f, x, kind, noise) &&
				!found.some((e) => Math.abs(e.x - x) <= gap)
			) {
				found.push({ x, y: f(x), kind, left, right });
			}
		}
		direction = sense;
		plateauStart = i;
	}
	return found;
}

/** Le sens (min ou max) d'un extremum de l'étude. */
function senseOf(type: ExtremumType): 'min' | 'max' {
	return type === 'local_minimum' || type === 'global_minimum' ? 'min' : 'max';
}

/** Local seulement : une réponse approchée ne garantit pas qu'un extremum est global. */
function localOf(kind: 'min' | 'max'): ExtremumType {
	return kind === 'min' ? 'local_minimum' : 'local_maximum';
}

/** Un extremum de l'étude, en extremum de la réponse (son type gardé, ou local). */
function fromStudy(extremum: ExtremumInfo, keepType: boolean): IntervalExtremum | null {
	const xValue = extremum.xApproximate;
	const yValue = extremum.yApproximate;
	if (xValue === undefined || yValue === undefined) return null;
	return {
		...(extremum.exact && { x: extremum.x, y: extremum.y }),
		xValue,
		yValue,
		exact: extremum.exact,
		type: keepType ? extremum.type : localOf(senseOf(extremum.type))
	};
}

/** Un extremum du balayage, en extremum approché de la réponse. */
function fromSweep(extremum: SweptExtremum): IntervalExtremum {
	return { xValue: extremum.x, yValue: extremum.y, exact: false, type: localOf(extremum.kind) };
}

/**
 * Les extremums de f sur l'intervalle étudié, contrôlés ou repliés.
 *
 * @param expression - f, valeurs de la session substituées
 * @param variable - La variable d'étude
 * @param domain - L'ensemble étudié (`dans ]-10 ; 10[`) : balayé seulement s'il
 *   est UN intervalle borné (une réunion choisie par l'élève ne se balaie pas)
 * @param study - L'étude exacte sur ce domaine, ou ce qui l'a empêchée
 * @returns `study` : l'étude fait foi (ou rien à balayer) ; `approached` : la
 *   réponse en extremums approchés, ceux de l'étude gardés exacts
 */
export function extremaOnInterval(
	expression: MathNode,
	variable: string,
	domain: Domain,
	study: VariationResult | MissingStudy
): ExtremaOnInterval {
	const bounds = boundedInterval(domain);
	if (bounds === null) return { status: 'study' };
	let compiled: CompiledFn;
	try {
		compiled = compile(expression);
	} catch {
		return { status: 'study' };
	}
	const swept = sweepExtrema(compiled, variable, bounds);

	if (study === 'derivative' || study === 'unresolved') {
		return { status: 'approached', reason: study, extrema: swept.map(fromSweep) };
	}
	if (study.derivativeZerosUnresolved === true) {
		return { status: 'approached', reason: 'unresolved', extrema: swept.map(fromSweep) };
	}

	// Un extremum du balayage est celui de l'étude quand elle en a un du même sens
	// dans son encadrement (un pas de plus de chaque côté)
	const step = (bounds.upper - bounds.lower) / SWEEP_SAMPLES;
	const inside = (x: number | undefined, found: SweptExtremum) =>
		x !== undefined && x >= found.left - step && x <= found.right + step;
	const knownBy = (found: SweptExtremum) =>
		study.extrema.find((e) => senseOf(e.type) === found.kind && inside(e.xApproximate, found));
	if (swept.every((found) => knownBy(found) !== undefined)) return { status: 'study' };

	// ⚠️ Un extremum manqué : l'étude ne fait plus foi (celle de sin(x²) sur
	// ]-10 ; 10[ range même des maximums en minimums). Chaque extremum vient du
	// balayage ; son écriture exacte, de l'étude quand elle en a un (ou un point
	// critique exact) au même endroit. Tous locaux : « global » n'est plus garanti.
	const extrema = swept.map((found): IntervalExtremum => {
		const type = localOf(found.kind);
		const known = knownBy(found);
		if (known !== undefined && known.exact) {
			return {
				x: known.x,
				xValue: known.xApproximate ?? found.x,
				y: known.y,
				yValue: known.yApproximate ?? found.y,
				exact: true,
				type
			};
		}
		const critical = study.criticalPoints.find(
			(c) => c.exact && c.y !== undefined && inside(c.xApproximate, found)
		);
		if (critical?.y !== undefined) {
			return {
				x: critical.x,
				xValue: critical.xApproximate ?? found.x,
				y: critical.y,
				yValue: critical.yApproximate ?? found.y,
				exact: true,
				type
			};
		}
		return fromSweep(found);
	});
	// Les extremums de l'étude SUR une borne fermée (le balayage ne les voit pas)
	const onBounds = study.extrema.filter(
		(e) =>
			e.xApproximate !== undefined &&
			(Math.abs(e.xApproximate - bounds.lower) < step / 2 ||
				Math.abs(e.xApproximate - bounds.upper) < step / 2)
	);
	return {
		status: 'approached',
		reason: 'missed',
		extrema: [...extrema, ...onBounds.flatMap((e) => fromStudy(e, false) ?? [])].sort(
			(a, b) => a.xValue - b.xValue
		)
	};
}

/**
 * Avant l'étude exacte : la réponse approchée quand le balayage trouve trop
 * d'extremums pour elle (`crowded`) ; `null` : lancer l'étude.
 */
export function crowdedExtrema(
	expression: MathNode,
	variable: string,
	domain: Domain
): ExtremaOnInterval | null {
	const bounds = boundedInterval(domain);
	if (bounds === null) return null;
	let compiled: CompiledFn;
	try {
		compiled = compile(expression);
	} catch {
		return null;
	}
	const swept = sweepExtrema(compiled, variable, bounds);
	if (swept.length <= EXACT_STUDY_LIMIT) return null;
	return { status: 'approached', reason: 'crowded', extrema: swept.map(fromSweep) };
}

/**
 * Les extremums de f sur ]xMin ; xMax[ : l'étude exacte, contrôlée par le
 * balayage, ou repliée (DSL de géométrie, `extrema(f)`). Rien de calculable :
 * aucun extremum.
 */
export function extremaBetween(
	expression: MathNode,
	variable: string,
	xMin: number,
	xMax: number
): IntervalExtremum[] {
	const domain = intervalSet([
		interval(openEndpoint(numericNode(xMin)), openEndpoint(numericNode(xMax)))
	]);
	const crowded = crowdedExtrema(expression, variable, domain);
	if (crowded !== null && crowded.status === 'approached') return [...crowded.extrema];
	let study: VariationResult | MissingStudy;
	try {
		study = computeVariations(expression, { variable, domain });
	} catch {
		study = 'derivative';
	}
	const answer = extremaOnInterval(expression, variable, domain, study);
	if (answer.status === 'approached') return [...answer.extrema];
	if (typeof study === 'string') return [];
	return study.extrema.flatMap((e) => fromStudy(e, true) ?? []);
}

/** Les extremums d'une étude qui fait foi, leur type gardé (global compris). */
export function studyExtrema(study: VariationResult): IntervalExtremum[] {
	return study.extrema.flatMap((e) => fromStudy(e, true) ?? []).sort((a, b) => a.xValue - b.xValue);
}

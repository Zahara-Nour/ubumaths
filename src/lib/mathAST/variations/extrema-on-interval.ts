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
	/** Trop d'extremums pour les lister : le balayage dépend de son pas. */
	| { readonly status: 'dense' }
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
	/** `true` : sur une borne fermée (f(a) plus petite ou plus grande que ses voisines). */
	readonly onBound?: true;
}

/** Un intervalle borné, ses bornes en nombres. */
interface Bounds {
	readonly lower: number;
	readonly upper: number;
	readonly lowerClosed: boolean;
	readonly upperClosed: boolean;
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

/**
 * Écart relatif aux deux valeurs comparées sous lequel elles sont égales (bruit
 * de calcul). Relatif à ELLES, pas à la plus grande |f| de l'intervalle : un
 * échantillon près d'un pôle n'aveugle pas le balayage ailleurs.
 */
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
 * Une pointe raide (|x|^0,2 en 0) dépasse le saut toléré au pas h, mais son
 * saut diminue quand le pas diminue ; celui d'un pôle ou d'un saut non. Pas
 * divisé par 100 : le saut doit au moins diminuer de moitié.
 */
const CONTINUITY_SHRINK = 100;

/**
 * Écart relatif à la largeur sous lequel une abscisse trouvée est ramenée à 0
 * (la section dorée n'est précise qu'à ~1e-8 sur un extremum plat :
 * `f(-7,4506 × 10⁻⁹) ≈ 1` pour |x² − 1|), si f(0) est au moins aussi extrême.
 */
const ZERO_SNAP_RELATIVE = 1e-6;

/**
 * Facteurs des balayages de contrôle, IRRATIONNELS : avec 2 et 4, sin(100x)
 * sur ]0 ; 1000[ se replie en la même fausse oscillation à chaque pas (169
 * extremums trois fois).
 */
const SWEEP_REFINEMENTS = [(1 + Math.sqrt(5)) / 2, 1 + Math.SQRT2] as const;

/** Sous cette valeur absolue, une ordonnée approchée est un reste de calcul. */
const RESIDUE = 1e-10;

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
	const { lower, upper, lowerInclusive, upperInclusive } = bounds;
	if (!Number.isFinite(lower) || !Number.isFinite(upper) || !(lower < upper)) return null;
	return { lower, upper, lowerClosed: lowerInclusive, upperClosed: upperInclusive };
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

/** Le bruit de calcul entre deux valeurs de f. */
function noiseBetween(a: number, b: number): number {
	return NOISE_RELATIVE * Math.max(1, Math.abs(a), Math.abs(b));
}

/**
 * f continue en `x` du côté `side` (−1 à gauche, +1 à droite) : le saut entre
 * f(x) et f(x ± h) est petit, ou diminue avec le pas (une pointe raide) ; un
 * pôle, un saut de `floor` non.
 */
function continuousSide(f: (x: number) => number, x: number, y: number, side: -1 | 1): boolean {
	const h = CONTINUITY_STEP * Math.max(1, Math.abs(x));
	const near = f(x + side * h);
	if (Number.isNaN(near)) return false;
	const jump = Math.abs(near - y);
	if (jump <= CONTINUITY_JUMP * Math.max(1, Math.abs(y))) return true;
	const nearer = f(x + (side * h) / CONTINUITY_SHRINK);
	return !Number.isNaN(nearer) && Math.abs(nearer - y) <= jump / 2;
}

/**
 * Un vrai extremum en `x` : f y est continue (ni pôle, ni saut) et ses deux
 * voisines sont du bon côté.
 */
function isGenuineExtremum(f: (x: number) => number, x: number, kind: 'min' | 'max'): boolean {
	const y = f(x);
	if (Number.isNaN(y)) return false;
	if (!continuousSide(f, x, y, -1) || !continuousSide(f, x, y, 1)) return false;
	const h = CONTINUITY_STEP * Math.max(1, Math.abs(x));
	const [left, right] = [f(x - h), f(x + h)];
	const noise = noiseBetween(y, Math.max(Math.abs(left), Math.abs(right)));
	return kind === 'min'
		? left >= y - noise && right >= y - noise
		: left <= y + noise && right <= y + noise;
}

/**
 * L'abscisse ramenée à 0 quand elle en est à un bruit près et que f(0) est au
 * moins aussi extrême (sinon gardée telle quelle).
 */
function snappedToZero(
	f: (x: number) => number,
	x: number,
	kind: 'min' | 'max',
	width: number,
	left: number,
	right: number
): number {
	if (x === 0 || Math.abs(x) > ZERO_SNAP_RELATIVE * Math.max(1, width)) return x;
	if (!(left <= 0 && 0 <= right)) return x;
	const [atZero, atX] = [f(0), f(x)];
	if (Number.isNaN(atZero) || Number.isNaN(atX)) return x;
	const noise = noiseBetween(atZero, atX);
	return (kind === 'min' ? atZero <= atX + noise : atZero >= atX - noise) ? 0 : x;
}

/**
 * L'extremum sur une borne FERMÉE : f y est continue (côté intérieur) et la
 * première valeur différente en s'éloignant de la borne dit son sens (plus
 * grande : minimum). `null` : un trou avant, ou f constante jusqu'au bout.
 */
function boundExtremum(
	f: (x: number) => number,
	xs: readonly number[],
	ys: readonly number[],
	fromStart: boolean
): SweptExtremum | null {
	const last = xs.length - 1;
	const at = (k: number) => (fromStart ? k : last - k);
	const [x, y] = [xs[at(0)], ys[at(0)]];
	if (Number.isNaN(y) || !continuousSide(f, x, y, fromStart ? 1 : -1)) return null;
	for (let k = 1; k <= last; k++) {
		const other = ys[at(k)];
		if (Number.isNaN(other)) return null;
		if (Math.abs(other - y) <= noiseBetween(other, y)) continue;
		const kind = other > y ? 'min' : 'max';
		const [left, right] = fromStart ? [x, xs[at(k)]] : [xs[at(k)], x];
		return { x, y: withoutResidue(y), kind, left, right, onBound: true };
	}
	return null;
}

/**
 * Les extremums locaux de f sur ]lower ; upper[, par balayage de f (pas de f').
 * Les paliers (écarts sous le bruit de calcul) ne comptent pas : `floor(x)` n'a
 * aucun changement de sens, une racine plate en garde un seul.
 */
function sweepExtrema(
	compiled: CompiledFn,
	variable: string,
	bounds: Bounds,
	samples: number
): SweptExtremum[] {
	const { lower, upper } = bounds;
	const step = (upper - lower) / samples;
	const f = (x: number) => valueAt(compiled, variable, x);
	const xs: number[] = [];
	const ys: number[] = [];
	for (let i = 0; i <= samples; i++) {
		// La dernière abscisse est la borne elle-même (pas d'erreur d'arrondi)
		const x = i === samples ? upper : lower + i * step;
		xs.push(x);
		ys.push(f(x));
	}
	const gap = BOUND_RELATIVE_GAP * Math.max(1, upper - lower);

	const found: SweptExtremum[] = [];
	// Le dernier sens (+1 monte, −1 descend, 0 inconnu) et le début du palier en cours
	let direction = 0;
	let plateauStart = 0;
	for (let i = 1; i <= samples; i++) {
		if (Number.isNaN(ys[i - 1]) || Number.isNaN(ys[i])) {
			// Un trou (hors du domaine, un pôle) : le sens repart de zéro
			direction = 0;
			plateauStart = i;
			continue;
		}
		const difference = ys[i] - ys[i - 1];
		const sense =
			Math.abs(difference) <= noiseBetween(ys[i], ys[i - 1]) ? 0 : Math.sign(difference);
		if (sense === 0) continue;
		if (direction !== 0 && sense !== direction && plateauStart >= 1) {
			const kind = direction > 0 ? 'max' : 'min';
			const left = xs[plateauStart - 1];
			const right = xs[i];
			const g = kind === 'min' ? f : (x: number) => -f(x);
			const golden = goldenMinimum(g, left, right);
			const x = golden === null ? null : snappedToZero(f, golden, kind, upper - lower, left, right);
			if (
				x !== null &&
				x - lower > gap &&
				upper - x > gap &&
				isGenuineExtremum(f, x, kind) &&
				!found.some((e) => Math.abs(e.x - x) <= gap)
			) {
				found.push({ x, y: withoutResidue(f(x)), kind, left, right });
			}
		}
		direction = sense;
		plateauStart = i;
	}
	const first = bounds.lowerClosed ? boundExtremum(f, xs, ys, true) : null;
	const last = bounds.upperClosed ? boundExtremum(f, xs, ys, false) : null;
	return [...(first ? [first] : []), ...found, ...(last ? [last] : [])];
}

/** Les extremums intérieurs (hors bornes fermées). */
function interiorOf(swept: readonly SweptExtremum[]): SweptExtremum[] {
	return swept.filter((found) => found.onBound !== true);
}

/**
 * Le balayage, s'il ne dépend pas du pas : on le refait plus fin (pas divisé
 * par 1,618, puis 2,414) jusqu'à ce que deux balayages successifs trouvent autant
 * d'extremums intérieurs. Sinon `'dense'` : le pas est plus grand que les oscillations
 * (sin(100x) sur ]0 ; 1000[ : 169 points au lieu de ~31 800), la liste serait
 * partielle et présentée comme complète.
 */
function stableSweep(
	compiled: CompiledFn,
	variable: string,
	bounds: Bounds
): SweptExtremum[] | 'dense' {
	let coarse = sweepExtrema(compiled, variable, bounds, SWEEP_SAMPLES);
	for (const factor of SWEEP_REFINEMENTS) {
		const fine = sweepExtrema(compiled, variable, bounds, Math.round(SWEEP_SAMPLES * factor));
		if (interiorOf(fine).length === interiorOf(coarse).length) return fine;
		coarse = fine;
	}
	return 'dense';
}

/**
 * Une ordonnée approchée minuscule (|sin x| en kπ : 3,7 × 10⁻¹⁶) est un reste
 * de calcul : 0.
 */
function withoutResidue(y: number): number {
	return Math.abs(y) < RESIDUE ? 0 : y;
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
	const swept = stableSweep(compiled, variable, bounds);
	if (swept === 'dense') return { status: 'dense' };
	// Les bornes fermées : l'étude les juge elle-même quand elle fait foi
	const interior = interiorOf(swept);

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
	if (interior.every((found) => knownBy(found) !== undefined)) return { status: 'study' };

	// ⚠️ Un extremum manqué : l'étude ne fait plus foi (celle de sin(x²) sur
	// ]-10 ; 10[ range même des maximums en minimums). Chaque extremum vient du
	// balayage ; son écriture exacte, de l'étude quand elle en a un (ou un point
	// critique exact) au même endroit. Tous locaux : « global » n'est plus garanti.
	// Une borne fermée aussi (sin(x²) sur [-3 ; 3] : f(±3) = sin 9, minimums).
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
	return { status: 'approached', reason: 'missed', extrema };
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
	const first = sweepExtrema(compiled, variable, bounds, SWEEP_SAMPLES);
	if (interiorOf(first).length <= EXACT_STUDY_LIMIT) return null;
	const swept = stableSweep(compiled, variable, bounds);
	if (swept === 'dense') return { status: 'dense' };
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
	if (crowded !== null && crowded.status === 'dense') return [];
	let study: VariationResult | MissingStudy;
	try {
		study = computeVariations(expression, { variable, domain });
	} catch {
		study = 'derivative';
	}
	const answer = extremaOnInterval(expression, variable, domain, study);
	if (answer.status === 'approached') return [...answer.extrema];
	if (answer.status === 'dense') return [];
	if (typeof study === 'string') return [];
	return study.extrema.flatMap((e) => fromStudy(e, true) ?? []);
}

/** Les extremums d'une étude qui fait foi, leur type gardé (global compris). */
export function studyExtrema(study: VariationResult): IntervalExtremum[] {
	return study.extrema.flatMap((e) => fromStudy(e, true) ?? []).sort((a, b) => a.xValue - b.xValue);
}

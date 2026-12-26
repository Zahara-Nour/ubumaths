/**
 * Atelier — le nuage aux points qu'on déplace, sous `.ajustement L : M`
 *
 * Chantier lois-post-bac, L3e (phase 0 du lot 3 § 6, Q-L3-5 (a), validée le
 * 2026-12-08) : sous la ligne, le dessin du nuage (points, droite des moindres
 * carrés, point moyen G). On glisse un point : la droite, G, r et l'équation
 * suivent sous le dessin. La ligne tapée et les listes ne changent JAMAIS (Q-G-1) :
 * « Revenir » remet les points, « Écrire » ajoute en bas de l'historique
 * `.ajustement` avec les valeurs du dessin écrites en clair.
 *
 * Le dessin de départ passe par le parseur du bloc ```nuage (mêmes axes, même
 * droite) ; ensuite tout se recalcule ici, en fractions exactes comme le bloc
 * et `.ajustement` (`bivariateFit`), sur les valeurs AIMANTÉES (un point glissé
 * tombe sur une valeur ronde, celle qu'« Écrire » recopie).
 *
 * L3f (§ 6, Q-L3-6 (a)) : « Carrés des écarts » dessine le carré de l'écart
 * vertical de chaque point à la droite et écrit leur somme ; « Droite à la
 * main » ajoute une droite à deux poignées (glissées verticalement, à deux
 * abscisses fixes) dont la somme s'écrit à côté de celle des moindres carrés,
 * qui reste la plus petite. Le clavier passe d'un point à l'autre par Tab, d'un
 * seul arrêt (`nextTarget`).
 *
 * Seul l'Atelier dessine : `pnpm math` garde le texte de `.ajustement`.
 *
 * @module atelier/scatter-drag
 */

import { bivariateFit, readExactValue, toSafeNumber } from '#lib/statistics/bivariate.ts';
import { Fraction } from '#lib/statistics/fraction.ts';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import {
	affineExpression,
	exactCorrelationText,
	related,
	scatterEquation,
	scatterNumber,
	type ScatterPrediction
} from '#lib/ubumark/utils/scatter-lines.ts';
import {
	buildStatChartScene,
	type ScatterScene,
	type ScatterSquare,
	type ScatterTarget,
	type ScenePoint
} from '#lib/ubumark/utils/stat-chart-scene.ts';

export type { ScatterTarget };
import { STAT_TEXT } from '#lib/ubumark/utils/stat-chart-text.ts';

// =============================================================================
// Types
// =============================================================================

/** Les valeurs du dessin, écrites en langue interne (point décimal, `-`) */
export interface DragValues {
	readonly xs: readonly string[];
	readonly ys: readonly string[];
}

/** Ce que rend `.ajustement` au dessin : les valeurs telles que lues, les prévisions */
export interface ScatterCloud {
	readonly xs: readonly string[];
	readonly ys: readonly string[];
	readonly predictions: readonly ScatterPrediction[];
}

/** Une flèche du clavier sur un point (Maj : dix crans) */
export type DragKey = 'left' | 'right' | 'up' | 'down';

/** La droite à la main (L3f) : les ordonnées de ses deux poignées, en langue interne */
export interface HandLine {
	readonly ys: readonly [string, string];
}

/** Ce que montrent les deux boutons sous le dessin (L3f) */
export interface DragOptions {
	/** « Carrés des écarts » */
	readonly squares: boolean;
	/** « Droite à la main », ou null */
	readonly hand: HandLine | null;
}

/** Le nuage dessiné pour des valeurs : la scène, et ce qui s'écrit dessous */
export interface DraggedScatter {
	readonly scene: ScatterScene;
	/** Droite, point moyen, r — ou pourquoi il n'y a pas de droite */
	readonly lines: readonly string[];
}

// =============================================================================
// Constantes
// =============================================================================

/** Au plus 50 points dans le dessin (§ 6) : le Graphe garde les nuages plus grands */
export const SCATTER_DRAG_MAX_POINTS = 50;

/** Décimales des textes sous le dessin, celles de `.ajustement` */
const PLACES = 3;

/** Le texte du nuage, en français : l'Atelier n'a pas d'autre langue */
const TEXT = STAT_TEXT.fr.scatter;

/** Abscisses toutes égales après un glisser : la phrase, le dessin reste (§ 6, limite) */
export const NO_LINE_TEXT = 'Les abscisses sont toutes égales : pas de droite des moindres carrés.';

/** Les textes des carrés et de la droite à la main (L3f) */
const SQUARES_TEXT = {
	sum: (relation: string) => `Somme des carrés des écarts : S ${relation}`,
	hand: (equation: string) => `Ta droite : ${equation}`,
	handSum: (relation: string) => `Somme des carrés, ta droite : S ${relation}`,
	fitSum: (relation: string, same: boolean) =>
		`Somme des carrés, droite des moindres carrés : S ${relation} (la plus petite${same ? ' : ta droite est celle-ci' : ''})`
};

/** Les poignées de la droite à la main, à un cinquième du cadre de chaque bord */
const HAND_INSET = 1 / 5;

/** Aucun moyen de glisser sans les deux boutons : le dessin de L3e */
const NO_OPTIONS: DragOptions = { squares: false, hand: null };

// =============================================================================
// Fonctions
// =============================================================================

/** Décimales écrites d'une valeur (`2.25` → 2) ; une fraction n'en a pas de finies */
function decimalsOf(text: string): number {
	if (text.includes('/')) return Number.POSITIVE_INFINITY;
	const dot = text.indexOf('.');
	return dot === -1 ? 0 : text.length - dot - 1;
}

/**
 * Le pas d'aimantation d'un axe : la précision des données, mais jamais plus fin
 * qu'un dixième de graduation arrondi à une puissance de dix (des notes entières
 * restent entières ; des valeurs au centième, sur un axe gradué de 0,5 en 0,5,
 * tombent sur 0,05).
 */
function snapUnit(values: readonly string[], step: number): number {
	const decimals = Math.max(...values.map(decimalsOf));
	const data = Number.isFinite(decimals) ? 10 ** -decimals : 0;
	const grid = 10 ** Math.floor(Math.log10(step / 10) + 1e-9);
	return Math.max(data, grid);
}

/** Le pas entre deux graduations d'un axe (1 faute de deux graduations) */
function tickStep(ticks: readonly { value: number }[]): number {
	return ticks.length >= 2 ? Math.abs(ticks[1].value - ticks[0].value) : 1;
}

/** Une valeur sur la grille du pas, écrite sans bruit flottant (`0.30000000000000004` → `0.3`) */
function snapped(value: number, unit: number): string {
	const places = Math.max(0, Math.round(-Math.log10(unit)));
	const rounded = Math.round(value / unit) * unit;
	// `toFixed` et non `String(Number(…))` : jamais `1e-7`, que `.ajustement` ne lit pas (revue)
	const fixed = rounded.toFixed(places);
	const text = fixed.includes('.') ? fixed.replace(/\.?0+$/, '') : fixed;
	return /^-0(\.0*)?$/.test(text) ? '0' : text;
}

/** Une valeur écrite à la française pour l'historique (`2.5` → `2,5`) */
function french(text: string): string {
	return text.replace('.', ',');
}

/** Une valeur écrite à la française pour la lecture (`-2.5` → `−2,5`) */
function shown(text: string): string {
	const value = readExactValue(text);
	return value === null ? french(text) : scatterNumber(value, PLACES, 'fr').text;
}

/**
 * Le dessin de départ du nuage, avec ce qu'il faut pour le glisser — ou null
 * au-delà de 50 points (le texte de `.ajustement` reste).
 *
 * @param names les noms des listes (`L`, `M`), titres des axes ; x et y sinon
 */
export function scatterDragScene(
	cloud: ScatterCloud,
	names: { readonly x?: string; readonly y?: string } = {}
): ScatterScene | null {
	if (cloud.xs.length > SCATTER_DRAG_MAX_POINTS) return null;
	const written = (values: readonly string[]) => values.map(french).join(' ; ');
	const source = [
		...(names.x === undefined ? [] : [`nom x: ${names.x}`]),
		...(names.y === undefined ? [] : [`nom y: ${names.y}`]),
		`x: ${written(cloud.xs)}`,
		`y: ${written(cloud.ys)}`,
		'ajustement: affine',
		'indicateurs: point moyen'
	].join('\n');
	const node = parseStatChartContent('nuage', source);
	if (node.spec === null) return null;
	const scene = buildStatChartScene(node.spec, { locale: 'fr' });
	if (scene.kind !== 'nuage') return null;
	return {
		...scene,
		// Les textes vivent sous le dessin (droite, G, r), et suivent le glisser
		indicators: [],
		drag: {
			xs: [...cloud.xs],
			ys: [...cloud.ys],
			predictions: [...cloud.predictions],
			units: {
				x: snapUnit(cloud.xs, tickStep(scene.xTicks)),
				y: snapUnit(cloud.ys, tickStep(scene.ticks))
			}
		}
	};
}

/** Les valeurs de départ du dessin : celles de la ligne tapée */
export function startValues(scene: ScatterScene): DragValues {
	const drag = scene.drag!;
	return { xs: [...drag.xs], ys: [...drag.ys] };
}

/** Les valeurs ont-elles bougé depuis la ligne tapée ? */
export function hasMoved(scene: ScatterScene, values: DragValues): boolean {
	const drag = scene.drag!;
	// Les valeurs lues, pas les écritures : `2.0` ramené sur 2 n'a pas bougé (revue)
	const differs = (a: string, b: string) => valueOf(a) !== valueOf(b);
	return (
		values.xs.some((x, i) => differs(x, drag.xs[i])) ||
		values.ys.some((y, i) => differs(y, drag.ys[i]))
	);
}

/** Une valeur du dessin en nombre (`1/3` compris), NaN si elle ne se lit pas */
function valueOf(text: string): number {
	const value = readExactValue(text);
	return value === null ? Number.NaN : toSafeNumber(value);
}

/** Une valeur ramenée dans le cadre du dessin, puis aimantée */
function placed(value: number, min: number, max: number, unit: number): string {
	// Aimantée vers l'intérieur : jamais hors du cadre
	const low = Math.ceil(min / unit - 1e-9) * unit;
	const high = Math.floor(max / unit + 1e-9) * unit;
	return snapped(Math.min(Math.max(value, low), high), unit);
}

/** Le point `index` glissé en (x ; y), dans l'unité des axes */
export function movePoint(
	scene: ScatterScene,
	values: DragValues,
	index: number,
	x: number,
	y: number
): DragValues {
	const { units } = scene.drag!;
	// Un pointeur hors de tout nombre : le point ne bouge pas (jamais `NaN` écrit)
	if (!Number.isFinite(x) || !Number.isFinite(y)) return values;
	const xs = [...values.xs];
	const ys = [...values.ys];
	xs[index] = placed(x, scene.xMin, scene.xMax, units.x);
	ys[index] = placed(y, scene.yMin, scene.yMax, units.y);
	return { xs, ys };
}

/** Une flèche du clavier sur le point `index` : un cran d'aimantation, dix avec Maj */
export function stepPoint(
	scene: ScatterScene,
	values: DragValues,
	index: number,
	key: DragKey,
	big = false
): DragValues {
	const { units } = scene.drag!;
	const count = big ? 10 : 1;
	// `valueOf` et non `Number` : `1/3` est une valeur de `.ajustement` (revue)
	const x = valueOf(values.xs[index]);
	const y = valueOf(values.ys[index]);
	const dx = key === 'left' ? -1 : key === 'right' ? 1 : 0;
	const dy = key === 'down' ? -1 : key === 'up' ? 1 : 0;
	return movePoint(scene, values, index, x + dx * count * units.x, y + dy * count * units.y);
}

/**
 * La droite y = ax + b coupée au cadre, ou null si elle n'y passe pas : le
 * cadre reste celui de départ pendant le glisser (les axes ne sautent pas).
 */
function lineInFrame(a: number, b: number, scene: ScatterScene): [ScenePoint, ScenePoint] | null {
	let low = scene.xMin;
	let high = scene.xMax;
	if (Math.abs(a) > 1e-12) {
		const [x1, x2] = [(scene.yMin - b) / a, (scene.yMax - b) / a].sort((p, q) => p - q);
		low = Math.max(low, x1);
		high = Math.min(high, x2);
	} else if (b < scene.yMin || b > scene.yMax) {
		return null;
	}
	if (high <= low) return null;
	return [
		{ x: low, y: a * low + b },
		{ x: high, y: a * high + b }
	];
}

/** Une droite y = ax + b en fractions exactes */
interface ExactLine {
	readonly slope: Fraction;
	readonly intercept: Fraction;
}

/** Les écarts verticaux à une droite : les carrés à dessiner et leur somme, exacte */
function squaresTo(
	line: ExactLine,
	xs: readonly Fraction[],
	ys: readonly Fraction[]
): { squares: ScatterSquare[]; sum: Fraction } {
	let sum = Fraction.ZERO;
	const squares = xs.map((x, i) => {
		const fitted = line.slope.mul(x).add(line.intercept);
		const gap = ys[i].sub(fitted);
		sum = sum.add(gap.mul(gap));
		return { x: toSafeNumber(x), y: toSafeNumber(ys[i]), fitted: toSafeNumber(fitted) };
	});
	return { squares, sum };
}

/** `= 132` ou `≈ 1,619` */
function relationOf(value: Fraction): string {
	return related(scatterNumber(value, PLACES, 'fr'));
}

/** La droite à la main en fractions exactes : celle qui passe par ses deux poignées */
function exactHandLine(scene: ScatterScene, hand: HandLine): ExactLine {
	const [x1, x2] = handAbscissas(scene).map((t) => readExactValue(t)!);
	const [y1, y2] = hand.ys.map((t) => readExactValue(t)!);
	const slope = y2.sub(y1).div(x2.sub(x1));
	return { slope, intercept: y1.sub(slope.mul(x1)) };
}

/** Le nuage pour ces valeurs : les points, la droite, G, les carrés, la droite à la main, et les textes dessous */
export function draggedScatter(
	scene: ScatterScene,
	values: DragValues,
	options: DragOptions = NO_OPTIONS
): DraggedScatter {
	const xs = values.xs.map((t) => readExactValue(t)!);
	const ys = values.ys.map((t) => readExactValue(t)!);
	const points = xs.map((x, i) => ({ x: toSafeNumber(x), y: toSafeNumber(ys[i]) }));
	const fit = bivariateFit(xs, ys);
	const spoken = [TEXT.points(points.length)];

	// La droite à la main (L3f) : la sienne, ses carrés, sa somme
	const hand = options.hand === null ? null : exactHandLine(scene, options.hand);
	const handSquares = hand === null ? null : squaresTo(hand, xs, ys);
	const handPart =
		options.hand === null || hand === null
			? {}
			: {
					hand: {
						line: lineInFrame(toSafeNumber(hand.slope), toSafeNumber(hand.intercept), scene),
						handles: handAbscissas(scene).map((x, i) => ({
							x: valueOf(x),
							y: valueOf(options.hand!.ys[i])
						})) as [ScenePoint, ScenePoint]
					}
				};
	const handLines =
		hand === null || handSquares === null
			? []
			: [SQUARES_TEXT.hand(handEquation(hand)), SQUARES_TEXT.handSum(relationOf(handSquares.sum))];

	if (fit === null) {
		// Abscisses toutes égales : pas de droite, ni de G à placer seul
		return {
			scene: {
				...scene,
				points,
				line: null,
				mean: null,
				...(options.squares && handSquares !== null ? { squares: handSquares.squares } : {}),
				...handPart,
				description: `${[...spoken, NO_LINE_TEXT].join(' ; ')}`
			},
			lines: [NO_LINE_TEXT, ...handLines]
		};
	}
	const round = (value: (typeof xs)[number]) => scatterNumber(value, PLACES, 'fr').text;
	const equation = scatterEquation(fit, PLACES, 'fr');
	const mean = TEXT.meanPoint(round(fit.meanX), round(fit.meanY));
	const lines = [TEXT.fitLine(equation), TEXT.meanLine(mean)];
	if (fit.correlation !== null) {
		lines.push(TEXT.correlation(exactCorrelationText(fit.correlation, PLACES, 'fr')));
	}
	const fitSquares = options.squares || handSquares !== null ? squaresTo(fit, xs, ys) : null;
	if (handSquares !== null && fitSquares !== null) {
		const same = handSquares.sum.equals(fitSquares.sum);
		lines.push(...handLines, SQUARES_TEXT.fitSum(relationOf(fitSquares.sum), same));
	} else if (fitSquares !== null) {
		lines.push(SQUARES_TEXT.sum(relationOf(fitSquares.sum)));
	}
	// Les carrés dessinés : ceux de la droite qu'on règle, sinon ceux des moindres carrés
	const drawnSquares = options.squares ? (handSquares ?? fitSquares)?.squares : undefined;
	return {
		scene: {
			...scene,
			points,
			line: lineInFrame(toSafeNumber(fit.slope), toSafeNumber(fit.intercept), scene),
			mean: { x: toSafeNumber(fit.meanX), y: toSafeNumber(fit.meanY) },
			...(drawnSquares === undefined ? {} : { squares: drawnSquares }),
			...handPart,
			description: `${[...spoken, TEXT.meanSpoken(mean), TEXT.fitSpoken(equation)].join(' ; ')}.`
		},
		lines
	};
}

/** `y = 0,2x + 7,6` : l'équation de la droite à la main, arrondie comme celle des moindres carrés */
function handEquation(line: ExactLine): string {
	const a = scatterNumber(line.slope, PLACES, 'fr').text;
	const b = scatterNumber(line.intercept, PLACES, 'fr').text;
	return `y = ${affineExpression(a, b, 'x')}`;
}

/**
 * Les abscisses des deux poignées de la droite à la main : à un cinquième du
 * cadre de chaque bord, aimantées comme les points (fixes : on les glisse en
 * hauteur seulement, deux hauteurs suffisent à régler toute droite non verticale)
 */
export function handAbscissas(scene: ScatterScene): [string, string] {
	const { units } = scene.drag!;
	const width = scene.xMax - scene.xMin;
	const low = placed(scene.xMin + width * HAND_INSET, scene.xMin, scene.xMax, units.x);
	const high = placed(scene.xMax - width * HAND_INSET, scene.xMin, scene.xMax, units.x);
	if (Number(low) < Number(high)) return [low, high];
	// Un cadre trop étroit pour son aimantation : les bords
	return [
		placed(scene.xMin, scene.xMin, scene.xMax, units.x),
		placed(scene.xMax, scene.xMin, scene.xMax, units.x)
	];
}

/** La droite à la main au départ : horizontale, à la hauteur du point moyen */
export function startHandLine(scene: ScatterScene, values: DragValues): HandLine {
	const { units } = scene.drag!;
	const mean = values.ys.reduce((total, y) => total + valueOf(y), 0) / values.ys.length;
	const y = placed(mean, scene.yMin, scene.yMax, units.y);
	return { ys: [y, y] };
}

/** La poignée `index` de la droite à la main glissée à la hauteur y, aimantée, dans le cadre */
export function moveHandle(
	scene: ScatterScene,
	hand: HandLine,
	index: number,
	y: number
): HandLine {
	if (!Number.isFinite(y)) return hand;
	const ys: [string, string] = [hand.ys[0], hand.ys[1]];
	ys[index] = placed(y, scene.yMin, scene.yMax, scene.drag!.units.y);
	return { ys };
}

/** Une flèche sur une poignée : haut et bas d'un cran (dix avec Maj) ; gauche et droite rien */
export function stepHandle(
	scene: ScatterScene,
	hand: HandLine,
	index: number,
	key: DragKey,
	big = false
): HandLine {
	const dy = key === 'down' ? -1 : key === 'up' ? 1 : 0;
	if (dy === 0) return hand;
	const step = (big ? 10 : 1) * scene.drag!.units.y;
	return moveHandle(scene, hand, index, valueOf(hand.ys[index]) + dy * step);
}

/**
 * L'arrêt suivant (Tab, `step` = 1) ou précédent (Maj + Tab, −1) du clavier :
 * les points dans l'ordre, puis les deux poignées si la droite à la main est
 * là ; du dernier au premier. Une poignée sans droite à la main : le premier point.
 */
export function nextTarget(
	count: number,
	withHand: boolean,
	target: ScatterTarget,
	step: 1 | -1
): ScatterTarget {
	const stops = count + (withHand ? 2 : 0);
	if (target.kind === 'hand' && !withHand) return { kind: 'point', index: 0 };
	const at = target.kind === 'point' ? target.index : count + target.index;
	const next = (at + step + stops) % stops;
	return next < count ? { kind: 'point', index: next } : { kind: 'hand', index: next - count };
}

/** « Point 3 : (4 ; 22) » ou « Poignée 1 de ta droite : (2 ; 8) », pour le lecteur d'écran */
export function targetSpoken(
	scene: ScatterScene,
	values: DragValues,
	hand: HandLine | null,
	target: ScatterTarget
): string {
	if (target.kind === 'hand' && hand !== null) {
		const x = handAbscissas(scene)[target.index];
		return `Poignée ${target.index + 1} de ta droite : (${shown(x)} ; ${shown(hand.ys[target.index])})`;
	}
	return pointSpoken(values, target.kind === 'point' ? target.index : 0);
}

/** « Point 3 : (4 ; 22) », pour le lecteur d'écran */
export function pointSpoken(values: DragValues, index: number): string {
	return `Point ${index + 1} : (${shown(values.xs[index])} ; ${shown(values.ys[index])})`;
}

/**
 * La ligne qu'« Écrire » ajoute en bas de l'historique : `.ajustement` avec les
 * valeurs du dessin en clair (Q-L3-5), les prévisions de la ligne tapée gardées.
 */
export function writtenLine(scene: ScatterScene, values: DragValues): string {
	const { predictions } = scene.drag!;
	const list = (texts: readonly string[]) => texts.map(french).join(' ; ');
	const forecast =
		predictions.length === 0
			? ''
			: ` en ${predictions.map((p) => `${p.axis} = ${french(p.value)}`).join(' ; ')}`;
	return `.ajustement ${list(values.xs)} : ${list(values.ys)}${forecast}`;
}

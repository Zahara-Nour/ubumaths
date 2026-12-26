/**
 * Cache-cache (code `polonais-masque`) : le pack des courbes (2de). Lot 7 du journal
 * docs/archive/wip/qui-est-ce-progress.md (D45 à D49) : la courbe seule sur la carte, dans la fenêtre
 * [−4 ; 4] ; questions dans le vocabulaire mathématique ; la formule aux corrections seulement.
 *
 * Une carte est un NUMÉRO : son rang dans `CURVE_CARDS`. Chaque fonction n'est rangée qu'avec sa
 * famille et ses coefficients : toutes les réponses sont calculées exactement (le test les
 * recalcule sur un tracé point par point).
 *
 * Croissante / décroissante : au sens strict, sur tout l'ensemble de définition dans la fenêtre.
 * 1/x n'est donc ni l'une ni l'autre (elle l'est sur chaque intervalle). Pas de fonction
 * constante au catalogue : croissante ET décroissante au sens large, la question reste à trancher.
 *
 * Les questions ne nomment pas la fenêtre (D47) : le catalogue ne garde que des fonctions qui
 * répondent pareil sur [−4 ; 4] et sur tout leur ensemble de définition (0,5x + 3 est positive
 * sur [−4 ; 4], pas sur ℝ : exclue ; contrôlé par le test sur [−20 ; 20]). Limites du calcul :
 * sommet d'inverse dans ]−4 ; 4[, début de racine avant 4 (gardes du test).
 */

import { GRID_SIZE } from './pack-id.ts';

// ============================================================================
// Types
// ============================================================================

/**
 * La fonction, par famille : ax + b ; a(x − h)² + k ; a/(x − h) + k ; a√(x − h) + k ; ax³ + k ;
 * a|x − h| + k.
 */
export type Curve =
	| { family: 'affine'; a: number; b: number }
	| { family: 'square'; a: number; h: number; k: number }
	| { family: 'inverse'; a: number; h: number; k: number }
	| { family: 'sqrt'; a: number; h: number; k: number }
	| { family: 'cube'; a: number; k: number }
	| { family: 'abs'; a: number; h: number; k: number };

export interface CurveProperties {
	affine: boolean;
	/** Strictement, sur tout l'ensemble de définition dans la fenêtre. */
	increasing: boolean;
	decreasing: boolean;
	decreasingThenIncreasing: boolean;
	increasingThenDecreasing: boolean;
	/** Les x de la fenêtre où f s'annule, dans l'ordre. */
	zeros: number[];
	/** f(x) ≥ 0 partout où f est définie dans la fenêtre. */
	positive: boolean;
	/** undefined si f n'est pas définie en 0. */
	valueAtZero: number | undefined;
	/** Symétrique par rapport à l'axe des ordonnées. */
	symmetric: boolean;
	definedEverywhere: boolean;
}

export type CurveQuestion =
	| { kind: 'curve_affine' }
	| { kind: 'curve_increasing' }
	| { kind: 'curve_decreasing' }
	| { kind: 'curve_down_up' }
	| { kind: 'curve_up_down' }
	| { kind: 'curve_f0_zero' }
	| { kind: 'curve_vanishes' }
	| { kind: 'curve_positive' }
	| { kind: 'curve_f0_positive' }
	| { kind: 'curve_symmetric' }
	| { kind: 'curve_defined' };

// ============================================================================
// Constantes
// ============================================================================

/** La fenêtre : x et y de −4 à 4. */
const MIN = -4;
const MAX = 4;

/**
 * Le catalogue, coefficients simples : zéros sur les demi-unités, sommet et f(0) dans la
 * fenêtre (contrôlé par le test). Une même famille y est plusieurs fois : le tirage n'en garde
 * qu'une par grille quand elles répondent pareil à tout.
 */
// prettier-ignore
export const CURVE_CARDS: readonly Curve[] = [
	// Fonctions affines (jamais constantes)
	{ family: 'affine', a: 1, b: 0 },
	{ family: 'affine', a: -1, b: 0 },
	{ family: 'affine', a: 2, b: 0 },
	{ family: 'affine', a: 1, b: 2 },
	{ family: 'affine', a: 1, b: -2 },
	{ family: 'affine', a: -1, b: 1 },
	{ family: 'affine', a: -1, b: -3 },
	{ family: 'affine', a: 2, b: -3 },
	{ family: 'affine', a: -2, b: -2 },
	// Fonction carré, déplacée
	{ family: 'square', a: 1, h: 0, k: 0 },
	{ family: 'square', a: 1, h: 0, k: -4 },
	{ family: 'square', a: 0.5, h: 0, k: -2 },
	{ family: 'square', a: 1, h: 0, k: 1 },
	{ family: 'square', a: -1, h: 0, k: 0 },
	{ family: 'square', a: -1, h: 0, k: 4 },
	{ family: 'square', a: -1, h: 0, k: -1 },
	{ family: 'square', a: 1, h: 1, k: 0 },
	{ family: 'square', a: 1, h: -1, k: -4 },
	{ family: 'square', a: -1, h: 1, k: 1 },
	{ family: 'square', a: 1, h: 2, k: 0 },
	{ family: 'square', a: -0.5, h: 0, k: 2 },
	// Fonction inverse
	{ family: 'inverse', a: 1, h: 0, k: 0 },
	{ family: 'inverse', a: -1, h: 0, k: 0 },
	{ family: 'inverse', a: 1, h: 0, k: 1 },
	{ family: 'inverse', a: 1, h: 1, k: 0 },
	{ family: 'inverse', a: 1, h: 0, k: -2 },
	{ family: 'inverse', a: -1, h: 0, k: 1 },
	{ family: 'inverse', a: 2, h: -1, k: 0 },
	// Fonction racine carrée
	{ family: 'sqrt', a: 1, h: 0, k: 0 },
	{ family: 'sqrt', a: 1, h: 0, k: -1 },
	{ family: 'sqrt', a: -1, h: 0, k: 0 },
	{ family: 'sqrt', a: 1, h: -4, k: 0 },
	{ family: 'sqrt', a: 1, h: -4, k: -1 },
	{ family: 'sqrt', a: 1, h: 1, k: 0 },
	{ family: 'sqrt', a: -1, h: -4, k: 1 },
	// Fonction cube
	{ family: 'cube', a: 1, k: 0 },
	{ family: 'cube', a: -1, k: 0 },
	{ family: 'cube', a: 1, k: 1 },
	{ family: 'cube', a: 1, k: -1 },
	// Fonction valeur absolue
	{ family: 'abs', a: 1, h: 0, k: 0 },
	{ family: 'abs', a: 1, h: 0, k: -2 },
	{ family: 'abs', a: -1, h: 0, k: 2 },
	{ family: 'abs', a: 1, h: 1, k: 0 },
	{ family: 'abs', a: 1, h: -1, k: 1 },
	{ family: 'abs', a: -1, h: 0, k: 0 },
	{ family: 'abs', a: -1, h: 2, k: -1 }
];

/** Les questions du pack, dans l'ordre où la liste les montre (D47). */
export const CURVE_QUESTIONS: readonly CurveQuestion[] = [
	{ kind: 'curve_affine' },
	{ kind: 'curve_increasing' },
	{ kind: 'curve_decreasing' },
	{ kind: 'curve_down_up' },
	{ kind: 'curve_up_down' },
	{ kind: 'curve_f0_zero' },
	{ kind: 'curve_vanishes' },
	{ kind: 'curve_positive' },
	{ kind: 'curve_f0_positive' },
	{ kind: 'curve_symmetric' },
	{ kind: 'curve_defined' }
];

const WINDOW = `[${num(MIN)} ; ${num(MAX)}]`;

// ============================================================================
// Fonctions
// ============================================================================

/** Arrondi au milliardième : 2,0000000001 redevient 2. */
function clean(n: number): number {
	const r = Math.round(n * 1e9) / 1e9;
	return Object.is(r, -0) ? 0 : r;
}

/** Un nombre écrit à la française : virgule, moins typographique. */
function num(n: number): string {
	const r = clean(n);
	const digits = String(Math.abs(r)).replace('.', ',');
	return r < 0 ? `−${digits}` : digits;
}

/** f(x), ou NaN hors de l'ensemble de définition. */
export function evaluateCurve(curve: Curve, x: number): number {
	switch (curve.family) {
		case 'affine':
			return curve.a * x + curve.b;
		case 'square':
			return curve.a * (x - curve.h) ** 2 + curve.k;
		case 'inverse':
			return x === curve.h ? Number.NaN : curve.a / (x - curve.h) + curve.k;
		case 'sqrt':
			return x < curve.h ? Number.NaN : curve.a * Math.sqrt(x - curve.h) + curve.k;
		case 'cube':
			return curve.a * x ** 3 + curve.k;
		case 'abs':
			return curve.a * Math.abs(x - curve.h) + curve.k;
	}
}

function isDefinedAt(curve: Curve, x: number): boolean {
	return !Number.isNaN(evaluateCurve(curve, x));
}

/** Le début de l'ensemble de définition dans la fenêtre (l'inverse a un trou, pas de début). */
function domainStart(curve: Curve): number {
	return curve.family === 'sqrt' ? Math.max(curve.h, MIN) : MIN;
}

function domainText(curve: Curve): string {
	if (curve.family === 'inverse')
		return `[${num(MIN)} ; ${num(curve.h)}[ ∪ ]${num(curve.h)} ; ${num(MAX)}]`;
	return `[${num(domainStart(curve))} ; ${num(MAX)}]`;
}

/** Les solutions de f(x) = 0 dans la fenêtre. */
function zerosOf(curve: Curve): number[] {
	const candidates: number[] = [];
	switch (curve.family) {
		case 'affine':
			candidates.push(-curve.b / curve.a);
			break;
		case 'cube':
			candidates.push(Math.cbrt(-curve.k / curve.a));
			break;
		case 'square':
		case 'abs': {
			const r = -curve.k / curve.a;
			if (r >= 0) {
				const d = curve.family === 'square' ? Math.sqrt(r) : r;
				candidates.push(curve.h - d, curve.h + d);
			}
			break;
		}
		case 'inverse':
			if (curve.k !== 0) candidates.push(curve.h - curve.a / curve.k);
			break;
		case 'sqrt': {
			const r = -curve.k / curve.a;
			if (r >= 0) candidates.push(curve.h + r * r);
			break;
		}
	}
	const zeros = candidates.map(clean).filter((x) => x >= MIN && x <= MAX && isDefinedAt(curve, x));
	return [...new Set(zeros)].sort((a, b) => a - b);
}

/** Le sommet (carré, valeur absolue) s'il est à l'intérieur de la fenêtre. */
function innerVertex(curve: Curve): number | undefined {
	if (curve.family !== 'square' && curve.family !== 'abs') return undefined;
	return curve.h > MIN && curve.h < MAX ? curve.h : undefined;
}

export function curveProperties(curve: Curve): CurveProperties {
	const vertex = innerVertex(curve);
	const monotone =
		curve.family === 'affine' ||
		curve.family === 'cube' ||
		curve.family === 'sqrt' ||
		((curve.family === 'square' || curve.family === 'abs') && vertex === undefined);
	// Carré ou valeur absolue au sommet hors fenêtre : le sens dépend du côté
	const rising =
		curve.family === 'square' || curve.family === 'abs'
			? curve.a * ((MIN + MAX) / 2 - curve.h) > 0
			: curve.a > 0;
	const turns = vertex !== undefined;
	// Le minimum : aux bords de l'ensemble de définition, ou au sommet ; l'inverse descend à −∞
	const candidates = [domainStart(curve), MAX, ...(vertex === undefined ? [] : [vertex])];
	const positive =
		curve.family !== 'inverse' && candidates.every((x) => evaluateCurve(curve, x) >= -1e-12);
	const f0 = evaluateCurve(curve, 0);
	return {
		affine: curve.family === 'affine',
		increasing: monotone && rising,
		decreasing: monotone && !rising,
		decreasingThenIncreasing: turns && curve.a > 0,
		increasingThenDecreasing: turns && curve.a < 0,
		zeros: zerosOf(curve),
		positive,
		valueAtZero: Number.isNaN(f0) ? undefined : clean(f0),
		symmetric: (curve.family === 'square' || curve.family === 'abs') && curve.h === 0,
		definedEverywhere: curve.family !== 'inverse' && !(curve.family === 'sqrt' && curve.h > MIN)
	};
}

/** Les propriétés de chaque carte, calculées une fois. */
const PROPERTIES: readonly CurveProperties[] = CURVE_CARDS.map(curveProperties);

export function isCurveCard(card: number): boolean {
	return Number.isInteger(card) && card >= 0 && card < CURVE_CARDS.length;
}

export function curveOf(card: number): Curve {
	if (!isCurveCard(card)) throw new Error(`Carte inconnue du pack des courbes : ${card}`);
	return CURVE_CARDS[card];
}

export function curvePropertiesOf(card: number): CurveProperties {
	curveOf(card);
	return PROPERTIES[card];
}

/** a devant une expression : « x² », « −x² », « 0,5x² ». */
function times(a: number, body: string): string {
	if (a === 1) return body;
	if (a === -1) return `−${body}`;
	return `${num(a)}${body}`;
}

/** « x », « x − 1 », « x + 4 ». */
function shifted(h: number): string {
	if (h === 0) return 'x';
	return h > 0 ? `x − ${num(h)}` : `x + ${num(-h)}`;
}

/** « », « + 2 », « − 3 ». */
function plus(k: number): string {
	if (k === 0) return '';
	return k > 0 ? ` + ${num(k)}` : ` − ${num(-k)}`;
}

/** La formule de f(x), sans « f(x) = » : « x² − 4 », « 1/(x − 1) », « −|x − 2| − 1 ». */
export function formulaText(curve: Curve): string {
	switch (curve.family) {
		case 'affine':
			return `${times(curve.a, 'x')}${plus(curve.b)}`;
		case 'square':
			return `${times(curve.a, curve.h === 0 ? 'x²' : `(${shifted(curve.h)})²`)}${plus(curve.k)}`;
		case 'inverse': {
			const denominator = curve.h === 0 ? 'x' : `(${shifted(curve.h)})`;
			return `${num(curve.a)}/${denominator}${plus(curve.k)}`;
		}
		case 'sqrt':
			return `${times(curve.a, curve.h === 0 ? '√x' : `√(${shifted(curve.h)})`)}${plus(curve.k)}`;
		case 'cube':
			return `${times(curve.a, 'x³')}${plus(curve.k)}`;
		case 'abs':
			return `${times(curve.a, `|${shifted(curve.h)}|`)}${plus(curve.k)}`;
	}
}

/** La carte nommée : « la fonction x ↦ x² − 4 ». */
export function curveLabel(card: number): string {
	return `la fonction x ↦ ${formulaText(curveOf(card))}`;
}

export function isCurveQuestion(question: { kind: string }): question is CurveQuestion {
	return question.kind.startsWith('curve_');
}

export function answerCurveQuestion(card: number, question: CurveQuestion): boolean {
	const p = curvePropertiesOf(card);
	switch (question.kind) {
		case 'curve_affine':
			return p.affine;
		case 'curve_increasing':
			return p.increasing;
		case 'curve_decreasing':
			return p.decreasing;
		case 'curve_down_up':
			return p.decreasingThenIncreasing;
		case 'curve_up_down':
			return p.increasingThenDecreasing;
		case 'curve_f0_zero':
			return p.valueAtZero === 0;
		case 'curve_vanishes':
			return p.zeros.length > 0;
		case 'curve_positive':
			return p.positive;
		case 'curve_f0_positive':
			return p.valueAtZero !== undefined && p.valueAtZero > 0;
		case 'curve_symmetric':
			return p.symmetric;
		case 'curve_defined':
			return p.definedEverywhere;
	}
}

export function curveQuestionText(question: CurveQuestion): string {
	switch (question.kind) {
		case 'curve_affine':
			return 'Ta fonction est-elle affine ?';
		case 'curve_increasing':
			return 'Est-elle croissante ?';
		case 'curve_decreasing':
			return 'Est-elle décroissante ?';
		case 'curve_down_up':
			return 'Est-elle décroissante, puis croissante ?';
		case 'curve_up_down':
			return 'Est-elle croissante, puis décroissante ?';
		case 'curve_f0_zero':
			return 'A-t-on f(0) = 0 ?';
		case 'curve_vanishes':
			return 'Ta fonction s’annule-t-elle ?';
		case 'curve_positive':
			return 'Est-elle positive ?';
		case 'curve_f0_positive':
			return 'f(0) est-il strictement positif ?';
		case 'curve_symmetric':
			return 'Sa courbe est-elle symétrique par rapport à l’axe des ordonnées ?';
		case 'curve_defined':
			return `Est-elle définie sur tout ${WINDOW} ?`;
	}
}

/** Un nombre lisible d'un coup d'œil : au plus deux décimales. */
function isReadable(n: number): boolean {
	return Number.isFinite(n) && Number.isInteger(clean(n * 100));
}

/** « f(1) = 3 », ou « f(1) n’existe pas ». */
function valueText(curve: Curve, x: number): string {
	const y = evaluateCurve(curve, x);
	return Number.isNaN(y) ? `f(${num(x)}) n’existe pas` : `f(${num(x)}) = ${num(y)}`;
}

/**
 * Le sens de variation, en une phrase. Pour une inverse, le contre-exemple ne vient qu'à la
 * question qui demande le sens qu'elle a sur chaque intervalle (« décroissante ? » pour 1/x).
 */
function variationsText(curve: Curve, p: CurveProperties, asked: CurveQuestion['kind']): string {
	if (p.increasing) return `f est croissante sur ${domainText(curve)}`;
	if (p.decreasing) return `f est décroissante sur ${domainText(curve)}`;
	if (curve.family === 'inverse') {
		const [left, right] = [curve.h - 1, curve.h + 1];
		const sense = curve.a > 0 ? 'décroissante' : 'croissante';
		const order = curve.a > 0 ? '<' : '>';
		const pieces = `f est ${sense} sur [${num(MIN)} ; ${num(curve.h)}[ et sur ]${num(curve.h)} ; ${num(MAX)}]`;
		const askedSense = asked === 'curve_decreasing' ? 'décroissante' : 'croissante';
		const counterExample = asked === 'curve_decreasing' || asked === 'curve_increasing';
		if (!counterExample || askedSense !== sense) return pieces;
		return (
			`${pieces}, ` +
			`mais pas sur ${domainText(curve)} : ${num(left)} < ${num(right)} et ` +
			`f(${num(left)}) ${order} f(${num(right)})`
		);
	}
	const h = innerVertex(curve) ?? 0;
	const [first, second] = p.decreasingThenIncreasing
		? ['décroissante', 'croissante']
		: ['croissante', 'décroissante'];
	return `f est ${first} sur [${num(MIN)} ; ${num(h)}], puis ${second} sur [${num(h)} ; ${num(MAX)}]`;
}

/** Les points où chercher un exemple : 0, les entiers (1, −1, 2, −2…), puis les demi-unités. */
function pointsFromZero(): number[] {
	const points = [0];
	for (let i = 1; i <= MAX; i++) points.push(i, -i);
	for (let i = 1; i <= 2 * MAX; i += 2) points.push(i / 2, -i / 2);
	return points;
}

function notPositiveText(curve: Curve): string {
	const x = pointsFromZero().find((t) => {
		const y = evaluateCurve(curve, t);
		return y < 0 && isReadable(y);
	});
	if (x === undefined) return 'f prend des valeurs strictement négatives';
	return `f n’est pas positive : ${valueText(curve, x)}`;
}

function notSymmetricText(curve: Curve): string {
	const base = 'la courbe n’est pas symétrique par rapport à l’axe des ordonnées';
	const readable = (y: number) => Number.isNaN(y) || isReadable(y);
	const differ = (a: number, b: number) =>
		Number.isNaN(a) !== Number.isNaN(b) || Math.abs(a - b) > 1e-9;
	const positives = pointsFromZero().filter((t) => t > 0);
	// D'abord deux valeurs lisibles ; sinon une seule, et « ≠ » pour l'autre
	const both = positives.find((t) => {
		const [a, b] = [evaluateCurve(curve, -t), evaluateCurve(curve, t)];
		return differ(a, b) && readable(a) && readable(b);
	});
	if (both !== undefined)
		return `${base} : ${valueText(curve, -both)} et ${valueText(curve, both)}`;
	for (const t of positives) {
		const [a, b] = [evaluateCurve(curve, -t), evaluateCurve(curve, t)];
		if (!differ(a, b)) continue;
		if (isReadable(a)) return `${base} : f(${num(-t)}) = ${num(a)} mais f(${num(t)}) ≠ ${num(a)}`;
		if (isReadable(b)) return `${base} : f(${num(t)}) = ${num(b)} mais f(${num(-t)}) ≠ ${num(b)}`;
	}
	return base;
}

function zerosText(zeros: readonly number[]): string {
	return zeros.map((x) => `en ${num(x)}`).join(' et ');
}

/** Ce qui est vrai pour la carte, en clair : « pour f(x) = x² − 4, f(0) = −4 ». */
export function curveQuestionFact(card: number, question: CurveQuestion): string {
	const curve = curveOf(card);
	const p = curvePropertiesOf(card);
	const subject = `pour f(x) = ${formulaText(curve)}, `;
	switch (question.kind) {
		case 'curve_affine':
			return (
				subject +
				(p.affine
					? 'f est affine : sa courbe est une droite'
					: 'f n’est pas affine : sa courbe n’est pas une droite')
			);
		case 'curve_increasing':
		case 'curve_decreasing':
		case 'curve_down_up':
		case 'curve_up_down':
			return subject + variationsText(curve, p, question.kind);
		case 'curve_f0_zero':
		case 'curve_f0_positive':
			return (
				subject +
				(p.valueAtZero === undefined
					? 'f(0) n’existe pas : f n’est pas définie en 0'
					: `f(0) = ${num(p.valueAtZero)}`)
			);
		case 'curve_vanishes':
			return (
				subject + (p.zeros.length > 0 ? `f s’annule ${zerosText(p.zeros)}` : 'f ne s’annule jamais')
			);
		case 'curve_positive':
			return (
				subject +
				(p.positive ? `f(x) ≥ 0 pour tout x de ${domainText(curve)}` : notPositiveText(curve))
			);
		case 'curve_symmetric':
			return (
				subject +
				(p.symmetric
					? 'la courbe est symétrique par rapport à l’axe des ordonnées : f(−x) = f(x)'
					: notSymmetricText(curve))
			);
		case 'curve_defined':
			if (p.definedEverywhere) return `${subject}f est définie sur tout ${WINDOW}`;
			if (curve.family === 'inverse') return `${subject}f n’est pas définie en ${num(curve.h)}`;
			return `${subject}f est définie sur ${domainText(curve)} seulement`;
	}
}

export function curveQuestionKey(question: CurveQuestion): string {
	return question.kind;
}

/** Les réponses d'une carte à toutes les questions : deux cartes de même signature sont inséparables. */
export function curveSignature(card: number): string {
	return CURVE_QUESTIONS.map((q) => (answerCurveQuestion(card, q) ? '1' : '0')).join('');
}

/**
 * 24 cartes, dans l'ordre du catalogue (droites d'abord). Jamais deux cartes qu'aucune question
 * ne départage : on peut toujours finir par une question.
 */
export function drawCurveGrid(rng: () => number): number[] {
	const pool = CURVE_CARDS.map((_, i) => i);
	const chosen: number[] = [];
	const signatures = new Set<string>();
	for (let i = 0; i < pool.length && chosen.length < GRID_SIZE; i++) {
		const j = i + Math.floor(rng() * (pool.length - i));
		[pool[i], pool[j]] = [pool[j], pool[i]];
		const sig = curveSignature(pool[i]);
		if (signatures.has(sig)) continue;
		chosen.push(pool[i]);
		signatures.add(sig);
	}
	if (chosen.length < GRID_SIZE)
		throw new Error('Pas assez de courbes séparables pour une grille.');
	return chosen.sort((a, b) => a - b);
}

/**
 * Statistiques — queues, encadrements et quantiles des lois en flottants
 * (chantier lois-post-bac, PR L1a ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md`
 * § 2 et 3)
 *
 * Une loi y est décrite par ses deux queues en un point (`TailPair` :
 * P(X ⩽ x) et P(X > x), chacune calculée sans passer par « 1 − l'autre » quand
 * elle est petite). Ce module en tire :
 * - P(a ⩽ X ⩽ b), par la différence qui ne perd rien (deux queues du même côté) ;
 * - les quantiles : `lower` → x tel que P(X ⩽ x) = p ; `upper` → x tel que
 *   P(X > x) = p. Lois discrètes : le plus petit k tel que P(X ⩽ k) ⩾ p, ou tel
 *   que P(X > k) ⩽ p (la règle de `seuil:` et de l'algorithme de seuil).
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/tails
 */

import type { TailPair } from './special-functions';

export type { TailPair } from './special-functions';

// =============================================================================
// Types
// =============================================================================

/** `lower` : P(X ⩽ x) = p ; `upper` : P(X > x) = p */
export type Tail = 'lower' | 'upper';

/** Une loi à densité, telle que l'inversion la lit */
export interface ContinuousLaw {
	readonly tails: (x: number) => TailPair;
	readonly density: (x: number) => number;
	/** Support [low ; high], bornes infinies permises */
	readonly low: number;
	readonly high: number;
	/** Point de départ de la recherche (approximation du quantile) */
	readonly guess: number;
}

// =============================================================================
// Constantes
// =============================================================================

const MAX_STEPS = 400;

/**
 * Écart toléré entre ln(queue au quantile rendu) et ln p : au-delà, le vrai
 * quantile n'est pas un flottant (sous 5 × 10⁻³²⁴ ou au-delà de 1,8 × 10³⁰⁸)
 * et la recherche s'est arrêtée au bord des flottants.
 */
const OUT_OF_RANGE_LOG_GAP = 1e-6;

/** ln du plus grand flottant et du plus petit sous-normal : la recherche sur ln x reste dedans */
const LOG_MAX_FLOAT = Math.log(Number.MAX_VALUE);
const LOG_MIN_FLOAT = Math.log(Number.MIN_VALUE);

// =============================================================================
// Fonctions
// =============================================================================

/** Refuse une probabilité hors de ]0 ; 1[ (les appelants l'ont déjà dit à l'élève) */
export function checkProbability(p: number): void {
	if (!(p > 0 && p < 1)) {
		throw new RangeError(`probabilité strictement entre 0 et 1 attendue : ${p}`);
	}
}

/**
 * P(a ⩽ X ⩽ b) d'après `belowA` = queues en a⁻ (P(X < a), P(X ⩾ a)) et
 * `atB` = queues en b : la différence de deux queues du même côté quand les
 * deux bornes sont dans la même moitié de la loi, sinon 1 moins les deux queues.
 */
export function betweenTails(belowA: TailPair, atB: TailPair): number {
	let value: number;
	if (belowA.lower > 0.5) value = belowA.upper - atB.upper;
	else if (atB.upper > 0.5) value = atB.lower - belowA.lower;
	else value = 1 - belowA.lower - atB.upper;
	return Math.max(0, value);
}

/**
 * Le quantile d'une loi à densité : Newton sur ln(queue) − ln p (bonne
 * convergence jusque dans les queues extrêmes, p = 10⁻³⁰⁰), gardé dans un
 * encadrement qui se resserre ; dichotomie quand le pas de Newton en sort.
 *
 * - p > ½ : la question est posée par l'autre queue, avec 1 − p (exact en
 *   flottants pour p ⩾ ½) : la queue petite garde tous ses chiffres, la grande
 *   (1 − petite) en perdrait jusqu'à 7 pour p = 1 − 10⁻¹⁴.
 * - Quantile hors des flottants : 0 (support [0 ; +∞[) ou ±∞, du côté que dit
 *   le signe de h au point d'arrêt, jamais une valeur fausse sans signal ;
 *   l'appelant dit « < 10⁻³⁰⁰ » ou « > 10³⁰⁰ ». Le côté ne se déduit PAS de
 *   la queue : la médiane elle-même peut être hors des flottants (revue L4a,
 *   Bêta(5·10⁵ ; 5·10⁻⁴), F(10⁶ ; 10⁻³)).
 */
export function continuousQuantile(law: ContinuousLaw, tail: Tail, p: number): number {
	checkProbability(p);
	if (p > 0.5) return continuousQuantile(law, tail === 'lower' ? 'upper' : 'lower', 1 - p);
	// Support [0 ; +∞[ : recherche sur u = ln x, où une queue près de 0 (χ²,
	// P(K ⩽ x) ≈ c·x^(ν/2)) devient presque affine : Newton y converge en
	// quelques pas, là où la dichotomie mettrait des centaines de pas jusqu'à 10⁻³⁰⁰
	if (law.low === 0 && law.high === Infinity) {
		const logLaw: ContinuousLaw = {
			tails: (u) => law.tails(Math.exp(u)),
			density: (u) => law.density(Math.exp(u)) * Math.exp(u),
			// Bornée aux flottants : au bord, t = eᵘ reste fini et h y garde son vrai signe
			low: LOG_MIN_FLOAT,
			high: LOG_MAX_FLOAT,
			guess: Math.log(law.guess)
		};
		return Math.exp(continuousQuantile(logLaw, tail, p));
	}
	const target = Math.log(p);
	// h croissante en x : < 0 sous le quantile, > 0 au-dessus
	const h = (x: number): number => {
		const pair = law.tails(x);
		const gap = Math.log(tail === 'lower' ? pair.lower : pair.upper) - target;
		return tail === 'lower' ? gap : -gap;
	};
	const x = searchQuantile(law, tail, h);
	const gap = h(x);
	if (Math.abs(gap) <= OUT_OF_RANGE_LOG_GAP) return x;
	// Arrêt au bord des flottants : le vrai quantile est au-delà.
	// - La queue y est une vraie probabilité (> 0) : du côté où h s'annule (h
	//   croissante : négative en x, le quantile est au-dessus). Cas d'une médiane
	//   hors des flottants (Bêta(5·10⁵ ; 5·10⁻⁴) : 1, F(10⁶ ; 10⁻³) : +∞).
	// - Elle y est nulle (sous-dépassement, ou x infini) : la recherche a filé au
	//   bout de sa propre queue, le quantile est de ce côté (p ⩽ ½ ici : un
	//   quantile `lower` est sous la médiane ; χ²(1) à 10⁻²⁰⁰ : 0).
	const pair = law.tails(x);
	const probability = tail === 'lower' ? pair.lower : pair.upper;
	if (probability > 0 && Number.isFinite(gap)) return gap < 0 ? Infinity : -Infinity;
	return tail === 'lower' ? -Infinity : Infinity;
}

/** Recherche de x tel que h(x) = 0 (h croissante), Newton gardé par un encadrement */
function searchQuantile(law: ContinuousLaw, tail: Tail, h: (x: number) => number): number {
	// Encadrement [low ; high] : élargi depuis l'approximation sur un support infini
	let low = law.low;
	let high = law.high;
	let x = Math.min(Math.max(law.guess, law.low), law.high);
	let value = h(x);
	if (value === 0) return x;
	if (value < 0) low = x;
	else high = x;
	let step = Math.max(1, Math.abs(x));
	while (!Number.isFinite(low) && value > 0) {
		x -= step;
		step *= 2;
		value = h(x);
		if (value <= 0) low = x;
		else high = x;
	}
	while (!Number.isFinite(high) && value < 0) {
		x += step;
		step *= 2;
		value = h(x);
		if (value >= 0) high = x;
		else low = x;
	}
	if (value === 0) return x;
	for (let i = 0; i < MAX_STEPS; i++) {
		// Pas de Newton : h'(x) = f(x)/queue(x)
		const pair = law.tails(x);
		const probability = tail === 'lower' ? pair.lower : pair.upper;
		const slope = law.density(x) / probability;
		let next = x - value / slope;
		if (!(next > low && next < high)) next = low + (high - low) / 2;
		if (next === x || next === low || next === high) return x;
		x = next;
		value = h(x);
		if (value === 0) return x;
		if (value < 0) low = x;
		else high = x;
		if (high - low <= 4e-16 * Math.max(Math.abs(low), Math.abs(high))) return x;
	}
	return x;
}

/**
 * Le plus petit entier k ⩾ `from` qui vérifie `holds` (croissante : fausse puis
 * vraie), cherché autour de `guess` : pas doublés jusqu'à l'encadrer, puis
 * dichotomie. `to` : le plus grand k possible (support fini) ou l'infini.
 */
export function smallestInteger(
	holds: (k: number) => boolean,
	guess: number,
	from: number,
	to: number
): number {
	let k = Math.min(Math.max(Math.round(guess), from), to);
	let low: number;
	let high: number;
	let step = 1;
	if (holds(k)) {
		high = k;
		low = k - step;
		while (low >= from && holds(low)) {
			high = low;
			step *= 2;
			low = high - step;
		}
		if (low < from) {
			if (holds(from)) return from;
			low = from;
		}
	} else {
		low = k;
		high = k + step;
		while (high <= to && !holds(high)) {
			low = high;
			step *= 2;
			high = low + step;
		}
		if (high > to) high = to;
	}
	// holds(low) faux, holds(high) vrai
	while (high - low > 1) {
		k = Math.floor((low + high) / 2);
		if (holds(k)) high = k;
		else low = k;
	}
	return high;
}

/**
 * Le quantile d'une loi discrète à valeurs entières : le plus petit k tel que
 * P(X ⩽ k) ⩾ p (`lower`) ou P(X > k) ⩽ p (`upper`).
 */
export function discreteQuantile(
	tailsAt: (k: number) => TailPair,
	tail: Tail,
	p: number,
	guess: number,
	from: number,
	to: number
): number {
	checkProbability(p);
	const holds =
		tail === 'lower' ? (k: number) => tailsAt(k).lower >= p : (k: number) => tailsAt(k).upper <= p;
	return smallestInteger(holds, guess, from, to);
}

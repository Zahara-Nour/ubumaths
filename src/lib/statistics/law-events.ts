/**
 * Statistiques — la probabilité d'un événement d'une loi calculée en flottants
 * ET celle de l'événement contraire (chantier lois-post-bac, PR L1b ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 3, Q-L1-4)
 *
 * Chaque probabilité se calcule par ses queues (`TailPair`) : P(X ⩽ 8) et
 * P(X > 8) pour N(0 ; 1) gardent chacune leurs chiffres, et l'affichage
 * (`probability-text`) dit « ≈ 1 (l’événement contraire a une probabilité
 * ≈ 6,2 × 10⁻¹⁶) » sans soustraction qui perdrait la petite.
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/law-events
 */

import type { FloatProbability } from './probability-text';
import { betweenTails, type TailPair } from './tails';

// =============================================================================
// Types
// =============================================================================

/**
 * Une loi vue par ses queues : `tails(x)` = (P(X ⩽ x), P(X > x)). Loi discrète :
 * valeurs entières de `support.low` à `support.high` (infini possible), bornes
 * des événements entières et incluses. Loi à densité : bornes réelles.
 */
export interface TailLaw {
	readonly tails: (x: number) => TailPair;
	readonly support: { readonly low: number; readonly high: number };
	readonly discrete: boolean;
}

/** Un intervalle d'événement ; `null` : pas de borne de ce côté */
export interface EventBounds {
	readonly low: number | null;
	readonly high: number | null;
}

/** Une probabilité demandée : P(A), P(A | B), ou le contraire de A (`P(|X − m| > a)`) */
export interface LawEvent extends EventBounds {
	readonly condition?: EventBounds;
	readonly complement?: boolean;
}

/** Une probabilité, son contraire, et si chacun rencontre le support */
interface Piece {
	readonly value: number;
	readonly possible: boolean;
}

// =============================================================================
// Constantes
// =============================================================================

/** En deçà, P(B) n'a plus assez de chiffres pour diviser (flottants dénormalisés) */
const CONDITION_FLOOR = 1e-300;

// =============================================================================
// Fonctions
// =============================================================================

/** Les bornes effectives [low ; high] d'un intervalle, dans le support */
function clamp(law: TailLaw, bounds: EventBounds): { low: number; high: number } {
	return {
		low: Math.max(bounds.low ?? -Infinity, law.support.low),
		high: Math.min(bounds.high ?? Infinity, law.support.high)
	};
}

/** L'intervalle rencontre-t-il le support (une valeur entière, ou une longueur non nulle) ? */
function meets(law: TailLaw, { low, high }: { low: number; high: number }): boolean {
	if (law.discrete) return Math.ceil(low) <= Math.floor(high);
	return low < high;
}

/** P(low ⩽ X ⩽ high), bornes déjà dans le support */
function inside(law: TailLaw, { low, high }: { low: number; high: number }): Piece {
	if (!meets(law, { low, high })) return { value: 0, possible: false };
	const from = law.discrete ? Math.ceil(low) : low;
	const to = law.discrete ? Math.floor(high) : high;
	const startsAtSupport = from <= law.support.low;
	const endsAtSupport = to >= law.support.high;
	if (startsAtSupport && endsAtSupport) return { value: 1, possible: true };
	// En deçà de `from` : P(X < from), soit P(X ⩽ from − 1) pour une loi discrète
	const below = law.tails(law.discrete ? from - 1 : from);
	if (startsAtSupport) return { value: law.tails(to).lower, possible: true };
	if (endsAtSupport) return { value: below.upper, possible: true };
	return { value: betweenTails(below, law.tails(to)), possible: true };
}

/** P(X ∈ [low ; high]) et P(X ∉ [low ; high]), chacune par ses queues */
function withContrary(law: TailLaw, bounds: EventBounds): FloatProbability {
	const clamped = clamp(law, bounds);
	const event = inside(law, clamped);
	// Le contraire : ce qui reste du support de part et d'autre
	const left = inside(law, {
		low: law.support.low,
		high: law.discrete ? Math.ceil(clamped.low) - 1 : clamped.low
	});
	const right = inside(law, {
		low: law.discrete ? Math.floor(clamped.high) + 1 : clamped.high,
		high: law.support.high
	});
	const contraryPossible =
		(clamped.low > law.support.low && left.possible) ||
		(clamped.high < law.support.high && right.possible) ||
		!event.possible;
	return {
		value: event.value,
		complement: !event.possible
			? 1
			: (clamped.low > law.support.low ? left.value : 0) +
				(clamped.high < law.support.high ? right.value : 0),
		possible: event.possible,
		complementPossible: contraryPossible
	};
}

/** L'intersection de deux intervalles */
function intersect(a: EventBounds, b: EventBounds): EventBounds {
	const low = a.low === null ? b.low : b.low === null ? a.low : Math.max(a.low, b.low);
	const high = a.high === null ? b.high : b.high === null ? a.high : Math.min(a.high, b.high);
	return { low, high };
}

/**
 * La probabilité d'un événement et celle de son contraire. P(A | B) =
 * P(A ∩ B) / P(B), le contraire P(B \ A) / P(B) (le parseur a refusé P(B) = 0) ;
 * `complement` : les deux échangées.
 */
export function eventProbability(law: TailLaw, event: LawEvent): FloatProbability {
	let result: FloatProbability;
	if (event.condition === undefined) {
		result = withContrary(law, event);
	} else {
		const given = withContrary(law, event.condition).value;
		const both = withContrary(law, intersect(event, event.condition));
		// B \ A : B privé de A, de part et d'autre de A
		const outside = (bounds: EventBounds) => withContrary(law, intersect(bounds, event.condition!));
		const shift = law.discrete ? 1 : 0;
		const before = event.low === null ? null : outside({ low: null, high: event.low - shift });
		const after = event.high === null ? null : outside({ low: event.high + shift, high: null });
		const rest = (before?.possible ? before.value : 0) + (after?.possible ? after.value : 0);
		result = {
			value: given > 0 ? both.value / given : 0,
			complement: given > 0 ? rest / given : 0,
			possible: both.possible,
			complementPossible: (before?.possible ?? false) || (after?.possible ?? false),
			// P(B) possible mais sous les flottants : le quotient serait faux, pas petit
			...(given < CONDITION_FLOOR && { conditionTooSmall: true })
		};
	}
	if (event.complement !== true) return result;
	return {
		...result,
		value: result.complement,
		complement: result.value,
		possible: result.complementPossible,
		complementPossible: result.possible
	};
}

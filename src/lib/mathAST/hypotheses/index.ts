/**
 * Préciser le domaine : `avec CONDITION`, `dans ENSEMBLE`
 * (chantier tidy-conditions, § 3, décisions de David du 2026-10-26 ; descendu
 * de l'Atelier le 2026-11-29, chantier `registre-reference`, étape H : le
 * registre des commandes lit l'hypothèse, l'Atelier appelle ce module)
 *
 * Sur une expression tapée et sur `.simplifier`, `.factoriser`, `.développer` :
 * `x/x avec x ≠ 0` → `1` ; `.simplifier ln(x) − ln(x) dans ]0;+∞[ ∩ ]-∞;5]`
 * → `0`. La simplification a lieu si l'hypothèse GARANTIT chaque condition
 * du bouton de la ligne (« Simplifier pour x ≠ 0 ») ; sinon la ligne garde
 * l'écriture et dit ce qui n'est pas garanti.
 *
 * `avec` lit les conditions de `parseStudentDomain` (`x > 0`,
 * `x ≠ 0 et x ≠ 1`, `x < 0 ou x > 2`, `0 < x ≤ 5`), une lettre par condition
 * (`x > 0 et y ≠ 0`) ; `dans`, un ensemble (intervalles, `ℝ \ {0}`, `∪`,
 * `∩`), pour une seule lettre.
 *
 * Une réécriture qui RÉTRÉCIT le domaine (`ln(x²) → 2 ln x`) a son bouton
 * (« Simplifier pour x > 0 », § 4.2) : `avec x > 0` la fait.
 *
 * @module mathAST/hypotheses
 */

import type { MathNode } from '../types';
import type { Domain } from '../domain/types';
import {
	avoidsPeriodicPoints,
	conditionSet,
	describeConditions,
	isIncluded,
	type TidyCondition
} from '../tidy';
import { parseStudentDomain } from '../domain/validation/parse-student-domain';
import { intersect, isEmpty } from '../domain/algebra';
import { computeDomain } from '../domain/compute';
import { formatInterval } from '../domain/format';
import { toCustom } from '../custom-generator';
import { getVariables } from '../eval/substitute';
import type { UnderCondition } from '../pedagogical-simplify/under-condition';

// =============================================================================
// Types
// =============================================================================

/** Une ligne coupée à son mot-clé : l'expression, puis l'hypothèse telle qu'écrite. */
export interface HypothesisSplit {
	readonly expression: string;
	readonly keyword: 'avec' | 'dans';
	readonly written: string;
}

/** L'ensemble que l'hypothèse donne à chaque lettre. */
export type Hypotheses = ReadonlyMap<string, Domain>;

export type HypothesesReading =
	| { readonly ok: true; readonly hypotheses: Hypotheses }
	| { readonly ok: false; readonly message: string };

/**
 * Ce que l'hypothèse fait d'une ligne : la simplification sous condition a
 * lieu (`applied`), ou la ligne garde l'écriture et dit pourquoi.
 */
export type HypothesisVerdict =
	| { readonly kind: 'applied'; readonly under: UnderCondition }
	/** Rien à simplifier sous condition : l'hypothèse ne sert pas */
	| { readonly kind: 'useless'; readonly note: string }
	/** L'expression n'existe nulle part sous l'hypothèse */
	| { readonly kind: 'undefined'; readonly note: string }
	/** Une condition de la simplification n'est pas garantie */
	| { readonly kind: 'insufficient'; readonly note: string };

// =============================================================================
// Constantes
// =============================================================================

/**
 * Le premier `avec` ou `dans`, mot entier, après l'expression ; en fin de
 * ligne aussi (`x/x avec` : il manque la suite, on le dit — le mot était lu
 * comme les lettres a, v, e, c).
 */
const KEYWORD = /\s(avec|dans)(?:\s|$)/i;

/**
 * Une lettre de condition : `x`, `y`, pas les mots `et` / `ou`, ni `e`, la
 * constante d'Euler (`avec x ≥ e`, § 5).
 */
const LETTER = /(?<![A-Za-z])[A-Za-df-z](?![A-Za-z])/g;

const AVEC_EXAMPLE = 'avec x > 0, avec x ≠ 0 et x ≠ 1, avec 0 < x ≤ 5';
const DANS_EXAMPLE = 'dans ]0;+∞[, dans ℝ \\ {0}, dans ]0;+∞[ ∩ ]-∞;5]';

// =============================================================================
// Fonctions
// =============================================================================

/** `x/x avec x ≠ 0` → `x/x`, `avec`, `x ≠ 0` ; `null` sans mot-clé. */
export function splitHypotheses(text: string): HypothesisSplit | null {
	const match = KEYWORD.exec(text);
	if (match === null) return null;
	const expression = text.slice(0, match.index).trim();
	const written = text.slice(match.index + match[0].length).trim();
	if (expression === '') return null;
	return { expression, keyword: match[1].toLowerCase() as 'avec' | 'dans', written };
}

/**
 * Lire l'hypothèse. `letters` : les lettres de l'expression, pour `dans`, qui
 * ne vaut que pour une seule.
 */
export function readHypotheses(
	split: HypothesisSplit,
	letters: ReadonlySet<string>
): HypothesesReading {
	const { keyword, written } = split;
	if (written === '') return { ok: false, message: `Il manque ce qui suit « ${keyword} ».` };
	if (keyword === 'dans') {
		if (letters.size > 1) {
			return {
				ok: false,
				message: `« dans » vaut pour une seule lettre : avec plusieurs, écris par exemple « avec x > 0 et y ≠ 0 ».`
			};
		}
		const letter = letters.size === 1 ? [...letters][0] : 'x';
		const read = parseStudentDomain(written, letter, { intersections: true });
		if (!read.success) {
			return {
				ok: false,
				message: `« ${written} » ne se lit pas comme un ensemble : écris par exemple ${DANS_EXAMPLE}.`
			};
		}
		return { ok: true, hypotheses: new Map([[letter, read.domain]]) };
	}

	// `et` et `ou` mêlés : la priorité se dit mieux avec des intervalles
	if (/\bet\b/i.test(written) && /\bou\b/i.test(written)) {
		return {
			ok: false,
			message: `« et » et « ou » ensemble ne se lisent pas : écris l'ensemble avec des intervalles, ∪ et ∩ (${DANS_EXAMPLE}).`
		};
	}
	const unreadable = {
		ok: false as const,
		message: `« ${written} » ne se lit pas : écris par exemple ${AVEC_EXAMPLE}.`
	};
	// Une condition par morceau ; les morceaux d'une même lettre se lisent ensemble
	const parts = /\bou\b/i.test(written) ? [written] : written.split(/\bet\b/i).map((p) => p.trim());
	const byLetter = new Map<string, string[]>();
	for (const part of parts) {
		const named = new Set(part.match(LETTER) ?? []);
		if (named.size !== 1) return unreadable;
		const [letter] = named;
		byLetter.set(letter, [...(byLetter.get(letter) ?? []), part]);
	}
	const hypotheses = new Map<string, Domain>();
	for (const [letter, texts] of byLetter) {
		const read = parseStudentDomain(texts.join(' et '), letter, { intersections: true });
		if (!read.success) return unreadable;
		hypotheses.set(letter, read.domain);
	}
	return { ok: true, hypotheses };
}

/** L'hypothèse garantit-elle la condition ? Prudent : `false` si on ne sait pas. */
export function guarantees(hypotheses: Hypotheses, condition: TidyCondition): boolean {
	const where = conditionSet(condition);
	if (where === null) {
		// `cos(x) ≠ 0` sur un intervalle borné : les points π/2 + kπ se comptent (§ 5, L4)
		const [letter] = getVariables(condition.expression);
		const assumed = letter === undefined ? undefined : hypotheses.get(letter);
		return assumed !== undefined && avoidsPeriodicPoints(condition, assumed);
	}
	const assumed = hypotheses.get(where.letter);
	if (assumed === undefined) return false;
	return isIncluded(assumed, where.domain);
}

/**
 * L'hypothèse laisse-t-elle un point où `node` est défini ? Revue Opus (§ 4.2) :
 * `.simplifier x/x + √(−x) avec x > 0` simplifiait une expression jamais définie
 * pour x > 0. Un domaine qu'on ne lit pas : `true`, on ne refuse pas sans savoir.
 */
export function meetsDomain(hypotheses: Hypotheses, node: MathNode): boolean {
	const letters = getVariables(node);
	for (const [letter, assumed] of hypotheses) {
		if (letters.size !== 1 || !letters.has(letter)) continue;
		const computed = computeDomain(node, letter);
		if ((computed.unresolved?.length ?? 0) > 0) continue;
		if (computed.domain.kind !== 'interval_set' && computed.domain.kind !== 'empty') continue;
		if (isEmpty(intersect(assumed, computed.domain))) return false;
	}
	return true;
}

/** Les conditions que l'hypothèse ne garantit pas : celles qui restent à dire. */
export function conditionsLeft(
	conditions: readonly TidyCondition[],
	hypotheses: Hypotheses
): TidyCondition[] {
	return conditions.filter((c) => !guarantees(hypotheses, c));
}

/**
 * Une ligne lue sous hypothèse : la simplification sous condition a lieu si
 * l'hypothèse garantit chacune de ses conditions ; sinon la ligne garde
 * l'écriture, et la note dit pourquoi. `written` : l'hypothèse telle qu'écrite.
 */
export function hypothesisVerdict(
	under: UnderCondition | undefined,
	hypotheses: Hypotheses,
	written: string
): HypothesisVerdict {
	if (under === undefined) {
		return { kind: 'useless', note: `« ${written} » ne change rien ici.` };
	}
	if (!meetsDomain(hypotheses, under.ast)) {
		return {
			kind: 'undefined',
			note: `${written} : l’expression n’est jamais définie pour ces valeurs, la ligne garde l’écriture.`
		};
	}
	const missing = under.conditions.filter((c) => !guarantees(hypotheses, c));
	if (missing.length > 0) {
		return {
			kind: 'insufficient',
			note: `${written} ne garantit pas ${conditionsText(missing)} : la ligne garde l’écriture.`
		};
	}
	return { kind: 'applied', under };
}

/** Les conditions écrites, reliées par « et » : `x ≠ 0 et y ≠ 0`. */
export function conditionsText(conditions: readonly TidyCondition[]): string {
	return describeConditions(conditions)
		.map((c) => c.text)
		.join(' et ');
}

/**
 * La note du mode « garder l'écriture » (Q5) : on peut simplifier davantage,
 * et comment le dire — `avec` toujours, `dans` si une seule lettre. Le domaine
 * rétrécit (`narrowed`, § 4.2) : l'écriture qu'on aurait, « Pour x > 0, on
 * peut écrire 2 ln(x) ».
 */
export function simplifyFurtherNote(
	conditions: readonly TidyCondition[],
	narrowed?: MathNode
): string {
	const text = conditionsText(conditions);
	// Seulement ce qui, recopié, simplifie vraiment la ligne (revue : `avec x^2−1 ≠ 0`
	// ne se relisait pas, `dans ℝ \ {π/2 + kπ}` non plus)
	const set = conditionsSet(conditions);
	const offers = [`avec ${text}`, ...(set === null ? [] : [`dans ${set}`])].filter((written) =>
		worksWhenCopied(written, conditions)
	);
	const base =
		narrowed === undefined
			? `On peut simplifier davantage pour ${text}`
			: `Pour ${text}, on peut écrire ${toCustom(narrowed).replace(/-/g, '−')}`;
	if (offers.length === 0) return `${base}.`;
	const [first, second] = offers;
	return `${base} : ajoute « ${first} »${second === undefined ? '' : ` (ou « ${second} »)`}.`;
}

/** L'hypothèse proposée se relit-elle, et garantit-elle chaque condition ? */
function worksWhenCopied(written: string, conditions: readonly TidyCondition[]): boolean {
	const split = splitHypotheses(`_ ${written}`);
	if (split === null) return false;
	const letters = new Set(conditions.flatMap((c) => [...getVariables(c.expression)]));
	const reading = readHypotheses(split, letters);
	return reading.ok && conditions.every((c) => guarantees(reading.hypotheses, c));
}

/** L'ensemble où toutes les conditions valent, écrit ; `null` sur plusieurs lettres. */
function conditionsSet(conditions: readonly TidyCondition[]): string | null {
	let letter: string | null = null;
	let domain: Domain | null = null;
	for (const condition of conditions) {
		const where = conditionSet(condition);
		if (where === null || (letter !== null && where.letter !== letter)) return null;
		letter = where.letter;
		domain = domain === null ? where.domain : intersect(domain, where.domain);
	}
	return domain === null ? null : formatInterval(domain);
}

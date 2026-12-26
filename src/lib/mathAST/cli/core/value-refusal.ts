/**
 * Les refus d'un calcul hors de l'ensemble de définition (V192, PR C10c du
 * chantier `registre-reference`, Q-C10c-2 (a)) : `ln(0)`, `sqrt(-1)`,
 * `arcsin(2)` n'ont pas de valeur. Le moteur garde ces écritures telles quelles
 * en exact ; c'est son calcul DÉCIMAL qui dit pourquoi, en anglais. Une seule
 * phrase pour Calcul, `pnpm math` et la grille de l'Atelier — celles que la
 * grille disait déjà.
 */

import type { MathNode } from '../../types';
import { isComplex, isFunction, isSuperscript } from '../../guards';
import { findNodes, getChildren } from '../../transforms';
import { getVariables } from '../../eval/substitute';
import { extractRational } from '../../common/numeric';
import { evaluate } from '../../eval/evaluate';

// =============================================================================
// Constantes
// =============================================================================

export const LOG_DOMAIN_MESSAGE =
	'Le logarithme n’est défini que pour un nombre strictement positif.';
export const NOT_REAL_MESSAGE = 'Le résultat n’est pas un nombre réel.';
export const DIVISION_BY_ZERO_MESSAGE = 'Division par zéro.';

/** En dessous, un nombre en décimal est peut-être nul : le calcul exact tranche. */
const ALMOST_ZERO = 1e-9;

/** Les raisons du moteur, et la phrase de chacune (la première qui convient). */
const REASONS: readonly (readonly [RegExp, (match: RegExpExecArray) => string])[] = [
	[/^(ln|log)\b.*positive/i, () => LOG_DOMAIN_MESSAGE],
	[
		/^(arcsin|arccos)\b.*\[-1, 1\]/i,
		(match) => `${match[1]} n’est défini que pour un nombre entre -1 et 1.`
	],
	// `tan n’est pas définie en cette valeur (division par zéro)` : déjà en français
	[/^(\S+) n’est pas définie en cette valeur \(division par zéro\)$/, (match) => `${match[0]}.`],
	// Pas « complex » : `2i`, `(1+i)^2` sont des calculs de Calcul (nombres complexes)
	[/non-negative|non-integer power of negative/i, () => NOT_REAL_MESSAGE],
	[/division by zero|0 raised to negative power/i, () => DIVISION_BY_ZERO_MESSAGE]
];

// =============================================================================
// Fonctions
// =============================================================================

/**
 * La phrase d'un calcul hors du domaine, d'après la raison du moteur, ou `null` :
 * la raison n'en est pas une (résultat trop grand pour rester exact, forme non
 * calculée…).
 *
 * @example
 * valueRefusalOf('ln argument must be positive')       // 'Le logarithme n’est défini…'
 * valueRefusalOf('arcsin argument must be in [-1, 1]') // 'arcsin n’est défini que pour…'
 * valueRefusalOf('factorial: result too large…')       // null
 */
export function valueRefusalOf(reason: string): string | null {
	for (const [pattern, phrase] of REASONS) {
		const match = pattern.exec(reason);
		if (match !== null) return phrase(match);
	}
	return null;
}

/**
 * La phrase du premier appel hors du domaine d'une expression sans variable, ou
 * `null` (V214) : le calcul exact simplifie avant de refuser — `0·ln(0)` → 0,
 * `ln(0) − ln(0)` → 0, `ln(0)^0` → 1. Un morceau sans valeur refuse tout le calcul
 * (phase 0 de David, 2026-12-06). Chaque appel est donc essayé seul, en décimal,
 * et le refus confirmé en exact : le décimal arrondit (`2cos(π/3)` vaut
 * 1,0000000000000002 et `arccos` refusait, revue) ; l'exact garde l'appel qu'il
 * ne sait pas calculer (`ln(0)` → `ln(0)`) et calcule le reste (`arccos(1)` → 0).
 *
 * Un logarithme d'un complexe (`ln(i)`, V213) est refusé comme `ln(-2)`. Une
 * expression qui contient `i` est un calcul de nombres complexes (`sqrt(-1)·i`,
 * revue de C10c) : seuls ses logarithmes y sont jugés (`i + ln(-1)` refusé,
 * V224), avec la phrase du logarithme même quand l'argument est une racine
 * d'un négatif (`i·ln(sqrt(-4))`, V246). Un appel à une fonction
 * de l'utilisateur, inconnue à ce stade, n'a pas de raison : il passe.
 *
 * @example
 * domainRefusalIn(parse('0*ln(0)'))   // 'Le logarithme n’est défini…'
 * domainRefusalIn(parse('2*ln(3)'))   // null
 */
export function domainRefusalIn(node: MathNode): string | null {
	// V213 : le logarithme d'un complexe n'est pas au programme — refusé comme `ln(-2)`
	if (findNodes(node, isLogOfComplex).length > 0) return LOG_DOMAIN_MESSAGE;
	const complexCalculation = findNodes(node, isComplex).length > 0;
	for (const call of findNodes(node, isFunction)) {
		if (getVariables(call).size > 0) continue;
		// V224 : dans un calcul de complexes, `sqrt(-4)` a une valeur, `ln(-1)` non
		if (complexCalculation && !isLogCall(call)) continue;
		// `ln(10^{-400})` existe : son argument vaut 0 en décimal, pas en exact
		if (isLogCall(call) && isFunction(call) && call.args.some(isAlmostButNotZero)) continue;
		const result = evaluate(call, { mode: 'decimal' });
		if (result.status !== 'unevaluable') continue;
		const refusal = valueRefusalOf(result.reason);
		if (refusal === null || !staysOutOfDomainExactly(call)) continue;
		// V246 : avec i, `ln(sqrt(-4))` bute sur la racine en décimal, mais `sqrt(-4)`
		// y vaut 2i — c'est le logarithme d'un complexe qui n'a pas de valeur
		if (complexCalculation && refusal === NOT_REAL_MESSAGE) return LOG_DOMAIN_MESSAGE;
		return refusal;
	}
	return null;
}

/**
 * « Division par zéro. » si un dénominateur sans lettre vaut 0 (`2/0`,
 * `x + 1/(3-3)`), ou si 0 a un exposant négatif (`0^{-1}`) ; `null` sinon (V275).
 *
 * @example
 * zeroDivisionRefusalIn(parse('x+2/0'))   // 'Division par zéro.'
 * zeroDivisionRefusalIn(parse('1/x'))     // null
 */
export function zeroDivisionRefusalIn(node: MathNode): string | null {
	const dividesByZero = findNodes(node, (part): part is MathNode => {
		if (part.type === 'division') return isExactlyZero(part.denominator);
		if (part.type !== 'superscript' || getVariables(part.superscript).size > 0) return false;
		const exponent = evaluate(part.superscript, { mode: 'decimal' });
		const negative =
			exponent.status === 'value' && typeof exponent.value === 'number' && exponent.value < 0;
		return negative && isExactlyZero(part.base);
	});
	return dividesByZero.length > 0 ? DIVISION_BY_ZERO_MESSAGE : null;
}

/**
 * « Le résultat n'est pas un nombre réel. » pour une puissance non entière d'un
 * nombre négatif (`(-9)^{1/2}`), que `domainRefusalIn` (les appels de fonctions)
 * ne voit pas ; `null` pour `(-8)^{1/3}` ou un calcul de nombres complexes.
 */
export function powerRefusalIn(node: MathNode): string | null {
	if (findNodes(node, isComplex).length > 0) return null;
	for (const power of findNodes(node, isSuperscript)) {
		if (getVariables(power).size > 0) continue;
		const result = evaluate(power, { mode: 'decimal' });
		if (result.status !== 'unevaluable') continue;
		if (valueRefusalOf(result.reason) === NOT_REAL_MESSAGE) return NOT_REAL_MESSAGE;
	}
	return null;
}

/** Presque nul en décimal, sans être nul en exact : le décimal ne dit pas son signe. */
function isAlmostButNotZero(node: MathNode): boolean {
	const decimal = evaluate(node, { mode: 'decimal' });
	return (
		decimal.status === 'value' &&
		typeof decimal.value === 'number' &&
		Math.abs(decimal.value) < ALMOST_ZERO &&
		!isExactlyZero(node)
	);
}

/** Un nombre sans lettre qui vaut 0 : presque nul en décimal, puis nul en exact. */
function isExactlyZero(node: MathNode): boolean {
	if (getVariables(node).size > 0) return false;
	const decimal = evaluate(node, { mode: 'decimal' });
	if (decimal.status !== 'value' || typeof decimal.value !== 'number') return false;
	if (!(Math.abs(decimal.value) < ALMOST_ZERO)) return false;
	const exact = evaluate(node, { mode: 'exact' });
	return exact.status === 'value' && extractRational(exact.node)?.n === 0n;
}

/** Le calcul exact de l'appel n'en vient pas à bout : l'appel reste, ou l'exact refuse aussi. */
function staysOutOfDomainExactly(call: MathNode & { type: 'function' }): boolean {
	const exact = evaluate(call, { mode: 'exact' });
	if (exact.status !== 'value') return true;
	return findNodes(exact.node, (node) => isFunction(node) && node.name === call.name).length > 0;
}

/** Les modules : `|3+4i|` est un réel positif, son logarithme existe. */
const MODULUS_FUNCTIONS: ReadonlySet<string> = new Set(['abs', 'cabs']);

/** Un appel à `ln`, `log` (`log2`, `log10`…). */
function isLogCall(node: MathNode): boolean {
	return isFunction(node) && /^(ln|log)/i.test(node.name);
}

/** `ln(…)`, `log(…)` d'un argument qui contient `i` hors d'un module. */
function isLogOfComplex(node: MathNode): boolean {
	return isLogCall(node) && isFunction(node) && node.args.some(hasComplexOutsideModulus);
}

function hasComplexOutsideModulus(node: MathNode): boolean {
	if (isComplex(node)) return true;
	if (isFunction(node) && MODULUS_FUNCTIONS.has(node.name)) return false;
	return getChildren(node).some(hasComplexOutsideModulus);
}

/**
 * Les solutions d'une équation, en LaTeX
 *
 * `.solve` n'écrivait ses solutions qu'en texte de terminal :
 * `x = 0 ou x = {1/2}sqrt(2) ou x = -{1/2}sqrt(2)`. L'atelier affiche la
 * réponse en écriture mathématique (décision de David, 2026-10-08) ; quand
 * les étapes pédagogiques ne savent pas faire (degré ≥ 3, transcendantes,
 * trigonométriques), c'est ce LaTeX, bâti sur les solutions STRUCTURÉES du
 * solveur, qu'il montre — jamais une relecture du texte.
 *
 * Forme : l'ensemble des solutions, toujours (chantier `registre-reference`,
 * Q2) — `S = \left\{ … \,;\, … \right\}` dans l'ordre croissant, une solution
 * comprise (`S = \left\{ 3 \right\}`), `S = \emptyset` sans solution,
 * `S = \mathbb{R}`, et les familles périodiques
 * `S = \left\{ a + 2k\pi \,;\, b + 2k\pi ,\; k \in \mathbb{Z} \right\}` (David,
 * 2026-11-03). La valeur approchée d'une solution en ln va au bouton ≈ ; seul
 * le seuil d'une suite la garde (`n > … \approx 10.32`, David, 2026-11-03).
 *
 * @module mathAST/cli/commands/solve-latex
 */

import type { MathNode } from '../../types';
import type { SolveResult, Solution } from '../../solve';
import type { FamilyIntegers, PeriodicSolutionFamily } from '../../solve/types';
import { mergePeriodicFamilies } from '../../solve/periodic';
import { hasPeriodicFamily, isSolverFailure } from '../../solve/types';
import type { Domain, IntervalSet } from '../../domain/types';
import type { ZeroInfo } from '../../sign/types';
import type { AnswerQuantity } from '../web/types';
import { formatInterval } from '../../domain/format';
import {
	isDivision,
	isEulerConstant,
	isFunction,
	isOpposite,
	isInfinity,
	isNumber,
	isPiConstant,
	isSuperscript
} from '../../guards';
import { toLatex } from '../../latex-generator';
import { toCustom } from '../../custom-generator';
import { findNodes } from '../../transforms';
import { exactValueToShow } from '../../eval/exact-value';
import {
	approximateDigitsOf,
	approximateSolutionsLatex,
	approximationLatex,
	approximationNode,
	approximationText,
	isFloatWriting,
	isWrittenNumber,
	type ApproximateDigits
} from '../approximation';
import { computeNumericValue } from '../../eval/numeric-value';
import { numericNode } from '../../common/numeric';
import { divide, number, opposite, withUnit } from '../../factory';
import { parseOrThrow as parseUnitOrThrow } from '../../units';

// =============================================================================
// Types
// =============================================================================

/**
 * L'écriture des valeurs d'une réponse, d'après la ligne tapée (registre-reference,
 * PR 2c, David, 2026-11-09) : `decimal`, un décimal tapé garde les solutions à
 * écriture décimale finie en décimal (Q46 : `x + 0,5 = 2` → `S = \{1,5\}`) ;
 * `angles`, un angle tapé en degrés reste en degrés (`anglesAsTyped`) ;
 * `degrees`, une famille périodique s'écrit en degrés, période comprise
 * (`familyInDegrees`, E54 : `cos(x) = cos(20°)` → `20° + k·360°`).
 */
export interface SolutionWriting {
	readonly decimal: boolean;
	readonly angles: (node: MathNode) => MathNode;
	readonly degrees?: boolean;
}

/** Sans décimal ni degré tapé : les valeurs telles que le solveur les rend. */
export const PLAIN_WRITING: SolutionWriting = { decimal: false, angles: (node) => node };

/** Plus grand coefficient de période écrit (`1000k\pi`) : au-delà, la famille n’est pas écrite. */
const MAX_PERIOD_INTEGER = 1000;

// =============================================================================
// Solutions en ln : décimaux gardés, valeur approchée (décision de David,
// 2026-10-09 — seuils des suites géométriques, 1re / Tle). Depuis le
// 2026-11-03 (registre-reference), seul le SEUIL d'une inéquation la garde
// (`n > … \approx 10.32`) ; une solution d'équation la laisse au bouton ≈.
// =============================================================================

/** Les logarithmes : une valeur qui en contient se lit avec sa valeur approchée. */
const LOGARITHMS = new Set(['ln', 'log']);

/** Nombre de décimales de la valeur approchée. */
const APPROXIMATION_PLACES = 2;

/**
 * Un ln (ou log) ou une exponentielle (`e^2`, `exp(…)`) quelque part dans la
 * valeur : elle ne se lit pas sans sa valeur approchée. Le nombre e seul
 * (`ln x = 1` → x = e) n'en reçoit pas.
 */
function hasLogarithm(node: MathNode): boolean {
	return (
		findNodes(
			node,
			(n) =>
				(isFunction(n) && (LOGARITHMS.has(n.name) || n.name === 'exp')) ||
				(isSuperscript(n) && isEulerConstant(n.base))
		).length > 0
	);
}

/**
 * Une valeur de la réponse en LaTeX : angles et registre décimal de la ligne
 * tapée, décimaux au point (`1.5`, langue interne : la porte écrit `1{,}5`).
 */
export function solutionValueLatex(value: MathNode, writing: SolutionWriting): string {
	const shown = writing.angles(value);
	return toLatex(exactValueToShow(shown, { decimal: writing.decimal }));
}

/** La valeur approchée à 2 décimales, point décimal (`10.32`). */
function rounded(value: number): string {
	const text = value.toFixed(APPROXIMATION_PLACES);
	return /^-0\.0+$/.test(text) ? text.slice(1) : text;
}

/**
 * Une valeur qui contient un ln, en LaTeX : décimaux gardés,
 * suivie de sa valeur approchée — `\dfrac{\ln(0.1)}{\ln(0.8)} \approx 10.32`.
 * `null` sans ln : l'appelant garde son écriture.
 */
export function logarithmicValueLatex(value: MathNode, approximate?: number): string | null {
	const tidied = exactValueToShow(value);
	if (!hasLogarithm(tidied)) return null;
	const written = toLatex(tidied);
	const approximation = approximate ?? computeNumericValue(value);
	return approximation === null ? written : `${written} \\approx ${rounded(approximation)}`;
}

/**
 * Une valeur qui contient un ln, en LaTeX, SANS sa valeur approchée (élément
 * d'un ensemble de solutions : le bouton ≈ la donne) — `\ln\left( 0.5 \right)`.
 * `null` sans ln.
 */
export function logarithmicExactLatex(value: MathNode): string | null {
	const tidied = exactValueToShow(value);
	return hasLogarithm(tidied) ? toLatex(tidied) : null;
}

/**
 * La même valeur en texte, pour dire la même chose que le LaTeX :
 * `ln(0.1)/ln(0.8) ≈ 10.32`. `null` sans ln.
 */
export function logarithmicValueText(value: MathNode, approximate?: number): string | null {
	// Mis au propre comme le LaTeX : ln(3)/2, pas {1/2}ln(3)
	const tidied = exactValueToShow(value);
	if (!hasLogarithm(tidied)) return null;
	const approximation = approximate ?? computeNumericValue(value);
	const written = toCustom(tidied);
	return approximation === null ? written : `${written} ≈ ${rounded(approximation)}`;
}

/**
 * Le rang d'une suite : la seule inconnue dont l'inéquation s'écrit en seuil.
 * Décision du 2026-10-09 (seuils des suites géométriques) ; toute autre
 * inconnue garde l'ensemble du lycée, `ln(x) > 2` → `S = ]e² ; +∞[` (K9-L2,
 * David, 2026-12-06).
 */
const SEQUENCE_RANK = 'n';

/**
 * Un seuil : l'inconnue est le rang `n` d'une suite et l'ensemble est UN
 * intervalle infini d'un côté, sans point exclu, dont la borne finie contient
 * un ln — `]\frac{\ln 0,1}{\ln 0,8} ; +∞[`. Il s'écrit alors `n > …`, valeur
 * approchée comprise ; sinon `null`.
 */
function thresholdOf(
	domain: Domain,
	variable: string
): { bound: MathNode; latexSign: string; textSign: string } | null {
	if (variable !== SEQUENCE_RANK) return null;
	if (domain.kind !== 'interval_set') return null;
	if (domain.intervals.length !== 1 || domain.excludedPoints.length > 0) return null;
	const [{ lower, upper }] = domain.intervals;
	const lowerInfinite = isInfinity(lower.value);
	const upperInfinite = isInfinity(upper.value);
	if (lowerInfinite === upperInfinite) return null;
	const end = lowerInfinite ? upper : lower;
	if (!hasLogarithm(exactValueToShow(end.value))) return null;
	const open = end.type === 'open';
	if (lowerInfinite) {
		return { bound: end.value, latexSign: open ? '<' : '\\leq', textSign: open ? '<' : '≤' };
	}
	return { bound: end.value, latexSign: open ? '>' : '\\geq', textSign: open ? '>' : '≥' };
}

/** Un seuil en LaTeX (`n > \dfrac{…}{…} \approx 10.32`), ou `null`. */
function thresholdLatex(domain: Domain, variable: string): string | null {
	const threshold = thresholdOf(domain, variable);
	if (threshold === null) return null;
	const value = logarithmicValueLatex(threshold.bound);
	return value === null ? null : `${variable} ${threshold.latexSign} ${value}`;
}

/** Le même seuil en texte (`n > ln(0.1)/ln(0.8) ≈ 10.32`), ou `null`. */
export function inequalityThresholdText(domain: Domain, variable: string): string | null {
	const threshold = thresholdOf(domain, variable);
	if (threshold === null) return null;
	const value = logarithmicValueText(threshold.bound);
	return value === null ? null : `${variable} ${threshold.textSign} ${value}`;
}

/** Plus grand dénominateur reconnu dans une période (`\dfrac{k\pi}{12}`). */
const MAX_PERIOD_DENOMINATOR = 24;

/** Écart toléré pour reconnaître une période rationnelle (en π ou non). */
const PERIOD_TOLERANCE = 1e-9;

/** Le terme `k·T` d'une période, en LaTeX et en texte. */
interface PeriodTerm {
	readonly latex: string;
	readonly text: string;
}

function gcd(a: number, b: number): number {
	return b === 0 ? a : gcd(b, a % b);
}

/**
 * Le terme `k·T` d'une période T = (p/q)·π — `k\pi`, `6k\pi`, `\dfrac{k\pi}{3}` —
 * ou T = p/q sans π (`sin(πx) = 0` : période 1 → `k`). `null` si T n'a pas
 * cette forme : on n'écrit pas une famille qu'on ne sait pas dire.
 *
 * Lue sur sa VALEUR, le nœud étant exact (2π/(1/3) = 6π, voir
 * `solvers/transcendental.ts`) : 6π, 2·3π ou 18π/3 s'écrivent tous `6k\pi`.
 */
function periodTerm(period: MathNode): PeriodTerm | null {
	const value = computeNumericValue(period);
	if (value === null || value <= 0) return null;
	const withPi = findNodes(period, isPiConstant).length > 0;
	const ratio = withPi ? value / Math.PI : value;
	for (let q = 1; q <= MAX_PERIOD_DENOMINATOR; q++) {
		const p = Math.round(ratio * q);
		if (Math.abs(ratio * q - p) > PERIOD_TOLERANCE * q) continue;
		if (p < 1 || p > MAX_PERIOD_INTEGER) return null;
		const g = gcd(p, q);
		const [a, b] = [p / g, q / g];
		const pi = withPi ? '\\pi' : '';
		const top = `${a === 1 ? '' : a}k${pi}`;
		return {
			latex: b === 1 ? top : `\\dfrac{${top}}{${b}}`,
			// Écrit comme les solutions (`\pi/4`, `{5\pi}/6`) : `k\pi/2`, `{2k\pi}/3`
			text: b === 1 ? top : a === 1 ? `${top}/${b}` : `{${top}}/${b}`
		};
	}
	return null;
}

/**
 * La famille écrite au plus court : `{0 ; 3π} + 6kπ` devient `3kπ`, `{0 ; π} +
 * 2kπ` devient `kπ` (réduction de `mergePeriodicFamilies`, qui rend la MÊME
 * famille) ; `null` de la réunion → la famille d'origine.
 */
function shortestFamily(family: PeriodicSolutionFamily): PeriodicSolutionFamily {
	try {
		return mergePeriodicFamilies([family]) ?? family;
	} catch {
		return family;
	}
}

/** Les solutions rangées dans l'ordre croissant, quand toutes ont une valeur approchée. */
function sorted(solutions: readonly Solution[]): readonly Solution[] {
	const allNumeric = solutions.every(
		(s) => s.approximate !== undefined && Number.isFinite(s.approximate)
	);
	if (!allNumeric) return solutions;
	return [...solutions].sort((a, b) => (a.approximate ?? 0) - (b.approximate ?? 0));
}

/**
 * Les dénominateurs décimaux d'une mesure en degrés (`12,34 °`, jusqu'à quatre
 * chiffres après la virgule) : essayés seulement quand la ligne tapée porte un
 * décimal, et à 10⁻⁹ degré près — sinon une mesure quelconque passait pour
 * exacte (`cos(x) = cos(17°)/2 dans [180;360]` répondait 298,5648°, revue).
 */
const DECIMAL_DEGREE_DENOMINATORS: readonly number[] = [100, 1000, 10000];

/** Écart toléré, en degrés, pour reconnaître une mesure décimale. */
const DECIMAL_DEGREE_TOLERANCE = 1e-9;

/** Un degré : π/180 rad. */
const DEGREE_UNIT = parseUnitOrThrow('°');

/**
 * Un nombre de RADIANS écrit en degrés, quand la mesure en degrés est un
 * rationnel de petit dénominateur, ou un décimal si la ligne en porte un (`decimal`) : 0,349… → `20°`, 0,392… →
 * `22,5°`, 2π/7 → `360/7 °`, 0,2153… → `12,34°`. Lue sur la valeur : `arccos(cos(20°))` ou
 * `π − arcsin(sin(20°))` n'ont pas d'écriture exacte plus simple dans le
 * moteur, mais leur mesure en degrés est celle que l'élève a tapée.
 * `null` sinon : la famille garde son écriture en radians.
 */
function degreeAngle(radians: number, decimal: boolean): MathNode | null {
	if (!Number.isFinite(radians)) return null;
	const degrees = (radians * 180) / Math.PI;
	const tolerance = PERIOD_TOLERANCE * Math.max(1, Math.abs(degrees));
	const small = Array.from({ length: MAX_PERIOD_DENOMINATOR }, (_, index) => index + 1);
	for (const q of decimal ? [...small, ...DECIMAL_DEGREE_DENOMINATORS] : small) {
		const p = Math.round(degrees * q);
		const allowed = q > MAX_PERIOD_DENOMINATOR ? DECIMAL_DEGREE_TOLERANCE : tolerance;
		if (Math.abs(degrees * q - p) > allowed * q) continue;
		const g = gcd(Math.abs(p), q);
		const [top, bottom] = [p / g, q / g];
		// Une écriture décimale finie (dénominateur 2^a·5^b) : `22.5`
		const finite = primeFactors(bottom).every((factor) => factor === 2 || factor === 5);
		const magnitude = Math.abs(top);
		const measure: MathNode = finite
			? numericNode(String(magnitude / bottom))
			: divide(number(String(magnitude)), number(String(bottom)), 'fraction');
		// Le signe hors de la grandeur : `-(20/7)[°]` se relit, `-20/7[°]` non
		const angle = withUnit(measure, DEGREE_UNIT);
		return top < 0 ? opposite(angle) : angle;
	}
	return null;
}

/**
 * Des solutions isolées écrites en degrés (V129, David, 2026-11-26 : `cos(x) =
 * cos(20°) dans [0;360]` → 20° et 340°), en LaTeX et en texte. Tout ou rien,
 * comme une famille : `null` dès qu'une valeur n'a pas de mesure simple en degrés.
 */
export function degreeValues(
	values: readonly MathNode[],
	writing: SolutionWriting
): { readonly latex: readonly string[]; readonly text: readonly string[] } | null {
	const angles: MathNode[] = [];
	for (const value of values) {
		const angle = degreeAngle(computeNumericValue(value) ?? Number.NaN, writing.decimal);
		if (angle === null) return null;
		angles.push(angle);
	}
	return {
		latex: angles.map((angle) => toLatex(angle)),
		text: angles.map((angle) => toCustom(angle))
	};
}

/**
 * Des solutions sans mesure simple en degrés, en valeurs approchées au dixième de
 * degré (V136, David, 2026-12-04 : `sin(x) = 2sin(10°) dans [0;360]` → 20,3° et
 * 159,7°). `null` si une valeur n'est pas un nombre.
 */
export function approximateDegreeValues(
	values: readonly MathNode[]
): { readonly latex: readonly string[]; readonly text: readonly string[] } | null {
	const angles: MathNode[] = [];
	for (const value of values) {
		const radians = computeNumericValue(value);
		if (radians === null || !Number.isFinite(radians)) return null;
		const tenths = Math.round((radians * 1800) / Math.PI);
		const angle = withUnit(numericNode(String(Math.abs(tenths) / 10)), DEGREE_UNIT);
		angles.push(tenths < 0 ? opposite(angle) : angle);
	}
	return {
		latex: angles.map((angle) => toLatex(angle)),
		text: angles.map((angle) => toCustom(angle))
	};
}

/** Les facteurs premiers d'un entier ≥ 1 (`20` → [2, 2, 5]). */
function primeFactors(n: number): number[] {
	const factors: number[] = [];
	let rest = n;
	for (let d = 2; d * d <= rest; d++) {
		while (rest % d === 0) {
			factors.push(d);
			rest /= d;
		}
	}
	if (rest > 1) factors.push(rest);
	return factors;
}

/**
 * Les membres d'une famille écrits en degrés (E54, David, 2026-11-24) :
 * `-20~\unit{°} + k \cdot 360~\unit{°}`, en texte `-20[°] + k·360[°]` —
 * `k \cdot T` plutôt que `Tk` : `360k°` se lirait mal. `null` dès qu'une
 * valeur (solution ou période) n'a pas de mesure simple en degrés.
 */
function degreeMembers(
	family: PeriodicSolutionFamily,
	decimal: boolean
): { readonly latex: readonly string[]; readonly text: readonly string[] } | null {
	const period = degreeAngle(computeNumericValue(family.period) ?? Number.NaN, decimal);
	if (period === null) return null;
	// La valeur du NŒUD, pas `approximate` : le solveur calcule celle-ci en
	// lisant `cos(20°)` comme cos de 20 radians (arccos(cos 20) ≈ 1,15)
	const radians: number[] = [];
	for (const solution of family.baseSolutions) {
		const value = computeNumericValue(solution.value);
		if (value === null) return null;
		radians.push(value);
	}
	const bases: MathNode[] = [];
	for (const value of [...radians].sort((a, b) => a - b)) {
		const base = degreeAngle(value, decimal);
		if (base === null) return null;
		bases.push(base);
	}
	const periodLatex = toLatex(period);
	const periodText = toCustom(period);
	// Une solution nulle : la période seule (`k \cdot 180°`), comme `kπ`
	const isZero = (base: MathNode) => computeNumericValue(base) === 0;
	return {
		latex: bases.map((base) =>
			isZero(base) ? `k \\cdot ${periodLatex}` : `${toLatex(base)} + k \\cdot ${periodLatex}`
		),
		text: bases.map((base) =>
			isZero(base) ? `k·${periodText}` : `${toCustom(base)} + k·${periodText}`
		)
	};
}

/**
 * Les membres d'UNE famille, éléments de S, en LaTeX (`a + 2k\pi`) et en
 * texte (`a + 2kπ`) — ou `null`.
 */
function familyMembers(
	periodic: PeriodicSolutionFamily,
	writing: SolutionWriting,
	reduce = true
): { readonly latex: readonly string[]; readonly text: readonly string[] } | null {
	// Une famille restreinte garde SA base : k ∈ ℕ* compte à partir d'elle
	const family = reduce ? shortestFamily(periodic) : periodic;
	if (family.baseSolutions.length === 0) return null;
	if (writing.degrees === true) {
		const inDegrees = degreeMembers(family, writing.decimal);
		if (inDegrees !== null) return inDegrees;
	}
	const term = periodTerm(family.period);
	if (term === null) return null;
	const bases = sorted(family.baseSolutions).map((solution) => {
		// Un décimal tapé reste décimal (Q46) : `cos(x) = cos(0,4)` → 0,4 + 2kπ
		const base = exactValueToShow(writing.angles(solution.value), { decimal: writing.decimal });
		return { base, isZero: isNumber(base) && base.value === '0' };
	});
	const member = (written: string, isZero: boolean, k: string) =>
		isZero ? k : `${written} + ${k}`;
	return {
		latex: bases.map(({ base, isZero }) => member(toLatex(base), isZero, term.latex)),
		text: bases.map(({ base, isZero }) => member(toCustom(base), isZero, term.text))
	};
}

/**
 * Les points isolés d'une famille (`(x − 1) cos x = 0` : 1, V143), en ordre
 * croissant, écrits comme les solutions d'un ensemble fini — ou `null` si
 * l'un ne s'écrit pas en degrés quand la ligne les demande (tout ou rien :
 * jamais un « 1 » en radians à côté de mesures en degrés).
 */
function isolatedMembers(
	periodic: PeriodicSolutionFamily,
	writing: SolutionWriting
): { readonly latex: readonly string[]; readonly text: readonly string[] } | null {
	const isolated = sorted(periodic.isolatedSolutions ?? []);
	if (writing.degrees === true) {
		const inDegrees = degreeValues(
			isolated.map((s) => s.value),
			writing
		);
		return inDegrees;
	}
	return {
		latex: isolated.map((s) => solutionValueLatex(s.value, writing)),
		text: isolated.map((s) =>
			toCustom(exactValueToShow(writing.angles(s.value), { decimal: writing.decimal }))
		)
	};
}

/**
 * Les membres d'une solution périodique, en LaTeX et en texte — ou `null`.
 * Les points isolés d'abord, puis l'écriture du manuel (`displayFamilies` :
 * une période par famille, `sin 2x = sin x` → 2kπ ou π/3 + 2kπ/3), sinon la
 * famille réunie.
 */
function periodicMembers(result: SolveResult, writing: SolutionWriting): PeriodicMembers | null {
	const restricted =
		result.periodicSolutions === undefined ? result.restrictedSolutions : undefined;
	const periodic =
		restricted === undefined
			? result.periodicSolutions
			: {
					baseSolutions: [restricted.base],
					period: restricted.period,
					periodNumeric: restricted.periodNumeric,
					...(restricted.isolatedSolutions && { isolatedSolutions: restricted.isolatedSolutions })
				};
	if (periodic === undefined) return null;
	// Un point isolé sans mesure simple en degrés : toute la réponse en radians
	const inDegrees = isolatedMembers(periodic, writing);
	const used = inDegrees === null ? { ...writing, degrees: false } : writing;
	const isolated = inDegrees ?? isolatedMembers(periodic, used);
	const members =
		restricted === undefined
			? familiesMembers(result, periodic, used)
			: familyMembers(periodic, used, false);
	if (isolated === null || members === null) return null;
	const integers = INTEGERS[restricted?.integers ?? 'ℤ'];
	return {
		latex: [...isolated.latex, ...members.latex],
		text: [...isolated.text, ...members.text],
		integersLatex: integers.latex,
		integersText: integers.text
	};
}

/** Les membres écrits d'une famille, et l'ensemble de ses rangs k. */
interface PeriodicMembers {
	readonly latex: readonly string[];
	readonly text: readonly string[];
	readonly integersLatex: string;
	readonly integersText: string;
}

/** L'ensemble des rangs k, en LaTeX et en texte (V147, V149 : ℕ, ℕ*, ℤ*). */
const INTEGERS: Readonly<Record<FamilyIntegers | 'ℤ', { latex: string; text: string }>> = {
	ℤ: { latex: '\\mathbb{Z}', text: 'ℤ' },
	'ℤ*': { latex: '\\mathbb{Z}^*', text: 'ℤ*' },
	ℕ: { latex: '\\mathbb{N}', text: 'ℕ' },
	'ℕ*': { latex: '\\mathbb{N}^*', text: 'ℕ*' }
};

/** Les membres des familles seules : l'écriture du manuel d'abord, sinon la famille réunie. */
function familiesMembers(
	result: SolveResult,
	periodic: PeriodicSolutionFamily,
	writing: SolutionWriting
): { readonly latex: readonly string[]; readonly text: readonly string[] } | null {
	if (result.displayFamilies !== undefined && result.displayFamilies.length > 0) {
		const parts = result.displayFamilies.map((f) => familyMembers(f, writing));
		if (parts.every((p) => p !== null)) {
			return {
				latex: parts.flatMap((p) => p?.latex ?? []),
				text: parts.flatMap((p) => p?.text ?? [])
			};
		}
	}
	return familyMembers(periodic, writing);
}

/**
 * La famille périodique, `S = \left\{ a + 2k\pi \,;\, … ,\; k \in \mathbb{Z} \right\}`
 * — ou `null`.
 */
function periodicLatex(
	result: SolveResult,
	writing: SolutionWriting = PLAIN_WRITING
): string | null {
	const members = periodicMembers(result, writing);
	if (members === null) return null;
	return `S = \\left\\{ ${members.latex.join(' \\,;\\, ')} ,\\; k \\in ${members.integersLatex} \\right\\}`;
}

/**
 * La même famille en texte, période comprise : `S = {3k\pi, k ∈ ℤ}`. Le texte
 * disait « x = 0 ou x = 3\pi » — deux solutions pour une infinité
 * (2026-10-09) ; l'ensemble, comme le LaTeX, depuis la PR 2c (Q2).
 * `null` sans famille, ou si elle ne s'écrit pas.
 */
export function periodicSolutionsText(
	result: SolveResult,
	writing: SolutionWriting = PLAIN_WRITING
): string | null {
	const members = periodicMembers(result, writing);
	if (members === null) return null;
	return `S = {${members.text.join(' ; ')}, k ∈ ${members.integersText}}`;
}

/**
 * Un ensemble aux bornes écrites comme la réponse (angles, registre décimal) :
 * le texte d'une inéquation dit ce que dit son LaTeX (revue de la PR 2c).
 */
export function domainWritten(domain: Domain, writing: SolutionWriting): Domain {
	if (domain.kind !== 'interval_set') return domain;
	const value = (node: MathNode) =>
		isInfinity(node) ? node : exactValueToShow(writing.angles(node), { decimal: writing.decimal });
	return {
		...domain,
		intervals: domain.intervals.map((i) => ({
			...i,
			lower: { ...i.lower, value: value(i.lower.value) },
			upper: { ...i.upper, value: value(i.upper.value) }
		})),
		excludedPoints: domain.excludedPoints.map((p) => ({ ...p, value: value(p.value) }))
	};
}

/**
 * Une borne calculée en flottant : un nombre écrit de plus de 15 chiffres
 * significatifs (`-1.8793852415718169`), qu'aucun élève ne tape. C'est ainsi
 * que le domaine de définition range une valeur interdite trouvée seulement
 * approchée (`1/(x³ − 3x + 1)`, `findZeros`) : elle n'y porte pas de drapeau
 * `exact` comme les zéros du tableau de signes (V197).
 */
function isComputedFloat(node: MathNode): boolean {
	return isWrittenNumber(node) && !isFloatWriting(node);
}

/**
 * Un ensemble d'inéquation dont une borne n'est qu'APPROCHÉE (un zéro `exact:
 * false` du tableau de signes, ou une valeur interdite calculée en flottant) :
 * toutes ses bornes finies en valeurs décimales, `S ≈ ]-1.8794 ; 0.3473[ ∪ …`
 * (V190, C10a-L1, V197). `null` sans borne approchée.
 */
export function approximateInequalitySet(
	domain: Domain,
	zeros: readonly ZeroInfo[],
	variable: string | undefined,
	writing: SolutionWriting = PLAIN_WRITING
): { latex: string; text: string } | null {
	if (domain.kind !== 'interval_set') return null;
	const inexact = new Set(zeros.filter((z) => !z.exact).map((z) => toLatex(z.value)));
	const bounds = domain.intervals.flatMap((i) => [i.lower.value, i.upper.value]);
	const points = domain.excludedPoints.map((p) => p.value);
	const approximate = (v: MathNode) =>
		!isInfinity(v) && (inexact.has(toLatex(v)) || isComputedFloat(v));
	if (![...bounds, ...points].some(approximate)) return null;
	let unwritten = false;
	const decimal = (node: MathNode): MathNode => {
		if (isInfinity(node)) return node;
		const digits = approximateDigitsOf(exactValueToShow(node));
		if (digits === null) {
			unwritten = true;
			return node;
		}
		return approximationNode(digits);
	};
	const written: Domain = {
		...domain,
		intervals: domain.intervals.map((i) => ({
			...i,
			lower: { ...i.lower, value: decimal(i.lower.value) },
			upper: { ...i.upper, value: decimal(i.upper.value) }
		})),
		excludedPoints: domain.excludedPoints.map((p) => ({ ...p, value: decimal(p.value) }))
	};
	if (unwritten) return null;
	const latex = inequalitySolutionLatex(written, variable, writing);
	if (latex === null || !latex.startsWith('S = ')) return null;
	return {
		latex: `S \\approx ${latex.slice('S = '.length)}`,
		text: `S ≈ ${formatInterval(written)}`
	};
}

/** Les chiffres en indice d'un rang : 12 → `₁₂`. */
function subscript(rank: number): string {
	return [...String(rank)].map((digit) => '₀₁₂₃₄₅₆₇₈₉'[Number(digit)]).join('');
}

/** Une fraction de nombres écrits (`1/2`, `-3`, `-2/3`) : une valeur rationnelle. */
function isRationalWriting(node: MathNode): boolean {
	const unsigned = isOpposite(node) ? node.operand : node;
	if (isNumber(unsigned)) return true;
	return isDivision(unsigned) && isNumber(unsigned.numerator) && isNumber(unsigned.denominator);
}

/**
 * Les solutions RANGÉES, dans l'ordre de la réponse (C10a-N4, demande de la
 * calculatrice, Q5 : le registre rend la pleine précision, l'outil arrondit) :
 * `solution1` (`x₁`), `solution2`… — `value` à pleine précision, `text`
 * l'écriture exacte (`sqrt(2)`) ou les 4 décimales d'une racine approchée,
 * `exact`, `fraction` pour une valeur rationnelle. `null` sans ensemble fini
 * de nombres (aucune solution, famille périodique, paramètre, condition).
 */
export function solutionQuantities(result: SolveResult): AnswerQuantity[] | null {
	if (result.status !== 'unique' && result.status !== 'multiple') return null;
	if (result.solutions.length === 0 || hasPeriodicFamily(result)) return null;
	return rankedQuantities(sorted(result.solutions), result.variable);
}

/**
 * Les solutions rangées d'une équation résolue `dans [a ; b]` (K9, demande de
 * la calculatrice) : les zéros trouvés dans l'intervalle, dans l'ordre, comme
 * `solutionQuantities`. `null` sans solution.
 */
export function intervalSolutionQuantities(
	zeros: readonly ZeroInfo[],
	variable: string
): AnswerQuantity[] | null {
	if (zeros.length === 0) return null;
	const ordered = [...zeros].sort((a, b) => (a.approximate ?? 0) - (b.approximate ?? 0));
	return rankedQuantities(ordered, variable);
}

/**
 * Une coordonnée exacte du couple solution d'un système (K9b), rangée sous
 * `id` avec son nom (`x`, `y`) : `text` son écriture exacte, `fraction` pour une
 * valeur rationnelle. `null` sans valeur numérique finie.
 */
export function exactCoordinateQuantity(
	value: MathNode,
	id: string,
	label: string
): AnswerQuantity | null {
	const shown = exactValueToShow(value);
	const approximate = computeNumericValue(shown);
	if (approximate === null || !Number.isFinite(approximate)) return null;
	const text = toCustom(shown);
	return {
		id,
		label,
		value: approximate,
		text,
		exact: true,
		...(isRationalWriting(shown) && { fraction: text })
	};
}

/** Une solution à ranger : celle du solveur ou un zéro trouvé dans un intervalle. */
interface RankedSolution {
	readonly value: MathNode;
	readonly approximate?: number;
	readonly exact: boolean;
	readonly condition?: MathNode;
}

/** Les solutions, déjà dans l'ordre de la réponse, rangées ; `null` si l'une ne se range pas. */
function rankedQuantities(
	solutions: readonly RankedSolution[],
	variable: string
): AnswerQuantity[] | null {
	const quantities: AnswerQuantity[] = [];
	for (const [index, s] of solutions.entries()) {
		if (s.condition !== undefined) return null;
		const shown = exactValueToShow(s.value);
		const value = s.approximate ?? computeNumericValue(shown);
		if (value === null || !Number.isFinite(value)) return null;
		const digits = s.exact ? null : approximateDigitsOf(shown);
		if (!s.exact && digits === null) return null;
		const text = digits === null ? toCustom(shown) : approximationText(digits);
		quantities.push({
			id: `solution${index + 1}`,
			label: `${variable}${subscript(index + 1)}`,
			value,
			text,
			exact: s.exact,
			...(s.exact && isRationalWriting(shown) && { fraction: text })
		});
	}
	return quantities;
}

/**
 * Une solution que le moteur n'a trouvée qu'APPROCHÉE (`exact: false` : degré 3
 * sans racine simple, degré 4 général). Sa valeur exacte n'existe pas dans le
 * résultat : la fraction tirée de ses 10 décimales (`-36706743/19531250`) ne
 * s'écrit jamais comme une valeur exacte (V190, PR C10a, Q-C10a-1 (a)).
 */
export function hasApproximateSolution(solutions: readonly Solution[]): boolean {
	return solutions.some((s) => !s.exact);
}

/**
 * L'ensemble écrit en valeurs approchées, toutes précédées d'un seul « ≈ » (règle
 * du bouton ≈ : 4 décimales) ; une solution exacte au milieu garde son écriture
 * décimale (`0`). `null` si l'une n'a pas de valeur décimale.
 */
function approximateSetDigits(solutions: readonly Solution[]): ApproximateDigits[] | null {
	const digits: ApproximateDigits[] = [];
	for (const s of sorted(solutions)) {
		const approximation = approximateDigitsOf(exactValueToShow(s.value));
		if (approximation === null) return null;
		digits.push(approximation);
	}
	return digits;
}

/** `S \approx \left\{ -1.8794 \,;\, 0.3473 \right\}` (au point : la porte écrit la virgule). */
export function approximateSetLatex(solutions: readonly Solution[]): string | null {
	const digits = approximateSetDigits(solutions);
	if (digits === null) return null;
	const values = digits.map((d) => approximationLatex(d)).join(' \\,;\\, ');
	return `S \\approx \\left\\{ ${values} \\right\\}`;
}

/** `S ≈ {-1.8794 ; 0.3473}`, le texte du terminal. */
export function approximateSetText(solutions: readonly Solution[]): string | null {
	const digits = approximateSetDigits(solutions);
	if (digits === null) return null;
	return `S ≈ {${digits.map((d) => approximationText(d)).join(' ; ')}}`;
}

/**
 * L'ensemble des solutions en texte du terminal, dans l'ordre et l'écriture
 * du LaTeX (Q2, texte compris — David, 2026-11-04 ; PR 2c) : `S = {3}`,
 * `S = {-2 ; 2}`, `S = {ln(3)}` (sa valeur approchée va au mode décimal),
 * `S = {1.5}` pour un décimal tapé. Point décimal : la syntaxe du terminal.
 */
export function solutionsSetText(
	solutions: readonly Solution[],
	writing: SolutionWriting = PLAIN_WRITING
): string {
	if (hasApproximateSolution(solutions)) {
		const approximate = approximateSetText(solutions);
		if (approximate !== null) return approximate;
	}
	const ordered = sorted(solutions);
	const common = commonCondition(ordered);
	const values = ordered.map(
		(s) =>
			toCustom(exactValueToShow(writing.angles(s.value), { decimal: writing.decimal })) +
			(common === undefined && s.condition ? ` si ${toCustom(s.condition)}` : '')
	);
	return `S = {${values.join(' ; ')}}` + (common ? `, si ${toCustom(common)}` : '');
}

/**
 * Les mêmes solutions en valeurs approchées, pour le mode décimal du
 * terminal : `S ≈ {1.0986}`, `S = {0.5}` (règle du bouton ≈ : 4 décimales,
 * « = » quand l'écriture décimale est exacte). `null` quand il n'y a rien à
 * montrer de plus (solutions déjà écrites en nombres, paramètre).
 */
export function approximateSolutionsText(solutions: readonly Solution[]): string | null {
	// Déjà écrites en valeurs approchées par `solutionsSetText`
	if (hasApproximateSolution(solutions)) return null;
	const values = sorted(solutions).map((s) => exactValueToShow(s.value));
	if (values.every(isWrittenNumber)) return null;
	const approximations: ApproximateDigits[] = [];
	for (const value of values) {
		const approximation = approximateDigitsOf(value);
		if (approximation === null) return null;
		approximations.push(approximation);
	}
	const relation = approximations.every((a) => a.exact) ? '=' : '≈';
	const written = approximations.map(({ digits, exponent }) =>
		exponent === null ? digits : `${digits} × 10^${exponent}`
	);
	return `S ${relation} {${written.join(' ; ')}}`;
}

/**
 * La condition sur les paramètres que portent TOUTES les solutions (x² = y :
 * y ≥ 0 sur les deux), écrite une seule fois ; `undefined` si aucune ou si
 * elles diffèrent (chaque solution porte alors la sienne).
 */
export function commonCondition(solutions: readonly Solution[]): MathNode | undefined {
	const [first] = solutions;
	if (first?.condition === undefined) return undefined;
	const latex = toLatex(first.condition);
	return solutions.every((s) => s.condition !== undefined && toLatex(s.condition) === latex)
		? first.condition
		: undefined;
}

/**
 * Le LaTeX des solutions d'un résultat du solveur — ou `null` quand il n'y a
 * rien de sûr à écrire (échec du solveur, statut inconnu) : l'appelant garde
 * alors le texte, qui EXPLIQUE l'échec.
 */
export function solutionsLatex(
	result: SolveResult,
	writing: SolutionWriting = PLAIN_WRITING
): string | null {
	switch (result.status) {
		case 'unique':
		case 'multiple': {
			if (result.solutions.length === 0) return null;
			const periodic = periodicLatex(result, writing);
			if (periodic !== null) return periodic;
			// Une famille qu'on ne sait pas écrire : ne pas la faire passer pour
			// un nombre fini de solutions
			if (hasPeriodicFamily(result)) return null;
			if (hasApproximateSolution(result.solutions)) return approximateSetLatex(result.solutions);
			const ordered = sorted(result.solutions);
			const common = commonCondition(ordered);
			// Une solution en ln garde ses décimaux (`\ln(0.5)`, S1), qu'elle soit
			// seule ou non (revue de la PR 2b)
			const written = (value: MathNode) =>
				logarithmicExactLatex(value) ?? solutionValueLatex(value, writing);
			const values = ordered.map(
				(s) =>
					written(s.value) +
					(common === undefined && s.condition ? ` \\text{ si } ${toLatex(s.condition)}` : '')
			);
			const suffix = common ? ` \\quad \\text{si } ${toLatex(common)}` : '';
			return `S = \\left\\{ ${values.join(' \\,;\\, ')} \\right\\}${suffix}`;
		}
		case 'infinite':
			// Une identité sur un domaine (`x²/x = x`) : tout le domaine, pas ℝ
			return result.domain === undefined
				? 'S = \\mathbb{R}'
				: inequalitySolutionLatex(result.domain, undefined, writing);
		case 'no-solution':
			return isSolverFailure(result) ? null : 'S = \\emptyset';
		case 'no-real-solution':
			return 'S = \\emptyset';
		default:
			return null;
	}
}

/**
 * Les solutions en valeurs approchées, pour le bouton ≈ de l'atelier :
 * `S \approx \left\{ -1.4142 \,;\, 1.4142 \right\}`, `S = \left\{ 0.5 \right\}` (règle de
 * `approximation.ts` : 4 décimales, « = » quand l'écriture décimale est exacte).
 *
 * `null` quand il n'y a rien à montrer : solutions déjà entières ou décimales,
 * famille périodique, paramètre, ensemble infini, seuil qui donne déjà sa
 * valeur approchée (`n > \dfrac{\ln…}{\ln…} \approx 10.32`).
 */
export function solutionsApproximationLatex(result: SolveResult): string | null {
	if (result.status !== 'unique' && result.status !== 'multiple') return null;
	if (result.solutions.length === 0 || hasPeriodicFamily(result)) return null;
	if (periodicLatex(result) !== null) return null;
	// La réponse est déjà approchée : le bouton redirait la même chose (C10a-L2)
	if (hasApproximateSolution(result.solutions)) return null;

	// Dans l'ordre et la forme de `solutionsLatex` : la ligne qu'elles accompagnent
	const values = sorted(result.solutions).map((s) => exactValueToShow(s.value));
	return approximateSolutionsLatex(values);
}

/** Une borne d'intervalle : `+\infty`, `-\infty`, sinon la valeur mise au propre. */
function boundLatex(value: MathNode, writing: SolutionWriting): string {
	if (isInfinity(value)) return value.sign === 'negative' ? '-\\infty' : '+\\infty';
	// Décimaux gardés dans les ln (`\ln(0.1)`, S1), comme un seuil
	const tidied = exactValueToShow(value);
	return hasLogarithm(tidied) ? toLatex(tidied) : solutionValueLatex(value, writing);
}

/**
 * Les bornes FINIES qui contiennent un ln, avec leur valeur approchée — dites
 * après un ensemble borné : `… \text{ avec } \dfrac{\ln(0.1)}{\ln(0.8)}
 * \approx 10.32`. Une borne qui revient n'est dite qu'une fois.
 */
export function logarithmicBounds(domain: Domain): { latex: string; text: string }[] {
	if (domain.kind !== 'interval_set') return [];
	const bounds: { latex: string; text: string }[] = [];
	for (const { lower, upper } of domain.intervals) {
		for (const { value } of [lower, upper]) {
			if (isInfinity(value)) continue;
			const latex = logarithmicValueLatex(value);
			const text = logarithmicValueText(value);
			if (latex === null || text === null || bounds.some((b) => b.latex === latex)) continue;
			bounds.push({ latex, text });
		}
	}
	return bounds;
}

/**
 * Les points qu'il manque à ℝ, quand l'ensemble EST ℝ privé d'un nombre fini
 * de points — `]-∞ ; 0[ ∪ ]0 ; +∞[` → [0], `]-∞ ; +∞[` → [] —, sinon `null`.
 *
 * ⚠️ Le solveur d'inéquations rend ℝ sous la forme d'un intervalle
 * `]-∞ ; +∞[` : `.résoudre x+1>x` affichait `S = ]-\infty ; +\infty[`, et
 * `x² > 0` `]-∞ ; 0[ ∪ ]0 ; +∞[` là où `.domaine 1/x` écrit `ℝ \ {0}`
 * (2026-10-08).
 */
function realLineExclusions(domain: IntervalSet): MathNode[] | null {
	const { intervals } = domain;
	const first = intervals[0];
	const last = intervals[intervals.length - 1];
	if (first === undefined || last === undefined) return null;
	if (!isInfinity(first.lower.value) || first.lower.value.sign !== 'negative') return null;
	if (!isInfinity(last.upper.value) || last.upper.value.sign === 'negative') return null;
	const gaps: MathNode[] = [];
	for (let i = 0; i + 1 < intervals.length; i++) {
		const upper = intervals[i].upper;
		const lower = intervals[i + 1].lower;
		// Deux intervalles qui se touchent en un point exclu des deux côtés
		if (upper.type !== 'open' || lower.type !== 'open') return null;
		if (toLatex(upper.value) !== toLatex(lower.value)) return null;
		gaps.push(upper.value);
	}
	return [...gaps, ...domain.excludedPoints.map((p) => p.value)];
}

/**
 * Le même ensemble, ℝ privé de points écrit comme tel : un `]-∞ ; +∞[` dont
 * les points manquants sont des `excludedPoints` — la forme que les
 * formateurs de domaine écrivent `ℝ` ou `ℝ \ {0}`, comme `.domaine`.
 * Tout autre ensemble est rendu inchangé.
 */
export function withRealLineWritten(domain: Domain): Domain {
	if (domain.kind !== 'interval_set') return domain;
	const missing = realLineExclusions(domain);
	const first = domain.intervals[0];
	const last = domain.intervals[domain.intervals.length - 1];
	if (missing === null || first === undefined || last === undefined) return domain;
	return {
		kind: 'interval_set',
		intervals: [{ kind: 'interval', lower: first.lower, upper: last.upper }],
		excludedPoints: missing.map((value) => ({ kind: 'excluded_point', value }))
	};
}

/**
 * L'ensemble des solutions d'une inéquation, en LaTeX, à la française :
 * `S = [0 ; 4[`, `S = ]-\infty ; -2] \cup [2 ; +\infty[`, `S = \emptyset`,
 * `S = \mathbb{R}` — la forme des conclusions de `pedagogical-solve`. Les
 * points exclus s'écrivent `\setminus \left\{ … \right\}`. `null` pour un
 * domaine qui n'est pas une réunion d'intervalles (condition, périodique).
 */
export function inequalitySolutionLatex(
	domain: Domain,
	variable?: string,
	writing: SolutionWriting = PLAIN_WRITING
): string | null {
	const threshold = variable === undefined ? null : thresholdLatex(domain, variable);
	if (threshold !== null) return threshold;
	switch (domain.kind) {
		case 'empty':
			return 'S = \\emptyset';
		case 'universal':
			return 'S = \\mathbb{R}';
		case 'interval_set': {
			if (domain.intervals.length === 0) return 'S = \\emptyset';
			const whole = realLineExclusions(domain);
			if (whole !== null) {
				if (whole.length === 0) return 'S = \\mathbb{R}';
				const points = whole.map((p) => solutionValueLatex(p, writing));
				return `S = \\mathbb{R} \\setminus \\left\\{ ${points.join(' \\,;\\, ')} \\right\\}`;
			}
			const intervals = domain.intervals.map((i) => {
				const open = i.lower.type === 'open' ? ']' : '[';
				const close = i.upper.type === 'open' ? '[' : ']';
				const lower = boundLatex(i.lower.value, writing);
				const upper = boundLatex(i.upper.value, writing);
				// [a ; a] est le singleton {a} (√x ≤ x : {0} ∪ [1 ; +∞[)
				if (open === '[' && close === ']' && lower === upper) return `\\{${lower}\\}`;
				return `${open}${lower} ; ${upper}${close}`;
			});
			const excluded = domain.excludedPoints.map((p) => solutionValueLatex(p.value, writing));
			const minus =
				excluded.length === 0
					? ''
					: ` \\setminus \\left\\{ ${excluded.join(' \\,;\\, ')} \\right\\}`;
			const set = intervals.join(' \\cup ');
			return `S = ${excluded.length > 0 && intervals.length > 1 ? `\\left(${set}\\right)` : set}${minus}`;
		}
		default:
			return null;
	}
}

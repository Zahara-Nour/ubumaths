/**
 * `.variations u` d'une suite EXPLICITE (chantier `registre-reference`, PR
 * « n entier », phase 0 validée par David le 2026-12-01) : plus de dérivée,
 * plus de réels. La différence u(n+1) − u(n) simplifiée, son signe sur les
 * rangs entiers à partir du premier, la conclusion en français, puis la limite
 * en +∞ (décision (3) de David).
 *
 * - signe établi par l'étude de signe du moteur, lu rang par rang :
 *   « croissante », « décroissante jusqu'au rang 2, croissante à partir du
 *   rang 2 ; plus petit terme u(2) = -4 », « u(2) = u(3) = -6 » ;
 * - signe non établi : deux écarts de signes STRICTS contraires parmi les
 *   premiers rangs prouvent « ni croissante ni décroissante » (`(-1)^n`,
 *   `sin(n)`) ;
 * - sinon, second chemin (validé par David le 2026-12-01) : la fonction
 *   x ↦ u(x), si elle est définie et de même sens sur TOUT [premier rang ; +∞[
 *   (`sqrt(n)`, `ln(n)`, `3^n/n`) : « x ↦ √x est croissante sur [0 ; +∞[, donc
 *   u est croissante » ;
 * - sinon refus honnête, jamais l'étude sur ℝ.
 *
 * Une suite géométrique (`3·2^n`, `0,5^n`) : la puissance a^(n+k) s'écrit
 * a^k · a^n, et a^n > 0 se met en facteur — le signe est celui de l'autre
 * facteur (`0,5^n(0,5 − 1)`).
 *
 * La limite en +∞ n'est dite que si la fonction de n en a une : u en a alors
 * la même. « Pas de limite » pour la fonction ne dirait rien de la suite
 * (`sin(πn)` vaut 0 à chaque rang).
 *
 * Appelé par le registre (`variations.command.ts`), que l'Atelier interroge aussi.
 */

import type { MathNode } from '../../types';
import type { SignAnalysisResult, Sign } from '../../sign/types';
import { analyzeSign } from '../../sign';
import { compile } from '../../eval/compile';
import { evaluate } from '../../eval/evaluate';
import { getVariables, substitute } from '../../eval/substitute';
import { add, func, multiply, number, power, relation, subtract, variable } from '../../factory';
import { isInfinity, isSuperscript } from '../../guards';
import { mapNode } from '../../transforms';
import { toCustom } from '../../custom-generator';
import { toLatex } from '../../latex-generator';
import { simplifyWithCondition } from '../../pedagogical-simplify/under-condition';
import { concludeLimit, expressionBody } from './limit-answer';
import { exactTermNode, writesDecimal } from './recurrence-exact';
import {
	exactRationalOf,
	firstRankOf,
	noFirstRankMessage,
	RANK,
	ranksOf,
	studiedFromSentence,
	valueInWords,
	type RankAnswer
} from './integer-ranks';
import type { Rational } from '../../normal/types';
import type { MonotonicInterval } from '../../variations/types';
import { computeVariations } from '../../variations/compute';
import { readableText } from '../../variations/display';
import { computeDomain } from '../../domain/compute';
import { studyDomain } from '../../domain/study';
import { formatInterval } from '../../domain/format';
import {
	endpointToNumber,
	isInfiniteEndpoint,
	isPositiveInfinityEndpoint
} from '#lib/math/intervals/endpoint.ts';
import { rationalToNode } from '../../common/numeric';

// =============================================================================
// Types
// =============================================================================

/** Le signe de u(n+1) − u(n) sur des rangs consécutifs. */
interface SignRun {
	readonly from: number;
	readonly to: number;
	readonly sign: Exclude<Sign, 'unknown'>;
}

// =============================================================================
// Constantes
// =============================================================================

/** La lettre qui tient la puissance a^n, mise en facteur. */
const POWER_FACTOR = '__puissance';

/** Les premiers rangs où l'on cherche deux écarts de signes contraires. */
const SEARCHED_RANKS = 50;

/** La lettre de la fonction x ↦ u(x) du second chemin. */
const REAL = 'x';

/** Un écart plus petit (relativement) ne tranche pas entre deux flottants. */
const STRICT_GAP = 1e-9;

// =============================================================================
// Fonctions — la commande
// =============================================================================

/**
 * L'argument d'une commande qui désigne une suite par son nom : `u`, `u(n)`,
 * `u_n`, `u_{n}` → `u` ; `null` sinon (`u(n)+1`, `n^2`, `u ; n`).
 */
export function sequenceNamed(argument: string): string | null {
	const match = /^([A-Za-z])(?:\s*(?:\\left)?\(\s*n\s*(?:\\right)?\)|_n|_\{\s*n\s*\})?$/.exec(
		argument.trim()
	);
	return match === null ? null : match[1];
}

/**
 * Les variations de la suite `name` de formule `body` (en n) : la différence
 * en LaTeX (la réponse), la conclusion et la limite (la note) — ou le refus.
 */
export function sequenceVariations(name: string, body: MathNode, startsAt = 0): RankAnswer {
	const defined = firstRankOf(body);
	if (defined === null) return { ok: false, message: noFirstRankMessage(name) };
	// `startsAt` : le rang de départ réglé sur la carte de l'Atelier
	const first = Math.max(defined, startsAt);
	const difference = differenceOf(body);
	const runs = signRuns(difference.signed, first);
	const conclusion =
		runs !== null
			? monotonyConclusion(name, body, runs, first)
			: alternationConclusion(name, body, first);
	// Second chemin : ni signe ni écarts contraires, la fonction x ↦ u(x)
	const byFunction = conclusion === null ? functionConclusion(name, body, first) : null;
	const said = conclusion ?? byFunction?.sentence ?? null;
	if (said === null) {
		return {
			ok: false,
			message: `Je ne sais pas trouver le signe de ${name}(n+1) − ${name}(n) sur les rangs : je ne conclus pas sur les variations de ${name}.`
		};
	}
	const limit = limitSentence(name, body);
	// Rang de départ de la carte au-delà du premier terme : u(first − 1) existe
	const note = [studiedFromSentence(name, first, defined), said, limit]
		.filter((sentence): sentence is string => sentence !== null)
		.join(' ');
	// Par la fonction : la réponse est la fonction, pas une différence qui ne conclut pas
	if (byFunction !== null) {
		return {
			ok: true,
			latex: `${REAL} \\mapsto ${toLatex(byFunction.body)}`,
			text: `${byFunction.written}\n${note}`,
			note
		};
	}
	const written = relation(
		'=',
		subtract(func(name, [add(variable(RANK), number('1'))]), func(name, [variable(RANK)])),
		difference.shown
	);
	return {
		ok: true,
		latex: toLatex(written),
		text: `${toCustom(written)}\n${note}`,
		note
	};
}

// =============================================================================
// Fonctions — la différence
// =============================================================================

/** u(n+1) : n remplacé UNE fois par n + 1. */
function nextTerm(body: MathNode): MathNode {
	return substitute(body, { [RANK]: add(variable(RANK), number('1')) }, { maxIterations: 1 });
}

/**
 * La différence à montrer, et l'expression dont le signe est celui de la
 * différence (la même, ou le facteur qui reste quand a^n > 0 est mis en facteur).
 */
function differenceOf(body: MathNode): { readonly shown: MathNode; readonly signed: MathNode } {
	const factored = geometricDifference(body);
	if (factored !== null) return factored;
	const shown = simplified(subtract(nextTerm(body), body));
	return { shown, signed: shown };
}

/** Un calcul interne : le résultat du moteur, même sans étape (`0,5n` → `n/2`). */
function simplified(node: MathNode): MathNode {
	return simplifyWithCondition(node, { withoutSteps: 'computed' }).shown;
}

/**
 * Une seule base a > 0, a ≠ 1, à des puissances linéaires c·n + k :
 * a^(c·n+k) = a^k · A, où A = a^(c·n) > 0 (`2^(n+1)`, `10^(-n)`, `2^(-n)`).
 * Différence homogène en A (`(0,5 − 1)A`) : son signe est celui du facteur.
 * `null` : pas de telle base, ou une puissance d'une autre forme.
 */
function geometricDifference(
	body: MathNode
): { readonly shown: MathNode; readonly signed: MathNode } | null {
	const found = singlePositiveBase(body);
	if (found === null) return null;
	const { base, slope } = found;
	const factor = variable(POWER_FACTOR);
	const withFactor = (node: MathNode): MathNode | null => {
		let failed = false;
		const replaced = mapNode(node, (n) => {
			if (!isSuperscript(n) || toCustom(n.base) !== toCustom(base)) return n;
			const linear = linearExponent(n.superscript);
			if (linear === null || !sameRational(linear.slope, slope)) {
				failed = true;
				return n;
			}
			return multiply(power(base, linear.constant), factor, 'dot');
		});
		return failed ? null : replaced;
	};
	const now = withFactor(body);
	const next = withFactor(nextTerm(body));
	if (now === null || next === null) return null;
	const inFactor = simplified(subtract(next, now));
	const exponent = sameRational(slope, { n: 1n, d: 1n })
		? variable(RANK)
		: simplified(multiply(rationalToNode(slope), variable(RANK), 'implicit'));
	const geometric = power(base, exponent);
	const atZero = exactRationalOf(simplified(substitute(inFactor, { [POWER_FACTOR]: number('0') })));
	// Pas homogène (`2^n + n`) : la différence, a^n rendu
	if (atZero === null || atZero.n !== 0n) {
		const shown = simplified(substitute(inFactor, { [POWER_FACTOR]: geometric }));
		return { shown, signed: shown };
	}
	const rest = simplified(substitute(inFactor, { [POWER_FACTOR]: number('1') }));
	const one = exactRationalOf(rest);
	const shown = one !== null && one.n === one.d ? geometric : multiply(rest, geometric, 'dot');
	return { shown, signed: rest };
}

/** Un exposant c·n + k (c rationnel non nul, k sans lettre), ou `null`. */
function linearExponent(
	exponent: MathNode
): { readonly slope: Rational; readonly constant: MathNode } | null {
	const at = (rank: number) => substitute(exponent, { [RANK]: number(String(rank)) });
	const [zero, one, two] = [at(0), at(1), at(2)].map(exactRationalOf);
	if (zero === null || one === null || two === null) return null;
	const slope = minus(one, zero);
	// Linéaire : la pente se retrouve entre 1 et 2
	if (slope.n === 0n || !sameRational(minus(two, one), slope)) return null;
	return { slope, constant: simplified(at(0)) };
}

function minus(a: Rational, b: Rational): Rational {
	return { n: a.n * b.d - b.n * a.d, d: a.d * b.d };
}

function sameRational(a: Rational, b: Rational): boolean {
	return a.n * b.d === b.n * a.d;
}

/** La base a > 0, a ≠ 1, sans lettre, de toutes les puissances en n — une seule, une seule pente. */
function singlePositiveBase(
	body: MathNode
): { readonly base: MathNode; readonly slope: Rational } | null {
	const bases = new Map<string, MathNode>();
	mapNode(body, (n) => {
		if (isSuperscript(n) && getVariables(n.superscript).has(RANK)) {
			bases.set(toCustom(n.base), n.base);
		}
		return n;
	});
	if (bases.size !== 1) return null;
	const [base] = bases.values();
	if (getVariables(base).size > 0) return null;
	let value: number;
	try {
		value = compile(base)({});
	} catch {
		return null;
	}
	if (!Number.isFinite(value) || value <= 0 || value === 1) return null;
	// La pente de la première puissance ; `withFactor` vérifie les autres
	let slope: Rational | null = null;
	mapNode(body, (n) => {
		if (slope === null && isSuperscript(n) && getVariables(n.superscript).has(RANK)) {
			slope = linearExponent(n.superscript)?.slope ?? null;
		}
		return n;
	});
	return slope === null ? null : { base, slope };
}

// =============================================================================
// Fonctions — le signe sur les rangs
// =============================================================================

/**
 * Le signe de la différence rang par rang, à partir de `first`, en suites de
 * rangs de même signe ; `null` si l'étude de signe ne l'établit pas pour TOUS
 * les rangs (un morceau de signe inconnu, un rang non couvert).
 */
function signRuns(difference: MathNode, first: number): SignRun[] | null {
	let analysis: SignAnalysisResult;
	try {
		analysis = analyzeSign(difference, { variable: RANK });
	} catch {
		return null;
	}
	const runs: SignRun[] = [];
	for (const { interval, sign } of analysis.signedIntervals) {
		const ranks = ranksOf(
			{ kind: 'interval_set', intervals: [interval], excludedPoints: [] },
			first
		);
		if (ranks === null) return null;
		if (ranks.length === 0) continue;
		if (sign === 'unknown') return null;
		for (const run of ranks) runs.push({ ...run, sign });
	}
	runs.sort((a, b) => a.from - b.from);
	// Tous les rangs, sans trou, du premier à +∞
	let expected = first;
	for (const run of runs) {
		if (run.from !== expected) return null;
		expected = run.to + 1;
	}
	if (expected !== Infinity) return null;
	return joinedRuns(runs);
}

function joinedRuns(runs: readonly SignRun[]): SignRun[] {
	const joined: SignRun[] = [];
	for (const run of runs) {
		const last = joined.at(-1);
		if (last !== undefined && last.sign === run.sign) {
			joined[joined.length - 1] = { ...last, to: run.to };
		} else {
			joined.push(run);
		}
	}
	return joined;
}

// =============================================================================
// Fonctions — conclure
// =============================================================================

const SIGN_WRITTEN: Readonly<Record<SignRun['sign'], string>> = {
	positive: '> 0',
	negative: '< 0',
	zero: '= 0'
};

const MONOTONY: Readonly<Record<SignRun['sign'], string>> = {
	positive: 'croissante',
	negative: 'décroissante',
	zero: 'constante'
};

/** « u(n+1) − u(n) < 0 pour n ≤ 1, > 0 pour n ≥ 2 : u est décroissante jusqu'au rang 2, … » */
function monotonyConclusion(
	name: string,
	body: MathNode,
	runs: readonly SignRun[],
	first: number
): string {
	const difference = `${name}(n+1) − ${name}(n)`;
	if (runs.length === 1) {
		const where = first === 0 ? 'pour tout n' : `pour tout n ≥ ${first}`;
		return `${difference} ${SIGN_WRITTEN[runs[0].sign]} ${where} : ${name} est ${MONOTONY[runs[0].sign]}.`;
	}
	const signs = runs.map((run) => `${SIGN_WRITTEN[run.sign]} pour ${rangeWritten(run, first)}`);
	const phrases = runs.map((run, index) => monotonyPhrase(name, body, run, index));
	const extremum = extremumPhrase(name, body, runs);
	// Un palier qui est aussi le plus petit (ou plus grand) terme se dit une seule fois
	const said = extremum !== null && runs.length === 3 ? [phrases[0], phrases[2]] : phrases;
	const described =
		runs[0].sign === 'zero' && runs[0].from === runs[0].to
			? `${said[0]}, puis ${name} est ${said.slice(1).join(', ')}`
			: `${name} est ${said.join(', ')}`;
	return `${difference} ${signs.join(', ')} : ${described}${extremum === null ? '' : ` ; ${extremum}`}.`;
}

/** `n = 2`, `n ≤ 1`, `n ≥ 3`, `2 ≤ n ≤ 5`. */
function rangeWritten(run: SignRun, first: number): string {
	if (run.from === run.to) return `n = ${run.from}`;
	if (run.to === Infinity) return `n ≥ ${run.from}`;
	if (run.from === first) return `n ≤ ${run.to}`;
	return `${run.from} ≤ n ≤ ${run.to}`;
}

/** Ce que fait u sur les rangs d'une suite de signes de la différence. */
function monotonyPhrase(name: string, body: MathNode, run: SignRun, index: number): string {
	const { from, to, sign } = run;
	if (sign === 'zero' && from === to) {
		return `${name}(${from}) = ${name}(${from + 1}) = ${termShown(body, from)}`;
	}
	const word = MONOTONY[sign];
	if (to === Infinity) return `${word} à partir du rang ${from}`;
	if (index === 0) return `${word} jusqu'au rang ${to + 1}`;
	return `${word} du rang ${from} au rang ${to + 1}`;
}

/**
 * Décroissante puis croissante : le plus petit terme ; l'inverse : le plus
 * grand. Un palier entre les deux (`u(3) = u(4) = 12`) : les deux termes.
 */
function extremumPhrase(name: string, body: MathNode, runs: readonly SignRun[]): string | null {
	const flat = runs.length === 3 && runs[1].sign === 'zero' && runs[1].from === runs[1].to;
	if (runs.length !== 2 && !flat) return null;
	const before = runs[0];
	const after = runs[runs.length - 1];
	const rank = flat ? runs[1].from : after.from;
	const value = termShown(body, rank);
	const terms = flat
		? `${name}(${rank}) = ${name}(${rank + 1}) = ${value}`
		: `${name}(${rank}) = ${value}`;
	if (before.sign === 'negative' && after.sign === 'positive') return `plus petit terme ${terms}`;
	if (before.sign === 'positive' && after.sign === 'negative') return `plus grand terme ${terms}`;
	return null;
}

/** Le terme de rang `rank`, exact. */
function termShown(body: MathNode, rank: number): string {
	const term = substitute(body, { [RANK]: number(String(rank)) });
	// Une suite écrite en décimaux garde ses décimaux (`0,3486784401`, pas une fraction)
	const exact = exactRationalOf(term);
	if (exact !== null) return toCustom(exactTermNode(exact, writesDecimal(body)));
	try {
		const result = evaluate(term);
		return toCustom(result.status === 'value' ? result.node : term);
	} catch {
		return toCustom(term);
	}
}

/**
 * Signe non établi : deux écarts de signes STRICTS contraires parmi les
 * premiers rangs prouvent que u n'est ni croissante ni décroissante. `null` :
 * on ne les trouve pas, on ne conclut pas.
 */
function alternationConclusion(name: string, body: MathNode, first: number): string | null {
	let term: (rank: number) => number;
	try {
		const compiled = compile(body);
		term = (rank) => compiled({ [RANK]: rank });
	} catch {
		return null;
	}
	const gaps: { readonly rank: number; readonly sign: 1 | -1 }[] = [];
	for (let rank = first; rank < first + SEARCHED_RANKS; rank++) {
		const [now, next] = [term(rank), term(rank + 1)];
		if (!Number.isFinite(now) || !Number.isFinite(next)) return null;
		const gap = next - now;
		if (Math.abs(gap) <= STRICT_GAP * Math.max(1, Math.abs(now), Math.abs(next))) continue;
		gaps.push({ rank, sign: gap > 0 ? 1 : -1 });
	}
	const [firstGap] = gaps;
	const opposite = gaps.find((gap) => gap.sign !== firstGap?.sign);
	if (firstGap === undefined || opposite === undefined) return null;
	const written = ({ rank, sign }: (typeof gaps)[number]) =>
		`${name}(${rank + 1}) ${sign > 0 ? '>' : '<'} ${name}(${rank})`;
	return `${name} n'est ni croissante ni décroissante : ${written(firstGap)} et ${written(opposite)}.`;
}

/**
 * Signe de la différence non trouvé : la fonction x ↦ u(x), quand elle est
 * définie sur tout [premier rang ; +∞[ et y garde le même sens (une dérivée
 * nulle au premier rang seulement ne change rien). C'est l'étude de fonction
 * de `.variations`, avec sa confiance : entre deux zéros TROUVÉS de la dérivée,
 * le signe peut être lu sur des valeurs. `null` : domaine troué ou non résolu,
 * zéros de la dérivée non trouvés, sens qui change ou inconnu — ou des termes
 * qui contredisent le sens trouvé (garde-fou).
 */
function functionConclusion(
	name: string,
	body: MathNode,
	first: number
): { readonly sentence: string; readonly body: MathNode; readonly written: string } | null {
	if (getVariables(body).has(REAL)) return null;
	const interval = `[${first} ; +∞[`;
	let pieces: readonly MonotonicInterval[];
	try {
		if (computeDomain(body, RANK).unresolved !== undefined) return null;
		const studied = studyDomain(interval, body, RANK);
		// Définie sur tout l'intervalle : ni trou, ni point exclu
		if (!studied.ok || formatInterval(studied.domain) !== interval) return null;
		const result = computeVariations(body, {
			variable: RANK,
			domain: studied.domain,
			includeBoundaryLimits: false
		});
		if (result.derivativeZerosUnresolved === true) return null;
		pieces = result.monotonicIntervals;
	} catch {
		return null;
	}
	const kept = pieces.filter((piece) => !isZeroAt(piece, first));
	const [firstPiece] = kept;
	const lastPiece = kept.at(-1);
	if (firstPiece === undefined || lastPiece === undefined) return null;
	// Les morceaux vont du premier rang à +∞ : jamais une conclusion sur une partie
	const { lower } = firstPiece.interval;
	if (isInfiniteEndpoint(lower.value) || endpointToNumber(lower.value) !== first) return null;
	if (!isPositiveInfinityEndpoint(lastPiece.interval.upper.value)) return null;
	const direction = firstPiece.monotonicity;
	if (direction !== 'increasing' && direction !== 'decreasing') return null;
	const expectedSign = direction === 'increasing' ? 'positive' : 'negative';
	if (kept.some((p) => p.monotonicity !== direction || p.derivativeSign !== expectedSign)) {
		return null;
	}
	if (!termsAgree(body, first, direction)) return null;
	const inReal = substitute(body, { [RANK]: variable(REAL) }, { maxIterations: 1 });
	const written = `${REAL} ↦ ${functionInWords(inReal)}`;
	const word = direction === 'increasing' ? 'croissante' : 'décroissante';
	return {
		sentence: `${written} est ${word} sur ${interval}, donc ${name} est ${word}.`,
		body: inReal,
		written
	};
}

/** Le morceau réduit au premier rang, où la dérivée s'annule. */
function isZeroAt(piece: MonotonicInterval, first: number): boolean {
	const { lower, upper } = piece.interval;
	return (
		piece.derivativeSign === 'zero' &&
		!isInfiniteEndpoint(lower.value) &&
		!isInfiniteEndpoint(upper.value) &&
		endpointToNumber(lower.value) === first &&
		endpointToNumber(upper.value) === first
	);
}

/** Garde-fou : aucun écart strict des premiers termes ne contredit le sens trouvé. */
function termsAgree(
	body: MathNode,
	first: number,
	direction: 'increasing' | 'decreasing'
): boolean {
	let term: (rank: number) => number;
	try {
		const compiled = compile(body);
		term = (rank) => compiled({ [RANK]: rank });
	} catch {
		return false;
	}
	for (let rank = first; rank < first + SEARCHED_RANKS; rank++) {
		const [now, next] = [term(rank), term(rank + 1)];
		// Un terme trop grand pour un flottant ne contredit rien
		if (!Number.isFinite(now) || !Number.isFinite(next)) return !Number.isNaN(now + next);
		const gap = next - now;
		if (Math.abs(gap) <= STRICT_GAP * Math.max(1, Math.abs(now), Math.abs(next))) continue;
		if (gap > 0 !== (direction === 'increasing')) return false;
	}
	return true;
}

/** La fonction dans une phrase : `√x`, `ln(x)/x`, `1/√x` — ni accolades ni `sqrt`. */
function functionInWords(body: MathNode): string {
	return valueInWords(readableText(body).replace(/sqrt\(([a-z])\)/g, '√$1'));
}

/** « Limite en +∞ : 0. », si la fonction de n en a une ; `null` sinon. */
function limitSentence(name: string, body: MathNode): string | null {
	try {
		const conclusion = concludeLimit({
			ast: body,
			variable: RANK,
			letter: RANK,
			point: { kind: 'infinite', sign: 'positive' },
			side: null,
			typedSide: null,
			body: expressionBody(body),
			subject: name
		});
		if (conclusion.kind !== 'valeur') return null;
		const { value } = conclusion;
		const shown = isInfinity(value) ? (value.sign === 'positive' ? '+∞' : '−∞') : toCustom(value);
		return `Limite en +∞ : ${shown}.`;
	} catch {
		return null;
	}
}

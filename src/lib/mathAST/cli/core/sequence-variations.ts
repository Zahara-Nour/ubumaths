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
 *   `sin(n)`) ; sinon refus honnête, jamais l'étude sur ℝ.
 *
 * Une suite géométrique (`3·2^n`, `0,5^n`) : la puissance a^(n+k) s'écrit
 * a^k · a^n, et a^n > 0 se met en facteur — le signe est celui de l'autre
 * facteur (`0,5^n(0,5 − 1)`).
 *
 * La limite en +∞ n'est dite que si la fonction de n en a une : u en a alors
 * la même. « Pas de limite » pour la fonction ne dirait rien de la suite
 * (`sin(πn)` vaut 0 à chaque rang).
 *
 * Partagé par le registre (`variations.command.ts`) et l'Atelier (`calcul.ts`).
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
import { exactRationalOf, firstRankOf, RANK, ranksOf, type RankAnswer } from './integer-ranks';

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

/** Le refus d'une suite dont on ne trouve pas de premier rang. */
export function noFirstRankMessage(name: string): string {
	return `Je ne sais pas calculer les termes de ${name} : je ne trouve pas son premier rang.`;
}

/**
 * Les variations de la suite `name` de formule `body` (en n) : la différence
 * en LaTeX (la réponse), la conclusion et la limite (la note) — ou le refus.
 */
export function sequenceVariations(name: string, body: MathNode): RankAnswer {
	const first = firstRankOf(body);
	if (first === null) return { ok: false, message: noFirstRankMessage(name) };
	const difference = differenceOf(body);
	const runs = signRuns(difference.signed, first);
	const conclusion =
		runs !== null
			? monotonyConclusion(name, body, runs, first)
			: alternationConclusion(name, body, first);
	if (conclusion === null) {
		return {
			ok: false,
			message: `Je ne sais pas trouver le signe de ${name}(n+1) − ${name}(n) sur les rangs : je ne conclus pas sur les variations de ${name}.`
		};
	}
	const limit = limitSentence(name, body);
	const note = limit === null ? conclusion : `${conclusion} ${limit}`;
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

function simplified(node: MathNode): MathNode {
	return simplifyWithCondition(node).shown;
}

/**
 * Une seule base a > 0, a ≠ 1, à des puissances n + k : a^(n+k) = a^k · A, où
 * A = a^n > 0. Différence homogène en A (`(0,5 − 1)A`) : son signe est celui du
 * facteur. `null` : pas de telle base, ou une puissance d'une autre forme.
 */
function geometricDifference(
	body: MathNode
): { readonly shown: MathNode; readonly signed: MathNode } | null {
	const base = singlePositiveBase(body);
	if (base === null) return null;
	const factor = variable(POWER_FACTOR);
	const withFactor = (node: MathNode): MathNode | null => {
		let failed = false;
		const replaced = mapNode(node, (n) => {
			if (!isSuperscript(n) || toCustom(n.base) !== toCustom(base)) return n;
			const shift = simplified(subtract(n.superscript, variable(RANK)));
			if (getVariables(shift).size > 0) {
				failed = true;
				return n;
			}
			return multiply(power(base, shift), factor, 'dot');
		});
		return failed ? null : replaced;
	};
	const now = withFactor(body);
	const next = withFactor(nextTerm(body));
	if (now === null || next === null) return null;
	const inFactor = simplified(subtract(next, now));
	const geometric = power(base, variable(RANK));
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

/** La base a > 0, a ≠ 1, sans lettre, de toutes les puissances en n de la formule — une seule. */
function singlePositiveBase(body: MathNode): MathNode | null {
	const bases = new Map<string, MathNode>();
	mapNode(body, (n) => {
		if (isSuperscript(n) && getVariables(n.superscript).has(RANK))
			bases.set(toCustom(n.base), n.base);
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
	return Number.isFinite(value) && value > 0 && value !== 1 ? base : null;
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
	const described =
		runs[0].sign === 'zero' && runs[0].from === runs[0].to
			? `${phrases[0]}, puis ${name} est ${phrases.slice(1).join(', ')}`
			: `${name} est ${phrases.join(', ')}`;
	const extremum = extremumPhrase(name, body, runs);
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

/** Décroissante puis croissante : le plus petit terme ; l'inverse : le plus grand. */
function extremumPhrase(name: string, body: MathNode, runs: readonly SignRun[]): string | null {
	if (runs.length !== 2) return null;
	const [before, after] = runs;
	const rank = after.from;
	if (before.sign === 'negative' && after.sign === 'positive') {
		return `plus petit terme ${name}(${rank}) = ${termShown(body, rank)}`;
	}
	if (before.sign === 'positive' && after.sign === 'negative') {
		return `plus grand terme ${name}(${rank}) = ${termShown(body, rank)}`;
	}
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

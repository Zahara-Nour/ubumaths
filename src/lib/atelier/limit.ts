/**
 * Atelier — `.limite` : ce que l'Atelier ajoute au calcul du registre
 *
 * La lecture de `EXPR en POINT`, le calcul (`evaluateLimit`), les phrases et
 * les refus vivent dans `mathAST/cli/core/limit-answer.ts`, que la commande
 * `limit` du registre appelle aussi (chantier `registre-reference`, Q1) : le
 * registre rend la valeur seule, l'Atelier affiche la formule
 * `\lim\limits_{x\to 1}\dfrac{x^2-1}{x-1} = 2` (syntaxe et réponses tranchées
 * par David le 2026-10-14, L1-L6).
 *
 * Ici, ce qui est propre à l'Atelier :
 * - une fonction de l'atelier garde son nom : `\lim f(x)` (L6), dans sa lettre ;
 * - une suite ne se cherche qu'en +∞ ;
 * - l'ensemble choisi d'une fonction (`sur [0;+∞[`) impose le côté ou refuse ;
 * - une valeur de l'atelier se lit après `en` (`en a`) ;
 * - « Comment ? » : les étapes de `pedagogical-limits`, seulement quand elles
 *   concluent la réponse de la ligne (`limit-steps.ts`).
 *
 * @module atelier/limit
 */

import type { Atelier } from './atelier.svelte';
import type { CalcResult } from './calcul';
import type { MathNode } from '#lib/mathAST/types.ts';
import type { LimitDirection } from '#lib/mathAST/limits/types.ts';
import {
	concludeLimit,
	expressionBody,
	limitApproach,
	limitLetter,
	pointTextOf,
	readLimitPoint,
	relationRefusal,
	splitLimitLine,
	typedExpressionRefusal,
	type LimitBody,
	type LimitPoint
} from '#lib/mathAST/cli/core/limit-answer.ts';
import { parse as parseCommandExpression } from '#lib/mathAST/cli/core/pipeline.ts';
import { getVariables } from '#lib/mathAST/eval/substitute.ts';
import type { Domain } from '#lib/mathAST/domain/types.ts';
import { containsValue } from '#lib/mathAST/domain/algebra.ts';
import { evaluateNodeToApproximatedNumber } from '#lib/mathAST/eval/evaluate.ts';
import { astOf } from './parse';
import { listCitedMessage } from './list-cited';
import {
	citedIntervalDomain,
	composedMessage,
	intervalDomainOf,
	intervalText,
	outsideIntervalMessage,
	type CitedInterval
} from './interval';
import { INTERNAL_LETTER, typedLetterOf } from './letter';
import { limitSteps, type LimitQuestion as StepsQuestion, type LimitSteps } from './limit-steps';

// =============================================================================
// Types
// =============================================================================

/** Ce que `.limite` attend de l'atelier. */
export interface LimitContext {
	readonly atelier: Atelier;
	/** Les noms de l'atelier remplacés par leurs expressions ; `null` si illisible. */
	readonly substitute: (text: string) => string | null;
	/** Le message d'une expression illisible, commun aux commandes. */
	readonly unreadable: string;
}

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Exécuter `.limite EXPR en POINT`.
 *
 * Les erreurs de saisie sont des refus ; « Je ne sais pas » et « Pas de
 * limite » sont des RÉPONSES (la commande a bien tourné), comme
 * `.factoriser` qui ne sait pas factoriser.
 */
export function limitCommand(context: LimitContext, input: string, typed: string): CalcResult {
	const { atelier } = context;
	// `.limite u` d'une suite explicite, sans point : en +∞ (phase 0 des suites, question 5)
	// Une récurrence aussi : elle reçoit alors le refus de `.limite u en +∞`
	const citedKind = citedObject(atelier, typed)?.kind;
	const withoutPoint =
		!/\sen(?:\s|$)/.test(` ${typed.trim()}`) &&
		(citedKind === 'sequence' || citedKind === 'refused');
	const line = splitLimitLine(withoutPoint ? `${typed.trim()} en +∞` : typed);
	if (!line.ok) return { kind: 'refus', message: line.message };
	const typedExpression = line.expression;

	const reading = readLimitPoint(line.point, context.substitute);
	if (!reading.ok) return { kind: 'refus', message: reading.message };
	const { point, variable: typedVariable } = reading.value;
	let side = reading.value.side;

	const unreadableTyped = typedExpressionRefusal(typedExpression);
	if (unreadableTyped !== null) return { kind: 'refus', message: unreadableTyped };
	// Une liste citée comme un nombre : la règle des cartes (`listCitedMessage`)
	const typedAst = astOf(typedExpression, 'command', atelier.functionNames);
	const listed =
		typedAst === null ? null : listCitedMessage(atelier.objects, getVariables(typedAst));
	if (listed !== null) return { kind: 'refus', message: listed };

	// L6 : une fonction (ou une suite) de l'atelier citée seule garde son nom
	const cited = citedObject(atelier, typedExpression);
	if (cited?.kind === 'refused') return { kind: 'refus', message: cited.message };

	const substituted = context.substitute(
		cited === null ? withSequenceCalls(atelier, typedExpression) : cited.bare
	);
	const ast = substituted === null ? undefined : parseCommandExpression(substituted).ast;
	if (ast === undefined) return { kind: 'refus', message: context.unreadable };
	const relation = relationRefusal(ast);
	if (relation !== null) return { kind: 'refus', message: relation };

	let variable: string;
	let shownLetter: string;
	if (cited !== null) {
		if (typedVariable !== null && typedVariable !== cited.letter) {
			return {
				kind: 'refus',
				message: `${cited.name} s'écrit avec la lettre ${cited.letter} : .limite ${cited.name} en ${cited.letter}=${reading.pointText}.`
			};
		}
		variable = cited.variable;
		shownLetter = cited.letter;
	} else {
		const guessed = limitLetter(ast, typedVariable, reading.pointText, typedExpression);
		if (!guessed.ok) return { kind: 'refus', message: guessed.message };
		variable = guessed.letter;
		shownLetter = guessed.letter;
	}

	// Une suite n'a de limite qu'en +∞, citée seule ou dans une expression (`2u_n`)
	const sequence =
		cited?.kind === 'sequence' ? cited.name : citedSequence(atelier, typedExpression);
	if (sequence !== null && !(point.kind === 'infinite' && point.sign === 'positive')) {
		const example = cited === null ? typedExpression : sequence;
		return {
			kind: 'refus',
			message: `${sequence} est une suite : sa limite se cherche en +∞ (.limite ${example} en +∞).`
		};
	}

	// I4 : l'ensemble choisi d'une fonction (`f(x) = x^2 sur [0;+∞[`), comme
	// `.évaluer` et `.intégrer` ; un bord se prend du côté intérieur
	const restricted = restrictedDomain(atelier, cited, typedExpression, shownLetter);
	if (restricted?.kind === 'composed') {
		return { kind: 'refus', message: composedMessage(restricted) };
	}
	if (restricted !== null) {
		const guarded = sideWithin(restricted, point, side, reading.pointText);
		if (!guarded.ok) return { kind: 'refus', message: guarded.message };
		side = guarded.side;
	}

	// Le calcul commun au registre : la valeur et sa formule, ou une phrase
	const body = shownBody(cited, typedAst ?? ast, shownLetter);
	const conclusion = concludeLimit({
		ast,
		variable,
		letter: shownLetter,
		point,
		side,
		typedSide: reading.value.side,
		body,
		subject: cited?.kind === 'function' ? cited.name : null
	});

	// « Comment ? » : les étapes portent sur l'expression, dans la lettre de
	// l'élève ; une fonction ou une suite citée seule garde son nom
	const direction: LimitDirection = side ?? 'both';
	const question: StepsQuestion = {
		expression: ast,
		variable,
		letter: shownLetter,
		approach: limitApproach(point),
		direction,
		subject: cited === null ? null : body.latex.replace(/\\left|\\right/g, '')
	};

	if (conclusion.kind === 'phrase') {
		// Seul « pas de limite » expliqué : les deux côtés, que la ligne écrit
		const explained =
			conclusion.sides === undefined
				? null
				: limitSteps(question, { kind: 'sides', ...conclusion.sides });
		return {
			kind: 'commande',
			input,
			output: conclusion.output,
			...(conclusion.latex !== undefined && { latex: conclusion.latex }),
			...stepsField(explained)
		};
	}
	const explained = limitSteps(question, {
		kind: 'value',
		value: conclusion.value,
		impliedSide: conclusion.impliedSide
	});
	return {
		kind: 'commande',
		input,
		output: conclusion.output,
		latex: conclusion.latex,
		...stepsField(explained)
	};
}

/** Les étapes et leur résumé, quand il y en a — sinon rien, pas de clé `undefined`. */
function stepsField(explained: LimitSteps | null): Partial<LimitSteps> {
	if (explained === null) return {};
	return explained.summary === undefined
		? { steps: explained.steps }
		: { steps: explained.steps, summary: explained.summary };
}

/** Ce que `.limite` cite seul : une fonction ou une suite de l'atelier. */
type CitedObject =
	| {
			readonly kind: 'function' | 'sequence';
			/** Le nom montré : `f`, `f'`, `u`. */
			readonly name: string;
			/** Ce qu'on remplace par l'expression RANGÉE : `f`, `f'`, `u`. */
			readonly bare: string;
			/** La lettre de l'élève, à l'affichage : `t` pour f(t) = 1/t, `n`. */
			readonly letter: string;
			/** La lettre du calcul : x pour une fonction (rangée en x), n pour une suite. */
			readonly variable: string;
			/** Le nom de la fonction dont vient l'ensemble choisi (`f` pour `f'`). */
			readonly base: string;
	  }
	| { readonly kind: 'refused'; readonly message: string };

/** `f`, `f'`, `f(t)`, `u_n`, `u(n)` : un nom, ses primes, un appel ou un indice. */
const CITED_ALONE = /^([A-Za-z](?:_\d+)?)(['′]*)\s*(?:\(([^()]*)\)|_\{?\s*([A-Za-z])\s*\}?)?$/;

/**
 * La fonction ou la suite de l'atelier citée SEULE, sinon `null` (`f(x)+1`
 * est une expression).
 *
 * Une fonction se lit `f`, `f'` ou `f(<sa lettre>)` : son expression RANGÉE
 * (en x) est calculée en x, et montrée dans sa lettre — `f(t)` avec
 * f(t) = 1/t donne `\lim_{t\to 0^+} f(t)`. Un autre argument (`f(t)` quand
 * f s'écrit en x, `f(2x)`) n'est pas « f seule » : `null`, l'expression se
 * calcule substituée, dans sa lettre — et `citedIntervalDomain` refuse la
 * composée d'une fonction à ensemble choisi. Une suite se lit `u`, `u_n` ou
 * `u(n)`, calculée en n.
 */
function citedObject(atelier: Atelier, typed: string): CitedObject | null {
	const match = CITED_ALONE.exec(typed.trim());
	if (match === null) return null;
	const [, base, primeMarks, argument, index] = match;
	const object = atelier.get(base);
	const primes = "'".repeat(primeMarks.length);
	const name = `${base}${primes}`;
	if (object?.kind === 'function' && index === undefined) {
		const letter = typedLetterOf(atelier, object);
		const call = argument?.trim();
		// Un autre argument (`f(t)` avec f en x, `f(2x)`) : une expression, calculée
		// substituée dans SA lettre ; une composée d'une fonction à ensemble y est refusée
		if (call !== undefined && call !== letter) return null;
		return { kind: 'function', name, bare: name, letter, variable: INTERNAL_LETTER, base };
	}
	if (object?.kind === 'sequence' && primes === '') {
		const letter = typedLetterOf(atelier, object);
		const written = (argument ?? index)?.trim();
		if (written !== undefined && written !== letter) return null;
		if (object.mode === 'recurrence') {
			return {
				kind: 'refused',
				message: `${base} est une suite récurrente : .limite ne sait pas encore en calculer la limite.`
			};
		}
		return { kind: 'sequence', name, bare: base, letter, variable: letter, base };
	}
	return null;
}

/**
 * L'ensemble choisi des fonctions citées (I4), ou `null` : celui de la
 * fonction citée seule, sinon celui des fonctions de l'expression
 * (`citedIntervalDomain` — une composée y est refusée).
 */
function restrictedDomain(
	atelier: Atelier,
	cited: CitedObject | null,
	typed: string,
	letter: string
): CitedInterval | null {
	const get = (name: string) => atelier.get(name);
	if (cited?.kind === 'function') {
		const domain = intervalDomainOf(get(cited.base));
		return domain === null
			? null
			: { kind: 'restricted', domain, name: cited.name, conditions: [] };
	}
	if (cited !== null) return null;
	return citedIntervalDomain(get, typed, letter);
}

/**
 * Le point est-il au bord ou dans l'ensemble choisi ? Le côté, s'il n'est
 * pas tapé, devient le côté intérieur d'un bord (`en 0` sur [0 ; +∞[ → 0⁺) ;
 * un côté tapé hors de l'ensemble, un point loin de lui : refus.
 */
function sideWithin(
	cited: { readonly domain: Domain; readonly name: string },
	point: LimitPoint,
	side: 'left' | 'right' | null,
	pointText: string
): { ok: true; side: 'left' | 'right' | null } | { ok: false; message: string } {
	const set = intervalText(cited.domain);
	if (point.kind === 'infinite') {
		// Un grand nombre du bon signe : un ensemble borné de ce côté ne le contient pas
		const far = point.sign === 'positive' ? 1e12 : -1e12;
		return containsValue(cited.domain, far)
			? { ok: true, side }
			: {
					ok: false,
					message: `${cited.name} n'est pas définie au voisinage de ${pointText} : son ensemble de définition est ${set}.`
				};
	}
	let at: number;
	try {
		at = evaluateNodeToApproximatedNumber(point.node);
	} catch {
		return { ok: true, side };
	}
	const step = 1e-9 * Math.max(1, Math.abs(at));
	const leftIn = containsValue(cited.domain, at - step);
	const rightIn = containsValue(cited.domain, at + step);
	const shown = pointTextOf(point, null);
	if (!leftIn && !rightIn) {
		return { ok: false, message: outsideIntervalMessage(cited.name, shown, cited.domain) };
	}
	if ((side === 'left' && !leftIn) || (side === 'right' && !rightIn)) {
		const where = side === 'left' ? 'à gauche' : 'à droite';
		return {
			ok: false,
			message: `${cited.name} n'est pas définie ${where} de ${shown} : son ensemble de définition est ${set}.`
		};
	}
	if (side !== null || (leftIn && rightIn)) return { ok: true, side };
	return { ok: true, side: leftIn ? 'left' : 'right' };
}

/** Ce qui suit `\lim` : `f(t)`, `f'(x)`, `u_n`, sinon l'expression tapée. */
function shownBody(cited: CitedObject | null, expression: MathNode, letter: string): LimitBody {
	if (cited?.kind === 'function') {
		const call = `${cited.name}(${letter})`;
		return { latex: call, text: call };
	}
	if (cited?.kind === 'sequence') {
		const sub = cited.name.includes('_') ? `(${cited.name})_${letter}` : `${cited.name}_${letter}`;
		return { latex: sub.replace(/[()]/g, (p) => (p === '(' ? '\\left(' : '\\right)')), text: sub };
	}
	return expressionBody(expression);
}

/** Le nom de la première suite de l'atelier que cite l'expression tapée (`u_k + 1`), sinon `null`. */
function citedSequence(atelier: Atelier, typed: string): string | null {
	for (const object of atelier.objects) {
		if (object.kind !== 'sequence') continue;
		if (new RegExp(`(?<![A-Za-z_\\\\])${object.name}(?![A-Za-z0-9])`).test(typed))
			return object.name;
	}
	return null;
}

/**
 * `u_n`, `u_{k}` d'une suite de l'atelier → `u(n)`, `u(k)` : la substitution
 * compose un APPEL (`(1/k)`), alors que `u_n` deviendrait `(1/n)_n`, un
 * indice illisible (`.limite u_n + 1 en +∞`).
 */
function withSequenceCalls(atelier: Atelier, typed: string): string {
	let text = typed;
	for (const object of atelier.objects) {
		if (object.kind !== 'sequence') continue;
		const indexed = new RegExp(`(?<![A-Za-z_\\\\])${object.name}_\\{?\\s*([A-Za-z])\\s*\\}?`, 'g');
		text = text.replace(indexed, `${object.name}($1)`);
	}
	return text;
}

/**
 * Asymptotes Command (`.asymptotes`, PR C10b-4 du chantier `registre-reference`)
 *
 * Les asymptotes d'une courbe, exactes quand les limites le sont : une phrase
 * par asymptote, verticales (x croissant), horizontales, obliques, courbes
 * (`.asymptotes (2x+1)/(x-1)` → « Asymptote verticale : x = 1. Asymptote
 * horizontale : y = 2 en -∞ et en +∞. »). Le calcul est dans
 * `mathAST/analysis/asymptotes.ts` ; la commande lit la ligne et écrit la
 * réponse.
 *
 * Syntax: .asymptotes expr[ dans I][ pour variable]
 *
 * - limite que le moteur ne sait pas : asymptote approchée, dite comme telle
 *   (« Asymptote horizontale (approchée) : y ≈ 1.5708 en +∞ ») — Q-C10b4-1 (a) ;
 * - infinité de verticales : la famille (« x = π/2 + kπ, k ∈ ℤ »), ou la liste
 *   de celles de l'intervalle `dans` — Q-C10b4-2 (a) ;
 * - `dans I` ne restreint que les verticales.
 *
 * Réponse rangée : `asymptotes`, pour la vue Graphe.
 */

import { BaseCommand } from './base-command';
import type { CommandContext, CommandResult, ErrorCode } from '../types';
import type { AnswerAsymptote } from '../web/types';
import type { MathNode } from '../../types';
import { parse } from '../core/pipeline';
import { withSessionValues } from '../core/session-values';
import {
	bareFunctionMessage,
	bareFunctionName,
	chosenVariable,
	keywordCommandLabel,
	readCommandArguments
} from '../core/variable-argument';
import {
	asymptotesOf,
	type Asymptote,
	type AsymptoteFamily,
	type AsymptoteInterval
} from '../../analysis/asymptotes';
import { tangentLine } from '../../analysis/tangent';
import {
	add,
	multiply,
	number,
	opposite,
	power,
	subtract,
	variable as variableNode
} from '../../factory';
import { numericNode } from '../../common/numeric';
import { toLatex } from '../../latex-generator';
import { flattenSumShallow } from '../../flatten';
import { readableText, withPiSymbol } from '../core/limit-answer';
import { approximateTrimmed } from './variations-points';
import { PARAMETER_DEPENDS } from './solve.command';
import { freeParameters } from '../core/integral-parameters';
import { dependsOnMessage } from '../core/parameter-refusal';
import { parseStudentDomain } from '../../domain/validation/parse-student-domain';
import { UNREADABLE_STUDY_DOMAIN } from '../../domain/study';
import { endpointToNumber } from '#lib/math/intervals/endpoint.ts';
import type { Domain } from '../../domain/types';

// =============================================================================
// Constantes
// =============================================================================

/** Le nom de chaque nature d'asymptote, en tête de sa phrase. */
const LEAD: Readonly<Record<Asymptote['kind'], string>> = {
	vertical: 'Asymptote verticale',
	horizontal: 'Asymptote horizontale',
	oblique: 'Asymptote oblique',
	curve: 'Courbe asymptote'
};

/** Le refus quand les verticales ne se trouvent pas, sans intervalle à balayer. */
const VERTICALS_UNKNOWN = (label: string, typed: string) =>
	`Je ne sais pas trouver les asymptotes verticales : donne un intervalle, comme ${label} ${typed} dans [-10 ; 10].`;

// =============================================================================
// Fonctions
// =============================================================================

/** Un refus. */
function refused(code: ErrorCode, message: string): CommandResult {
	return { success: false, output: '', error: { code, message } };
}

/** Un nombre arrondi à 4 décimales (règle du bouton ≈), sans `-0`. */
function rounded(value: number): number {
	const result = Number(value.toFixed(4));
	return Object.is(result, -0) ? 0 : result;
}

/** Un nœud sans ses « − » de tête, et la parité de leur nombre. */
function withoutMinus(node: MathNode): { node: MathNode; negative: boolean } {
	let negative = false;
	let bare = node;
	while (bare.type === 'opposite') {
		negative = !negative;
		bare = bare.operand;
	}
	return { node: bare, negative };
}

/**
 * Le texte d'un terme : un coefficient fractionnaire s'écrit sans ambiguïté
 * (revue) — `x/2`, `-x/2` (numérateur 1), `(2/3)x`, `-(2/3)x` ; jamais
 * `-1/2x`, qui se lit −1/(2x). Les autres termes : `readableText`.
 */
function termText(term: MathNode): string {
	const outer = withoutMinus(term);
	if (outer.node.type === 'multiplication') {
		const left = withoutMinus(outer.node.left);
		if (left.node.type === 'division') {
			const numerator = withoutMinus(left.node.numerator);
			const denominator = left.node.denominator;
			if (numerator.node.type === 'number' && denominator.type === 'number') {
				const negative = (outer.negative !== left.negative) !== numerator.negative;
				const sign = negative ? '-' : '';
				const rest = readableText(outer.node.right);
				const factor = /^[A-Za-z0-9^]+$/.test(rest) ? rest : `(${rest})`;
				return numerator.node.value === '1'
					? `${sign}${factor}/${denominator.value}`
					: `${sign}(${numerator.node.value}/${denominator.value})${factor}`;
			}
		}
	}
	return readableText(term);
}

/**
 * Le texte d'un nœud exact : `π/2`, `-3π/2`, `x + 5`, `x^2 + x + 1` — les
 * termes d'une somme séparés par des espaces, comme dans les phrases.
 */
function textOf(node: MathNode): string {
	const terms = flattenSumShallow(node);
	const written = terms
		.map(({ sign, term }, index) => {
			const text = termText(term);
			if (index === 0) return sign === '-' ? `-${text}` : text;
			return `${sign === '-' ? '-' : '+'} ${text}`;
		})
		.join(' ');
	// `(3π)/2` → `3π/2`
	return withPiSymbol(written).replace(/\((-?\d*π)\)/g, '$1');
}

/**
 * Un polynôme écrit du plus haut degré au plus bas (`x^2 + x + 1`,
 * `0.5x^2 - 3`), ses coefficients arrondis : une courbe asymptote approchée.
 */
function polynomialNode(coefficients: readonly number[], variable: string): MathNode {
	let written: MathNode | null = null;
	for (let k = coefficients.length - 1; k >= 0; k--) {
		const c = rounded(coefficients[k]);
		if (c === 0) continue;
		const magnitude = Math.abs(c);
		const letter = variableNode(variable);
		const xPower = k === 0 ? null : k === 1 ? letter : power(letter, number(String(k)));
		const term =
			xPower === null
				? numericNode(magnitude)
				: magnitude === 1
					? xPower
					: multiply(numericNode(magnitude), xPower, 'implicit');
		if (written === null) written = c < 0 ? opposite(term) : term;
		else written = c < 0 ? subtract(written, term) : add(written, term);
	}
	return written ?? number('0');
}

/** La famille, en texte et en LaTeX : `π/2 + kπ`, `π/4 + kπ/2`. */
function familyWriting(family: AsymptoteFamily): { text: string; latex: string } {
	const base = { text: textOf(family.base), latex: toLatex(family.base) };
	const period = { text: textOf(family.period), latex: toLatex(family.period) };
	// `kπ`, `2kπ`, `kπ/2` ; une autre période : `k·(…)`
	const multiple = /^(\d*)π(\/\d+)?$/.exec(period.text);
	const periodText =
		multiple !== null ? `${multiple[1]}kπ${multiple[2] ?? ''}` : `k·(${period.text})`;
	const latexMultiple = /^(\d*) ?\\pi$/.exec(period.latex);
	const latexFraction = /^\\dfrac\{(\d*) ?\\pi\}\{(\d+)\}$/.exec(period.latex);
	const periodLatex =
		latexMultiple !== null
			? `${latexMultiple[1]}k\\pi`
			: latexFraction !== null
				? `\\dfrac{${latexFraction[1]}k\\pi}{${latexFraction[2]}}`
				: `k \\cdot \\left(${period.latex}\\right)`;
	const zero = family.baseValue === 0;
	return {
		text: zero ? periodText : `${base.text} + ${periodText}`,
		latex: zero ? periodLatex : `${base.latex} + ${periodLatex}`
	};
}

/** Le membre de droite d'une asymptote, en texte et en LaTeX, et sa relation (= ou ≈). */
function equationOf(
	asymptote: Asymptote,
	variable: string
): { text: string; latex: string; approached: boolean } {
	const letter = asymptote.kind === 'vertical' ? variable : 'y';
	if (asymptote.family !== undefined) {
		const written = familyWriting(asymptote.family);
		return {
			text: `${letter} = ${written.text}`,
			latex: `${letter} = ${written.latex}`,
			approached: false
		};
	}
	if (!asymptote.approached && asymptote.exact !== undefined) {
		return {
			text: `${letter} = ${textOf(asymptote.exact)}`,
			latex: `${letter} = ${toLatex(asymptote.exact)}`,
			approached: false
		};
	}
	// Approchée : 4 décimales, zéros de fin retirés
	const [p, m] = asymptote.coefficients;
	if (asymptote.kind === 'vertical' || asymptote.kind === 'horizontal') {
		const shown = approximateTrimmed(p);
		const text = shown?.text ?? String(rounded(p));
		const latex = shown?.latex ?? String(rounded(p));
		return { text: `${letter} ≈ ${text}`, latex: `${letter} \\approx ${latex}`, approached: true };
	}
	const node =
		asymptote.kind === 'oblique'
			? tangentLine(numericNode(rounded(m)), numericNode(rounded(p)), variable)
			: polynomialNode(asymptote.coefficients, variable);
	return {
		text: `${letter} ≈ ${textOf(node)}`,
		latex: `${letter} \\approx ${toLatex(node)}`,
		approached: true
	};
}

/** Ce qui suit l'équation : le côté (`en -∞ et en +∞`, `(à droite)`). */
function sideWriting(asymptote: Asymptote): { text: string; latex: string } {
	if (asymptote.kind === 'vertical') {
		if (asymptote.side === 'both') return { text: '', latex: '' };
		const side = asymptote.side === 'left' ? 'à gauche' : 'à droite';
		return { text: ` (${side})`, latex: `\\text{ (${side})}` };
	}
	switch (asymptote.side) {
		case 'both':
			return { text: ' en -∞ et en +∞', latex: '\\text{ en }-\\infty\\text{ et en }+\\infty' };
		case 'left':
			return { text: ' en -∞', latex: '\\text{ en }-\\infty' };
		case 'right':
			return { text: ' en +∞', latex: '\\text{ en }+\\infty' };
	}
}

/** L'asymptote rangée pour la vue Graphe. */
function stored(asymptote: Asymptote, latex: string): AnswerAsymptote {
	const family = asymptote.family;
	return {
		kind: asymptote.kind,
		side: asymptote.side,
		approached: asymptote.approached,
		coefficients: asymptote.coefficients,
		latex,
		...(family !== undefined && {
			family: {
				base: family.baseValue,
				period: family.periodValue,
				latex: familyWriting(family).latex
			}
		})
	};
}

/** Lire `dans I` : l'appartenance et les bornes, ou `null` (illisible). */
function intervalOf(written: string, variable: string): AsymptoteInterval | null {
	const read = parseStudentDomain(written, variable);
	if (!read.success) return null;
	return intervalOfDomain(read.domain);
}

/** Un ensemble lu, en intervalle d'étude des verticales. */
function intervalOfDomain(domain: Domain): AsymptoteInterval | null {
	if (domain.kind === 'universal') {
		return { contains: () => true, min: -Infinity, max: Infinity };
	}
	if (domain.kind !== 'interval_set' || domain.intervals.length === 0) return null;
	const pieces = domain.intervals.map((piece) => ({
		lower: endpointToNumber(piece.lower.value),
		upper: endpointToNumber(piece.upper.value)
	}));
	if (pieces.some((piece) => Number.isNaN(piece.lower) || Number.isNaN(piece.upper))) return null;
	// L'adhérence : une verticale à une borne ouverte est dans l'étude (revue :
	// `ln(x) dans ]0 ; +∞[` disait « Aucune asymptote. ») ; un point exclu aussi
	const near = (a: number, b: number) => Math.abs(a - b) <= 1e-12 * Math.max(1, Math.abs(a));
	return {
		contains: (x) =>
			pieces.some(
				(piece) =>
					(x >= piece.lower || near(x, piece.lower)) && (x <= piece.upper || near(x, piece.upper))
			),
		min: Math.min(...pieces.map((piece) => piece.lower)),
		max: Math.max(...pieces.map((piece) => piece.upper))
	};
}

// =============================================================================
// Asymptotes Command
// =============================================================================

export class AsymptotesCommand extends BaseCommand {
	readonly name = 'asymptotes';
	readonly aliases = ['asymptote'] as const;
	readonly description = 'Asymptotes d’une courbe : .asymptotes expr[ dans I]';
	readonly usage = 'asymptotes <expression>[ dans <intervalle>][ pour <variable>]';
	readonly requiresAst = false;

	execute(ctx: CommandContext): CommandResult {
		const input = ctx.input.trim();
		const label = keywordCommandLabel('asymptotes');
		// Tapée seule : un refus écrit pour l'élève (V247)
		if (!input)
			return refused(
				'INPUT_REFUSED',
				'Il manque la fonction : écris-la après « asymptotes », comme asymptotes (2x+1)/(x-1).'
			);

		// `sin x` sans parenthèses : refusé, jamais lu s·i·n·x (décision de David)
		const bare = bareFunctionName(input);
		if (bare !== null) return refused('BARE_FUNCTION', bareFunctionMessage(bare));

		const reading = readCommandArguments('asymptotes', input);
		if (!reading.ok) return refused('COMMAND_SYNTAX', reading.message);
		const { expression, variable: explicitVariable, interval: within } = reading.args;

		const parserOptions = ctx.evalState
			? { evalState: ctx.evalState, expandFunctions: true }
			: undefined;
		const parsed = parse(expression, parserOptions);
		if (parsed.errors.length > 0 || !parsed.ast) {
			return refused(
				'PARSE_ERROR',
				parsed.errors[0]?.message ?? "Erreur d'analyse de l'expression"
			);
		}

		const chosen = chosenVariable(explicitVariable, parserOptions, {
			node: parsed.ast,
			bound: ctx.evalState?.bindings.keys(),
			label
		});
		if (!chosen.ok) return refused('AMBIGUOUS_VARIABLE', chosen.message);
		const variable = chosen.variable;

		const analyzed = withSessionValues(parsed.ast, ctx.evalState, { variable });
		// Une lettre non posée (`a/x`) : les asymptotes dépendent d'elle
		const parameters = freeParameters(analyzed, variable);
		if (parameters.length > 0) return refused(PARAMETER_DEPENDS, dependsOnMessage(parameters));

		const interval = within === null ? null : intervalOf(within, variable);
		if (within !== null && interval === null) {
			return refused('COMMAND_SYNTAX', UNREADABLE_STUDY_DOMAIN);
		}

		const study = asymptotesOf(analyzed, variable, interval);
		if (!study.ok) return refused('INPUT_REFUSED', VERTICALS_UNKNOWN(label, expression));
		return this.answer(study.asymptotes, variable);
	}

	/** La réponse : une phrase par asymptote, et les asymptotes rangées. */
	private answer(asymptotes: readonly Asymptote[], variable: string): CommandResult {
		if (asymptotes.length === 0) {
			return {
				success: true,
				output: 'Aucune asymptote.',
				answer: '\\text{Aucune asymptote.}',
				asymptotes: []
			};
		}
		const texts: string[] = [];
		const latexes: string[] = [];
		const kept: AnswerAsymptote[] = [];
		for (const asymptote of asymptotes) {
			const equation = equationOf(asymptote, variable);
			const side = sideWriting(asymptote);
			const lead =
				asymptote.family !== undefined
					? 'Asymptotes verticales'
					: `${LEAD[asymptote.kind]}${equation.approached ? ' (approchée)' : ''}`;
			const tail = asymptote.family !== undefined ? ', k ∈ ℤ' : side.text;
			const latexTail = asymptote.family !== undefined ? ',\\ k \\in \\mathbb{Z}' : side.latex;
			texts.push(`${lead} : ${equation.text}${tail}.`);
			latexes.push(`\\text{${lead} : } ${equation.latex}${latexTail}`);
			kept.push(stored(asymptote, equation.latex));
		}
		return {
			success: true,
			output: texts.join(' '),
			answer: latexes.join(' \\text{ ; } '),
			asymptotes: kept
		};
	}
}

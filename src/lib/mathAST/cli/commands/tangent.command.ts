/**
 * Tangent Command (`.tangente`, PR C10b-3 du chantier `registre-reference`)
 *
 * La tangente à la courbe de f au point d'abscisse a : y = f'(a)(x − a) + f(a),
 * réduite et exacte (`.tangente x^2-4x+1 en 1` → y = -2x). Le calcul est dans
 * `mathAST/analysis/tangent.ts` ; la commande lit la ligne et écrit la réponse.
 *
 * Syntax: .tangent expr en a[ pour variable]
 *
 * - dérivée non calculable (`|x − 2|`) : tangente approchée, ou un angle (refus
 *   qui dit les deux pentes) — Q-C10b3-1 (a) de David ;
 * - pente infinie (`√x` en 0) : « Tangente verticale en 0 : x = 0 », sans pente
 *   rangée (`verticalTangent`) — Q-C10b3-2 (a) ;
 * - f non définie ou discontinue en a : refus.
 *
 * Réponse rangée : `points[0]` = le point de contact, `points[0].slope` = la pente.
 */

import { BaseCommand } from './base-command';
import type { CommandContext, CommandResult, ErrorCode } from '../types';
import type { AnswerCoordinate, AnswerPoint } from '../web/types';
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
import { tangentAt, tangentLine, type TangentValue } from '../../analysis/tangent';
import { toCustom } from '../../custom-generator';
import { toLatex } from '../../latex-generator';
import { numericNode } from '../../common/numeric';
import { computeNumericValue } from '../../eval/numeric-value';
import { containsVariable } from '../../common/contains-variable';
import { exactCoordinate } from './solve-points';
import { approximateTrimmed } from './variations-points';
import { PARAMETER_DEPENDS } from './solve.command';
import { freeParameters } from '../core/integral-parameters';
import { dependsOnMessage } from '../core/parameter-refusal';

// =============================================================================
// Constantes
// =============================================================================

/**
 * Le code des refus de la tangente (pas de tangente en ce point) : un refus du
 * registre écrit pour l'élève, que l'Atelier montre tel quel.
 */
const NO_TANGENT: ErrorCode = 'INPUT_REFUSED';

/** Un point écrit avec une unité : `45°`, `45[°]`, `45\unit{°}`. */
const POINT_WITH_UNIT = /°|\[|\\unit\b/;

/** Un point infini : `∞`, `\infty`. */
const POINT_INFINITE = /∞|\\infty\b/;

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

/** Une pente mesurée, écrite dans un refus : `-1`, `0.5`. */
function slopeText(value: number): string {
	return String(rounded(value));
}

/** Une coordonnée : exacte quand l'écriture exacte est connue, sinon approchée. */
function coordinateOf(value: TangentValue, decimal: boolean): AnswerCoordinate | null {
	if (value.exact !== undefined) {
		const exact = exactCoordinate(value.exact, decimal, value.value);
		if (exact !== null) return exact;
	}
	return approximateTrimmed(value.value);
}

// =============================================================================
// Tangent Command
// =============================================================================

export class TangentCommand extends BaseCommand {
	readonly name = 'tangent';
	readonly aliases = ['tangente'] as const;
	readonly description = 'Tangente à une courbe en un point : .tangente expr en a';
	readonly usage = 'tangent <expression> en <a>[ pour <variable>]';
	readonly requiresAst = false;

	execute(ctx: CommandContext): CommandResult {
		const input = ctx.input.trim();
		const label = keywordCommandLabel('tangent');
		// Tapée seule : un refus écrit pour l'élève (V247)
		if (!input)
			return refused(
				'INPUT_REFUSED',
				'Il manque la fonction : écris-la après « tangente », avec le point, comme tangente x^2-4x+1 en 1.'
			);

		// `sin x` sans parenthèses : refusé, jamais lu s·i·n·x (décision de David)
		const bare = bareFunctionName(input);
		if (bare !== null) return refused('BARE_FUNCTION', bareFunctionMessage(bare));

		const reading = readCommandArguments('tangent', input);
		if (!reading.ok) return refused('COMMAND_SYNTAX', reading.message);
		const { expression, variable: explicitVariable, center, centerText } = reading.args;
		// Le point tapé : un nombre, ou une valeur exacte (`\pi/4`, `sqrt(2)`, V207)
		const pointText = centerText ?? (center === null ? null : String(center));
		if (pointText === null) {
			return refused('COMMAND_SYNTAX', `Écris le point : ${label} ${expression} en 1`);
		}
		// Le point dans les phrases : π et °, jamais `\pi` ni `[°]`
		const pointShown = pointText
			.replace(/\\pi(?![a-zA-Z])/g, 'π')
			.replace(/\[°\]|\\unit\{°\}/g, '°');
		// Revue de V207 : un angle en degrés se lirait `cos(45°)x + …` (faux), un
		// infini « dépend de ∞ » — deux refus de syntaxe
		if (POINT_WITH_UNIT.test(pointText)) {
			return refused(
				'COMMAND_SYNTAX',
				`Le point est un nombre, sans unité : en π/4, pas en ${pointShown}.`
			);
		}
		if (POINT_INFINITE.test(pointText)) {
			return refused('COMMAND_SYNTAX', 'Le point est un nombre réel, pas « ∞ ».');
		}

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
		// Une fonction de la session dans le point (`en f(2)`) : développée
		const point = parse(pointText, parserOptions);
		if (point.errors.length > 0 || !point.ast) {
			return refused('PARSE_ERROR', `Le point « ${pointShown} » est illisible.`);
		}

		const chosen = chosenVariable(explicitVariable, parserOptions, {
			node: parsed.ast,
			bound: ctx.evalState?.bindings.keys(),
			label
		});
		if (!chosen.ok) return refused('AMBIGUOUS_VARIABLE', chosen.message);
		const variable = chosen.variable;

		const analyzed = withSessionValues(parsed.ast, ctx.evalState, { variable });
		// Une lettre non posée (`a x^2 en 1`) : la tangente dépend d'elle — le
		// refus de `.integrate` et `.solve`, pas « non définie » (revue de la PR)
		const pointValue = withSessionValues(point.ast, ctx.evalState);
		if (containsVariable(pointValue, variable)) {
			return refused(
				'COMMAND_SYNTAX',
				`Le point ne doit pas contenir ${variable} : un nombre, ou une valeur exacte (en \\pi/4, en sqrt(2)).`
			);
		}
		const parameters = [
			...new Set([...freeParameters(analyzed, variable), ...freeParameters(pointValue, variable)])
		];
		if (parameters.length > 0) return refused(PARAMETER_DEPENDS, dependsOnMessage(parameters));
		const pointNumber = computeNumericValue(pointValue);
		if (pointNumber === null || !Number.isFinite(pointNumber)) {
			return refused('COMMAND_SYNTAX', `Le point « ${pointShown} » n’est pas un nombre réel.`);
		}
		// Un point décimal tapé (`en 0.5`) : les valeurs exactes s'écrivent en décimal
		return this.answer(analyzed, variable, pointValue, pointShown, pointText.includes('.'));
	}

	/** La réponse, d'après l'étude de la tangente. */
	private answer(
		expression: MathNode,
		variable: string,
		at: MathNode,
		pointText: string,
		decimal: boolean
	): CommandResult {
		const study = tangentAt(expression, variable, at);
		switch (study.kind) {
			case 'undefined':
				return refused(
					NO_TANGENT,
					`Pas de tangente en ${pointText} : la fonction n’est pas définie en ${pointText}.`
				);
			case 'discontinuous':
				return refused(
					NO_TANGENT,
					`Pas de tangente en ${pointText} : la fonction n’est pas continue en ${pointText}.`
				);
			case 'corner':
				return refused(
					NO_TANGENT,
					`Pas de tangente en ${pointText} : la courbe fait un angle (pente ${slopeText(study.left)} à gauche, ${slopeText(study.right)} à droite).`
				);
			case 'unknown':
				return refused(
					NO_TANGENT,
					`Je ne sais pas calculer la pente de la tangente en ${pointText}.`
				);
			case 'vertical': {
				const contact = this.contact(study.x, study.y, decimal);
				if (contact === null)
					return refused(NO_TANGENT, `Je ne sais pas écrire le point de contact.`);
				return {
					success: true,
					output: `Tangente verticale en ${contact.x.text} : ${variable} = ${contact.x.text}`,
					answer: `${variable} = ${contact.x.latex}`,
					points: [contact],
					verticalTangent: true
				};
			}
			case 'line': {
				const contact = this.contact(study.x, study.y, decimal);
				const slope = coordinateOf(study.slope, decimal);
				if (contact === null || slope === null) {
					return refused(NO_TANGENT, `Je ne sais pas écrire le point de contact.`);
				}
				const exactSlope = study.exact ? study.slope.exact : undefined;
				const exactIntercept = study.exact ? study.intercept.exact : undefined;
				const points: AnswerPoint[] = [{ ...contact, slope }];
				if (exactSlope !== undefined && exactIntercept !== undefined) {
					const line = tangentLine(exactSlope, exactIntercept, variable);
					return {
						success: true,
						output: `Tangente en ${contact.x.text} : y = ${toCustom(line)}`,
						answer: `y = ${toLatex(line)}`,
						ast: line,
						points
					};
				}
				// Mesurée : pente et ordonnée à l'origine arrondies à 4 décimales dans
				// le texte seulement ; la droite rangée (tracée) garde les valeurs
				// pleines, et passe par le point de contact (revue de la PR)
				const shown = tangentLine(
					numericNode(rounded(study.slope.value)),
					numericNode(rounded(study.intercept.value)),
					variable
				);
				const drawn = tangentLine(
					numericNode(study.slope.value),
					numericNode(study.intercept.value),
					variable
				);
				return {
					success: true,
					output: `Tangente approchée : y ≈ ${toCustom(shown)}`,
					answer: `y \\approx ${toLatex(shown)}`,
					ast: drawn,
					points,
					approached: true
				};
			}
		}
	}

	/** Le point de contact, rangé, ou `null` si l'une des coordonnées ne s'écrit pas. */
	private contact(x: TangentValue, y: TangentValue, decimal: boolean): AnswerPoint | null {
		const abscissa = coordinateOf(x, decimal);
		const ordinate = coordinateOf(y, decimal);
		return abscissa === null || ordinate === null
			? null
			: { id: 'point1', x: abscissa, y: ordinate };
	}
}

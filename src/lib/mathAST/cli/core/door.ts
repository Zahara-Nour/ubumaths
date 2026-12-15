/**
 * La porte du registre des commandes (ADR 0046).
 *
 * Le registre parle la **langue interne** : point décimal, virgule
 * séparatrice. Un humain tape et lit la **langue de saisie** : virgule
 * décimale, « ; » entre les arguments d'un appel. La porte traduit dans les
 * deux sens, et elle seule : ni une commande, ni un outil.
 *
 * - `readTyped` : la ligne tapée → la langue interne, ou le refus à dire ;
 * - `writeTyped` : la réponse du registre → l'écriture française.
 *
 * Le « ; » d'une commande (`dans [0 ; 1]`, `en a=1 ; b=2`, `.diff x^2 ; t`) est
 * sa ponctuation : il n'est pas traduit (Q-F1, David, 2026-11-29).
 *
 * @module cli/core/door
 */

import type {
	AnswerCoordinate,
	AnswerTabulation,
	ReplExecutionResult,
	TabulationCell
} from '../web/types';
import {
	commaRefusal,
	decimalCommaInput,
	decimalCommaLatex,
	decimalCommaProse,
	decimalCommaText
} from './decimal-comma';
import type { TypedLine } from './typed-line';
import { isLawLine } from './law-lines';

// =============================================================================
// Constantes
// =============================================================================

/** Les commandes de séries : `12,15,9` y reçoit sa forme corrigée (`12 ; 15 ; 9`). */
const SERIES_COMMAND = /^\s*\.(?:stats|linreg)(?:\s|$)/i;

// =============================================================================
// Fonctions
// =============================================================================

/** Ce que le morceau lu admet : forme corrigée d'une série, refus des couples. */
export interface TypedPartOptions {
	/** Commande de séries : `12,15,9` reçoit sa forme corrigée (`12 ; 15 ; 9`) */
	readonly series?: boolean;
	/** `(1 ; 2)`, `{1 ; 2}` refusés : une ligne de calcul ne lit pas les couples */
	readonly couples?: boolean;
}

/**
 * Un MORCEAU de ligne (l'argument d'une commande, une ligne de calcul déjà
 * substituée), en langue interne — ou le refus, qui cite la ligne entière.
 *
 * C'est la lecture de l'Atelier : il fait ses substitutions (noms, termes de
 * suite) entre la ligne tapée et l'appel au registre, et passe ici ce qu'il
 * en reste.
 *
 * @param part - Le morceau à lire
 * @param line - La ligne tapée, que le refus redit corrigée
 * @example
 * readTypedPart('2x = 0,6', '.résoudre 2x = 0,6')  // { ok: true, text: '2x = 0.6' }
 * readTypedPart('max(1,5)', '.développer max(1,5)') // { ok: false, message: '… max(1 ; 5)' }
 */
export function readTypedPart(
	part: string,
	line: string,
	options: TypedPartOptions = {}
): TypedLine {
	const refused = commaRefusal(part, line, options);
	if (refused !== null) return { ok: false, message: refused };
	return { ok: true, text: decimalCommaInput(part) };
}

/**
 * La ligne tapée, en langue interne.
 *
 * @example
 * readTyped('.solve 2x = 0,6')  // { ok: true, text: '.solve 2x = 0.6' }
 * readTyped('max(1,5 ; 2)')     // { ok: true, text: 'max(1.5 , 2)' }
 * readTyped('.stats 1,2,3')     // { ok: false, message: 'Pour séparer des valeurs, …' }
 */
export function readTyped(line: string): TypedLine {
	// Une ligne de loi est déjà dans la langue du bloc ```loi (`0,3`, « ; ») — PR C8b
	if (isLawLine(line)) return { ok: true, text: line };
	return readTypedPart(line, line.trim(), { series: SERIES_COMMAND.test(line) });
}

/** Une coordonnée d'un point rangé, écrite à la française (`-1,8414`, `-1{,}8414`). */
function writtenCoordinate(coordinate: AnswerCoordinate): AnswerCoordinate {
	return {
		...coordinate,
		text: decimalCommaText(coordinate.text),
		latex: decimalCommaLatex(coordinate.latex)
	};
}

/** Une case d'un tableau de valeurs, écrite comme `output` (`0,25`, `≈ 0,8415`). */
function writtenCell(cell: TabulationCell): TabulationCell {
	return {
		...cell,
		text: decimalCommaText(cell.text),
		...(cell.latex !== undefined && { latex: decimalCommaLatex(cell.latex) }),
		...(cell.approximate !== undefined && { approximate: decimalCommaText(cell.approximate) })
	};
}

/** Le tableau de `.tabulate` (PR C8c) : bornes et cases à la française. */
function writtenTabulation(tabulation: AnswerTabulation): AnswerTabulation {
	return {
		...tabulation,
		from: decimalCommaText(tabulation.from),
		to: decimalCommaText(tabulation.to),
		step: decimalCommaText(tabulation.step),
		shortOf: tabulation.shortOf === null ? null : decimalCommaText(tabulation.shortOf),
		rows: tabulation.rows.map((row) => ({
			...row,
			x: writtenCell(row.x),
			image: row.image === null ? null : writtenCell(row.image)
		}))
	};
}

/**
 * La réponse du registre, décimaux écrits à la française (`0,5`, `0{,}5`).
 *
 * L'arbre (`ast`, `quantityAst`) n'est pas une écriture : il ne change pas.
 */
export function writeTyped(result: ReplExecutionResult): ReplExecutionResult {
	const latex = (value: string | undefined) =>
		value === undefined ? undefined : decimalCommaLatex(value);
	const written = {
		latex: latex(result.latex),
		answer: latex(result.answer),
		decimal: latex(result.decimal),
		fullDecimal: latex(result.fullDecimal),
		approximateLatex: latex(result.approximateLatex),
		exactLatex: latex(result.exactLatex)
	};
	return {
		...result,
		output: result.success ? decimalCommaText(result.output) : decimalCommaProse(result.output),
		...Object.fromEntries(Object.entries(written).filter(([, value]) => value !== undefined)),
		// Les grandeurs rangées s'écrivent comme `output` (`2,29`)
		...(result.quantities !== undefined && {
			quantities: result.quantities.map((quantity) => ({
				...quantity,
				text: decimalCommaText(quantity.text)
			}))
		}),
		// Les points aussi : texte comme `output`, LaTeX comme `latex` (`-1{,}8414`)
		...(result.points !== undefined && {
			points: result.points.map((point) => ({
				...point,
				x: writtenCoordinate(point.x),
				y: writtenCoordinate(point.y),
				...(point.slope !== undefined && { slope: writtenCoordinate(point.slope) })
			}))
		}),
		...(result.integral !== undefined && { integral: writtenCoordinate(result.integral) }),
		...(result.tabulation !== undefined && { tabulation: writtenTabulation(result.tabulation) }),
		// Les asymptotes rangées : leur équation comme `latex` (`y \approx 1{,}5708`)
		...(result.asymptotes !== undefined && {
			asymptotes: result.asymptotes.map((asymptote) => ({
				...asymptote,
				latex: decimalCommaLatex(asymptote.latex),
				...(asymptote.family !== undefined && {
					family: { ...asymptote.family, latex: decimalCommaLatex(asymptote.family.latex) }
				})
			}))
		}),
		...(result.frequencyRows !== undefined && {
			frequencyRows: result.frequencyRows.map((row) => ({
				value: { ...row.value, text: decimalCommaText(row.value.text) },
				count: { ...row.count, text: decimalCommaText(row.count.text) },
				frequency: { ...row.frequency, text: decimalCommaText(row.frequency.text) },
				cumulativeCount: {
					...row.cumulativeCount,
					text: decimalCommaText(row.cumulativeCount.text)
				}
			}))
		}),
		// Les prévisions (V188) : valeur donnée, nom et phrase comme `output` (`y pour x = 5,5`)
		...(result.predictions !== undefined && {
			predictions: result.predictions.map((prediction) => ({
				...prediction,
				given: decimalCommaText(prediction.given),
				sentence: decimalCommaText(prediction.sentence),
				result:
					prediction.result === null
						? null
						: {
								...prediction.result,
								label: decimalCommaText(prediction.result.label),
								text: decimalCommaText(prediction.result.text)
							}
			}))
		}),
		// La phrase d'à côté cite l'hypothèse tapée (`x ≠ 0,5 ne garantit pas …`)
		...(result.note !== undefined && { note: decimalCommaProse(result.note) }),
		...(result.underCondition !== undefined && {
			underCondition: {
				...result.underCondition,
				answer: decimalCommaLatex(result.underCondition.answer)
			}
		}),
		...(result.restriction !== undefined && {
			restriction: {
				...result.restriction,
				answer: decimalCommaLatex(result.restriction.answer)
			}
		}),
		...(result.error !== undefined && {
			error: { ...result.error, message: decimalCommaProse(result.error.message) }
		})
	};
}

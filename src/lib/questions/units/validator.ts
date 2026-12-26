/**
 * Unit System - Answer Validation
 * =================================
 *
 * Provides answer validation functionality for quantity answers,
 * comparing user input with expected answers while accounting for:
 * - Unit conversions (e.g., 1 km = 1000 m)
 * - Numeric precision (PrecisionType from question types)
 * - Required unit enforcement (exact symbol match)
 *
 * @module questions/units/validator
 */

import {
	parseLatexQuantity,
	extractUnitFromLatex,
	parseUnitExpression,
	readsAsNumber
} from './parser';
import { unitWritingProblem } from '#lib/mathAST/units/parser.ts';
import {
	UNIT_FEEDBACK,
	ambiguousUnitMessage,
	requiredUnitMessage,
	unknownUnitMessage,
	wrongMagnitudeMessage
} from './feedback';
import {
	malformedNumberQuantity,
	normalizeStudentQuantity,
	studentNumericLatex
} from './student-input';
import { readStudentCalculation, type StudentCalculation } from './student-calculation';
import {
	calendarExpectedIn,
	readCompositeDuration,
	singleExpectedDuration,
	type DurationFormIssue
} from './composite-duration';
import { compareQuantities, type Tolerance } from './quantity-comparison';
import { isDuration, unitsAreCompatible } from './operations';
import type { PrecisionType } from '#lib/questions/types.ts';
import type { Unit } from './types';
import { convertAffine } from '#lib/mathAST/units/conversion.ts';
import {
	judgeRounding,
	roundToPrecision,
	roundingFeedback,
	type RoundingVerdict
} from '#lib/questions/rounding.ts';

// ============================================================================
// TYPES
// ============================================================================

/**
 * Result of answer validation
 */
export interface ValidationResult {
	isCorrect: boolean;
	feedback: string | null;
	errorType?: 'invalid_input' | 'incompatible_units' | 'wrong_unit' | 'wrong_value' | 'wrong_both';
	/**
	 * Vrai quand c'est l'UNITÉ qui est en cause (grandeur différente, unité
	 * oubliée, unité imposée non utilisée, écriture ambiguë ou inconnue) :
	 * `feedback` porte alors un message destiné à l'élève (`./feedback`).
	 */
	unitAtFault?: boolean;
	/**
	 * Vrai quand c'est l'ÉCRITURE de la durée composée qui est en cause, pas
	 * l'unité (« 2,5 h 15 min ») : `feedback` porte un message destiné à l'élève.
	 */
	durationWritingAtFault?: boolean;
	/**
	 * Vrai quand seule l'ÉCRITURE DU NOMBRE est en cause, devant l'unité
	 * (`36, mm`, `,036 m`), la valeur relue étant juste : l'appelant donne le message de forme.
	 */
	numberWritingAtFault?: boolean;
	/**
	 * Vrai quand c'est l'ARRONDI qui est en cause (trop de décimales ou de
	 * chiffres significatifs) : `feedback` porte un message destiné à l'élève
	 * (« Arrondis au centième. »).
	 */
	roundingAtFault?: boolean;
	/**
	 * Arrondi en cause ET réponse qui, arrondie, redonne l'attendu : seul
	 * l'arrondi manque → mauvaise forme (violation `rounding`, cf. questions/rounding)
	 */
	onlyRoundingMissing?: boolean;
	/**
	 * Durée composée lue (« 2 h 15 min ») : défaut de FORME à signaler si la
	 * valeur est juste (perfectible ou mauvaise forme, cf. `./composite-duration`).
	 */
	durationFormIssue?: DurationFormIssue;
	parsed: {
		value: number | null;
		unit: string | null;
	} | null;
	expected: {
		value: number | null;
		unit: string | null;
	} | null;
}

// ============================================================================
// DEFAULT MESSAGES
// ============================================================================

// Les messages où l'UNITÉ est en cause vivent dans `./feedback` (textes figés).
const DEFAULT_MESSAGES = {
	invalidInput: 'Réponse invalide : vérifier le format.',
	incorrectValue: 'Valeur incorrecte.',
	wrongBoth: 'Valeur et unité incorrectes.'
};

// ============================================================================
// PRECISION → TOLERANCE CONVERSION
// ============================================================================

/**
 * Convert PrecisionType to Tolerance for compareQuantities.
 * Only 'tolerance' type maps directly. The rounding types (decimal,
 * significant, magnitude) are judged by `judgeRoundedQuantity`, after the
 * exact comparison.
 */
function precisionToTolerance(precision?: PrecisionType): Tolerance | undefined {
	if (!precision || precision.type === 'none') return undefined;
	if (precision.type === 'tolerance') {
		return precision.mode === 'absolute'
			? { absolute: precision.tolerance }
			: { relative: precision.tolerance };
	}
	// decimal, significant, magnitude: jugés par judgeRoundedQuantity
	return undefined;
}

/** Écart relatif sous lequel deux flottants sont le même arrondi */
const SAME_ROUNDED_VALUE = 1e-9;

/**
 * Verdict d'une grandeur ARRONDIE (`decimal`, `significant`, `magnitude`),
 * comparée dans l'unité attendue — la précision porte sur elle.
 *
 * Le décompte des décimales tapées n'a de sens que dans l'unité attendue :
 * écrite dans une autre unité (314 cm pour des mètres), seule la valeur
 * convertie est comparée à l'arrondi. Exception : une unité seulement DÉCALÉE
 * (298,5 K pour des °C) est jugée dans l'unité de l'élève (cf. isPureOffsetConversion).
 *
 * @param numericLatex - partie numérique tapée si l'unité est celle attendue, sinon null
 */
function judgeRoundedQuantity(
	userValueInExpectedUnit: number,
	expectedValue: number,
	precision: Extract<PrecisionType, { type: 'decimal' | 'significant' | 'magnitude' }>,
	numericLatex: string | null
): RoundingVerdict {
	if (precision.type === 'magnitude') {
		const scale = 10 ** precision.digits;
		const user = Math.round(userValueInExpectedUnit / scale) * scale;
		const expected = Math.round(expectedValue / scale) * scale;
		const gap = Math.abs(user - expected);
		return { isCorrect: gap <= SAME_ROUNDED_VALUE * Math.max(Math.abs(user), Math.abs(expected)) };
	}
	// Autre unité : pas d'écriture à compter, la valeur seule est jugée
	const verdict = judgeRounding(
		numericLatex ?? '',
		userValueInExpectedUnit,
		expectedValue,
		precision
	);
	if (verdict.isCorrect || verdict.feedback) return verdict;
	// Valeur plus précise que l'arrondi demandé (3141,59 mm pour « au centième de m ») :
	// c'est l'arrondi qui manque, pas la valeur qui est fausse.
	const roundedUser = roundToPrecision(userValueInExpectedUnit, precision);
	const roundedExpected = roundToPrecision(expectedValue, precision);
	const scale = Math.max(Math.abs(roundedUser), Math.abs(roundedExpected));
	if (Math.abs(roundedUser - roundedExpected) <= SAME_ROUNDED_VALUE * scale) {
		return { isCorrect: false, feedback: roundingFeedback(precision), onlyRoundingMissing: true };
	}
	return verdict;
}

/**
 * Vrai quand les deux unités ne diffèrent que d'un DÉCALAGE (même échelle,
 * origines différentes : °C ↔ K). °C ↔ °F change aussi d'échelle : faux.
 */
function isPureOffsetConversion(
	from: { coefficient: number; offset?: number },
	to: { coefficient: number; offset?: number }
): boolean {
	const sameScale = Math.abs(from.coefficient - to.coefficient) <= 1e-9 * Math.abs(to.coefficient);
	return sameScale && (from.offset ?? 0) !== (to.offset ?? 0);
}

/** Résultat d'une grandeur arrondie, à partir du verdict d'arrondi */
function roundedQuantityResult(
	verdict: RoundingVerdict,
	parsed: NonNullable<ValidationResult['parsed']>,
	expected: NonNullable<ValidationResult['expected']>,
	duration: ReturnType<typeof readCompositeDuration> | null
): ValidationResult {
	if (verdict.feedback) {
		return {
			isCorrect: false,
			feedback: verdict.feedback,
			errorType: 'wrong_value',
			roundingAtFault: true,
			...(verdict.onlyRoundingMissing ? { onlyRoundingMissing: true } : {}),
			parsed,
			expected
		};
	}
	if (!verdict.isCorrect) {
		return {
			isCorrect: false,
			feedback: DEFAULT_MESSAGES.incorrectValue,
			errorType: 'wrong_value',
			parsed,
			expected
		};
	}
	return {
		isCorrect: true,
		feedback: null,
		...(duration?.kind === 'duration' && duration.issue
			? { durationFormIssue: duration.issue }
			: {}),
		parsed,
		expected
	};
}

/** Partie numérique d'une saisie normalisée `valeur\unit{…}` */
function numericPartOf(normalized: string): string {
	return normalized.replace(/\\unit\{(?:[^{}]|\{[^{}]*\})*\}/, '').trim();
}

// ============================================================================
// MAIN VALIDATION FUNCTION
// ============================================================================

/** Grandeur en syntaxe maison : `28[mm]`, `-5.003[km]`, `35[mm^2]` */
const HOUSE_QUANTITY_REGEX = /^(-?\d+(?:\.\d+)?)\[([^[\]]+)\]$/;

/**
 * Réponse attendue écrite en syntaxe maison (valeur d'une variable `7[mm]`, résultat
 * d'un `{{eval:4*a}}`) → `28\unit{mm}`, la forme que lit `parseLatexQuantity`.
 * Toute autre écriture est rendue telle quelle.
 */
export function houseQuantityToLatex(expected: string): string {
	// Écriture de `;()` (`(-3[m])`) et de `;+` (`+3[m]`) : même grandeur ; une durée
	// en h-min-s (`{2[h]}{30[min]}`) : UNE grandeur, `150[min]`
	const bare = singleExpectedDuration(expected)
		.trim()
		.replace(/^\((.*)\)$/, '$1')
		.replace(/^\+/, '');
	const match = HOUSE_QUANTITY_REGEX.exec(bare);
	return match ? `${match[1]}\\unit{${match[2]}}` : expected;
}

/**
 * Validate a quantity answer against an expected answer
 *
 * @param userAnswer - User's answer in LaTeX format
 * @param expectedAnswer - Expected answer in LaTeX format
 * @param precision - Optional precision for numeric comparison (PrecisionType)
 * @param requiredUnit - Optional required unit symbol (e.g., "m"). Rejects other units.
 * @returns ValidationResult with detailed feedback
 *
 * @example Basic usage (compatible units allowed)
 * validateQuantityAnswer('5000\\unit{m}', '5\\unit{km}')
 *
 * @example With required unit
 * validateQuantityAnswer('5\\unit{km}', '5000\\unit{m}', undefined, 'm')
 * // rejects: user used km, required m
 *
 * @example With precision
 * validateQuantityAnswer('10.3\\unit{m}', '10\\unit{m}', { type: 'tolerance', tolerance: 0.5, mode: 'absolute' })
 */
export function validateQuantityAnswer(
	userAnswer: string,
	expectedAnswer: string,
	precision?: PrecisionType,
	requiredUnit?: string
): ValidationResult {
	const houseExpectedLatex = houseQuantityToLatex(expectedAnswer);
	const houseExpectedQuantity = parseLatexQuantity(houseExpectedLatex);

	// Durée attendue : l'élève peut écrire une durée composée (« 2 h 15 min »),
	// lue ici en valeur dans sa plus petite unité (`135\unit{min}`)
	const duration =
		houseExpectedQuantity && isDuration(houseExpectedQuantity.unit)
			? readCompositeDuration(userAnswer)
			: null;
	const expectedDisplay = houseExpectedQuantity
		? {
				value: houseExpectedQuantity.value,
				unit: formatUnitForDisplay(houseExpectedQuantity.unit.components)
			}
		: null;
	// « 2 h 15 kg » : un terme d'une autre grandeur
	if (duration?.kind === 'foreign-unit') {
		return {
			isCorrect: false,
			feedback: UNIT_FEEDBACK.wrongMagnitude,
			errorType: 'incompatible_units',
			unitAtFault: true,
			parsed: null,
			expected: expectedDisplay
		};
	}
	// « 2,5 h 15 min » : refusé — le défaut est la virgule, pas l'unité ;
	// « 1 mois 3 j » : refusé — un mois n'a pas toujours le même nombre de jours
	if (duration?.kind === 'decimal-inside' || duration?.kind === 'mixed-families') {
		return {
			isCorrect: false,
			feedback: duration.feedback,
			errorType: 'invalid_input',
			durationWritingAtFault: true,
			parsed: null,
			expected: expectedDisplay
		};
	}
	// Unité imposée : une durée composée n'est pas écrite dans cette unité
	if (duration?.kind === 'duration' && duration.multiPart && requiredUnit) {
		return {
			isCorrect: false,
			feedback: requiredUnitMessage(requiredUnit),
			errorType: 'wrong_unit',
			unitAtFault: true,
			parsed: null,
			expected: expectedDisplay
		};
	}

	// Saisie MathLive de l'élève (`5\operatorname{\mathrm{km}}`, `\frac{90km}{h}`…)
	// ramenée à `valeur\unit{écriture}` ; l'attendue en syntaxe maison (`28[mm]`) aussi.
	const normalizedUser =
		duration?.kind === 'duration' ? duration.latex : normalizeStudentQuantity(userAnswer);
	const userQuantity = parseLatexQuantity(normalizedUser);
	// Années et mois des deux côtés : 1 an = 12 mois (l'analyseur compte 365 j et 30 j)
	const expectedLatex = calendarExpectedIn(houseExpectedLatex, normalizedUser, requiredUnit);
	const expectedQuantity =
		expectedLatex === houseExpectedLatex
			? houseExpectedQuantity
			: parseLatexQuantity(expectedLatex);

	// Check for parse failures
	if (!userQuantity) {
		// Nombre mal écrit devant l'unité (`36, mm`, `,036 m`) : relu pour juger la valeur
		// et l'unité. Valeur juste → la forme est en cause ; valeur fausse → faux, comme
		// la même saisie bien écrite ; unité illisible → son message (`36, xyz`)
		const repaired = malformedNumberQuantity(userAnswer);
		if (repaired !== null) {
			if (parseLatexQuantity(repaired)) {
				const verdict = validateQuantityAnswer(repaired, expectedAnswer, precision, requiredUnit);
				if (!verdict.isCorrect) return verdict;
				return {
					isCorrect: false,
					feedback: DEFAULT_MESSAGES.invalidInput,
					errorType: 'invalid_input',
					numberWritingAtFault: true,
					parsed: null,
					expected: expectedDisplay
				};
			}
			const repairedUnitMessage = unitWritingFeedback(repaired);
			if (repairedUnitMessage) {
				return {
					isCorrect: false,
					feedback: repairedUnitMessage,
					errorType: 'invalid_input',
					unitAtFault: true,
					parsed: null,
					expected: expectedDisplay
				};
			}
		}
		// Un calcul avec des unités (`2\times3\,m`, `3m+2m`) : seconde lecture en arbre,
		// la grandeur calculée est jugée comme une réponse (la forme l'est à part)
		// Une écriture d'unité ambiguë (`kg/m.s`) garde son message : rien n'y est deviné
		const writing = extractUnitFromLatex(normalizedUser);
		const ambiguous = writing !== null && unitWritingProblem(writing) !== null;
		const calculation = duration === null && !ambiguous ? readStudentCalculation(userAnswer) : null;
		if (calculation?.kind === 'quantity') {
			return validateQuantityAnswer(calculation.latex, expectedAnswer, precision, requiredUnit);
		}
		if (calculation?.kind === 'refused') {
			return refusedCalculationResult(calculation, expectedDisplay);
		}
		// Nombre sans unité, même illisible en valeur (`\sqrt{2}`) : l'unité est oubliée
		if (
			expectedQuantity &&
			expectedQuantity.unit.components.size > 0 &&
			extractUnitFromLatex(normalizedUser) === null &&
			readsAsNumber(normalizedUser)
		) {
			return {
				isCorrect: false,
				feedback: UNIT_FEEDBACK.missingUnit,
				errorType: 'incompatible_units',
				unitAtFault: true,
				parsed: null,
				expected: expectedDisplay
			};
		}
		const unitMessage = unitWritingFeedback(normalizedUser);
		return {
			isCorrect: false,
			feedback: unitMessage ?? DEFAULT_MESSAGES.invalidInput,
			errorType: 'invalid_input',
			...(unitMessage ? { unitAtFault: true } : {}),
			parsed: null,
			expected: expectedDisplay
		};
	}

	if (!expectedQuantity) {
		return {
			isCorrect: false,
			feedback: 'Erreur de configuration : réponse attendue invalide.',
			errorType: 'invalid_input',
			parsed: {
				value: userQuantity.value,
				unit: formatUnitForDisplay(userQuantity.unit.components)
			},
			expected: null
		};
	}

	// Extract display information
	const userUnitStr = formatUnitForDisplay(userQuantity.unit.components);
	const expectedUnitStr = formatUnitForDisplay(expectedQuantity.unit.components);

	// Check unit compatibility first
	if (!unitsAreCompatible(userQuantity.unit, expectedQuantity.unit)) {
		// Aucune unité tapée alors qu'une grandeur est attendue : l'unité est oubliée
		const missingUnit =
			userQuantity.unit.components.size === 0 && expectedQuantity.unit.components.size > 0;
		return {
			isCorrect: false,
			feedback: missingUnit
				? UNIT_FEEDBACK.missingUnit
				: wrongMagnitudeMessage(
						gluedProductMatches(extractUnitFromLatex(normalizedUser), expectedQuantity.unit)
					),
			errorType: 'incompatible_units',
			unitAtFault: true,
			parsed: {
				value: userQuantity.value,
				unit: userUnitStr
			},
			expected: {
				value: expectedQuantity.value,
				unit: expectedUnitStr
			}
		};
	}

	// Check requiredUnit — user must use exactly this unit (including prefix)
	// Uses checkExactUnitMatch to distinguish km from m (different coefficient)
	if (requiredUnit) {
		const unitsMatch = checkExactUnitMatch(userQuantity.unit, expectedQuantity.unit);
		if (!unitsMatch) {
			return {
				isCorrect: false,
				feedback: requiredUnitMessage(requiredUnit),
				errorType: 'wrong_unit',
				unitAtFault: true,
				parsed: {
					value: userQuantity.value,
					unit: userUnitStr
				},
				expected: {
					value: expectedQuantity.value,
					unit: expectedUnitStr
				}
			};
		}
	}

	// Convert precision to tolerance for compareQuantities
	const tolerance = precisionToTolerance(precision);

	// Use compareQuantities for value comparison with unit conversion
	const comparisonResult = compareQuantities(normalizedUser, expectedLatex, tolerance);

	// Build parsed details from comparison result
	const parsed = {
		value: comparisonResult.userValue,
		unit: comparisonResult.userUnit
	};

	const expected = {
		value: comparisonResult.expectedValue,
		unit: comparisonResult.expectedUnit
	};

	// Arrondi demandé : la comparaison exacte ne dit rien, on juge l'arrondi
	if (
		precision &&
		(precision.type === 'decimal' ||
			precision.type === 'significant' ||
			precision.type === 'magnitude') &&
		comparisonResult.userValue !== null &&
		comparisonResult.expectedValue !== null
	) {
		// Unités décalées d'une constante (°C ↔ K) : l'arrondi DÉCIMAL se juge dans
		// l'unité de l'élève — 25,34 °C vaut 298,49 K, dont l'arrondi au dixième est
		// 298,5 K. Significatifs et ordre de grandeur restent jugés dans l'unité
		// attendue : 2 c.s. en kelvins (300 K) effaceraient les degrés Celsius.
		if (
			precision.type === 'decimal' &&
			isPureOffsetConversion(userQuantity.unit, expectedQuantity.unit)
		) {
			const expectedInUserUnit = convertAffine(
				comparisonResult.expectedValue,
				expectedQuantity.unit,
				userQuantity.unit
			);
			if (expectedInUserUnit !== null) {
				const verdict = judgeRoundedQuantity(
					comparisonResult.userValue,
					expectedInUserUnit,
					precision,
					studentNumericLatex(userAnswer) ?? numericPartOf(normalizedUser)
				);
				return roundedQuantityResult(verdict, parsed, expected, duration);
			}
		}
		const userValueInExpectedUnit = convertAffine(
			comparisonResult.userValue,
			userQuantity.unit,
			expectedQuantity.unit
		);
		if (userValueInExpectedUnit !== null) {
			const sameUnit =
				checkExactUnitMatch(userQuantity.unit, expectedQuantity.unit) &&
				!(duration?.kind === 'duration' && duration.multiPart);
			const numericLatex = sameUnit
				? (studentNumericLatex(userAnswer) ?? numericPartOf(normalizedUser))
				: null;
			const verdict = judgeRoundedQuantity(
				userValueInExpectedUnit,
				comparisonResult.expectedValue,
				precision,
				numericLatex
			);
			return roundedQuantityResult(verdict, parsed, expected, duration);
		}
	}

	if (comparisonResult.isEqual) {
		return {
			isCorrect: true,
			feedback: null,
			...(duration?.kind === 'duration' && duration.issue
				? { durationFormIssue: duration.issue }
				: {}),
			parsed,
			expected
		};
	}

	return {
		isCorrect: false,
		feedback: DEFAULT_MESSAGES.incorrectValue,
		errorType: 'wrong_value',
		parsed,
		expected
	};
}

// ============================================================================
// HELPER FUNCTIONS
// ============================================================================

/** Verdict d'un calcul d'élève qui ne donne pas une grandeur lisible */
function refusedCalculationResult(
	calculation: Extract<StudentCalculation, { kind: 'refused' }>,
	expected: ValidationResult['expected']
): ValidationResult {
	// `3+2\,m` : les grandeurs du calcul sont en cause, l'élève lit pourquoi
	if (calculation.reason === 'dimensions') {
		return {
			isCorrect: false,
			feedback: calculation.feedback,
			errorType: 'incompatible_units',
			unitAtFault: true,
			parsed: null,
			expected
		};
	}
	// `2\sqrt{2}\,m` : une grandeur, mais pas la valeur attendue
	if (calculation.reason === 'irrational') {
		return {
			isCorrect: false,
			feedback: DEFAULT_MESSAGES.incorrectValue,
			errorType: 'wrong_value',
			parsed: null,
			expected
		};
	}
	return {
		isCorrect: false,
		feedback: DEFAULT_MESSAGES.invalidInput,
		errorType: 'invalid_input',
		parsed: null,
		expected
	};
}

/**
 * Message élève quand la saisie normalisée porte une écriture d'unité que le
 * parseur refuse : ambiguë (`kg/m.s`) ou inconnue (`xyz`). Null si la saisie
 * n'a pas d'unité ou si l'unité est lisible (l'erreur est alors ailleurs).
 */
function unitWritingFeedback(normalizedUser: string): string | null {
	const writing = extractUnitFromLatex(normalizedUser);
	if (!writing) return null;
	if (unitWritingProblem(writing) !== null) return ambiguousUnitMessage(writing);
	if (parseUnitExpression(writing) === null) return unknownUnitMessage(writing);
	return null;
}

/**
 * Symboles collés : des lettres seulement (`ms`, pas `m.s` ni `m^2`), 8 au plus.
 * Défense : seule une écriture déjà lue comme UNE unité arrive ici (la plus
 * longue, `semaine`, a 7 lettres), mais les découpes croissent exponentiellement.
 */
const GLUED_LETTERS = /^[A-Za-z]{2,8}$/;

/**
 * Vrai quand l'écriture de l'élève est faite de symboles d'unités collés qui,
 * lus comme un produit, mesurent la grandeur attendue : `ms` (lu milliseconde)
 * quand des m·s sont attendus. Toutes les découpes en deux symboles ou plus
 * sont essayées.
 */
function gluedProductMatches(writing: string | null, expectedUnit: Unit): boolean {
	if (writing === null || !GLUED_LETTERS.test(writing)) return false;
	return productSplits(writing).some((symbols) => {
		const product = parseUnitExpression(symbols.join('.'));
		return product !== null && unitsAreCompatible(product, expectedUnit);
	});
}

/** Les découpes de `writing` en deux symboles d'unités connus ou plus */
function productSplits(writing: string): string[][] {
	const splits: string[][] = [];
	for (let end = 1; end < writing.length; end++) {
		const head = writing.slice(0, end);
		if (parseUnitExpression(head) === null) continue;
		const tail = writing.slice(end);
		if (parseUnitExpression(tail) !== null) splits.push([head, tail]);
		for (const rest of productSplits(tail)) splits.push([head, ...rest]);
	}
	return splits;
}

/**
 * Check if two units match exactly (same components and coefficient)
 */
export function checkExactUnitMatch(
	userUnit: { components: ReadonlyMap<string, number>; coefficient: number; offset?: number },
	expectedUnit: { components: ReadonlyMap<string, number>; coefficient: number; offset?: number }
): boolean {
	const epsilon = 1e-9;
	if (Math.abs(userUnit.coefficient - expectedUnit.coefficient) > epsilon) {
		return false;
	}
	// Même échelle, zéro différent (°C / K) : ce n'est pas la même unité
	if (Math.abs((userUnit.offset ?? 0) - (expectedUnit.offset ?? 0)) > epsilon) {
		return false;
	}

	if (userUnit.components.size !== expectedUnit.components.size) {
		return false;
	}

	for (const [symbol, exponent] of userUnit.components) {
		if (expectedUnit.components.get(symbol) !== exponent) {
			return false;
		}
	}

	return true;
}

/**
 * Format unit components for display
 */
function formatUnitForDisplay(components: ReadonlyMap<string, number>): string | null {
	if (components.size === 0) {
		return null;
	}

	const parts: string[] = [];
	for (const [symbol, exponent] of components) {
		if (exponent === 1) {
			parts.push(symbol);
		} else {
			parts.push(`${symbol}^${exponent}`);
		}
	}

	return parts.join('·');
}

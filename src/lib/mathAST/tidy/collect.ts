/**
 * Le cœur de `tidy` : relire une expression comme une somme de termes.
 *
 * Une fonction par étape du contrat (docs/systeme/mathast/tidy-spec.md, §A) :
 *
 * | étape | fonction                                                        |
 * | ----- | --------------------------------------------------------------- |
 * | 1     | `flattenSumShallow` / `flattenProductShallow` (briques)          |
 * | 3     | `absorbFactor` (neutres, signes, `-(-x)`, `x/(-y)`)              |
 * | 4     | `absorbRational` (arithmétique exacte, jamais de décimal)        |
 * | 5     | `collectLikeTerms` (clé = hash des facteurs + unité)             |
 * | 6     | `addFactor` (exposants additionnés sur une base identique)       |
 * | 7     | `absorbSquareRoot` / `reduceRadicalFactors`                      |
 * | 9     | `tidyFunction` (arguments au propre, `sin^2(x)` → superscript)   |
 * | 10    | `absorbQuantity` / `composeUnit` (les grandeurs se composent)    |
 *
 * @module mathAST/tidy/collect
 */

import type { FunctionNode, MathNode, RelationNode, SuperscriptNode, UnitNode } from '../types';
import type { Unit } from '../units/types';
import type { Rational } from '../normal/types';
import type { TypeContext } from '../numtype';
import type { TidyCondition, TidyFactor, TidyQuantity, TidyTerm } from './types';
import type {
	DurationWriting,
	TermOrder,
	TidyOptions,
	TidyRule,
	UnitChoice
} from './step-recorder';
import { compositeDurationNode, typesCompositeDuration, writesDuration } from './duration';
import { TidyStepRecorder } from './step-recorder';
import { flattenProductShallow, flattenSumShallow } from '../flatten';
import { findNodes, getChildren, stripUnnecessaryBrackets } from '../transforms';
import { extractRational } from '../common/numeric';
import { hashMathNode, hashUnit, nodesEqual } from '../normal/hash';
import { extractPerfectPower, integerNthRoot } from '../normal/radical';
import {
	ONE,
	ZERO,
	addRational,
	floorRational,
	fromInteger,
	isInteger as isIntegerRational,
	isNegative as isNegativeRational,
	isOne as isOneRational,
	isPositive as isPositiveRational,
	isZero as isZeroRational,
	mulRational,
	negRational,
	powRational,
	subRational,
	rational,
	divRational,
	absRational,
	absBigInt,
	gcd,
	lcm
} from '../normal/rational';
import {
	divide,
	func,
	multiply,
	number,
	opposite,
	subscript,
	superscript,
	withUnit,
	sqrt as sqrtNode
} from '../factory';
import { isDelimiter, isDivision, isEulerConstant, isFunction } from '../guards';
import { parse as parseUnit, parseUnitTerms } from '../units/parser';
import { format as formatUnit } from '../units/formatter';
import { exactConversion, dimensionKey } from '../units/exact';
import { isMultipliedTemperature, recognizeDerivedUnit } from '../units/conversion';
import { schoolFamily } from '../units/selection';
import { buildSum } from './build';
import { decimalString, hasDecimalLiteral } from './decimal';
import { tidySignedTemperature, tidyTemperatureSum } from './affine';
import {
	cancelledBaseConditions,
	cancelledFactorConditions,
	cannotVanish,
	definedEverywhere,
	nonZeroBases,
	positiveBases,
	powerDefinedEverywhere
} from './sign';
import {
	containsSumFactor,
	isPlainTerm,
	numberFirst,
	orderUnderMinus,
	isAlgebraicComplex,
	isRationalTerm,
	isSumOfNumbers,
	sortFactors,
	sortTerms,
	withoutImaginaryUnitFirst
} from './order';

// =============================================================================
// Types internes
// =============================================================================

/** Les réglages d'un appel de `tidy`, transmis à chaque sous-expression. */
type Settings = {
	readonly unitChoice: UnitChoice;
	/** Les hypothèses déclarées sur les variables (S3) ; `undefined` : aucune. */
	readonly typeCtx: TypeContext | undefined;
	/** Les bases non nulles sur le domaine acquis (`domain`, S3), par leur hash. */
	readonly nonZero: ReadonlySet<string>;
	/** Les bases strictement positives sur ce domaine (arguments de `ln`…), par leur hash. */
	readonly positive: ReadonlySet<string>;
	/** L'ordre des termes d'une somme (S2). */
	readonly order: TermOrder;
	/**
	 * `tidyWithConditions` : les conditions posées par les simplifications que
	 * S3 refuse à `tidy`. `undefined` : `tidy`, qui garde le domaine.
	 */
	readonly conditions: TidyCondition[] | undefined;
	/**
	 * `'hms'` : appel de tête où l'élève a tapé au moins deux de h, min, s — la
	 * durée du résultat s'écrit en h-min-s ; `'single'` : UNE grandeur.
	 */
	readonly durations: DurationWriting;
};

/**
 * Les options d'un appel interne : les réglages déjà lus par l'appel de tête,
 * pour ne pas relire `domain` à chaque sous-expression.
 */
type InnerOptions = TidyOptions & {
	readonly settings?: Settings;
	/** Le carnet des conditions de `tidyWithConditions`, lu par l'appel de tête. */
	readonly conditions?: TidyCondition[];
};

/** Un facteur en cours d'accumulation — la version mutable de `TidyFactor`. */
type MutableFactor = {
	base: MathNode;
	exponent: Rational;
	readonly key: string;
	/**
	 * La part de l'exposant venue du dénominateur (≤ 0) : `x²/x` cumule
	 * `exponent = 1` et `denominator = −1`. Sert à ne pas faire quitter le
	 * dénominateur à une base qui peut s'annuler (S3, `keepDomain`).
	 */
	denominator: Rational;
	/**
	 * La base s'est rencontrée de part et d'autre de la barre : c'est
	 * `keepDomain` qui dira si elle se simplifie, donc si le geste se nomme.
	 */
	crossed: boolean;
	/** Deux facteurs de cette base se sont rejoints (`eˣ·eˣ`, Q29). */
	grouped: boolean;
	/**
	 * La base est passée sous une barre sans finir au dénominateur : `1/(1/x)`,
	 * `1/x⁻¹` — les deux inversions se compensent, `denominator` ne le voit pas
	 * (§ 4.3 de tidy-conditions). Lu par `keepsUnderBar`.
	 */
	barred: boolean;
};

/**
 * Accumulateur mutable, local à un terme : il ne sort jamais du module.
 *
 * `unitSymbols` compte les unités **nommées** (`km`, `h`) et leurs exposants
 * signés : c'est ce qui fait que `v[km/h]·t[h]` rend `km` et non `km.h/h`.
 */
type Accumulator = {
	coefficient: Rational;
	readonly factors: Map<string, MutableFactor>;
	readonly unitSymbols: Map<string, number>;
	/** Les réglages de l'appel, transmis aux sous-expressions (`tidyAtom`). */
	readonly settings: Settings;
	/** Le carnet de la narration. `undefined` : personne n'écoute. */
	readonly watch: FamilyWatch;
	/**
	 * Combien de signes ont été absorbés dans ce terme, le `−` porté par la
	 * somme compris. Deux signes qui se rencontrent se simplifient ; un seul est
	 * simplement porté devant, et ce n'est pas un geste.
	 */
	signCount: number;
	/**
	 * Le terme n'est qu'une somme opérande d'un `−` (`x − (−x − 1)`,
	 * `−(−x − 1)`) : ce n'est pas un facteur, son signe ne sort pas. Sinon le
	 * passage suivant aplatirait le `+(x + 1)` obtenu — `tidy` non idempotent.
	 */
	keepSumSign: boolean;
	/** Un nombre décimal non entier a été lu (`0,5`) : le registre décimal (S1). */
	decimal: boolean;
	/** Une fraction a été lue (`√(1/4)`, `√0,5`) : le résultat s'écrit en fraction (S1, Q8). */
	fraction: boolean;
	/**
	 * Une barre de fraction a été lue. Elle compte comme fraction, quel que
	 * soit le dénominateur (Q3, Q9) : `0,5/2 → 1/4`, `0,5/x → 1/(2x)`.
	 */
	bar: boolean;
	/**
	 * Un décimal a été lu sous une racine (Q8). Le registre se décide sur le
	 * terme fini : `√0,5·√0,5 → 0,5`, mais `√0,5 → √2/2` si une racine reste.
	 */
	decimalRoot: boolean;
	/** L'exposant d'un facteur englobant est négatif : on lit sous une barre (`barred`). */
	underBar: boolean;
};

/**
 * Les familles de travail que `tidy` fait **terme par terme**, pendant la
 * décomposition — les quatre gestes du niveau du facteur.
 *
 * ⚠️ Elles sont **observées**, jamais pilotées : un drapeau est posé quand la
 * famille a réellement changé l'écriture, et le résultat de `tidy` ne dépend
 * d'aucun de ces drapeaux. C'est ce qui garantit l'invariant 1 (le résultat ne
 * bouge pas, enregistreur ou non).
 */
/**
 * Les familles de gestes que le carnet observe.
 *
 * ⚠️ **On ne nomme un geste que si on est certain qu'il est le SEUL à avoir
 * travaillé.** `'other'` est la sentinelle du doute : elle n'a volontairement
 * pas d'entrée dans `FAMILY_RULE`, donc sa présence force le filet
 * `tidy-terms`. Une étiquette qui ment à l'élève est pire qu'une étiquette
 * grossière.
 */
export type TidyFamily = 'numbers' | 'radicals' | 'factors' | 'signs' | 'powers' | 'other';

/** Le carnet des familles qui ont travaillé, ou `undefined` si nul n'écoute. */
type FamilyWatch = Set<TidyFamily> | undefined;

// =============================================================================
// Constantes
// =============================================================================

/** Au-delà, la recherche du plus grand carré diviseur coûterait trop cher. */
const MAX_RADICAND_FOR_FACTORING = 1_000_000_000_000n;

/** Au-delà, l'indice d'une racine exacte (`27^{2/3}`) n'est pas cherché. */
const MAX_ROOT_INDEX = 64n;

/**
 * Plafond d'évaluation d'une puissance numérique (finding R2).
 *
 * `2^10` vaut 1024, mais `2^100000` est un entier de 30 103 chiffres : le
 * replier coûte cher et rend une écriture illisible. Au-delà du plafond la
 * puissance reste symbolique. Le plafond borne aussi la conversion
 * `bigint → number` des exposants, qui serait sinon silencieusement fausse.
 */
const MAX_NUMERIC_EXPONENT = 256n;

/** Aucune base connue non nulle : le cas sans `domain`. */
const NO_BASE: ReadonlySet<string> = new Set();

// =============================================================================
// Helpers rationnels et numériques
// =============================================================================

/** L'exposant tient-il dans le plafond d'évaluation ? */
function isEvaluableExponent(exponent: Rational): boolean {
	if (!isIntegerRational(exponent)) return false;
	const magnitude = exponent.n < 0n ? -exponent.n : exponent.n;
	return magnitude <= MAX_NUMERIC_EXPONENT;
}

/**
 * La valeur rationnelle d'un nœud, `extractRational` étendu aux quotients de
 * nombres : `extractRational` ne descend pas dans une `division`, si bien que
 * `sqrt(1/2)` passait pour un radicande symbolique (finding C7).
 */
function rationalValue(node: MathNode): Rational | null {
	const direct = extractRational(node);
	if (direct !== null) return direct;

	if (node.type === 'division') {
		const numerator = rationalValue(node.numerator);
		const denominator = rationalValue(node.denominator);
		if (numerator === null || denominator === null) return null;
		if (isZeroRational(denominator)) return null;
		return rational(numerator.n * denominator.d, numerator.d * denominator.n);
	}
	if (node.type === 'delimiter') return rationalValue(node.content);
	if (node.type === 'opposite') {
		const inner = rationalValue(node.operand);
		return inner === null ? null : negRational(inner);
	}
	if (node.type === 'positive') return rationalValue(node.operand);
	return null;
}

function isZeroNumberNode(node: MathNode): boolean {
	const value = extractRational(node);
	return value !== null && isZeroRational(value);
}

/**
 * Ce terme divise-t-il par zéro ? Un tel terme n'est jamais fusionné avec un
 * autre, et un coefficient nul ne l'efface pas : `0/0` n'est pas `0`
 * (finding C2).
 */
function dividesByZero(term: TidyTerm): boolean {
	return term.factors.some((factor) => factor.exponent.n < 0n && isZeroNumberNode(factor.base));
}

/**
 * Ce nœud contient-il un infini ou un zéro signé ? Ces nœuds sont opaques
 * **partout** : un terme qui en contient un ressort tel quel (finding C3).
 */
function containsOpaqueNode(node: MathNode): boolean {
	if (node.type === 'infinity' || node.type === 'signed-zero') return true;
	return getChildren(node).some(containsOpaqueNode);
}

// =============================================================================
// Unités
// =============================================================================

/** Une unité affine (°C, °F) ne se compose ni ne s'additionne (finding C5). */
function isAffineUnit(unit: Unit): boolean {
	return unit.offset !== undefined && unit.offset !== 0;
}

/**
 * La grandeur affine **signée** que porte ce nœud, signes repliés en un seul
 * atome : `-(-20[°C])` rend `20[°C]`, `+(-20[°C])` rend `-20[°C]`. `null` si
 * le nœud ne porte aucun signe, ou pas de grandeur affine — une grandeur
 * affine nue suit le chemin ordinaire (finding F2).
 */
function signedAffineAtom(node: MathNode): MathNode | null {
	let current = node;
	let negated = false;
	let signed = false;

	for (;;) {
		if (current.type === 'delimiter') {
			current = current.content;
			continue;
		}
		if (current.type === 'positive') {
			signed = true;
			current = current.operand;
			continue;
		}
		if (current.type === 'opposite') {
			signed = true;
			negated = !negated;
			current = current.operand;
			continue;
		}
		break;
	}

	if (!signed) return null;
	if (current.type !== 'unit' || !isAffineUnit(current.unit)) return null;
	return negated ? opposite(current) : current;
}

/**
 * L'écriture d'une unité composée, dans la grammaire du parseur d'unités :
 * unités positives jointes par `.`, chaque unité négative derrière un `/`
 * (`km.m/s^2`). `null` s'il ne reste aucune unité (tout s'est annulé).
 *
 * Passer par l'écriture — comme `combineUnitFactors` de `normal/denormalize` —
 * préserve l'unité écrite par l'utilisateur : `12[km]·3[km]` donne `36[km^2]`
 * et non `36[m^2]`, et `v[km/h]·t[h]` donne `km`, pas `km.h/h`.
 */
function unitLabel(symbols: ReadonlyMap<string, number>): string | null {
	const positive: string[] = [];
	const negative: string[] = [];

	for (const [symbol, exponent] of symbols) {
		if (exponent === 0) continue;
		const magnitude = Math.abs(exponent);
		const part = magnitude === 1 ? symbol : `${symbol}^${magnitude}`;
		(exponent < 0 ? negative : positive).push(part);
	}

	if (positive.length === 0 && negative.length === 0) return null;
	if (positive.length === 0) {
		// Pas d'unité au numérateur : `s^-1` plutôt que `/s`, qui n'a pas de
		// premier terme et que le parseur d'unités refuse.
		return [...symbols]
			.filter(([, exponent]) => exponent !== 0)
			.map(([symbol, exponent]) => `${symbol}^${exponent}`)
			.join('.');
	}
	return positive.join('.') + negative.map((part) => `/${part}`).join('');
}

/** L'écriture d'une unité, telle que l'utilisateur l'a posée. */
function unitWriting(unit: Unit): string {
	return unit.original ?? formatUnit(unit);
}

/** Étape 10 — compose les unités nommées d'un terme en une seule unité. */
function composeUnit(symbols: ReadonlyMap<string, number>): Unit | null {
	const label = unitLabel(symbols);
	if (label === null) return null;
	return parseUnit(label);
}

/**
 * L'unité de base d'une conversion, coefficient 1 : `km` → `m`,
 * `kg.m/s^2` → `g.m/s^2`. `null` si l'écriture n'est pas relisible.
 */
function baseUnitOf(components: ReadonlyMap<string, number>): Unit | null {
	const label = unitLabel(components);
	return label === null ? null : parseUnit(label);
}

/**
 * Le rapport exact d'une unité composée **sans dimension** (`h/min` vaut 60),
 * ou `null` si l'unité garde une dimension.
 *
 * ⚠️ Seules s'annulent des unités qui ont chacune une dimension : `3[h]/1[min]`
 * vaut 180, mais `2[rad]` ou `3[%]` écrits seuls gardent leur unité — c'est
 * une écriture, pas une simplification.
 */
function dimensionlessRatio(symbols: ReadonlyMap<string, number>, unit: Unit): Rational | null {
	if (isAffineUnit(unit)) return null;
	const conversion = exactConversion(unitWriting(unit));
	if (conversion === null || conversion.offset !== null || conversion.piPower !== 0) return null;
	if (conversion.components.size !== 0) return null;
	for (const symbol of symbols.keys()) {
		const own = exactConversion(symbol);
		if (own === null || own.components.size === 0) return null;
	}
	return conversion.coefficient;
}

/**
 * L'unité « écrite » d'une grandeur (`unitChoice: 'written'`) : chaque
 * dimension de base prend la **première** unité simple écrite qui la porte.
 * `7[mm]·5[cm]` → `mm^2`, `120[km]/2[h]` → `km/h`.
 *
 * `symbols` garde l'ordre d'écriture (ordre d'insertion de la `Map`). Une unité
 * dérivée (N, J) ne porte pas une dimension seule : elle ne compte pas. `null`
 * si une dimension n'a pas d'unité écrite qui s'y ramène.
 */
function writtenUnitOf(symbols: ReadonlyMap<string, number>, unit: Unit): Unit | null {
	const total = exactConversion(unitWriting(unit));
	if (total === null) return null;

	const firstBySymbol = new Map<string, { symbol: string; power: number }>();
	for (const symbol of symbols.keys()) {
		const own = exactConversion(symbol);
		if (own === null || own.offset !== null || own.piPower !== 0) continue;
		if (own.components.size !== 1) continue;
		const [[base, power]] = own.components;
		if (!firstBySymbol.has(base)) firstBySymbol.set(base, { symbol, power });
	}

	const parts = new Map<string, number>();
	for (const [base, exponent] of total.components) {
		const first = firstBySymbol.get(base);
		if (first === undefined || exponent % first.power !== 0) return null;
		parts.set(first.symbol, (parts.get(first.symbol) ?? 0) + exponent / first.power);
	}
	return composeUnit(parts);
}

/**
 * Les unités ÉCRITES où un terme produit peut s'exprimer (vide hors du mode
 * `'written'`) : pour chaque dimension de base, chacune des unités simples tapées
 * qui la portent (`7[mm]·5[cm]` → `mm^2`, `cm^2`), et l'unité composée telle que
 * tapée quand elle n'écrit pas deux fois une dimension (`3[kW]·2[h]` → `kW.h`).
 */
function writtenUnitsOf(
	symbols: ReadonlyMap<string, number>,
	unit: Unit | null,
	quantity: TidyQuantity | null,
	settings: Settings
): readonly Unit[] {
	if (settings.unitChoice !== 'written' || unit === null || quantity === null) return [];
	const combos = writtenCombinations(symbols, unit);
	const typed = coherentUnitOf(unit) === null && !isBaseFallback(symbols, unit) ? [unit] : [];
	return distinctUnits([...combos, ...typed]);
}

/** L'unité composée n'est pas faite que d'unités tapées (repli en unités de base) */
function isBaseFallback(symbols: ReadonlyMap<string, number>, unit: Unit): boolean {
	const terms = parseUnitTerms(unitWriting(unit));
	return terms === null || terms.some(({ symbol }) => !symbols.has(symbol));
}

/** La dimension d'une durée (`s^1`), clé de `TidyQuantity.dimension`. */
const DURATION_DIMENSION = 's^1:pi^0';

/** Plafond des combinaisons d'unités tapées d'un produit */
const MAX_WRITTEN_COMBINATIONS = 16;

/** Toutes les écritures « une unité tapée par dimension de base » de `unit`. */
function writtenCombinations(symbols: ReadonlyMap<string, number>, unit: Unit): Unit[] {
	const total = exactConversion(unitWriting(unit));
	if (total === null) return [];
	const bySymbol = new Map<string, { symbol: string; power: number }[]>();
	for (const symbol of symbols.keys()) {
		const own = exactConversion(symbol);
		if (own === null || own.offset !== null || own.piPower !== 0) continue;
		if (own.components.size !== 1) continue;
		const [[base, power]] = own.components;
		const list = bySymbol.get(base) ?? [];
		list.push({ symbol, power });
		bySymbol.set(base, list);
	}
	let partials: Map<string, number>[] = [new Map()];
	for (const [base, exponent] of total.components) {
		const options = (bySymbol.get(base) ?? []).filter((o) => exponent % o.power === 0);
		if (options.length === 0) return [];
		partials = partials.flatMap((parts) =>
			options.map((o) => {
				const next = new Map(parts);
				next.set(o.symbol, (next.get(o.symbol) ?? 0) + exponent / o.power);
				return next;
			})
		);
		if (partials.length > MAX_WRITTEN_COMBINATIONS) return [];
	}
	return partials.map(composeUnit).filter((u): u is Unit => u !== null);
}

/** Les unités, dans l'ordre, sans doublon d'écriture. */
function distinctUnits(units: readonly Unit[]): readonly Unit[] {
	const seen = new Set<string>();
	return units.filter((unit) => {
		const key = hashUnit(unit);
		if (seen.has(key)) return false;
		seen.add(key);
		return true;
	});
}

/**
 * Parmi les écritures d'une valeur dans les unités tapées (`null` si elle n'y
 * tombe pas juste) : celle qui a le MOINS DE CHIFFRES ; à égalité, la plus petite
 * unité (la plus grande valeur, celle qui évite la virgule). Une valeur sans
 * écriture décimale finie : la fraction la plus courte (David, 2026-11-02).
 * `12[km]+500[m]` → `12,5 km` ; `2000[m]+3[km]` → `5 km` ; `1[m]+1[km]` → `1001 m`.
 */
function chooseWrittenUnit(candidates: readonly (TidyTerm | null)[]): TidyTerm | null {
	const found = candidates.filter((candidate): candidate is TidyTerm => candidate !== null);
	if (found.length === 0) return null;
	return found.reduce((best, candidate) => {
		const diff = writtenLength(candidate) - writtenLength(best);
		if (diff !== 0) return diff < 0 ? candidate : best;
		return compareMagnitude(candidate, best) > 0 ? candidate : best;
	});
}

/** Le nombre de chiffres écrits de la valeur : `0,001` → 4, `5000` → 4, `1003/3` → 5. */
function writtenLength(term: TidyTerm): number {
	const magnitude = absRational(term.coefficient);
	const text = decimalString(magnitude) ?? `${magnitude.n}/${magnitude.d}`;
	return text.replace(/[^0-9]/g, '').length;
}

/** Signe de |a| − |b|. */
function compareMagnitude(a: TidyTerm, b: TidyTerm): number {
	const x = absRational(a.coefficient);
	const y = absRational(b.coefficient);
	const diff = x.n * y.d - y.n * x.d;
	return diff === 0n ? 0 : diff < 0n ? -1 : 1;
}

/**
 * Écart B (relecture de #483) — une unité qui écrit deux fois la même dimension
 * (`min.km/h`, `h.min`) se réécrit avec la première unité écrite de chaque
 * dimension : `min.km/h` → `km`. `null` si l'unité est déjà cohérente ou si
 * aucune écriture ne s'en déduit.
 */
function coherentUnitOf(unit: Unit): Unit | null {
	const terms = parseUnitTerms(unitWriting(unit));
	if (terms === null) return null;
	const symbols = new Map<string, number>();
	const bases = new Set<string>();
	let repeated = false;
	for (const { symbol, exponent } of terms) {
		symbols.set(symbol, (symbols.get(symbol) ?? 0) + exponent);
		const own = exactConversion(symbol);
		if (own === null || own.components.size !== 1) continue;
		const [[base]] = own.components;
		if (bases.has(base)) repeated = true;
		bases.add(base);
	}
	return repeated ? writtenUnitOf(symbols, unit) : null;
}

/**
 * Ce qu'il faut savoir d'une grandeur pour la regrouper et la réécrire.
 * `null` pour une unité que la table ne sait pas convertir exactement.
 */
function quantityOf(unit: Unit): TidyQuantity | null {
	const conversion = exactConversion(unitWriting(unit));
	if (conversion === null || conversion.offset !== null) return null;
	// π en facteur (le degré) : la valeur en unité de base n'est pas rationnelle
	// (`180[°]` vaut `π rad`, pas `1 rad`). L'unité écrite est conservée.
	if (conversion.piPower !== 0) return null;
	const baseUnit = baseUnitOf(conversion.components);
	if (baseUnit === null) return null;
	return {
		factor: conversion.coefficient,
		baseUnit,
		dimension: dimensionKey(conversion)
	};
}

// =============================================================================
// Accumulation des facteurs
// =============================================================================

/**
 * La clé d'une base de facteur. Avec l'ordre écrit (S2), deux écritures d'une
 * même somme (`1+x`, `x+1`) doivent rester semblables : la clé est celle de la
 * forme rangée, la base garde son écriture.
 */
function factorKey(base: MathNode, settings: Settings): string {
	if (settings.order === 'canonical' || !containsSum(base)) return hashMathNode(base);
	return hashMathNode(
		tidyExpression(base, {
			settings: { ...settings, order: 'canonical', durations: 'single' }
		})
	);
}

/** Une somme quelque part dans l'arbre : sa clé dépend alors de l'ordre. */
function containsSum(node: unknown): boolean {
	if (node === null || typeof node !== 'object') return false;
	if ('type' in node && (node.type === 'addition' || node.type === 'subtraction')) return true;
	return Object.values(node).some((value) =>
		Array.isArray(value) ? value.some(containsSum) : containsSum(value)
	);
}

function addFactor(acc: Accumulator, base: MathNode, exponent: Rational): void {
	const key = factorKey(base, acc.settings);
	const existing = acc.factors.get(key);
	const denominator = isNegativeRational(exponent) ? exponent : ZERO;
	const barred = acc.underBar && !isNegativeRational(exponent);

	if (existing === undefined) {
		if (isZeroRational(exponent)) return;
		acc.factors.set(key, {
			base,
			exponent,
			key,
			denominator,
			crossed: false,
			grouped: false,
			barred
		});
		return;
	}
	existing.grouped = true;
	existing.barred ||= barred;

	// Deux facteurs de même base se rejoignent : « on regroupe les facteurs ».
	// De part et d'autre de la barre, le geste n'est nommé que s'il a lieu (S3).
	if (isNegativeRational(existing.exponent) === isNegativeRational(exponent)) {
		acc.watch?.add('factors');
	} else {
		existing.crossed = true;
	}

	// Un exposant nul n'efface pas encore le facteur : `keepDomain` décide, une
	// fois le terme lu, si la base peut quitter le dénominateur.
	existing.exponent = addRational(existing.exponent, exponent);
	existing.denominator = addRational(existing.denominator, denominator);
}

/**
 * S3 — une base qui peut s'annuler ne quitte pas le dénominateur (David,
 * 2026-10-23) : `x/x`, `x²/x`, `(2x)/(4x) → x/(2x)` gardent leur domaine. La
 * base se simplifie si elle reste au dénominateur (`x/x² → 1/x`), si elle ne
 * peut pas valoir 0 (`eˣ/eˣ`, `(x²+1)/(x²+1)`) ou sous hypothèse déclarée.
 * Sinon elle est écrite des deux côtés, exposants cumulés : `x³·x/x² → x⁴/x²`.
 */
function keepDomain(factor: MutableFactor, settings: Settings, watch: FamilyWatch): TidyFactor[] {
	const { base, exponent, key, denominator } = factor;
	const leavesDenominator = isNegativeRational(denominator) && !isNegativeRational(exponent);
	const known = settings.nonZero.has(key) || cannotVanish(base, settings.typeCtx);
	const lost =
		leavesDenominator && !known && settings.conditions !== undefined
			? cancelledBaseConditions(base, settings.typeCtx, settings)
			: null;
	if (leavesDenominator && !known && lost !== null) settings.conditions?.push(...lost);
	else if (leavesDenominator && !known) {
		return [
			{ base, exponent: subRational(exponent, denominator), key },
			{ base, exponent: denominator, key }
		];
	}
	if (factor.crossed) watch?.add('factors');
	if (isZeroRational(exponent)) return [];
	const power = exponentRulePower(base, exponent, settings);
	if (power === null) return [{ base, exponent, key }];
	const powerKey = factorKey(power, settings);
	const sign = isNegativeRational(exponent) ? negRational(ONE) : ONE;
	return [
		factor.grouped
			? { base: power, exponent: sign, key: powerKey }
			: { base, exponent, key, likeKey: `${powerKey}^${sign.n}/${sign.d}` }
	];
}

/**
 * Q29 (David, 2026-10-24) — des exponentielles identiques regroupées s'écrivent
 * avec la règle des exposants, comme en classe : `eˣ·eˣ → e^{2x}`, `(eˣ)²·eˣ →
 * e^{3x}`, et non `(eˣ)²`. Une exponentielle : base `e` ou rationnel positif,
 * exposant non rationnel. Une puissance tapée seule (`(eˣ)²`) reste écrite,
 * mais se regroupe avec sa forme `e^{2x}` (`likeKey`) ; deux exposants
 * différents (`eˣ·e^{−x}`) ne se regroupent pas : c'est `réduire` (Q31, S4).
 * La puissance réécrite, ou `null` si la règle ne s'applique pas.
 */
function exponentRulePower(
	base: MathNode,
	exponent: Rational,
	settings: Settings
): MathNode | null {
	if (base.type !== 'superscript' || extractRational(base.superscript) !== null) return null;
	if (!isExponentRuleBase(base.base) || !isIntegerRational(exponent)) return null;
	const times = absRational(exponent);
	if (isOneRational(times)) return null;
	return tidyAtom(
		superscript(base.base, multiply(number(times.n.toString()), base.superscript, 'implicit')),
		settings
	);
}

/**
 * `e` ou un rationnel strictement positif (`2`, `1/2`). Ni `π` (`π^{2x}` et
 * `(πˣ)²` sont jugés différents par `areEquivalent`, revue de #1674), ni une
 * base négative ou nulle (`(−2)ˣ`, `0ˣ`).
 */
function isExponentRuleBase(node: MathNode): boolean {
	let inner = node;
	while (isDelimiter(inner)) inner = inner.content;
	if (isEulerConstant(inner)) return true;
	const value = extractRational(inner);
	return value !== null && isPositiveRational(value);
}

/**
 * Ajoute les unités **nommées** d'une écriture, exposants multipliés par celui
 * du facteur. `false` si l'écriture n'est pas relisible : la grandeur reste
 * alors un facteur opaque.
 */
function addUnitFactor(acc: Accumulator, unit: Unit, exponent: number): boolean {
	const terms = parseUnitTerms(unitWriting(unit));
	if (terms === null) return false;

	for (const term of terms) {
		const total = (acc.unitSymbols.get(term.symbol) ?? 0) + term.exponent * exponent;
		if (total === 0) acc.unitSymbols.delete(term.symbol);
		else acc.unitSymbols.set(term.symbol, total);
	}
	return true;
}

/** Étape 4 — arithmétique exacte : `r^exponent` replié dans le coefficient. */
function absorbRational(r: Rational, exponent: Rational, acc: Accumulator): boolean {
	if (!isEvaluableExponent(exponent)) return false;
	if (isZeroRational(r) && exponent.n <= 0n) return false; // 0^-1 et 0^0 restent écrits

	const value = powRational(r, Number(exponent.n));
	if (acc.watch !== undefined) {
		// Une puissance numérique calcule à elle seule : `2^3` rend `8`.
		// ⚠️ Mais `1/3` arrive ici en `absorbRational(3, −1)` — un dénominateur
		// n'est pas un calcul, d'où le test sur `±1` et non sur « exposant ≠ 1 ».
		const computes = exponent.n !== 1n && exponent.n !== -1n;
		// Sinon il faut DEUX nombres : `3x` n'en a qu'un, `2·3·x` replie 3 dans un
		// coefficient qui valait déjà 2.
		// ⚠️ En valeur absolue : `x·(−2)` pose d'abord un coefficient `−1`, qui
		// n'est pas « un » au sens strict et ferait passer le 2 pour un calcul.
		const second =
			!isOneRational(absRational(acc.coefficient)) && !isOneRational(absRational(value));
		if (computes || second) acc.watch.add('numbers');
	}

	acc.coefficient = mulRational(acc.coefficient, value);
	return true;
}

/**
 * Étape 7 — radicaux numériques. `sqrt(n/d) = (carré extrait/d)·sqrt(reste)`,
 * puis `sqrt(reste)^e = reste^⌊e/2⌋ · sqrt(reste)^(e mod 2)` — ce qui
 * rationalise aussi `1/sqrt(2) → sqrt(2)/2`.
 */
function absorbSquareRoot(radicand: Rational, exponent: Rational, acc: Accumulator): boolean {
	if (!isEvaluableExponent(exponent)) return false;
	if (!isPositiveRational(radicand)) return false;

	const product = radicand.n * radicand.d;
	if (product > MAX_RADICAND_FOR_FACTORING) return false;

	const [extracted, rest] = extractPerfectPower(product, 2n);
	// `sqrt(3)` ressort `sqrt(3)` : rien n'a été extrait, donc rien à raconter.
	// ⚠️ Et « on extrait les carrés parfaits » ne se dit que si un carré SORT.
	// `1/√2 → √2/2` est une rationalisation, `√3² → 3` une annulation : aucune
	// phrase ne les décrit, donc elles passent sous le filet plutôt que de
	// mentir à l'élève.
	if (extracted > 1n) acc.watch?.add('radicals');
	else if (radicand.d > 1n || !isOneRational(exponent)) acc.watch?.add('other');

	const outside = rational(extracted, radicand.d);
	acc.coefficient = mulRational(acc.coefficient, powRational(outside, Number(exponent.n)));

	if (rest > 1n) {
		const halves = floorRational(rational(exponent.n, 2n));
		const remainder = exponent.n - 2n * halves;
		acc.coefficient = mulRational(acc.coefficient, powRational(fromInteger(rest), Number(halves)));
		if (remainder === 1n) addFactor(acc, sqrtNode(number(rest.toString())), ONE);
	}
	return true;
}

/**
 * Étape 7 bis — puissance d'un rationnel positif d'exposant non entier (Q47,
 * lot 5f-5 de simplify-carte, David 2026-10-24) : un exposant de dénominateur
 * 2 s'écrit avec une racine carrée (`2^{0,5} → √2`, `8^{1/2} → 2√2`,
 * `2^{3/2} → 2√2`) — `b^{n/2} = (√b)ⁿ`, que l'étape 7 sait écrire ; un autre
 * dénominateur seulement sur un entier dont la racine est exacte
 * (`27^{2/3} → 9`, `2^{1/3}` reste).
 */
function absorbFractionalPower(base: MathNode, exponent: Rational, acc: Accumulator): boolean {
	if (isIntegerRational(exponent)) return false;
	const value = rationalValue(base);
	if (value === null || !isPositiveRational(value)) return false;
	const times = rational(exponent.n, 1n);

	if (exponent.d === 2n) {
		if (!absorbSquareRoot(value, times, acc)) return false;
		acc.watch?.add('powers');
		// Registre du radicande, comme `√0,25 → 0,5` (Q8)
		if (hasDecimalLiteral(base)) acc.decimalRoot = true;
		if (findNodes(base, (n) => n.type === 'division').length > 0) acc.fraction = true;
		return true;
	}

	// Q47 dit « valeur exacte entière » : une base entière seulement
	if (value.d !== 1n || exponent.d > MAX_ROOT_INDEX) return false;
	const root = integerNthRoot(value.n, exponent.d);
	if (root === null || !absorbRational(fromInteger(root), times, acc)) return false;
	// `8^{1/3} → 2` calcule, même si l'exposant restant vaut 1
	acc.watch?.add('numbers');
	return true;
}

/** Le radicande rationnel positif d'un `sqrt(...)`, ou `null`. */
function squareRootRadicand(node: MathNode): Rational | null {
	if (!isFunction(node)) return null;
	if (node.name !== 'sqrt' || node.args.length !== 1) return null;
	if (node.power !== undefined || node.base !== undefined) return null;
	const value = rationalValue(node.args[0]);
	return value !== null && isPositiveRational(value) ? value : null;
}

/**
 * Après fusion des facteurs, `sqrt(2)·sqrt(2)` est devenu `sqrt(2)^2` : on
 * repasse ces facteurs radicaux dans l'étape 7, jusqu'au point fixe (chaque
 * passe retire au moins un facteur radical, donc la boucle termine).
 */
function reduceRadicalFactors(acc: Accumulator): void {
	let changed = true;
	while (changed) {
		changed = false;
		// Instantané obligatoire : la boucle retire, remet et ajoute des entrées
		// dans `acc.factors` — itérer la map elle-même revisiterait une clé remise
		// en fin de map dans la même passe.
		const snapshot = [...acc.factors];
		for (const [key, factor] of snapshot) {
			if (isOneRational(factor.exponent)) continue;
			const radicand = squareRootRadicand(factor.base);
			if (radicand === null) continue;

			acc.factors.delete(key);
			if (absorbSquareRoot(radicand, factor.exponent, acc)) {
				changed = true;
			} else {
				acc.factors.set(key, factor);
			}
		}
	}
}

/**
 * Étape 10 — une grandeur cède son unité au terme, et son expression au reste
 * de l'accumulation : une valeur rejoint le coefficient (`12[km]`), un symbole
 * devient un facteur ordinaire (`v[km/h]` → facteur `v`, unité `km/h`).
 *
 * Une unité affine (°C, °F) ne se compose pas : la grandeur reste opaque
 * **en bloc** (finding C5, et §D.2).
 */
function absorbQuantity(node: UnitNode, exponent: Rational, acc: Accumulator): boolean {
	if (isAffineUnit(node.unit)) return false;
	if (!isEvaluableExponent(exponent)) return false;
	if (!addUnitFactor(acc, node.unit, Number(exponent.n))) return false;

	absorbFactor(node.expression, exponent, acc);
	return true;
}

/**
 * Étape 9 — `sin^2(x)` et `sin(x)^2` sont la même chose : `tidy` rend le
 * `superscript`, donc le nœud fonction perd son `power` au profit d'un
 * exposant de facteur.
 */
function absorbFunctionPower(node: FunctionNode, exponent: Rational, acc: Accumulator): boolean {
	if (node.power === undefined) return false;
	const p = extractRational(node.power);
	if (p === null) return false;

	const bare = func(node.name, node.args, {
		...(node.base !== undefined && { base: node.base }),
		...(node.derivativeOrder !== undefined && { derivativeOrder: node.derivativeOrder }),
		...(node.isInverse === true && { isInverse: node.isInverse })
	});
	absorbFactor(bare, mulRational(exponent, p), acc);
	return true;
}

/** `0^0` n'a pas de valeur : la puissance reste écrite (finding C6). */
function isIndeterminatePower(node: SuperscriptNode, totalExponent: Rational): boolean {
	return isZeroRational(totalExponent) && isZeroNumberNode(node.base);
}

/**
 * Étapes 1, 3, 4, 6, 7, 10 — absorbe `node^exponent` dans l'accumulateur.
 *
 * Les délimiteurs sont traversés : à l'intérieur d'un produit ils ne portent
 * aucune information (les parenthèses sont **réécrites** à la construction).
 *
 * `alreadyTidied` évite de remettre au propre une base déjà traitée : une base
 * opaque est d'abord mise au propre, puis **ré-absorbée** (finding C1), pour
 * que `x·(3−1)` donne `2x` dès la première passe.
 */
function absorbFactor(
	node: MathNode,
	exponent: Rational,
	acc: Accumulator,
	alreadyTidied = false
): void {
	// Sous une barre, ce qui suit l'est aussi, même si un second exposant
	// négatif le remonte au numérateur (`1/(1/x)`, § 4.3 de tidy-conditions)
	const underBar = acc.underBar;
	if (isNegativeRational(exponent)) acc.underBar = true;
	try {
		absorbFactorBody(node, exponent, acc, alreadyTidied);
	} finally {
		acc.underBar = underBar;
	}
}

function absorbFactorBody(
	node: MathNode,
	exponent: Rational,
	acc: Accumulator,
	alreadyTidied: boolean
): void {
	// §D.2 / finding F2 — une grandeur affine SIGNÉE est un atome opaque en
	// bloc : sortir son signe changerait l'atome (`2·(−20 °C)` n'est pas
	// `−2·20 °C`) et `areEquivalent(tidy(x), x)` deviendrait faux.
	const affineAtom = signedAffineAtom(node);
	if (affineAtom !== null) {
		addFactor(acc, affineAtom, exponent);
		return;
	}

	switch (node.type) {
		case 'delimiter':
			absorbFactor(node.content, exponent, acc, alreadyTidied);
			return;

		case 'positive':
			absorbFactor(node.operand, exponent, acc, alreadyTidied);
			return;

		case 'opposite':
			if (isIntegerRational(exponent)) {
				// ⚠️ Un signe PORTÉ n'est pas un signe SIMPLIFIÉ : `−x·x·x` déplace le
				// moins devant, et le vrai geste y est la fusion des facteurs. On ne
				// nomme que lorsqu'un SECOND signe vient rencontrer le premier —
				// `−(−x)`, `(−x)/(−y)`.
				if (exponent.n % 2n !== 0n) {
					acc.signCount += 1;
					acc.coefficient = negRational(acc.coefficient);
				}
				absorbFactor(node.operand, exponent, acc, alreadyTidied);
				return;
			}
			break;

		case 'multiplication':
			absorbFactor(node.left, exponent, acc, alreadyTidied);
			absorbFactor(node.right, exponent, acc, alreadyTidied);
			return;

		case 'division':
			acc.bar = true;
			absorbFactor(node.numerator, exponent, acc, alreadyTidied);
			absorbFactor(node.denominator, negRational(exponent), acc, alreadyTidied);
			return;

		case 'superscript': {
			// `2^{1/2}` : l'exposant est une division, que `extractRational` ne lit pas
			const fractional = rationalValue(node.superscript);
			if (
				fractional !== null &&
				absorbFractionalPower(node.base, mulRational(exponent, fractional), acc)
			) {
				return;
			}
			const innerExponent = extractRational(node.superscript);
			if (innerExponent !== null) {
				const total = mulRational(exponent, innerExponent);
				if (!isIndeterminatePower(node, total)) {
					absorbFactor(node.base, total, acc, alreadyTidied);
					return;
				}
			}
			break;
		}

		case 'number': {
			const value = extractRational(node);
			if (value !== null && absorbRational(value, exponent, acc)) {
				if (value.d !== 1n) acc.decimal = true;
				return;
			}
			break;
		}

		case 'unit':
			if (absorbQuantity(node, exponent, acc)) return;
			break;

		case 'function': {
			if (absorbFunctionPower(node, exponent, acc)) return;
			const radicand = squareRootRadicand(node);
			if (radicand !== null && absorbSquareRoot(radicand, exponent, acc)) {
				// `√0,25 → 0,5`, mais `√(1/4) → 1/2` : le registre du radicande ;
				// `√0,5 → √2/2`, sans écriture décimale finie (Q8)
				if (hasDecimalLiteral(node.args[0])) acc.decimalRoot = true;
				if (findNodes(node.args[0], (n) => n.type === 'division').length > 0) {
					acc.fraction = true;
				}
				return;
			}
			break;
		}

		default:
			break;
	}

	if (alreadyTidied) {
		addSumFactor(acc, node, exponent);
		return;
	}

	// Finding C1 : la base est mise au propre AVANT d'être absorbée. Si la mise
	// au propre l'a changée (`3−1` devient `2`), on la ré-absorbe pour que le
	// nombre rejoigne le coefficient au lieu de rester un facteur.
	const cleaned = tidyAtom(node, acc.settings);
	if (hashMathNode(cleaned) === hashMathNode(node)) {
		addSumFactor(acc, cleaned, exponent);
		return;
	}
	// ⚠️ `tidyAtom` repart dans `tidyExpression` SANS options : le carnet n'y voit
	// rien. `x·x·(y+2·3)` a donc aussi replié `2·3` en `6`, et nommer l'étape
	// « on regroupe les facteurs » tairait la moitié du geste. Sentinelle.
	acc.watch?.add('other');
	absorbFactor(cleaned, exponent, acc, true);
}

/**
 * Un facteur déjà mis au propre. Une somme dont le terme de gauche est négatif
 * y perd son signe −, parité de l'exposant respectée (David, 2026-10-06 pour
 * les sommes toutes négatives de degré 1, étendu le 2026-10-20) :
 * `3(−x − 1)` → `−3(x + 1)`, `(−x − 1)²` → `(x + 1)²`, `(−x − 1)³` → `−(x + 1)³`,
 * `3(−x² + 2x − 1)` → `−3(x² − 2x + 1)`. Une somme de deux termes de signes
 * opposés commence toujours par le positif (`1 − x²`) : elle ne bouge pas. Hors
 * d'un facteur, `−x² + 2x − 1` reste tel quel : ce chemin n'est emprunté que par
 * la base d'un facteur.
 */
function addSumFactor(acc: Accumulator, node: MathNode, exponent: Rational): void {
	const positive =
		!acc.keepSumSign && isIntegerRational(exponent) ? positiveLeadingSum(node, acc) : null;
	if (positive === null) {
		addFactor(acc, node, exponent);
		return;
	}
	if (exponent.n % 2n !== 0n) acc.coefficient = negRational(acc.coefficient);
	addFactor(acc, positive, exponent);
}

/**
 * `−x² + 2x − 1` → `x² − 2x + 1` ; `null` si le terme de gauche est déjà positif.
 * Un complexe garde sa forme a + ib : `3(−2 + i)` ne bouge pas.
 */
function positiveLeadingSum(node: MathNode, acc: Accumulator): MathNode | null {
	if (!isSumNode(node)) return null;
	const terms = toSumTerms(node, undefined, acc.settings);
	if (terms.length < 2 || !terms.every(isPlainTerm) || isAlgebraicComplex(terms)) return null;
	if (!isNegativeRational(sortTerms(terms)[0].coefficient)) return null;
	return buildSum(sortTerms(terms.map(negateTerm)));
}

// =============================================================================
// Étape 4 bis — une fraction de sommes rendue irréductible (2026-10-20)
// =============================================================================

/**
 * Un nombre du terme, avec sa place : dans le coefficient, ou DANS une somme
 * (l'indice du facteur). La réduction le divise sans le déplacer : le nombre
 * qui ne se simplifie pas reste où il est écrit (`(6x+3)/2` garde son `6x+3`).
 */
type NumberPart = { value: bigint; readonly home: 'coefficient' | number };

/** Une somme facteur du terme : facteur numérique × somme à coefficients entiers premiers entre eux. */
type SumContent = {
	readonly index: number;
	readonly content: Rational;
	readonly primitive: TidyTerm[];
};

/**
 * Le facteur numérique positif commun à des termes : PGCD des numérateurs sur
 * PPCM des dénominateurs de leurs coefficients. `6x+3` → 3, `x/2+1/3` → 1/6.
 */
function numericContent(terms: readonly TidyTerm[]): Rational {
	let numerator = 0n;
	let denominator = 1n;
	for (const { coefficient } of terms) {
		numerator = gcd(numerator, coefficient.n);
		denominator = lcm(denominator, coefficient.d);
	}
	return rational(numerator, denominator);
}

function scaleTerms(terms: readonly TidyTerm[], factor: Rational): TidyTerm[] {
	return terms.map((term) => ({ ...term, coefficient: mulRational(term.coefficient, factor) }));
}

/**
 * La somme d'un facteur, lue pour la réduction, ou `null` si elle sort de ce
 * que la réduction sait traiter : exposant non entier, grandeur, nœud opaque,
 * ou un terme qui contient lui-même une somme (`2(x+1)+4` : y diviser un
 * nombre reviendrait à développer).
 */
function sumContentOf(factor: TidyFactor, index: number, settings: Settings): SumContent | null {
	if (!isIntegerRational(factor.exponent) || !isSumNode(factor.base)) return null;
	const terms = toSumTerms(factor.base, undefined, settings);
	if (terms.length < 2) return null;
	const plain = terms.every(
		(term) =>
			isPlainTerm(term) &&
			!dividesByZero(term) &&
			!term.factors.some((inner) => isSumNode(inner.base))
	);
	if (!plain) return null;
	const content = numericContent(terms);
	if (isZeroRational(content)) return null;
	return { index, content, primitive: scaleTerms(terms, divRational(ONE, content)) };
}

/**
 * Le terme s'écrit-il avec une barre de fraction ? Un coefficient décimal n'en
 * a pas (S1) : `0,5(x+1)` ne devient ni `(x+1)/2` ni, négatif, `0,5(1−x)`.
 */
function hasFractionBar(term: TidyTerm): boolean {
	return (
		(term.coefficient.d !== 1n && !term.decimal) ||
		term.factors.some((factor) => factor.exponent.n < 0n)
	);
}

/** Divise les nombres par `divisor`, ceux des sommes d'abord. */
function divideParts(parts: readonly NumberPart[], divisor: bigint): void {
	let rest = divisor;
	const inSums = parts.filter((part) => part.home !== 'coefficient');
	const inCoefficient = parts.filter((part) => part.home === 'coefficient');
	for (const part of [...inSums, ...inCoefficient]) {
		const common = gcd(part.value, rest);
		part.value /= common;
		rest /= common;
	}
}

function productOf(parts: readonly NumberPart[]): bigint {
	return parts.reduce((product, part) => product * part.value, 1n);
}

/**
 * Étape 4 bis — un terme qui est une fraction dont une somme est facteur, rendu
 * irréductible sur ses NOMBRES (décisions de David, 2026-10-20) :
 *
 * - le facteur numérique commun se simplifie, la barre de fraction reste
 *   unique : `(6x+3)/9` → `(2x+1)/3`, jamais `2x/3 + 1/3` ;
 * - les fractions numériques internes sont chassées : `(x/2+1)/3` → `(x+2)/6`,
 *   `1/(x/2+1)` → `2/(x+2)` ; un décimal aussi, quel que soit le
 *   dénominateur (Q9, rouverte le 2026-11-02) : `(0,5x+1)/3` → `(x+2)/6`,
 *   `(0,5x+1)/(x+1)` → `(x+2)/(2(x+1))` ;
 * - le signe − passe dans l'unique numérateur, quel que soit son degré, si le
 *   nombre de signes − y diminue : `(6x−3)/(−9)` → `(1−2x)/3`,
 *   `(−6x²+3)/(−9)` → `(2x²−1)/3` ; jamais à égalité ni devant un premier
 *   terme négatif : `(3x²−6x+3)/(−9)` → `−(x²−2x+1)/3`, `(3x²−3)/(−6x)` →
 *   `−(x²−1)/(2x)` ;
 * - seul le NOMBRE se simplifie : `(6x²−3x)/(3x)` → `(2x²−x)/x`. Si la
 *   réduction fait apparaître une somme égale à un facteur de l'autre côté
 *   (`(2x+2)/(4(x+1))`), elle y reste des deux côtés (S3) — simplifier par
 *   `x+1` changerait le domaine : `(x+1)/(2(x+1))`.
 *
 * Elle travaille sur le terme ACCUMULÉ, pas sur la fraction écrite : `−(6x+3)/9`
 * et `(x(6x+3))/(9x)` sont le même terme que `(6x+3)/9`, et `tidy` reste
 * idempotent. Un terme sans dénominateur ne se réduit que si un nombre commun
 * simplifie (`2(x/2+1/2)` → `x+1`, `4(x/2+1)` → `2(x+2)`) et n'y gagne jamais
 * de dénominateur : `3(x/2+1)`, `6(x/4+1)`, `2(x+1)` ne bougent pas, ni rien
 * quand la règle n'a rien à faire (`(6x+3)/2`, `3(x+1)/4`).
 */
function reduceFractionOfSums(term: TidyTerm, settings: Settings, watch: FamilyWatch): TidyTerm {
	if (term.unit !== null || term.verbatim || dividesByZero(term)) return term;
	const hasDenominator = hasFractionBar(term);

	const sums: SumContent[] = [];
	term.factors.forEach((factor, index) => {
		const sum = sumContentOf(factor, index, settings);
		if (sum !== null) sums.push(sum);
	});
	if (sums.length === 0) return term;

	// Les nombres de part et d'autre de la barre, chacun à sa place. Le
	// dénominateur d'une fraction interne change de côté (`(x/2+1)/3` : le 2 descend).
	const top: NumberPart[] = [{ value: absBigInt(term.coefficient.n), home: 'coefficient' }];
	const bottom: NumberPart[] = [{ value: term.coefficient.d, home: 'coefficient' }];
	for (const { index, content, primitive } of sums) {
		const exponent = term.factors[index].exponent.n;
		const power = exponent < 0n ? -exponent : exponent;
		// Une puissance de somme cède son nombre au coefficient : `((6x+3)/9)²` → `(2x+1)²/9` ;
		// une somme qui rejoint un facteur de l'autre côté aussi, pour s'écrire
		// comme lui (`signes-06`) : `(4x+4)/(2(x+1))` → `2(x+1)/(x+1)`
		const home =
			power === 1n && !meetsAcross(term, index, primitive, settings) ? index : 'coefficient';
		const [own, other] = exponent > 0n ? [top, bottom] : [bottom, top];
		own.push({ value: content.n ** power, home });
		other.push({ value: content.d ** power, home: 'coefficient' });
	}

	const common = gcd(productOf(top), productOf(bottom));
	const innerFraction = sums.some(({ content }) => content.d !== 1n);
	// Une somme qui rejoint un facteur de l'autre côté se réécrit même sans
	// nombre commun (revue) : `(2x+2)/(x+1)` → `2(x+1)/(x+1)`, comme écrit ainsi
	const meets = sums.some(
		({ index, content, primitive }) =>
			!isOneRational(content) && meetsAcross(term, index, primitive, settings)
	);
	// Sans dénominateur, seul un nombre commun justifie de toucher au terme
	if (!hasDenominator && common === 1n) return term;
	if (common === 1n && !innerFraction && !meets) return term;

	divideParts(top, common);
	divideParts(bottom, common);

	const inCoefficient = (parts: readonly NumberPart[]) =>
		productOf(parts.filter((part) => part.home === 'coefficient'));
	const inSum = (index: number) =>
		[...top, ...bottom].find((part) => part.home === index)?.value ?? 1n;

	const coefficient = rational(
		(isNegativeRational(term.coefficient) ? -1n : 1n) * inCoefficient(top),
		inCoefficient(bottom)
	);
	const factors = [...term.factors];
	for (const { index, primitive } of sums) {
		const scaled = scaleTerms(primitive, fromInteger(inSum(index)));
		const base = buildSum(ordered(scaled, settings));
		factors[index] = { base, exponent: factors[index].exponent, key: factorKey(base, settings) };
	}

	if (!hasDenominator && coefficient.d !== 1n) return term;

	watch?.add('other');
	return { ...term, coefficient, factors: mergeKeepingDomain(factors, settings, watch) };
}

/**
 * La somme, réduite à sa partie primitive, est-elle un facteur de l'autre côté
 * de la barre ? `4x+4` face à `x+1` dans `(4x+4)/(2(x+1))`.
 */
function meetsAcross(
	term: TidyTerm,
	index: number,
	primitive: readonly TidyTerm[],
	settings: Settings
): boolean {
	const below = term.factors[index].exponent.n < 0n;
	const key = factorKey(buildSum(ordered(primitive, settings)), settings);
	return term.factors.some(
		(factor, other) => other !== index && factor.key === key && factor.exponent.n < 0n !== below
	);
}

/**
 * Les facteurs égaux réunis après la réduction, selon S3 (`keepDomain`) : une
 * somme réduite qui rencontre un facteur de l'autre côté de la barre y reste
 * des deux côtés, comme si la fraction avait été écrite réduite (`signes-06`,
 * David, 2026-11-02) : `(2x+2)/(4(x+1))` → `(x+1)/(2(x+1))`, comme
 * `2(x+1)/(4(x+1))` ; `(2x+2)/(4(x+1)²)` → `1/(2(x+1))`. Du même côté, ils se
 * multiplient : `(6x+3)(4x+2)/12` → `(2x+1)²/2`.
 */
function mergeKeepingDomain(
	factors: readonly TidyFactor[],
	settings: Settings,
	watch: FamilyWatch
): TidyFactor[] {
	const merged = new Map<string, MutableFactor>();
	for (const { base, exponent, key } of factors) {
		const denominator = isNegativeRational(exponent) ? exponent : ZERO;
		const existing = merged.get(key);
		if (existing === undefined) {
			merged.set(key, {
				base,
				exponent,
				key,
				denominator,
				crossed: false,
				grouped: false,
				barred: false
			});
			continue;
		}
		existing.crossed ||= isNegativeRational(existing.exponent) !== isNegativeRational(exponent);
		existing.exponent = addRational(existing.exponent, exponent);
		existing.denominator = addRational(existing.denominator, denominator);
	}
	return sortFactors([...merged.values()].flatMap((factor) => keepDomain(factor, settings, watch)));
}

/**
 * Les facteurs égaux réunis. Une somme réduite ne doit rencontrer aucun facteur
 * de l'autre côté de la barre : ils s'annuleraient (domaine) — `null`. Du même
 * côté, ils se multiplient : `(6x+3)(4x+2)/12` → `(2x+1)²/2`.
 *
 * Exception : une base déjà écrite des deux côtés, que `keepDomain` y a gardée
 * (S3), reste des deux côtés sans s'annuler : `(x+1)(2x+2)/(4(x+1))` →
 * `(x+1)²/(2(x+1))`.
 *
 * @param split - Les clés déjà présentes des deux côtés de la barre
 */
function mergeFactors(
	factors: readonly TidyFactor[],
	split: ReadonlySet<string>
): TidyFactor[] | null {
	// Une entrée par base et par côté de la barre
	const merged = new Map<string, TidyFactor>();
	for (const factor of factors) {
		const below = factor.exponent.n < 0n;
		const side = `${below ? '/' : '*'}${factor.key}`;
		const across = `${below ? '*' : '/'}${factor.key}`;
		if (merged.has(across) && !split.has(factor.key)) return null;
		const existing = merged.get(side);
		merged.set(
			side,
			existing === undefined
				? factor
				: { ...existing, exponent: addRational(existing.exponent, factor.exponent) }
		);
	}
	return sortFactors([...merged.values()]);
}

/** Les bases écrites des deux côtés de la barre (gardées par `keepDomain`, S3). */
function splitKeys(factors: readonly TidyFactor[]): ReadonlySet<string> {
	const above = new Set(factors.filter((f) => f.exponent.n > 0n).map((f) => f.key));
	return new Set(factors.filter((f) => f.exponent.n < 0n && above.has(f.key)).map((f) => f.key));
}

// =============================================================================
// Un terme, une somme
// =============================================================================

function toTerm(
	node: MathNode,
	watch: FamilyWatch,
	settings: Settings,
	carriedSigns = 0,
	keepSumSign = false
): TidyTerm {
	const acc: Accumulator = {
		coefficient: ONE,
		factors: new Map<string, MutableFactor>(),
		unitSymbols: new Map<string, number>(),
		settings,
		watch,
		// ⚠️ Le `−` de tête est consommé par `flattenSumShallow`, donc il n'atteint
		// jamais `absorbFactor`. Sans lui, `−(−x)` ne comptait qu'UN signe et
		// passait sous le filet alors que deux signes s'y annulent.
		signCount: carriedSigns,
		keepSumSign,
		decimal: false,
		fraction: false,
		bar: false,
		decimalRoot: false,
		underBar: false
	};

	for (const { factor } of flattenProductShallow(node)) {
		absorbFactor(factor, ONE, acc);
	}
	reduceRadicalFactors(acc);
	if (keepsUnderBar(acc)) return verbatimTerm(keptUnderBar(node, settings), false);

	// Deux signes qui se rencontrent se simplifient : `−(−x)`, `(−x)·(−y)`.
	// Un seul est porté devant — `−x·x·x` — et le vrai geste y est ailleurs.
	if (acc.signCount >= 2) acc.watch?.add('signs');

	const factors: TidyFactor[] = [...acc.factors.values()].flatMap((factor) =>
		keepDomain(factor, acc.settings, acc.watch)
	);

	const composed = composeUnit(acc.unitSymbols);
	// Un quotient de grandeurs de même dimension est un nombre : `3[h]/1[min]`
	// vaut 180, pas « 3 h/min ». Le rapport exact des unités rejoint le coefficient.
	const ratio = composed === null ? null : dimensionlessRatio(acc.unitSymbols, composed);
	const coefficient = ratio === null ? acc.coefficient : mulRational(acc.coefficient, ratio);
	const unit = ratio === null ? composed : null;
	const quantity = unit === null ? null : quantityOf(unit);

	const term: TidyTerm = {
		coefficient,
		factors: sortFactors(factors),
		unit,
		verbatim: false,
		quantity,
		decimal:
			(acc.decimal || acc.decimalRoot) &&
			!readsFraction(acc, factors, unit !== null) &&
			writesDecimal(coefficient),
		written: writtenUnitsOf(acc.unitSymbols, unit, quantity, settings)
	};
	return reduceFractionOfSums(term, settings, watch);
}

/**
 * Une base qui peut s'annuler est passée sous une barre et en ressort (`1/(1/x)`,
 * `1/x⁻¹`) : la simplifier ferait perdre le domaine. `tidy` garde alors le terme
 * écrit (Q4 de tidy-conditions, David 2026-10-26 : pas `x²/x`) ;
 * `tidyWithConditions` simplifie et note la condition, s'il sait l'écrire.
 */
function keepsUnderBar(acc: Accumulator): boolean {
	const { settings } = acc;
	const lost: TidyCondition[] = [];
	for (const { base, exponent, key, barred, denominator } of acc.factors.values()) {
		// Au dénominateur à la fin, ou gardé des deux côtés par `keepDomain` (S3) : rien à faire
		if (!barred || isNegativeRational(exponent) || isNegativeRational(denominator)) continue;
		if (settings.nonZero.has(key) || cannotVanish(base, settings.typeCtx)) continue;
		if (settings.conditions === undefined) return true;
		const conditions = cancelledBaseConditions(base, settings.typeCtx, settings);
		if (conditions === null) return true;
		lost.push(...conditions);
	}
	settings.conditions?.push(...lost);
	return false;
}

/**
 * Le terme gardé (`keepsUnderBar`), en une fraction : le numérateur (facteurs
 * et numérateurs) mis au propre d'un bloc, chaque dénominateur mis au propre
 * seul — sa barre reste (revue : `2·3/(1/x)` → `6/(1/x)`, `(3−1)/(1/x)` →
 * `2/(1/x)`). Une puissance négative (`(x⁻¹)⁻¹`) reste un facteur à part. Les
 * fractions s'écrivent empilées, comme `tidy` les écrit : `1/(1/x)` tapé en
 * ligne donne `\dfrac{1}{\dfrac{1}{x}}`.
 */
function keptUnderBar(node: MathNode, settings: Settings): MathNode {
	const tidied = (child: MathNode) => tidyExpression(child, innerOptions(settings));
	const numerators: MathNode[] = [];
	const denominators: MathNode[] = [];
	const powers: MathNode[] = [];
	const read = (part: MathNode): void => {
		switch (part.type) {
			case 'delimiter':
				read(part.content);
				return;
			case 'multiplication':
				read(part.left);
				read(part.right);
				return;
			case 'division':
				numerators.push(part.numerator);
				denominators.push(part.denominator);
				return;
			case 'superscript':
				powers.push(superscript(tidied(part.base), part.superscript));
				return;
			default:
				numerators.push(part);
		}
	};
	read(node);
	const product = (parts: readonly MathNode[]) =>
		parts.reduce((left, right) => multiply(left, right, 'implicit'));
	const parts = [...powers];
	if (numerators.length > 0 || denominators.length > 0) {
		const numerator = tidied(numerators.length === 0 ? number('1') : product(numerators));
		parts.push(
			denominators.length === 0
				? numerator
				: divide(numerator, product(denominators.map(tidied)), 'fraction')
		);
	}
	return stripUnnecessaryBrackets(product(parts));
}

/** Un terme rendu tel quel : il porte un nœud opaque (infini, zéro signé). */
function verbatimTerm(node: MathNode, negative: boolean): TidyTerm {
	return {
		coefficient: negative ? { n: -1n, d: 1n } : ONE,
		factors: [{ base: node, exponent: ONE, key: hashMathNode(node) }],
		unit: null,
		verbatim: true,
		quantity: null,
		decimal: false,
		written: []
	};
}

function isSumNode(node: MathNode): boolean {
	return node.type === 'addition' || node.type === 'subtraction';
}

/** Le nœud sous ses parenthèses : `((−x − 1))` → `−x − 1`. */
function stripDelimiters(node: MathNode): MathNode {
	let current = node;
	while (isDelimiter(current)) current = current.content;
	return current;
}

function negateTerm(term: TidyTerm): TidyTerm {
	return { ...term, coefficient: negRational(term.coefficient) };
}

/**
 * Ce terme n'est qu'une somme, sans coefficient ni unité : ses propres termes
 * remontent dans la somme englobante. Le coefficient doit valoir exactement 1 —
 * à −1 il s'agit de `-(x+2)`, que le contrat laisse tel quel (pas de
 * distribution).
 */
function expandableSum(term: TidyTerm): MathNode | null {
	if (term.verbatim || term.unit !== null) return null;
	if (!isOneRational(term.coefficient)) return null;
	if (term.factors.length !== 1) return null;

	const [factor] = term.factors;
	if (!isOneRational(factor.exponent)) return null;
	return isSumNode(factor.base) ? factor.base : null;
}

/**
 * Étape 1 — aplatir la somme. Un délimiteur précédé d'un `+` ne sépare rien
 * (`(a+b)+c → a+b+c`) ; précédé d'un `-` il reste opaque, sinon `tidy`
 * distribuerait le signe — ce que le contrat interdit (`-(x+2)` inchangé).
 */
function toSumTerms(node: MathNode, watch: FamilyWatch, settings: Settings): TidyTerm[] {
	const terms: TidyTerm[] = [];

	for (const { sign, term } of flattenSumShallow(node)) {
		if (containsOpaqueNode(term)) {
			terms.push(verbatimTerm(term, sign === '-'));
			continue;
		}
		if (sign === '+' && isDelimiter(term) && isSumNode(term.content)) {
			terms.push(...toSumTerms(term.content, watch, settings));
			continue;
		}

		const negated = sign === '-';
		const collected = toTerm(
			term,
			watch,
			settings,
			negated ? 1 : 0,
			negated && isSumNode(stripDelimiters(term))
		);
		// Précédé d'un `-`, une somme reste groupée : `-(x+2)` n'est pas distribué.
		const inner = sign === '+' ? expandableSum(collected) : null;
		if (inner !== null) {
			terms.push(...toSumTerms(inner, watch, settings));
			continue;
		}
		terms.push(withoutDoubleSign(sign === '-' ? negateTerm(collected) : collected, settings));
	}

	return terms;
}

/**
 * Le terme de signe opposé, son numérateur retourné, ou `null` : une fraction
 * dont l'unique numérateur est une somme de deux termes de signes opposés
 * (`(2x − 1)/3` ↔ `−(1 − 2x)/3`). `null` aussi si le numérateur retourné
 * rencontrerait un facteur de l'autre côté de la barre : `(2x − 1)/(3(1 − 2x))`.
 */
function flipNumerator(term: TidyTerm, settings: Settings): TidyTerm | null {
	if (term.verbatim || term.unit !== null) return null;
	if (!hasFractionBar(term)) return null;
	const numerators = term.factors.filter(
		(factor) => isSumNode(factor.base) && factor.exponent.n > 0n
	);
	const [numerator] = numerators;
	if (numerators.length !== 1 || numerator.exponent.n !== 1n || numerator.exponent.d !== 1n) {
		return null;
	}
	// Une base gardée des deux côtés de la barre (S3) ne se retourne pas :
	// `(x−1)/(x−1)` deviendrait `−(1−x)/(x−1)`, que rien ne remet d'aplomb (revue)
	if (splitKeys(term.factors).has(numerator.key)) return null;

	const terms = toSumTerms(numerator.base, undefined, settings);
	const negatives = terms.filter((inner) => isNegativeRational(inner.coefficient));
	if (terms.length !== 2 || negatives.length !== 1 || !terms.every(isPlainTerm)) return null;
	// Une somme écrite en terme ne se retourne pas : `(x − (x+1))/2` deviendrait
	// `−((x+1) − x)/2`, dont la parenthèse, inutile, tomberait au passage suivant
	// (`−1/2`) — `tidy` ne serait plus idempotent (revue de 5f-1)
	if (terms.some(containsSumFactor)) return null;
	if (isAlgebraicComplex(terms)) return null;

	const base = buildSum(sortTerms(terms.map(negateTerm)));
	const factors = term.factors.map((factor) =>
		factor === numerator ? { base, exponent: ONE, key: factorKey(base, settings) } : factor
	);
	const merged = mergeFactors(factors, splitKeys(term.factors));
	if (merged === null) return null;
	return { ...term, coefficient: negRational(term.coefficient), factors: merged };
}

/**
 * La clé des facteurs d'un terme, coefficient exclu. Triée : elle ne dépend pas
 * de l'ordre des facteurs, que l'ordre écrit (S2) peut laisser différer entre
 * deux termes semblables (`e^x(1+x)` et `(x+1)e^x`, revue du lot 4c).
 */
function factorsKey(term: TidyTerm): string {
	return term.factors
		.map((factor) => factor.likeKey ?? `${factor.key}^${factor.exponent.n}/${factor.exponent.d}`)
		.sort()
		.join('*');
}

/**
 * Les termes regroupés, le − de chaque fraction entré dans son numérateur
 * (David, 2026-10-20) : `(x² − 1)/(−3)` et `−(x² − 1)/3` → `(1 − x²)/3`.
 *
 * Avant de regrouper, chaque numérateur retournable prend une orientation
 * canonique (la plus petite clé) : `(x − 1)/3` et `−(1 − x)/3` deviennent
 * semblables, `−(x − 1)/3 − (1 − x)/3` → `0` (revue de #1559). Après, un terme
 * négatif retourne son numérateur, et le terme se lit après son signe : le
 * résultat ne dépend pas de l'écriture.
 */
function collectWithSigns(terms: readonly TidyTerm[], settings: Settings): TidyTerm[] {
	const canonical = terms.map((term) => {
		const flipped = flipNumerator(term, settings);
		return flipped !== null && factorsKey(flipped) < factorsKey(term) ? flipped : term;
	});
	return collectLikeTerms(canonical, settings).map((term) =>
		isNegativeRational(term.coefficient) ? (flipNumerator(term, settings) ?? term) : term
	);
}

/**
 * Un terme négatif dont un facteur est un complexe : ce facteur garde l'ordre
 * d'avant la règle a + ib s'il commençait par un signe −, pour ne pas écrire
 * `−(−2 + i)` (voir `orderUnderMinus`). `−(i − 2)`, `−3(i − 2)`.
 */
function withoutDoubleSign(term: TidyTerm, settings: Settings): TidyTerm {
	if (term.verbatim || !isNegativeRational(term.coefficient)) return term;
	let changed = false;
	const factors = term.factors.map((factor) => {
		if (!isSumNode(factor.base)) return factor;
		const order = orderUnderMinus(toSumTerms(factor.base, undefined, settings));
		if (order === null) return factor;
		changed = true;
		const base = buildSum(order);
		return { base, exponent: factor.exponent, key: factorKey(base, settings) };
	});
	return changed ? { ...term, factors: sortFactors(factors) } : term;
}

/**
 * Un groupe en cours de regroupement. Tant que tous les termes partagent la
 * même écriture d'unité, le coefficient reste dans cette écriture ; dès qu'une
 * écriture diffère (`12[km]` et `500[m]`), le groupe bascule **en unités de
 * base** et n'en ressort plus — c'est `chooseUnit` qui rendra son écriture.
 */
type TermGroup = {
	coefficient: Rational;
	term: TidyTerm;
	inBase: boolean;
	/** Le registre des termes réunis (S1) : un décimal lu, une fraction lue. */
	decimal: boolean;
	fraction: boolean;
	/** Les termes réunis, réécrits tels quels si leur somme nulle perdait le domaine. */
	members: TidyTerm[];
};

/** Chaque facteur du terme est défini pour toute valeur des variables (S3). */
function termDefinedEverywhere(term: TidyTerm, settings: Settings): boolean {
	const { typeCtx } = settings;
	return term.factors.every(
		({ base, exponent, key }) =>
			definedEverywhere(base, typeCtx, settings) &&
			powerDefinedEverywhere(base, exponent, typeCtx, settings, key)
	);
}

/** Ce que fait perdre l'effacement du terme (`tidyWithConditions`), `null` si ça ne s'écrit pas. */
function termConditions(term: TidyTerm, settings: Settings): TidyCondition[] | null {
	const found: TidyCondition[] = [];
	for (const { base, exponent } of term.factors) {
		const lost = cancelledFactorConditions(base, exponent, settings.typeCtx, settings);
		if (lost === null) return null;
		found.push(...lost);
	}
	return found;
}

/** Le coefficient peut-il s'écrire en décimal (S1) ? Il faut une écriture finie. */
function writesDecimal(coefficient: Rational): boolean {
	return decimalString(absRational(coefficient)) !== null;
}

/**
 * Le terme a-t-il lu une fraction (S1) ? Une barre en est une, quel que soit
 * son dénominateur (Q3, Q9 rouverte le 2026-11-02) : `0,5/2 → 1/4`,
 * `0,5/x → 1/(2x)`, `(0,5x+1)/(x+1) → (x+2)/(2(x+1))`. Un facteur resté au
 * dénominateur aussi : `0,5·x⁻¹` s'écrit `1/(2x)`, relu de même — `tidy`
 * reste idempotent (B1, revue du lot 4b).
 *
 * Sauf (revue de la PR, E1) pour une grandeur, dont la valeur reste décimale
 * (§D : `0,5 m/x`), et pour une division par zéro, qui ressort telle quelle
 * (`1,5/0`, jamais `3/(2·0)`) : là, seul un dénominateur numérique compte.
 */
function readsFraction(
	acc: Accumulator,
	factors: readonly TidyFactor[],
	hasUnit: boolean
): boolean {
	const lettered = hasVariableDenominator(factors);
	const keepsDecimal =
		hasUnit || factors.some((factor) => factor.exponent.n < 0n && isZeroNumberNode(factor.base));
	return (
		acc.fraction ||
		(acc.bar && !lettered) ||
		(lettered && !keepsDecimal) ||
		(acc.decimalRoot && hasRootFactor(factors))
	);
}

/** Une racine carrée reste parmi les facteurs : `√2` dans `√0,5 → √2/2` (Q8). */
function hasRootFactor(factors: readonly TidyFactor[]): boolean {
	return factors.some((factor) => squareRootRadicand(factor.base) !== null);
}

/** Un facteur autre qu'un nombre est sous la barre : `x`, `x+1`. */
function hasVariableDenominator(factors: readonly TidyFactor[]): boolean {
	return factors.some((factor) => factor.exponent.n < 0n);
}

/** Un coefficient écrit en fraction : non entier, hors du registre décimal (S1). */
function isFractionTerm(term: TidyTerm): boolean {
	return !term.decimal && term.coefficient.d !== 1n;
}

/** La valeur d'un terme en unités de base. */
function baseValue(coefficient: Rational, quantity: TidyQuantity): Rational {
	return mulRational(coefficient, quantity.factor);
}

/** Bascule un groupe en unités de base : même valeur, autre écriture. */
function switchToBase(group: TermGroup, quantity: TidyQuantity): void {
	group.coefficient = baseValue(group.coefficient, quantity);
	group.term = {
		...group.term,
		unit: quantity.baseUnit,
		quantity: { ...quantity, factor: ONE }
	};
	group.inBase = true;
}

/** La clé de regroupement d'un terme ; un terme opaque ou singulier ne se regroupe avec rien. */
function likeKey(term: TidyTerm, index: number): string {
	if (term.verbatim || dividesByZero(term)) return `!${index}`;
	const unitKey =
		term.quantity !== null
			? `D:${term.quantity.dimension}`
			: term.unit === null
				? ''
				: `U:${hashUnit(term.unit)}`;
	return `${factorsKey(term)}|${unitKey}`;
}

/**
 * Les termes rangés, ceux qu'une annulation a gardés pour le domaine côte à
 * côte (Q41, lot 5f-1) : `3 − ln x + x + ln x → ln(x) − ln(x) + x + 3`, pas
 * `ln(x) + x + 3 − ln(x)`. Après le regroupement, deux termes de même clé ne
 * peuvent être que ceux-là ; chacun suit le précédent de sa clé. Le résultat
 * ne dépend que de l'ensemble des termes : idempotent.
 */
function sortKeepingCancelled(terms: readonly TidyTerm[]): TidyTerm[] {
	const runs = new Map<string, TidyTerm[]>();
	sortTerms(terms).forEach((term, index) => {
		const key = likeKey(term, index);
		const run = runs.get(key);
		if (run === undefined) runs.set(key, [term]);
		else run.push(term);
	});
	return [...runs.values()].flat();
}

/**
 * Une fraction gardée pour son domaine (`keepsUnderBar`) de numérateur entier :
 * `−3/(1/x)` → `−3` et `1/x`. `null` pour tout autre terme, infinis compris.
 */
function keptFraction(term: TidyTerm): { value: Rational; denominator: MathNode } | null {
	if (!term.verbatim) return null;
	const { base } = term.factors[0];
	if (!isDivision(base) || containsOpaqueNode(base)) return null;
	const numerator = extractRational(base.numerator);
	if (numerator === null || !isIntegerRational(numerator)) return null;
	return { value: mulRational(term.coefficient, numerator), denominator: base.denominator };
}

/**
 * L67 — les fractions gardées de même dénominateur se regroupent, la barre
 * reste : `1/(1/x) + 1/(1/x) → 2/(1/x)`, comme `1/x + 1/x → 2/x`. Une
 * annulation reste écrite : l'effacer perdrait le domaine (S3).
 */
function mergeKeptFractions(terms: readonly TidyTerm[]): readonly TidyTerm[] {
	const groups = new Map<string, { value: Rational; denominator: MathNode; indices: number[] }>();
	terms.forEach((term, index) => {
		const read = keptFraction(term);
		if (read === null) return;
		const key = hashMathNode(read.denominator);
		const group = groups.get(key);
		if (group === undefined) {
			groups.set(key, { ...read, indices: [index] });
			return;
		}
		group.value = addRational(group.value, read.value);
		group.indices.push(index);
	});

	const result: (TidyTerm | null)[] = [...terms];
	for (const { value, denominator, indices } of groups.values()) {
		if (indices.length < 2 || isZeroRational(value)) continue;
		const [first, ...others] = indices;
		const numerator = number(absRational(value).n.toString());
		result[first] = verbatimTerm(
			divide(numerator, denominator, 'fraction'),
			isNegativeRational(value)
		);
		for (const index of others) result[index] = null;
	}
	return result.filter((term) => term !== null);
}

/**
 * Étape 5 — termes semblables : même clé structurelle, coefficients repliés.
 *
 * Deux grandeurs de même **dimension** sont semblables même écrites dans des
 * unités différentes (§D.3) : `12[km]+500[m]` fait un seul terme.
 */
function collectLikeTerms(terms: readonly TidyTerm[], settings: Settings): TidyTerm[] {
	const groups = new Map<string, TermGroup>();

	mergeKeptFractions(terms).forEach((term, index) => {
		const key = likeKey(term, index);
		const existing = groups.get(key);
		if (existing === undefined) {
			groups.set(key, {
				coefficient: term.coefficient,
				term,
				inBase: false,
				decimal: term.decimal,
				fraction: isFractionTerm(term),
				members: [term]
			});
			return;
		}
		existing.members.push(term);
		existing.decimal ||= term.decimal;
		existing.fraction ||= isFractionTerm(term);

		const quantity = term.quantity;
		const existingQuantity = existing.term.quantity;
		if (quantity === null || existingQuantity === null) {
			existing.coefficient = addRational(existing.coefficient, term.coefficient);
			return;
		}

		// Écritures différentes : tout le groupe passe en unités de base.
		const existingUnit = existing.term.unit;
		const incomingUnit = term.unit;
		const sameWriting =
			existingUnit !== null &&
			incomingUnit !== null &&
			hashUnit(existingUnit) === hashUnit(incomingUnit);
		if (!existing.inBase && !sameWriting) {
			switchToBase(existing, existingQuantity);
		}
		existing.coefficient = addRational(
			existing.coefficient,
			existing.inBase ? baseValue(term.coefficient, quantity) : term.coefficient
		);
	});

	const result: TidyTerm[] = [];
	for (const { coefficient, term, decimal, fraction, members } of groups.values()) {
		if (isZeroRational(coefficient) && !dividesByZero(term)) {
			// S3 : des termes qui s'annulent n'effacent pas leur domaine
			// (`ln(x) − ln(x)`, `1/x − 1/x` restent ; David, 2026-10-24). Un terme
			// seul de coefficient nul (`0·ln(x)`, `0/x`) n'est pas une annulation
			if (members.length > 1 && !termDefinedEverywhere(term, settings)) {
				const lost = settings.conditions === undefined ? null : termConditions(term, settings);
				if (lost === null) result.push(...members);
				else settings.conditions?.push(...lost);
			}
			// Un coefficient nul efface le terme — sauf s'il divise par zéro : `0/0`
			// n'est pas `0` (finding C2).
			continue;
		}
		// S1 : décimal si un décimal est lu, aucune fraction, et l'écriture finie
		// (`0,5x + 0,25x → 0,75x`, `0,5x + x/3 → 5x/6`)
		result.push({
			...term,
			coefficient,
			decimal: decimal && !fraction && writesDecimal(coefficient),
			written: distinctUnits(members.flatMap((member) => member.written))
		});
	}
	return result;
}

// =============================================================================
// Étape 10 (suite) — l'unité adaptée à l'ordre de grandeur (§D.3)
// =============================================================================

/**
 * Réécrit une grandeur **numérique** dans une unité **scolaire** : la plus
 * grande dont la valeur est ≥ 1, et à défaut la plus petite (§D.3, révisé par
 * le finding B1 du 2026-09-20 — `5[m]` ne s'écrit pas `0,5 dam`).
 *
 * - famille scolaire (`km/m/cm/mm`, `kg/g/mg`, `h/min/s/ms`, `L/mL`, aires,
 *   volumes) : la meilleure unité de la famille ;
 * - unité composée sans famille (`kg.m/s^2`) : l'unité dérivée reconnue (`N`) ;
 * - sinon l'unité écrite est conservée (`12[km/h]`).
 *
 * Une valeur sans écriture décimale finie (`1/3 [km]`) garde son unité écrite
 * et sa fraction. Une grandeur **symbolique** (`x[m]`) et une **température**
 * (unité affine, donc sans `quantity`) ne passent jamais par ici.
 *
 * `imposed` est l'unité qu'un terme symbolique de la même dimension impose à
 * toute la somme (finding I5) : `x[km]+500[m]` s'écrit `x[km]+0,5[km]`.
 */
function chooseUnit(term: TidyTerm, imposed: Unit | null, settings: Settings): TidyTerm {
	const quantity = term.quantity;
	if (quantity === null || term.verbatim || term.factors.length > 0) return term;

	const value = baseValue(term.coefficient, quantity);

	const rewritten = (unit: Unit, finiteOnly = true): TidyTerm | null => {
		const conversion = exactConversion(unitWriting(unit));
		if (conversion === null || conversion.piPower !== 0 || conversion.offset !== null) return null;
		const coefficient = divRational(value, conversion.coefficient);
		const finite = decimalString(absRational(coefficient)) !== null;
		// Sans écriture décimale finie, l'unité écrite est conservée.
		if (!finite && finiteOnly) return null;
		return {
			...term,
			coefficient,
			unit,
			quantity: { ...quantity, factor: conversion.coefficient },
			decimal: finite
		};
	};

	// `'written'`, rien ne tombe juste : la fraction revient dans l'unité ÉCRITE, pas
	// dans l'unité de base où le regroupement d'une somme l'a laissée (relecture de #483)
	// Écart B : sinon, une unité qui écrit deux fois la même dimension (`min.km/h`) est
	// simplifiée (`km`), la valeur en fraction si rien ne tombe juste.
	const writtenFraction = (): TidyTerm | null => {
		if (settings.unitChoice === 'written' && term.written.length > 0)
			return chooseWrittenUnit(term.written.map((unit) => rewritten(unit, false)));
		const coherent = term.unit === null ? null : coherentUnitOf(term.unit);
		return coherent === null ? null : rewritten(coherent, false);
	};

	if (imposed !== null) {
		const chosen = rewritten(imposed);
		if (chosen !== null) return chosen;
	}

	// `unitChoice: 'written'` — une durée tapée en au moins deux de h, min, s :
	// h-min-s, si elle tombe juste en secondes (David, 2026-11-02).
	const composite = compositeDuration(term, value, settings);
	if (composite !== null) return composite;

	// `unitChoice: 'written'` — une unité tapée, celle où la valeur s'écrit avec le
	// moins de chiffres (David, 2026-11-02).
	if (settings.unitChoice === 'written' && term.written.length > 0) {
		const chosen = chooseWrittenUnit(term.written.map((unit) => rewritten(unit)));
		if (chosen !== null) return chosen;
	}

	// Famille scolaire : la plus grande unité dont la valeur est ≥ 1.
	const family = schoolFamily(quantity.baseUnit.components);
	if (family !== null) {
		let smallest: TidyTerm | null = null;
		for (const symbol of family) {
			const unit = parseUnit(symbol);
			if (unit === null) continue;
			const candidate = rewritten(unit);
			if (candidate === null) continue;
			const magnitude = absRational(candidate.coefficient);
			if (magnitude.n >= magnitude.d) return candidate;
			smallest = candidate;
		}
		if (smallest !== null) return smallest;
		return writtenFraction() ?? term;
	}

	// Unité composée sans famille : l'unité dérivée nommée, quand il y en a une.
	if (quantity.baseUnit.components.size >= 2) {
		const derived = recognizeDerivedUnit(quantity.baseUnit);
		const chosen = derived === null ? null : rewritten(derived);
		if (chosen !== null) return chosen;
	}

	// Sinon l'unité écrite est conservée, la valeur en décimal si elle est finie.
	const fraction = writtenFraction();
	if (fraction !== null) return fraction;
	return decimalString(absRational(term.coefficient)) === null ? term : { ...term, decimal: true };
}

/**
 * La durée composée d'un terme (`2[h] 30[min]`), en terme gardé tel quel, ou
 * `null` : hors du mode `'written'` ou de `durations: 'hms'` (l'élève a tapé au
 * moins deux de h, min, s), ou si la durée ne tombe pas juste en secondes.
 */
function compositeDuration(term: TidyTerm, seconds: Rational, settings: Settings): TidyTerm | null {
	if (settings.unitChoice !== 'written' || settings.durations !== 'hms') return null;
	if (term.quantity === null || term.quantity.dimension !== DURATION_DIMENSION) return null;
	const node = compositeDurationNode(seconds);
	return node === null ? null : verbatimTerm(node, false);
}

/**
 * Finding I5 — une somme garde **une seule unité par dimension**. Un terme
 * symbolique impose son unité : `x[m]+2000[m]` ne devient pas `x[m]+2[km]`.
 */
function chooseUnits(terms: readonly TidyTerm[], settings: Settings): TidyTerm[] {
	const imposed = new Map<string, Unit>();
	for (const term of terms) {
		if (term.quantity === null || term.unit === null) continue;
		if (term.verbatim || term.factors.length === 0) continue;
		if (!imposed.has(term.quantity.dimension)) imposed.set(term.quantity.dimension, term.unit);
	}

	return terms.map((term) =>
		chooseUnit(
			term,
			term.quantity === null ? null : (imposed.get(term.quantity.dimension) ?? null),
			settings
		)
	);
}

// =============================================================================
// Points d'entrée récursifs
// =============================================================================

/** Étape 9 — les arguments d'une fonction sont mis au propre. */
function tidyFunction(node: FunctionNode, settings: Settings): MathNode {
	const options = innerOptions(settings);
	// ⚠️ Jamais `.map(tidyExpression)` : `map` passe l'INDEX en second argument,
	// qui atterrirait dans `options`. Et la narration reste au niveau de tête —
	// on ne raconte pas la mise au propre des arguments d'une fonction.
	return func(
		node.name,
		node.args.map((arg) => tidyExpression(arg, options)),
		{
			...(node.power !== undefined && { power: tidyExpression(node.power, options) }),
			...(node.base !== undefined && { base: tidyExpression(node.base, options) }),
			...(node.derivativeOrder !== undefined && { derivativeOrder: node.derivativeOrder }),
			...(node.isInverse === true && { isInverse: node.isInverse })
		}
	);
}

/**
 * Une base de facteur : ce que `tidy` ne sait pas décomposer ressort tel quel,
 * enfants mis au propre (§E du contrat). Les nœuds opaques (infini, zéro
 * signé) ne sont pas touchés.
 */
function tidyAtom(node: MathNode, settings: Settings): MathNode {
	if (containsOpaqueNode(node)) return node;
	const options = innerOptions(settings);

	switch (node.type) {
		case 'function':
			return tidyFunction(node, settings);
		case 'addition':
		case 'subtraction':
			return tidyExpression(node, options);
		case 'unit':
			// Finding C5 — `2*20[°C]` reste tel quel : une température ne se multiplie pas
			if (isMultipliedTemperature(node)) return node;
			return withUnit(tidyExpression(node.expression, options), node.unit);
		case 'superscript':
			return superscript(
				tidyExpression(node.base, options),
				tidyExpression(node.superscript, options)
			);
		case 'subscript':
			return subscript(tidyExpression(node.base, options), node.subscript);
		case 'relation':
		case 'matrix':
		case 'piecewise':
		case 'limit':
		case 'logical':
		case 'logical-not':
		case 'complex':
		case 'composition':
			return tidyStructure(node, settings);
		default:
			return node;
	}
}

/**
 * Les réglages d'un appel, lus une fois dans ses options. `node` : l'expression
 * de l'appel de tête, où se lisent les unités de durée tapées (sans lui, une
 * durée reste UNE grandeur).
 */
function settingsOf(options: InnerOptions | undefined, node?: MathNode): Settings {
	if (options?.settings !== undefined) return options.settings;
	const domain = options?.domain ?? [];
	return {
		unitChoice: options?.unitChoice ?? 'written',
		typeCtx: options?.typeCtx,
		nonZero: domain.length === 0 ? NO_BASE : nonZeroBases(domain, (n) => tidyExpression(n)),
		positive: domain.length === 0 ? NO_BASE : positiveBases(domain, (n) => tidyExpression(n)),
		order: options?.order ?? 'canonical',
		conditions: options?.conditions,
		durations:
			options?.durations !== 'single' && node !== undefined && typesDurations(node)
				? 'hms'
				: 'single'
	};
}

/** Au moins deux de h, min, s tapées dans le calcul (`2*(1[h] 30[min])` compris). */
function typesDurations(node: MathNode): boolean {
	const units = findNodes(node, (n) => n.type === 'unit');
	return typesCompositeDuration(
		units.map((n) => (n.type === 'unit' ? (n.unit.original ?? '') : ''))
	);
}

/** Les termes dans l'ordre réglé : rangés, ou tels qu'écrits (S2). */
function ordered(terms: readonly TidyTerm[], settings: Settings): readonly TidyTerm[] {
	return settings.order === 'kept' ? terms : sortKeepingCancelled(terms);
}

/**
 * Les options à transmettre à une sous-expression : les réglages, jamais
 * l'enregistreur. Une durée ne s'écrit en h-min-s qu'au niveau de tête : dans
 * `(2[h]+30[min])/1[s]`, la somme reste UNE grandeur, sinon le quotient ne se
 * simplifie plus (`valueIn`, 2026-11-03).
 */
function innerOptions(settings: Settings): InnerOptions {
	return {
		settings: settings.durations === 'single' ? settings : { ...settings, durations: 'single' }
	};
}

/** Une expression : somme de termes, regroupés puis ordonnés puis réécrits. */
export function tidyExpression(
	node: MathNode,
	options?: InnerOptions,
	source?: MathNode
): MathNode {
	const recorder = options?.recorder;
	const settings = settingsOf(options, node);
	const written = source ?? node;

	// §D.2 — l'arithmétique des températures est à part : elle ne se ramène pas
	// à une somme de termes semblables (`30[°C]-20[°C]` vaut `10[K]`).
	const temperature = tidyTemperatureSum(node);
	if (temperature !== null) {
		recordDirect(recorder, 'tidy-collect-like-terms', written, temperature);
		return temperature;
	}

	// §D.2 / finding F1 — une chaîne de signes autour d'une température seule se
	// replie dans sa valeur : `-(-20[°C])` s'écrit `20[°C]`.
	const signedTemperature = tidySignedTemperature(node);
	if (signedTemperature !== null) {
		recordDirect(recorder, 'tidy-terms', written, signedTemperature);
		return signedTemperature;
	}

	// Invariant 2 — narration gratuite : sans enregistreur il n'y a pas de
	// carnet, donc pas un `Set` de plus ni une décomposition de plus.
	const families: FamilyWatch = recorder === undefined ? undefined : new Set<TidyFamily>();
	const terms = toSumTerms(node, families, settings);

	// Chemin muet : aucune expression intermédiaire n'est construite.
	if (recorder === undefined || families === undefined) {
		return buildSum(ordered(chooseUnits(collectWithSigns(terms, settings), settings), settings));
	}

	return narrateSum(written, terms, families, recorder, settings);
}

/** Enregistre un geste d'un seul tenant, quand il n'y a pas de stage à couper. */
function recordDirect(
	recorder: TidyStepRecorder | undefined,
	rule: TidyRule,
	before: MathNode,
	after: MathNode
): void {
	if (recorder !== undefined && !nodesEqual(before, after)) {
		recorder.recordRule(rule, before, after);
	}
}

/**
 * L'ensemble des écritures d'unité portées par des termes, en une clé.
 *
 * Sert à nommer le geste : dès que cet ensemble change, ce que l'élève voit est
 * une **conversion**, quel que soit le stage du pipeline qui l'a produite.
 * `12[km]+500[m] → 12,5[km]` passe de `km|m` à `km` ; `2[km]+3[km] → 5[km]`
 * reste sur `km`, et reste donc un regroupement.
 */
function unitWritings(terms: readonly TidyTerm[]): string {
	const writings = new Set<string>();
	for (const term of terms) {
		if (term.unit !== null) writings.add(unitWriting(term.unit));
	}
	return [...writings].sort().join('|');
}

/**
 * Le nom de chaque famille observée.
 *
 * ⚠️ `'other'` n'y figure pas, et ce n'est pas un oubli : c'est la sentinelle du
 * doute, posée quand une famille a travaillé sans qu'on sache laquelle (la
 * récursion de `tidyAtom`) ou quand aucune phrase française ne décrit
 * honnêtement le geste (la rationalisation d'un dénominateur). Sa présence
 * force le filet `tidy-terms`.
 */
const FAMILY_RULE: Readonly<Partial<Record<TidyFamily, TidyRule>>> = {
	numbers: 'tidy-fold-numbers',
	radicals: 'tidy-extract-radicals',
	factors: 'tidy-merge-factors',
	signs: 'tidy-simplify-signs',
	powers: 'tidy-power-to-root'
};

/**
 * Le nom du geste fait terme par terme — `undefined` s'il n'y en a pas.
 *
 * ⚠️ **Une étape = une FAMILLE appliquée partout**, pas une occurrence : on ne
 * nomme donc que lorsqu'une SEULE famille a travaillé sur toute la somme.
 *
 * Nommer les gestes d'une somme où deux familles ont bougé demanderait une
 * expression intermédiaire où l'une est faite et l'autre non — et cette
 * expression n'est pas écrivable. Mesuré (sonde du 2026-09-21, `buildSum` +
 * `sortFactors`) : un produit dont les nombres ne sont pas repliés se réécrit
 * `x*2*3`, trois `x` non fusionnés se réécrivent `xxx`, et `-(-x)` dont les
 * signes ne sont pas repliés se réécrit `--x`. Le filet `tidy-terms` sort
 * alors le travail d'un bloc, comme au lot 1.
 */
function soleFamilyRule(families: ReadonlySet<TidyFamily>): TidyRule | undefined {
	if (families.size !== 1) return undefined;
	const [only] = families;
	return FAMILY_RULE[only];
}

/** Un terme « nu » : un nombre, sans facteur ni unité. */
function isBareNumber(term: TidyTerm): boolean {
	return !term.verbatim && term.unit === null && term.factors.length === 0;
}

/**
 * Ce regroupement met-il des fractions au même dénominateur — et RIEN d'autre ?
 *
 * Il y faut au moins deux nombres nus dont l'un est une fraction (`3+1` se
 * calcule, il ne se met pas au même dénominateur).
 *
 * ⚠️ Et il faut que le regroupement n'ait fusionné QUE ces nombres. Sans ce
 * second test, `3+1/2+x+x → 7/2+2x` s'annonçait « on met au même dénominateur
 * et on calcule » en taisant le `x+x → 2x` qu'il faisait au passage.
 */
function mergesFractions(terms: readonly TidyTerm[], collected: readonly TidyTerm[]): boolean {
	const bare = terms.filter(isBareNumber);
	if (bare.length < 2 || !bare.some(isFractionTerm)) return false;

	const others = (list: readonly TidyTerm[]) => list.filter((term) => !isBareNumber(term)).length;
	return others(collected) === others(terms);
}

/**
 * Matérialise des termes en expression, pour la montrer.
 *
 * ⚠️ **Toujours à travers `chooseUnits`, et sans les coefficients nuls.** Le
 * chemin muet ne construit `buildSum` qu'une fois, tout à la fin : l'appeler
 * au milieu expose des états internes que personne n'écrirait. Mesuré en
 * revue : `0,005 m` s'affichait `(1/200) m` faute de drapeau décimal (posé par
 * `chooseUnit` seul), et `x×0` s'affichait `0x` parce que c'est
 * `collectLikeTerms` qui jette les coefficients nuls.
 */
function materialise(terms: readonly TidyTerm[], settings: Settings): MathNode {
	const written = terms.filter((term) => term.verbatim || !isZeroRational(term.coefficient));
	return buildSum(chooseUnits(written, settings));
}

/**
 * Raconte la mise au propre d'une somme.
 *
 * `tidy` décompose en `TidyTerm[]`, accumule, reconstruit : il n'existe aucune
 * expression intermédiaire « naturelle ». On en matérialise une entre deux
 * stages du pipeline, et chaque stage devient un geste.
 *
 * Un geste qui ne change pas l'écriture n'est pas une étape : la comparaison
 * est structurelle (`nodesEqual`), jamais par référence — reconstruire rend
 * toujours un objet neuf.
 */
function narrateSum(
	source: MathNode,
	terms: readonly TidyTerm[],
	families: ReadonlySet<TidyFamily>,
	recorder: TidyStepRecorder,
	settings: Settings
): MathNode {
	let previous = source;

	const step = (rule: TidyRule, after: MathNode): MathNode => {
		if (!nodesEqual(previous, after)) {
			recorder.recordRule(rule, previous, after);
			previous = after;
		} else if (writesDuration(after) && !writesDuration(previous)) {
			// `1[h]+30[min]` → `1[h] 30[min]` : même arbre, seul l'affichage change ; c'est
			// pourtant un geste que l'élève voit (David, 2026-11-03)
			recorder.recordRule('tidy-write-duration', previous, after);
			previous = after;
		}
		return after;
	};

	const united = chooseUnits(terms, settings);
	const collected = collectLikeTerms(terms, settings);
	const signed = collectWithSigns(terms, settings);
	const unitedCollected = chooseUnits(signed, settings);

	// Le travail fait terme par terme pendant la décomposition. Une seule
	// famille a bougé : elle porte son nom. Plusieurs : le filet `tidy-terms`.
	// Une écriture d'unité qui change prime sur tout — c'est une conversion que
	// l'élève voit, quel que soit le stage qui l'a produite.
	const perTerm: TidyRule =
		unitWritings(terms) !== unitWritings(united)
			? 'tidy-choose-unit'
			: (soleFamilyRule(families) ?? 'tidy-terms');
	step(perTerm, materialise(terms, settings));

	const grouping: TidyRule =
		unitWritings(united) !== unitWritings(unitedCollected)
			? 'tidy-choose-unit'
			: mergesFractions(terms, collected)
				? 'tidy-add-fractions'
				: 'tidy-collect-like-terms';
	step(grouping, materialise(collected, settings));
	// Le − d'une fraction entre dans son numérateur (`collectWithSigns`)
	step('tidy-terms', materialise(signed, settings));

	// Somme sans variable, ou partie réelle d'un complexe (`3i − 2` → `−2 + 3i`) :
	// le nombre passe d'abord en tête (sa propre phrase),
	// puis les autres termes se rangent — l'étape de rangement ne s'attribue
	// pas un déplacement qui n'est pas « par degré décroissant ».
	// L'ordre écrit (S2) : rien ne se range, donc rien à raconter
	if (settings.order === 'kept') return step('tidy-terms', buildSum(unitedCollected));
	// `i√2 + √5` → `√5 + i√2` : aucun entier ne passe en tête, l'étape parle de i
	const led = numberFirst(unitedCollected);
	const leading: TidyRule =
		led.length > 0 && isRationalTerm(led[0]) ? 'tidy-number-first' : 'tidy-without-i-first';
	step(leading, buildSum(led));
	// `iy + x` → `x + iy` : sa propre phrase aussi (V34)
	step('tidy-without-i-first', buildSum(withoutImaginaryUnitFirst(led)));
	// Sans lettre, il n'y a pas de degré à dire (V87)
	const sorting: TidyRule = isSumOfNumbers(unitedCollected)
		? 'tidy-sort-numbers'
		: 'tidy-sort-terms';
	return step(sorting, buildSum(sortKeepingCancelled(unitedCollected)));
}

/**
 * Met une relation au propre, en la racontant ENTIÈRE.
 *
 * Décision de David (2026-09-21) : l'élève voit `3x+2x=5 → 5x=5`, jamais
 * `3x+2x → 5x` tout seul. On met donc chaque membre au propre avec son propre
 * enregistreur, puis on rejoue ses étapes sur la relation complète.
 */
function tidyRelation(
	node: RelationNode,
	options: InnerOptions | undefined,
	written: MathNode
): MathNode {
	const recorder = options?.recorder;
	const inner = innerOptions(settingsOf(options));
	if (recorder === undefined) {
		return { ...node, left: tidyNode(node.left, inner), right: tidyNode(node.right, inner) };
	}

	let previous = written;
	let left = node.left;
	let right = node.right;

	const replay = (side: 'left' | 'right'): void => {
		const own = new TidyStepRecorder();
		const member = side === 'left' ? node.left : node.right;
		const tidied = tidyNode(member, { ...inner, recorder: own }, member);
		for (const recorded of own.getSteps()) {
			const after: MathNode =
				side === 'left'
					? { ...node, left: recorded.after, right }
					: { ...node, left, right: recorded.after };
			recorder.recordRule(recorded.rule, previous, after);
			previous = after;
		}
		if (side === 'left') left = tidied;
		else right = tidied;
	};

	replay('left');
	replay('right');

	return { ...node, left, right };
}

/**
 * §E — relation, matrice, morceau, limite : le nœud est conservé, ses enfants
 * mis au propre.
 */
function tidyStructure(node: MathNode, settings: Settings): MathNode {
	const options = innerOptions(settings);
	switch (node.type) {
		case 'relation':
			return { ...node, left: tidyNode(node.left, options), right: tidyNode(node.right, options) };
		case 'matrix':
			return { ...node, rows: node.rows.map((row) => row.map((cell) => tidyNode(cell, options))) };
		case 'piecewise':
			return {
				...node,
				pieces: node.pieces.map((piece) => ({
					condition: tidyNode(piece.condition, options),
					value: tidyNode(piece.value, options)
				})),
				...(node.otherwise !== undefined && { otherwise: tidyNode(node.otherwise, options) })
			};
		case 'limit':
			return {
				...node,
				expression: tidyNode(node.expression, options),
				approach: tidyNode(node.approach, options)
			};
		case 'logical':
			return { ...node, left: tidyNode(node.left, options), right: tidyNode(node.right, options) };
		case 'logical-not':
			return { ...node, operand: tidyNode(node.operand, options) };
		case 'complex':
			return {
				...node,
				real: tidyNode(node.real, options),
				imaginary: tidyNode(node.imaginary, options)
			};
		case 'composition':
			return {
				...node,
				outer: tidyNode(node.outer, options),
				inner: tidyNode(node.inner, options)
			};
		default:
			return node;
	}
}

/** Point d'entrée récursif : aiguille entre structure et expression. */
export function tidyNode(node: MathNode, options?: InnerOptions, source?: MathNode): MathNode {
	switch (node.type) {
		case 'relation':
			return tidyRelation(node, options, source ?? node);
		case 'matrix':
		case 'piecewise':
		case 'limit':
		case 'logical':
		case 'logical-not':
		case 'complex':
		case 'composition':
			return tidyStructure(node, settingsOf(options));
		case 'boolean':
		case 'infinity':
		case 'signed-zero':
		case 'hole':
			return node;
		default:
			return tidyExpression(node, options, source);
	}
}

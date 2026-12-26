/**
 * Unit AST - Unit Definitions and Resolution
 *
 * Central definitions for all supported units and SI prefixes.
 * Provides the resolveUnit function for unit lookup and parsing.
 *
 * Unit categories:
 * - SI_PREFIXES: Standard metric prefixes (nano to giga)
 * - BASE_UNITS: SI base units and dimensionless
 * - SPECIAL_UNITS: Non-SI units and units with special conversions
 * - UNIT_ALIASES: Alternative symbols for units
 *
 * @module mathAST/units/definitions
 */

import type { BaseUnitDef, Dimension } from './types';

// =============================================================================
// SI PREFIXES
// =============================================================================

/**
 * SI metric prefixes mapping
 *
 * Standard metric prefixes from nano (10^-9) to giga (10^9).
 * Covers the most common range used in educational contexts.
 *
 * Key: prefix symbol or empty string for no prefix
 * Value: multiplication factor (power of 10)
 *
 * Order in Map: longest prefixes first (important for parsing)
 * This ensures 'μ' is matched before 'm' (which is meter, not milli).
 *
 * @example
 * SI_PREFIXES.get('k')  // 1000 (kilo)
 * SI_PREFIXES.get('m')  // 0.001 (milli)
 * SI_PREFIXES.get('')   // 1 (no prefix)
 * SI_PREFIXES.get('μ')  // 1e-6 (micro)
 */
export const SI_PREFIXES: ReadonlyMap<string, number> = new Map([
	['G', 1e9], // Giga
	['M', 1e6], // Mega
	['k', 1e3], // Kilo
	['h', 1e2], // Hecto
	['da', 1e1], // Deca
	['', 1], // No prefix (unity)
	['d', 1e-1], // Deci
	['c', 1e-2], // Centi
	['m', 1e-3], // Milli
	['μ', 1e-6], // Micro (Greek letter mu)
	['n', 1e-9], // Nano
	['p', 1e-12] // Pico
]);

// =============================================================================
// BASE UNITS (SI)
// =============================================================================

/**
 * SI base units and their reference dimensions
 *
 * These are the fundamental units of the SI system.
 * All other units are derived from combinations of these.
 *
 * For each base unit:
 * - symbol: The standard SI symbol (typically 1-2 characters)
 * - dimension: The physical dimension it measures
 * - name: Full name in French (for user-facing display)
 *
 * Example: meter (m) is the base unit for length dimension
 *
 * @example
 * BASE_UNITS.get('m')   // { dimension: 'length', name: 'mètre' }
 * BASE_UNITS.get('kg')  // { dimension: 'mass', name: 'kilogramme' }
 * BASE_UNITS.get('s')   // { dimension: 'time', name: 'seconde' }
 */
export const BASE_UNITS: ReadonlyMap<string, { dimension: Dimension; name: string }> = new Map([
	['m', { dimension: 'length', name: 'mètre' }],
	['g', { dimension: 'mass', name: 'gramme' }],
	['s', { dimension: 'time', name: 'seconde' }],
	['A', { dimension: 'electric_current', name: 'ampère' }],
	['K', { dimension: 'temperature', name: 'kelvin' }],
	['mol', { dimension: 'amount', name: 'mole' }],
	['cd', { dimension: 'luminous_intensity', name: 'candela' }],
	['rad', { dimension: 'angle', name: 'radian' }],
	['1', { dimension: 'dimensionless', name: 'dimensionless' }]
]);

// =============================================================================
// SPECIAL UNITS (Non-SI and derived units)
// =============================================================================

/**
 * Special units with custom conversion factors
 *
 * These are units that either:
 * - Don't follow SI prefix convention (e.g., hour, minute)
 * - Have non-decimal conversion factors (e.g., degree = π/180 radians)
 * - Are used frequently in educational contexts (e.g., liter)
 *
 * Each entry fully specifies the unit's properties including conversion.
 *
 * Time units:
 * - ms (millisecond): 0.001 seconds
 * - min (minute): 60 seconds
 * - h (hour): 3600 seconds
 * - j (jour/day): 86400 seconds
 *
 * Mass units:
 * - t (tonne): 1,000,000 grams (metric ton)
 * - q (quintal): 100,000 grams (100 kg)
 *
 * Angle units:
 * - ° (degree): π/180 radians
 * - deg (alias for degree): π/180 radians
 *
 * Currency:
 * - € (euro): base unit = 1
 * - $ (dollar): base unit = 1
 *
 * @example Time conversions
 * SPECIAL_UNITS.get('h')   // hour -> 3600 seconds
 * SPECIAL_UNITS.get('min') // minute -> 60 seconds
 * SPECIAL_UNITS.get('ms')  // millisecond -> 0.001 seconds
 *
 * @example Angle conversions
 * SPECIAL_UNITS.get('°')   // degree -> Math.PI/180 radians
 * SPECIAL_UNITS.get('deg') // degree (alias) -> Math.PI/180 radians
 */
export const SPECIAL_UNITS: ReadonlyMap<string, BaseUnitDef> = new Map([
	// =========== TIME UNITS ===========
	[
		'ms',
		{
			symbol: 'ms',
			baseSymbol: 's',
			coefficient: 0.001,
			dimension: 'time',
			name: 'milliseconde'
		}
	],
	[
		'min',
		{
			symbol: 'min',
			baseSymbol: 's',
			coefficient: 60,
			dimension: 'time',
			name: 'minute'
		}
	],
	[
		'h',
		{
			symbol: 'h',
			baseSymbol: 's',
			coefficient: 3600,
			dimension: 'time',
			name: 'heure'
		}
	],
	[
		'j',
		{
			symbol: 'j',
			baseSymbol: 's',
			coefficient: 86400,
			dimension: 'time',
			name: 'jour'
		}
	],
	[
		'semaine',
		{
			symbol: 'semaine',
			baseSymbol: 's',
			coefficient: 604800,
			dimension: 'time',
			name: 'semaine'
		}
	],
	[
		'mois',
		{
			symbol: 'mois',
			baseSymbol: 's',
			coefficient: 2592000,
			dimension: 'time',
			name: 'mois'
		}
	],
	[
		'an',
		{
			symbol: 'an',
			baseSymbol: 's',
			coefficient: 31536000,
			dimension: 'time',
			name: 'année'
		}
	],

	// =========== MASS UNITS ===========
	[
		't',
		{
			symbol: 't',
			baseSymbol: 'g',
			coefficient: 1e6,
			dimension: 'mass',
			name: 'tonne'
		}
	],
	[
		'q',
		{
			symbol: 'q',
			baseSymbol: 'g',
			coefficient: 1e5,
			dimension: 'mass',
			name: 'quintal'
		}
	],

	// =========== IMPERIAL UNITS ===========
	// Distance
	[
		'in',
		{
			symbol: 'in',
			baseSymbol: 'm',
			coefficient: 0.0254,
			dimension: 'length',
			name: 'inch'
		}
	],
	[
		'ft',
		{
			symbol: 'ft',
			baseSymbol: 'm',
			coefficient: 0.3048,
			dimension: 'length',
			name: 'foot'
		}
	],
	[
		'yd',
		{
			symbol: 'yd',
			baseSymbol: 'm',
			coefficient: 0.9144,
			dimension: 'length',
			name: 'yard'
		}
	],
	[
		'mi',
		{
			symbol: 'mi',
			baseSymbol: 'm',
			coefficient: 1609.344,
			dimension: 'length',
			name: 'mile'
		}
	],
	// Mass (avoirdupois)
	[
		'oz',
		{
			symbol: 'oz',
			baseSymbol: 'g',
			coefficient: 28.349523125,
			dimension: 'mass',
			name: 'ounce'
		}
	],
	[
		'lb',
		{
			symbol: 'lb',
			baseSymbol: 'g',
			coefficient: 453.59237,
			dimension: 'mass',
			name: 'pound'
		}
	],
	// Volume (US)
	[
		'gal',
		{
			symbol: 'gal',
			baseSymbol: 'm',
			components: new Map([['m', 3]]),
			coefficient: 0.003785411784,
			dimension: 'volume',
			name: 'gallon (US)'
		}
	],
	[
		'qt',
		{
			symbol: 'qt',
			baseSymbol: 'm',
			components: new Map([['m', 3]]),
			coefficient: 0.000946352946,
			dimension: 'volume',
			name: 'quart (US)'
		}
	],
	[
		'pt',
		{
			symbol: 'pt',
			baseSymbol: 'm',
			components: new Map([['m', 3]]),
			coefficient: 0.000473176473,
			dimension: 'volume',
			name: 'pint (US)'
		}
	],
	[
		'floz',
		{
			symbol: 'floz',
			baseSymbol: 'm',
			components: new Map([['m', 3]]),
			coefficient: 2.95735295625e-5,
			dimension: 'volume',
			name: 'fluid ounce (US)'
		}
	],

	// =========== AREA UNITS ===========
	// Areas use the new `components` field (Map([['m', 2]])) introduced for
	// named SI derived units. No SI prefixes accepted (would be redundant —
	// hectare is already hecto-are).
	//
	// **Note on dimensional signature**: `getDimensionalSignature(unit('ha'))`
	// returns `{ length: 2 }`, not `{ area: 1 }`. This diverges from how
	// `'volume'` is treated (litre is a BASE_UNITS entry with dimension 'volume',
	// giving `{ volume: 1 }`). Here `'area'` is **catalog metadata only**:
	// `unitsAreCompatible` works correctly because it compares components maps
	// directly. Any future code that branches on the dimension signature for
	// area must rely on `{ length: 2 }` rather than `{ area: 1 }`.
	[
		'a',
		{
			symbol: 'a',
			baseSymbol: 'm',
			components: new Map([['m', 2]]),
			coefficient: 100,
			dimension: 'area',
			name: 'are'
		}
	],
	[
		'ha',
		{
			symbol: 'ha',
			baseSymbol: 'm',
			components: new Map([['m', 2]]),
			coefficient: 10000,
			dimension: 'area',
			name: 'hectare'
		}
	],
	[
		'acre',
		{
			symbol: 'acre',
			baseSymbol: 'm',
			components: new Map([['m', 2]]),
			coefficient: 4046.8564224,
			dimension: 'area',
			name: 'acre'
		}
	],

	// =========== TEMPERATURE UNITS (AFFINE) ===========
	// Celsius and Fahrenheit use affine (offset-based) conversions to Kelvin.
	// Conversion formula (in conversion.ts/convertAffine):
	//   value_in_base = (value + offset) * coefficient
	// Composition with any other unit raises AFFINE_COMPOSITION_FORBIDDEN.
	[
		'°C',
		{
			symbol: '°C',
			baseSymbol: 'K',
			coefficient: 1,
			offset: 273.15,
			dimension: 'temperature',
			name: 'celsius'
		}
	],
	[
		'°F',
		{
			symbol: '°F',
			baseSymbol: 'K',
			coefficient: 5 / 9,
			// 5/9 n'a pas d'écriture décimale finie : le rationnel exact prime.
			exact: { n: 5, d: 9 },
			offset: 459.67,
			dimension: 'temperature',
			name: 'fahrenheit'
		}
	],

	// =========== ANGLE UNITS ===========
	[
		'°',
		{
			symbol: '°',
			baseSymbol: 'rad',
			coefficient: Math.PI / 180,
			// π/180, π porté en facteur symbolique : 180[°] ≡ π rad.
			exact: { n: 1, d: 180, piPower: 1 },
			dimension: 'angle',
			name: 'degré'
		}
	],
	[
		'deg',
		{
			symbol: 'deg',
			baseSymbol: 'rad',
			coefficient: Math.PI / 180,
			// π/180, π porté en facteur symbolique : 180[deg] ≡ π rad.
			exact: { n: 1, d: 180, piPower: 1 },
			dimension: 'angle',
			name: 'degré'
		}
	],

	// =========== CURRENCY UNITS ===========
	[
		'€',
		{
			symbol: '€',
			baseSymbol: '€',
			coefficient: 1,
			dimension: 'currency',
			name: 'euro'
		}
	],
	[
		'$',
		{
			symbol: '$',
			baseSymbol: '$',
			coefficient: 1,
			dimension: 'currency',
			name: 'dollar'
		}
	],
	// =========== INFORMATION (2026-10-13) ===========
	// Nommées une à une, sans préfixe SI générique : `mo` (milli-octet) n'existe
	// pas. Multiples décimaux (ko = 1 000 o) et binaires (Kio = 1 024 o) ; le bit
	// vaut 1/8 d'octet.
	[
		'o',
		{
			symbol: 'o',
			baseSymbol: 'o',
			coefficient: 1,
			dimension: 'information',
			name: 'octet'
		}
	],
	[
		'ko',
		{
			symbol: 'ko',
			baseSymbol: 'o',
			coefficient: 1000,
			dimension: 'information',
			name: 'kilooctet'
		}
	],
	[
		'Mo',
		{
			symbol: 'Mo',
			baseSymbol: 'o',
			coefficient: 1000000,
			dimension: 'information',
			name: 'mégaoctet'
		}
	],
	[
		'Go',
		{
			symbol: 'Go',
			baseSymbol: 'o',
			coefficient: 1000000000,
			dimension: 'information',
			name: 'gigaoctet'
		}
	],
	[
		'To',
		{
			symbol: 'To',
			baseSymbol: 'o',
			coefficient: 1000000000000,
			dimension: 'information',
			name: 'téraoctet'
		}
	],
	[
		'Kio',
		{
			symbol: 'Kio',
			baseSymbol: 'o',
			coefficient: 1024,
			dimension: 'information',
			name: 'kibioctet'
		}
	],
	[
		'Mio',
		{
			symbol: 'Mio',
			baseSymbol: 'o',
			coefficient: 1024 ** 2,
			dimension: 'information',
			name: 'mébioctet'
		}
	],
	[
		'Gio',
		{
			symbol: 'Gio',
			baseSymbol: 'o',
			coefficient: 1024 ** 3,
			dimension: 'information',
			name: 'gibioctet'
		}
	],
	[
		'Tio',
		{
			symbol: 'Tio',
			baseSymbol: 'o',
			coefficient: 1024 ** 4,
			dimension: 'information',
			name: 'tébioctet'
		}
	],
	[
		'bit',
		{
			symbol: 'bit',
			baseSymbol: 'o',
			coefficient: 1 / 8,
			dimension: 'information',
			name: 'bit'
		}
	],
	[
		'kbit',
		{
			symbol: 'kbit',
			baseSymbol: 'o',
			coefficient: 1e3 / 8,
			dimension: 'information',
			name: 'kilobit'
		}
	],
	[
		'Mbit',
		{
			symbol: 'Mbit',
			baseSymbol: 'o',
			coefficient: 1e6 / 8,
			dimension: 'information',
			name: 'mégabit'
		}
	],
	[
		'Gbit',
		{
			symbol: 'Gbit',
			baseSymbol: 'o',
			coefficient: 1e9 / 8,
			dimension: 'information',
			name: 'gigabit'
		}
	]
]);

// =============================================================================
// DERIVED SI UNITS (named units composed of base units)
// =============================================================================

/**
 * Named SI derived units (Newton, Joule, Watt, Pascal, etc.).
 *
 * Each entry stores the **full SI base signature** in `components` (e.g., for
 * Newton: `g·m·s⁻²`) and a `coefficient` that scales to base SI. Note that the
 * project uses `g` (gram) as the mass base — therefore a Newton's coefficient
 * is `1000`, since `1 N = 1 kg·m·s⁻² = 1000 g·m·s⁻²`. Conversely, a Farad's
 * coefficient is `0.001` because it contains `kg⁻¹`.
 *
 * Unlike `SPECIAL_UNITS`, derived units **accept SI prefixes** (`kN`, `mJ`,
 * `μF`, `MΩ`, `kHz`, `kPa`, `mW`, etc.) — `resolveUnit` handles this.
 *
 * @example
 * DERIVED_UNITS.get('N')
 * // {
 * //   symbol: 'N',
 * //   baseSymbol: 'g',                                  // primary representative (display fallback)
 * //   components: Map([['g',1],['m',1],['s',-2]]),      // full SI signature
 * //   coefficient: 1000,                                // 1 N = 1000 g·m·s⁻²
 * //   dimension: 'force',
 * //   name: 'newton'
 * // }
 */
export const DERIVED_UNITS: ReadonlyMap<string, BaseUnitDef> = new Map([
	[
		'Hz',
		{
			symbol: 'Hz',
			baseSymbol: 's',
			components: new Map([['s', -1]]),
			coefficient: 1,
			dimension: 'frequency',
			name: 'hertz'
		}
	],
	[
		'N',
		{
			symbol: 'N',
			baseSymbol: 'g',
			components: new Map([
				['g', 1],
				['m', 1],
				['s', -2]
			]),
			coefficient: 1000,
			dimension: 'force',
			name: 'newton'
		}
	],
	[
		'Pa',
		{
			symbol: 'Pa',
			baseSymbol: 'g',
			components: new Map([
				['g', 1],
				['m', -1],
				['s', -2]
			]),
			coefficient: 1000,
			dimension: 'pressure',
			name: 'pascal'
		}
	],
	[
		'J',
		{
			symbol: 'J',
			baseSymbol: 'g',
			components: new Map([
				['g', 1],
				['m', 2],
				['s', -2]
			]),
			coefficient: 1000,
			dimension: 'energy',
			name: 'joule'
		}
	],
	[
		'W',
		{
			symbol: 'W',
			baseSymbol: 'g',
			components: new Map([
				['g', 1],
				['m', 2],
				['s', -3]
			]),
			coefficient: 1000,
			dimension: 'power',
			name: 'watt'
		}
	],
	[
		'C',
		{
			symbol: 'C',
			baseSymbol: 'A',
			components: new Map([
				['A', 1],
				['s', 1]
			]),
			coefficient: 1,
			dimension: 'electric_charge',
			name: 'coulomb'
		}
	],
	[
		'V',
		{
			symbol: 'V',
			baseSymbol: 'g',
			components: new Map([
				['g', 1],
				['m', 2],
				['s', -3],
				['A', -1]
			]),
			coefficient: 1000,
			dimension: 'electric_potential',
			name: 'volt'
		}
	],
	[
		'Ω',
		{
			symbol: 'Ω',
			baseSymbol: 'g',
			components: new Map([
				['g', 1],
				['m', 2],
				['s', -3],
				['A', -2]
			]),
			coefficient: 1000,
			dimension: 'electric_resistance',
			name: 'ohm'
		}
	],
	[
		'F',
		{
			symbol: 'F',
			baseSymbol: 'g',
			components: new Map([
				['g', -1],
				['m', -2],
				['s', 4],
				['A', 2]
			]),
			coefficient: 0.001,
			dimension: 'electric_capacitance',
			name: 'farad'
		}
	],

	// ⚠️ ORDRE SIGNIFICATIF — `recognizeDerivedUnit` (units/conversion.ts) rend la
	// PREMIÈRE entrée dont les composants correspondent. Le wattheure a les mêmes
	// composants que le joule : placé plus haut, il lui volerait la reconnaissance
	// et « 2 N × 3 m » rendrait 6 Wh au lieu de 6 J. Les entrées ajoutées après
	// coup vont donc ici, en fin de liste.
	// Le litre est un VOLUME, donc un `m^3` déguisé : il doit porter les mêmes
	// composants qu'un cube de longueur, sans quoi `L` et `dm^3` ont des
	// signatures dimensionnelles incomparables et toute conversion entre les deux
	// rend `null`. Même patron que l'are et l'hectare, qui valent `{ m: 2 }`.
	// Déclaré ici plutôt que dans BASE_UNITS pour garder les préfixes SI
	// (mL, cL, dL, kL passent par « préfixe × unité dérivée »).
	[
		'L',
		{
			symbol: 'L',
			baseSymbol: 'm',
			components: new Map([['m', 3]]),
			coefficient: 0.001,
			dimension: 'volume',
			name: 'litre'
		}
	],
	// Wattheure : `kWh` ne se lisait pas, la résolution essayant « préfixe +
	// unité » et `Wh` n'existant pas. 1 Wh = 3600 J, et J vaut 1000 g.m^2.s^-2.
	[
		'Wh',
		{
			symbol: 'Wh',
			baseSymbol: 'g',
			components: new Map([
				['g', 1],
				['m', 2],
				['s', -2]
			]),
			coefficient: 3.6e6,
			dimension: 'energy',
			name: 'wattheure'
		}
	]
]);

// =============================================================================
// UNIT ALIASES
// =============================================================================

/**
 * Alternative symbols and names for units
 *
 * Maps commonly used alternative notations to their canonical symbols.
 * This allows flexible user input while normalizing internally.
 *
 * Examples:
 * - 'euro' -> '€' (full name to symbol)
 * - 'l' -> 'L' (lowercase to uppercase liter)
 * - 'minute' -> 'min' (full name)
 * - 'metre' -> 'm' (French full name to symbol)
 *
 * Order in Map: longer aliases first to prevent partial matches
 * This ensures 'minute' is matched before 'min'.
 *
 * @example
 * UNIT_ALIASES.get('euro')   // '€'
 * UNIT_ALIASES.get('l')      // 'L'
 * UNIT_ALIASES.get('minute') // 'min'
 */
export const UNIT_ALIASES: ReadonlyMap<string, string> = new Map([
	// Currency
	['euro', '€'],
	['euros', '€'],
	['EUR', '€'],
	['dollar', '$'],

	// Information
	['octet', 'o'],
	['octets', 'o'],
	['bits', 'bit'],
	// « Ko », l'écriture courante des élèves (décision de David, 2026-10-18)
	['Ko', 'ko'],

	// Volume
	['litre', 'L'],
	['litres', 'L'],
	['l', 'L'],

	// Time (full names and plurals)
	['minute', 'min'],
	['mins', 'min'],
	['heure', 'h'],
	['heures', 'h'],
	['jour', 'j'],
	['jours', 'j'],
	['semaines', 'semaine'],
	['ans', 'an'],
	// Écritures du pluriel affiché (outil 110) : elles doivent se relire
	['minutes', 'min'],
	['secondes', 's'],

	// Base units (French names)
	['metre', 'm'],
	['gramme', 'g'],
	['seconde', 's'],

	// Imperial (French aliases)
	['pouce', 'in'],
	['pied', 'ft'],
	['livre', 'lb'],

	// Area (French aliases + plurals)
	['are', 'a'],
	['ares', 'a'],
	['hectare', 'ha'],
	['hectares', 'ha'],
	['acres', 'acre'],

	// Angle
	['degré', 'deg'],
	['degres', '°'],
	['degree', 'deg'],
	['degrees', '°'],

	// Micro (ASCII alternative)
	['u', 'μ'],

	// Other
	['ohm', 'Ω']
]);

// =============================================================================
// UNIT RESOLUTION
// =============================================================================

/**
 * Resolve a unit symbol to its full definition
 *
 * Attempts to recognize a unit symbol by checking in the following order:
 * 1. SPECIAL_UNITS (non-SI units, priority handling)
 * 2. UNIT_ALIASES (alternative spellings and full names)
 * 3. SI prefix combinations (longest prefix first to avoid ambiguity)
 *    - Checks SI_PREFIXES × BASE_UNITS combinations
 * 4. BASE_UNITS (without prefix)
 *
 * The function uses longest-prefix matching for prefixed units to handle
 * ambiguous cases (e.g., 'μm' should be micro-meter, not mu-meter-meter).
 *
 * @param symbol - The unit symbol to resolve
 * @returns The full BaseUnitDef if recognized, null if unknown
 *
 * @example Recognizing base units
 * resolveUnit('m')  // { symbol: 'm', baseSymbol: 'm', coefficient: 1, ... }
 * resolveUnit('s')  // { symbol: 's', baseSymbol: 's', coefficient: 1, ... }
 *
 * @example Recognizing prefixed units
 * resolveUnit('km')  // { symbol: 'km', baseSymbol: 'm', coefficient: 1000, ... }
 * resolveUnit('mg')  // { symbol: 'mg', baseSymbol: 'g', coefficient: 0.001, ... }
 * resolveUnit('μm')  // { symbol: 'μm', baseSymbol: 'm', coefficient: 1e-6, ... }
 *
 * @example Recognizing special units
 * resolveUnit('h')   // { symbol: 'h', baseSymbol: 's', coefficient: 3600, ... }
 * resolveUnit('min') // { symbol: 'min', baseSymbol: 's', coefficient: 60, ... }
 *
 * @example Recognizing aliases
 * resolveUnit('l')     // Resolves 'L' -> { symbol: 'L', baseSymbol: 'm', ... }
 * resolveUnit('euro')  // Resolves '€' -> { symbol: '€', baseSymbol: '€', ... }
 *
 * @example Unknown units
 * resolveUnit('xyz')  // null
 * resolveUnit('foo')  // null
 */
export function resolveUnit(symbol: string): BaseUnitDef | null {
	// Step 1: Check SPECIAL_UNITS (priority)
	if (SPECIAL_UNITS.has(symbol)) {
		return SPECIAL_UNITS.get(symbol)!;
	}

	// Step 2: Resolve UNIT_ALIASES (iterative with cycle detection)
	let normalizedSymbol = symbol;
	const visited = new Set<string>();

	while (UNIT_ALIASES.has(normalizedSymbol)) {
		if (visited.has(normalizedSymbol)) {
			// Circular alias detected - return null to prevent infinite loop
			return null;
		}
		visited.add(normalizedSymbol);
		normalizedSymbol = UNIT_ALIASES.get(normalizedSymbol)!;
	}

	// After alias resolution, check SPECIAL_UNITS again (alias might resolve to special unit)
	if (visited.size > 0 && SPECIAL_UNITS.has(normalizedSymbol)) {
		return SPECIAL_UNITS.get(normalizedSymbol)!;
	}

	// Step 3: Try SI prefix combinations (longest prefix first)
	// SI_PREFIXES is already ordered with longest prefixes first
	const prefixEntries = Array.from(SI_PREFIXES.entries());
	for (let i = 0; i < prefixEntries.length; i++) {
		const [prefix, factor] = prefixEntries[i];
		// Skip empty prefix for now (handle at the end)
		if (prefix === '') continue;

		// Try to match: prefix + base unit
		if (normalizedSymbol.startsWith(prefix)) {
			const baseSymbol = normalizedSymbol.slice(prefix.length);

			// Check if the remainder is a base unit
			const baseUnit = BASE_UNITS.get(baseSymbol);
			if (baseUnit) {
				return {
					symbol: normalizedSymbol,
					baseSymbol,
					coefficient: factor,
					dimension: baseUnit.dimension,
					name: `${prefix}${baseUnit.name}`
				};
			}

			// Or a named SI derived unit (Hz, N, J, ...)
			const derivedUnit = DERIVED_UNITS.get(baseSymbol);
			if (derivedUnit) {
				return {
					symbol: normalizedSymbol,
					baseSymbol: derivedUnit.baseSymbol,
					components: derivedUnit.components,
					coefficient: factor * derivedUnit.coefficient,
					dimension: derivedUnit.dimension,
					name: `${prefix}${derivedUnit.name ?? derivedUnit.symbol}`
				};
			}
		}
	}

	// Step 4: Check BASE_UNITS (without prefix)
	if (BASE_UNITS.has(normalizedSymbol)) {
		const baseUnit = BASE_UNITS.get(normalizedSymbol)!;
		return {
			symbol: normalizedSymbol,
			baseSymbol: normalizedSymbol,
			coefficient: 1,
			dimension: baseUnit.dimension,
			name: baseUnit.name
		};
	}

	// Step 5: Check DERIVED_UNITS (without prefix)
	if (DERIVED_UNITS.has(normalizedSymbol)) {
		return DERIVED_UNITS.get(normalizedSymbol)!;
	}

	// Not recognized
	return null;
}

// =============================================================================
// UNIT FAMILIES (for 'best' conversion mode)
// =============================================================================

/**
 * Unit families for the 'best' unit selection algorithm.
 *
 * Maps base SI symbols to ordered arrays of compatible unit symbols.
 * Units are ordered from largest to smallest coefficient for efficient
 * selection of the most readable unit for a given value.
 *
 * The algorithm will choose the first unit that puts the value
 * in the "readable" range (0.1 to 1000).
 *
 * @example
 * // For length:
 * UNIT_FAMILIES['m'] = ['km', 'm', 'dm', 'cm', 'mm', 'μm', 'nm']
 *
 * // 5000 m -> 5 km (first unit that fits in 0.1-1000)
 * // 0.005 m -> 5 mm
 */
export const UNIT_FAMILIES: Readonly<Record<string, readonly string[]>> = {
	// Length (meter-based)
	m: ['km', 'hm', 'dam', 'm', 'dm', 'cm', 'mm', 'μm', 'nm'],

	// Mass (gram-based)
	g: ['t', 'q', 'kg', 'hg', 'dag', 'g', 'dg', 'cg', 'mg', 'μg'],

	// Time (second-based)
	s: ['an', 'mois', 'semaine', 'j', 'h', 'min', 's', 'ms', 'μs', 'ns'],

	// Volume (liter-based)
	L: ['kL', 'hL', 'daL', 'L', 'dL', 'cL', 'mL', 'μL'],

	// Angle (radian-based)
	rad: ['rad', '°'],

	// Electric current (ampere-based)
	A: ['kA', 'A', 'mA', 'μA', 'nA'],

	// Amount of substance (mole-based)
	mol: ['mol', 'mmol', 'μmol', 'nmol'],

	// Temperature (kelvin - no common alternatives in SI)
	K: ['K'],

	// Luminous intensity (candela - no common alternatives)
	cd: ['cd'],

	// Information (octet-based) : les multiples décimaux, ceux qu'affichent les appareils
	o: ['To', 'Go', 'Mo', 'ko', 'o'],

	// Currency
	'€': ['€'],
	$: ['$']
	// TODO: add an area family (e.g., m², a, ha, km², acre) when 'best' mode
	// supports composite-signature lookup. Currently area units fall back to
	// `getUnitFamily('m') = ['km', ..., 'nm']` which is length, not m².
} as const;

/**
 * Get the unit family for a given base symbol.
 *
 * Returns all compatible units ordered from largest to smallest coefficient.
 * If no family is found, returns an array with just the base symbol.
 *
 * @param baseSymbol - The SI base symbol (e.g., 'm', 'g', 's')
 * @returns Array of compatible unit symbols, largest to smallest
 *
 * @example
 * getUnitFamily('m')  // ['km', 'hm', 'dam', 'm', 'dm', 'cm', 'mm', 'μm', 'nm']
 * getUnitFamily('g')  // ['t', 'q', 'kg', 'hg', 'dag', 'g', 'dg', 'cg', 'mg', 'μg']
 * getUnitFamily('A')  // ['kA', 'A', 'mA', 'μA', 'nA']
 * getUnitFamily('xyz')  // ['xyz'] (unknown unit, returns just the symbol)
 */
export function getUnitFamily(baseSymbol: string): readonly string[] {
	return UNIT_FAMILIES[baseSymbol] ?? [baseSymbol];
}

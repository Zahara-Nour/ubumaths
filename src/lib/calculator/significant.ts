/**
 * La valeur approchée que montre la calculatrice (décisions 14 et 23 du
 * chantier calculatrice) : 7 chiffres significatifs, notation scientifique à
 * partir de 10¹⁰ et sous 10⁻⁴, virgule décimale.
 *
 * Elle se lit sur la pleine précision du registre (`fullDecimal`, K0), dont
 * chaque chiffre est juste : on arrondit des chiffres, sans repasser par un
 * flottant (D1 : la calculatrice ne calcule rien elle-même).
 *
 * @module calculator/significant
 */

// Types

export interface Significant {
	/** En LaTeX, virgule `{,}` : `5{,}830952`, `2{,}5 \times 10^{-5}`. */
	readonly latex: string;
	/** `true` : aucun chiffre non nul n'est tombé, la valeur montrée est la valeur exacte. */
	readonly exact: boolean;
}

// Constantes

export const SIGNIFICANT_DIGITS = 7;

/** `-5{,}83095189484530`, `1{,}84 \times 10^{19}`, avec une unité `~\unit{km}` éventuelle. */
const FULL_DECIMAL =
	/^(-?)(\d+)(?:\{,\}(\d+))?(?: \\times 10\^\{?(-?\d+)\}?)?((?:~\\unit\{[^{}]*\})?)$/;

/** Bornes de la notation scientifique (décision 23) : ≥ 10¹⁰ ou < 10⁻⁴. */
const LARGE_EXPONENT = 10;
const SMALL_EXPONENT = -4;

// Fonctions

/**
 * Les chiffres arrondis au plus proche, `count` au plus. Rend les chiffres et
 * le décalage de l'exposant (une retenue qui sort : 9,99 → 10,0).
 */
function rounded(
	digits: string,
	count: number
): { digits: string; carry: boolean; dropped: boolean } {
	if (digits.length <= count) return { digits, carry: false, dropped: false };
	const kept = digits.slice(0, count).split('').map(Number);
	const rest = digits.slice(count);
	const dropped = /[1-9]/.test(rest);
	if (Number(rest[0]) >= 5) {
		let i = kept.length - 1;
		while (i >= 0 && kept[i] === 9) {
			kept[i] = 0;
			i--;
		}
		if (i < 0) return { digits: ['1', ...kept.slice(0, count - 1)].join(''), carry: true, dropped };
		kept[i]++;
	}
	return { digits: kept.join(''), carry: false, dropped };
}

/** `d{,}ddd`, les zéros de fin ôtés seulement pour une valeur exacte. */
function withComma(integer: string, fraction: string, trimZeros: boolean): string {
	const shown = trimZeros ? fraction.replace(/0+$/, '') : fraction;
	return shown === '' ? integer : `${integer}{,}${shown}`;
}

/**
 * La valeur approchée à 7 chiffres significatifs d'un `fullDecimal` du
 * registre (`exact` : son `fullDecimalExact`), ou `null` pour une écriture
 * inattendue.
 *
 * @example
 * significant('5{,}83095189484530', false) // { latex: '5{,}830952', exact: false }
 * significant('0{,}000025', true)          // { latex: '2{,}5 \\times 10^{-5}', exact: true }
 */
export function significant(fullDecimal: string, exact: boolean): Significant | null {
	const match = FULL_DECIMAL.exec(fullDecimal.trim());
	if (match === null) return null;
	const [, sign, integer, fraction = '', power = '0', unit] = match;

	// Les chiffres significatifs et l'exposant du premier : valeur = 0,d₁d₂… × 10^(point)
	const all = `${integer}${fraction}`;
	const leading = all.search(/[1-9]/);
	if (leading === -1) return { latex: `0${unit}`, exact };
	const digits = all.slice(leading);
	let point = integer.length - leading + Number(power);

	const round = rounded(digits, SIGNIFICANT_DIGITS);
	if (round.carry) point++;
	const isExact = exact && !round.dropped;
	// Un arrondi garde ses 7 chiffres (`53{,}13010`) ; une valeur exacte, les siens seulement
	const shown = isExact ? round.digits.replace(/0+$/, '') || '0' : round.digits;

	const exponent = point - 1;
	if (exponent >= LARGE_EXPONENT || exponent < SMALL_EXPONENT) {
		const mantissa = withComma(shown[0], shown.slice(1), isExact);
		return { latex: `${sign}${mantissa} \\times 10^{${exponent}}${unit}`, exact: isExact };
	}
	let written: string;
	if (point <= 0) {
		written = withComma('0', `${'0'.repeat(-point)}${shown}`, isExact);
	} else if (point >= shown.length) {
		written = `${shown}${'0'.repeat(point - shown.length)}`;
	} else {
		written = withComma(shown.slice(0, point), shown.slice(point), isExact);
	}
	return { latex: `${sign}${written}${unit}`, exact: isExact };
}

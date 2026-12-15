/**
 * Les grandeurs rangées du registre (`AnswerQuantity`), écrites par la
 * calculatrice : 7 chiffres significatifs, `=` quand la valeur tombe juste,
 * `≈` sinon (Q-K11-1 (a) pour Statistiques, Q-K12-1 (a) pour les lois).
 *
 * La valeur pleine vient de la fraction du registre (`fraction`), dont on écrit
 * les chiffres sans flottant ; à défaut (écart type d'une variance non carrée,
 * loi aux fractions géantes), du flottant, toujours `≈`. Sorti de
 * `statistiques.ts` à K12a pour servir aussi Calculs et Probabilités.
 *
 * @module calculator/quantities
 */

import type { AnswerQuantity } from '#lib/mathAST/cli/web/types.ts';
import { significant } from './significant';

// Types

/** Une valeur montrée : `=` ou `≈`, puis la décimale (LaTeX, virgule `{,}`). */
export interface ShownValue {
	readonly relation: '=' | '≈';
	readonly latex: string;
}

// Constantes

/** Les chiffres écrits après la virgule d'une fraction : bien plus que les 7 montrés. */
const FRACTION_DIGITS = 40;

const FRACTION = /^(-?\d+)(?:\/(\d+))?$/;

const SUPERSCRIPTS: Readonly<Record<string, string>> = {
	'-': '⁻',
	'0': '⁰',
	'1': '¹',
	'2': '²',
	'3': '³',
	'4': '⁴',
	'5': '⁵',
	'6': '⁶',
	'7': '⁷',
	'8': '⁸',
	'9': '⁹'
};

// Fonctions

/**
 * Les chiffres d'une fraction du registre (`83/7`), multipliée par `scale`
 * (100 pour un pourcentage), écrits comme un `fullDecimal` : `11{,}857142…`.
 * Une division posée : aucun flottant, aucun chiffre faux. `exact` : la
 * division s'est arrêtée.
 */
export function fractionDecimal(
	fraction: string,
	scale: bigint
): { full: string; exact: boolean } | null {
	const match = FRACTION.exec(fraction.trim());
	if (match === null) return null;
	const numerator = BigInt(match[1]) * scale;
	const denominator = BigInt(match[2] ?? '1');
	if (denominator === 0n) return null;
	const negative = numerator < 0n;
	const absolute = negative ? -numerator : numerator;
	const integer = absolute / denominator;
	let rest = absolute % denominator;
	let digits = '';
	while (rest !== 0n && digits.length < FRACTION_DIGITS) {
		rest *= 10n;
		digits += String(rest / denominator);
		rest %= denominator;
	}
	const sign = negative ? '-' : '';
	const full = digits === '' ? `${sign}${integer}` : `${sign}${integer}{,}${digits}`;
	return { full, exact: rest === 0n };
}

/** Un flottant écrit comme un `fullDecimal` : `1{,}80701580581050`, `2{,}5 \times 10^{-7}`. */
function floatDecimal(value: number): string {
	const [mantissa, exponent] = value.toPrecision(15).split('e');
	const written = mantissa.replace('.', '{,}');
	return exponent === undefined ? written : `${written} \\times 10^{${Number(exponent)}}`;
}

/**
 * La valeur montrée d'une grandeur ; `scale` : 100 pour une fréquence en %.
 * Une fraction dont les 40 chiffres sont des zéros (10⁻⁵⁰) passe par le flottant.
 */
export function shownQuantity(quantity: AnswerQuantity, scale = 1): ShownValue {
	const decimal =
		quantity.fraction === undefined ? null : fractionDecimal(quantity.fraction, BigInt(scale));
	const fromFraction =
		decimal !== null && (decimal.exact || /[1-9]/.test(decimal.full)) ? decimal : null;
	const rounded =
		fromFraction === null
			? significant(floatDecimal(quantity.value * scale), false)
			: significant(fromFraction.full, fromFraction.exact);
	// Une écriture inattendue : le texte du registre, arrondi
	if (rounded === null) return { relation: '≈', latex: quantity.text.replace(',', '{,}') };
	return { relation: rounded.exact ? '=' : '≈', latex: rounded.latex };
}

/** Une décimale LaTeX en texte (`0{,}3333333` → `0,3333333`, `5{,}9049 \times 10^{-6}` → `5,9049 × 10^-6`). */
export function plainDecimal(latex: string): string {
	return latex.replace(/\{,\}/g, ',').replace(/ \\times 10\^\{(-?\d+)\}/, ' × 10^$1');
}

/** Les chiffres d'un exposant, en exposant (`10^-6` → `10⁻⁶`) : la ligne est du texte. */
function withSuperscript(text: string): string {
	return text.replace(/\^(-?\d+)/, (_, power: string) =>
		[...power].map((char) => SUPERSCRIPTS[char] ?? char).join('')
	);
}

/**
 * Les lignes d'une loi du registre (`P(X ⩽ 4) ≈ 0,850`, `σ(X) ≈ 1,45`,
 * `… : k = 5 (P(X ⩽ 5) ≈ 0,953)`), chaque valeur arrondie par le dessin
 * réécrite à 7 chiffres d'après sa grandeur (Q-K12-1 (a)) :
 * `P(X ⩽ 4) ≈ 0,8497317`, `P(X = 10) = 5,9049 × 10⁻⁶`. Le reste de la ligne,
 * mot pour mot ; une grandeur exacte (`E(X) = 3`) ne bouge pas.
 */
export function dressLawLines(output: string, quantities: readonly AnswerQuantity[]): string {
	let dressed = output;
	// Les grandeurs suivent l'ordre des lignes : chacune se cherche après la précédente
	let cursor = 0;
	for (const quantity of quantities) {
		// Une grandeur exacte ne bouge pas, et ne déplace pas la recherche : l'étiquette
		// `a` de l'intervalle se trouverait sur la ligne d'après (revue de K12a)
		if (quantity.exact) continue;
		const at = dressed.indexOf(quantity.label, cursor);
		if (at === -1) continue;
		cursor = at + quantity.label.length;
		const shown = shownQuantity(quantity);
		const rounded = `≈ ${quantity.text}`;
		// La valeur arrondie qui suit l'étiquette, sur sa ligne
		const lineEnd = dressed.indexOf('\n', at);
		const where = dressed.slice(at, lineEnd === -1 ? dressed.length : lineEnd).indexOf(rounded);
		if (where === -1) continue;
		const start = at + where;
		const written = `${shown.relation} ${withSuperscript(plainDecimal(shown.latex))}`;
		dressed = `${dressed.slice(0, start)}${written}${dressed.slice(start + rounded.length)}`;
		cursor = start + written.length;
	}
	return dressed;
}

/**
 * Une probabilité sans déclarer X (outil 118, David, 2026-12-07) :
 * `binomiale(10 ; 0,5 ; 3)` = P(X = 3), `binomialecumul(10 ; 0,5 ; 3)` = P(X ⩽ 3),
 * et de même `géométrique(0,2 ; 3)`, `géométriquecumul(0,2 ; 3)` (Q118-5).
 *
 * Chaque appel devient sa valeur dans la ligne, entre parenthèses : la ligne se
 * calcule ensuite comme tout calcul (Q118-1 : le nombre seul ; Q118-4 :
 * `1 − binomialecumul(…)`). La valeur vient du même bloc ```loi que `P(X ⩽ 3)`
 * (`lawEvent`) : mêmes valeurs, mêmes refus de n et p, un k impossible donne
 * 0 ou 1 comme `P(X = 11)` (Q118-2).
 *
 * @module mathAST/cli/core/law-calls
 */

import { lawEvent } from './law-commands';

// =============================================================================
// Types
// =============================================================================

/** La ligne, appels remplacés par leur valeur, ou le refus du premier appel mal écrit */
export type LawCallsResult =
	{ readonly ok: true; readonly text: string } | { readonly ok: false; readonly message: string };

type CallFamily = {
	/** Le mot tel qu'on l'écrit dans les messages */
	readonly word: string;
	/** La tête du bloc ```loi, d'après les paramètres */
	readonly head: (parameters: readonly string[]) => string;
	/** La loi dans l'écriture du cours, pour le refus de k manquant */
	readonly declared: (parameters: readonly string[]) => string;
	/** Le nombre de paramètres de la loi (k vient après) */
	readonly arity: number;
	/** L'exemple de paramètres, pour l'écriture attendue */
	readonly example: string;
	/** La forme des paramètres, pour l'écriture attendue */
	readonly shape: string;
};

// =============================================================================
// Constantes
// =============================================================================

const BINOMIAL: CallFamily = {
	word: 'binomiale',
	head: ([n, p]) => `X ~ B(${n} ; ${p})`,
	declared: ([n, p]) => `X ~ B(${n} ; ${p})`,
	arity: 2,
	example: '10 ; 0,5',
	shape: 'n ; p'
};

const GEOMETRIC: CallFamily = {
	word: 'géométrique',
	head: ([p]) => `X ~ G(${p})`,
	declared: ([p]) => `X ~ G(${p})`,
	arity: 1,
	example: '0,2',
	shape: 'p'
};

/** Les mots, le plus long d'abord : `binomialecumul` avant `binomiale` */
const CALL_WORDS: Readonly<Record<string, { family: CallFamily; cumulative: boolean }>> = {
	binomialecumul: { family: BINOMIAL, cumulative: true },
	binomiale: { family: BINOMIAL, cumulative: false },
	géométriquecumul: { family: GEOMETRIC, cumulative: true },
	geometriquecumul: { family: GEOMETRIC, cumulative: true },
	géométrique: { family: GEOMETRIC, cumulative: false },
	geometrique: { family: GEOMETRIC, cumulative: false }
};

/**
 * Un appel : le mot, puis sa parenthèse. Pas de lettre devant ; un point
 * seulement en tête de ligne (`.binomiale (10;0,5;3)`, le champ qui a fini le
 * mot, V233). Groupe 1 : le point ; groupe 2 : le mot.
 */
const CALL =
	/(?<![\p{L}_.])(\.?)(binomialecumul|binomiale|géométriquecumul|geometriquecumul|géométrique|geometrique)\s*\(/gu;

/** `X ~ binomiale(10 ; 0,5)`, `X suit binomiale(…)` : une loi déclarée (outil 117), pas un appel */
const DECLARATION_BEFORE = /(?:~|\\sim|\bsuit)\s*$/;

/** Un nombre tapé : `10`, `0,5`, `-1`, `1/3`, `(1/3)` (le champ écrit `\frac` ainsi) */
const NUMBER = /^[-−]?\d+(?:[.,]\d+)?(?:\/\d+)?$/;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Remplace chaque appel de loi de la ligne par sa valeur ; `null` si la ligne
 * n'en a aucun.
 */
export function lawCallsIn(
	line: string,
	isObjectName: (name: string) => boolean = () => false
): LawCallsResult | null {
	let text = '';
	let from = 0;
	let found = false;
	CALL.lastIndex = 0;
	for (let match = CALL.exec(line); match !== null; match = CALL.exec(line)) {
		const start = match.index;
		if (start < from) continue;
		// Le point d'une commande : seulement en tête de ligne
		if (match[1] === '.' && line.slice(0, start).trim() !== '') continue;
		if (DECLARATION_BEFORE.test(line.slice(0, start))) continue;
		const open = start + match[0].length - 1;
		const close = closingParenthesis(line, open);
		if (close === -1) continue;
		// `binomiale(x) = 2x` en tête de ligne : une définition, pas un appel
		if (line.slice(0, start).trim() === '' && /^\s*=/.test(line.slice(close + 1))) continue;
		// Une fonction `binomiale` de l'élève : la sienne (comme l'outil 117, revue)
		if (isObjectName(match[2])) continue;
		const call = CALL_WORDS[match[2]];
		const value = callValue(call.family, call.cumulative, line.slice(open + 1, close));
		if (!value.ok) return value;
		found = true;
		text += line.slice(from, start) + value.text;
		from = close + 1;
		CALL.lastIndex = from;
	}
	if (!found) return null;
	return { ok: true, text: text + line.slice(from) };
}

/** L'indice de la parenthèse qui ferme celle de `open`, ou -1 */
function closingParenthesis(line: string, open: number): number {
	let depth = 0;
	for (let index = open; index < line.length; index++) {
		if (line[index] === '(') depth++;
		else if (line[index] === ')') {
			depth--;
			if (depth === 0) return index;
		}
	}
	return -1;
}

/** La valeur d'un appel, entre parenthèses, d'après ce qu'il y a entre ses parenthèses */
function callValue(family: CallFamily, cumulative: boolean, inside: string): LawCallsResult {
	const name = `${family.word}${cumulative ? 'cumul' : ''}`;
	const event = cumulative ? 'P(X ⩽ 3)' : 'P(X = 3)';
	const parameters = inside.split(';').map(numberOf);
	const readable = parameters.every((parameter) => parameter !== null);
	if (readable && parameters.length === family.arity) {
		return {
			ok: false,
			message: `Il manque k : ${name}(${parameters.join(' ; ')} ; 3) donne ${event}. Pour poser la loi : ${family.declared(parameters)}.`
		};
	}
	if (!readable || parameters.length !== family.arity + 1) {
		return {
			ok: false,
			message: `Écris ${name}(${family.shape} ; k), par exemple ${name}(${family.example} ; 3) pour ${event}.`
		};
	}
	const lawParameters = parameters.slice(0, family.arity);
	const k = parameters[family.arity] as string;
	// Un k non entier (`2,5`, `1/3`) : P(X = k) = 0 et P(X ⩽ k) = P(X ⩽ ⌊k⌋), comme
	// `P(X = 2,5)` (Q118-2) ; la loi est lue quand même, pour refuser un n ou un p faux
	const whole = Number.isInteger(numericValue(k)) ? k : String(Math.floor(numericValue(k)));
	const result = lawEvent(
		() => family.head(lawParameters),
		`P(X ${cumulative ? '⩽' : '='} ${whole})`
	);
	if (!result.ok) return result;
	if (!cumulative && whole !== k) return { ok: true, text: '(0)' };
	if (result.value === undefined || result.value === null) {
		return { ok: false, message: `${name} : la probabilité ne se calcule pas.` };
	}
	return { ok: true, text: `(${valueText(result.value)})` };
}

/** La valeur d'un nombre tapé (`2,5`, `-1`, `1/3`) */
function numericValue(written: string): number {
	const [numerator, denominator = '1'] = written.replace(',', '.').split('/');
	return Number(numerator) / Number(denominator);
}

/** Le nombre tapé, sans espaces ni parenthèses autour ; `null` si ce n'en est pas un */
function numberOf(written: string): string | null {
	let number = written.replace(/\s/g, '');
	while (number.startsWith('(') && closingParenthesis(number, 0) === number.length - 1) {
		number = number.slice(1, -1);
	}
	return NUMBER.test(number) ? number.replace('−', '-') : null;
}

/** Au-delà, une valeur exacte s'écrit en flottant : la ligne resterait lisible (revue, B(1000 ; 0,5)) */
const MAX_EXACT_DIGITS = 15;

/**
 * La valeur écrite : un décimal exact quand la fraction en a un court (`0,1171875`),
 * sinon la fraction si elle est courte (`5120/19683`) ; sinon le flottant.
 */
function valueText(value: { fraction?: string; float: number }): string {
	if (value.fraction === undefined) return floatText(value.float);
	const [numerator, denominator = '1'] = value.fraction.split('/');
	const decimal = exactDecimal(BigInt(numerator), BigInt(denominator));
	if (decimal !== null && significantDigits(decimal) <= MAX_EXACT_DIGITS) return decimal;
	if (decimal === null && numerator.length + denominator.length <= 2 * MAX_EXACT_DIGITS) {
		return `${numerator}/${denominator}`;
	}
	return floatText(value.float);
}

/** Les chiffres significatifs d'un décimal écrit (`0,0000059049` → 5) */
function significantDigits(decimal: string): number {
	return decimal.replace(/\D/g, '').replace(/^0+/, '').length;
}

/** `a/b` en décimal exact, si b n'a que les facteurs 2 et 5 ; sinon `null` */
function exactDecimal(numerator: bigint, denominator: bigint): string | null {
	let twos = 0;
	let fives = 0;
	let rest = denominator;
	while (rest % 2n === 0n) {
		rest /= 2n;
		twos++;
	}
	while (rest % 5n === 0n) {
		rest /= 5n;
		fives++;
	}
	if (rest !== 1n) return null;
	const digits = Math.max(twos, fives);
	const scaled = (numerator * 10n ** BigInt(digits)) / denominator;
	const negative = scaled < 0n;
	const absolute = (negative ? -scaled : scaled).toString().padStart(digits + 1, '0');
	const whole = absolute.slice(0, absolute.length - digits);
	const fraction = absolute.slice(absolute.length - digits).replace(/0+$/, '');
	return `${negative ? '-' : ''}${whole}${fraction === '' ? '' : `,${fraction}`}`;
}

/** Un flottant écrit avec 15 chiffres significatifs, en virgule ; `m*10^(e)` hors des décimaux courants */
function floatText(float: number): string {
	const [mantissa, exponent] = float.toExponential(14).split('e');
	const trimmed = mantissa.replace(/\.?0+$/, '').replace('.', ',');
	const power = Number(exponent);
	if (power >= -6 && power <= 6) {
		return Number(float.toPrecision(15)).toString().replace('.', ',');
	}
	return `${trimmed}*10^(${power})`;
}

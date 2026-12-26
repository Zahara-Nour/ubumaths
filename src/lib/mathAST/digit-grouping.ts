/**
 * Groupement des chiffres par trois : UNE règle pour le juge de forme
 * (`checkSpacesViolation`), l'affichage des formules (`toLocaleDecimal`) et
 * les textes de l'Atelier (Calcul, simulations, tableur).
 *
 * Usage du BIPM (brochure SI) : « lorsqu'il n'y a que quatre chiffres avant ou
 * après le séparateur décimal, il est d'usage de ne pas isoler un chiffre par
 * une espace ». À 4 chiffres l'espace est facultative et on ne l'écrit pas ;
 * dès 5 chiffres on l'écrit. Chaque côté de la virgule est compté à part.
 * Décision E2, docs/archive/wip/simplify-carte-progress.md § 15. Un modèle de question
 * peut garder la règle de l'école, espace dès 4 chiffres (réglage
 * « Espaces dès 4 chiffres », § 43) : d'où le seuil `minDigits`.
 *
 * @module mathAST/digit-grouping
 */

/** Nombre de chiffres (d'un côté de la virgule) à partir duquel on groupe. */
export const MIN_DIGITS_FOR_GROUPING = 5;

/** Seuil de la règle de l'école, pour un modèle réglé « Espaces dès 4 chiffres ». */
export const SCHOOL_MIN_DIGITS_FOR_GROUPING = 4;

/** Une suite de chiffres coupée en groupes de trois depuis la droite, en temps linéaire. */
function groupDigitRun(run: string, separator: string): string {
	const groups: string[] = [];
	const firstLength = run.length % 3 || 3;
	groups.push(run.slice(0, firstLength));
	for (let i = firstLength; i < run.length; i += 3) groups.push(run.slice(i, i + 3));
	return groups.join(separator);
}

/**
 * Partie entière groupée depuis la droite : `30000` → `30 000`, `1024` inchangé.
 * Pas d'expression régulière qui regarde la fin du nombre depuis chaque chiffre
 * (`(?=(\d{3})+(?!\d))`) : quadratique, elle figeait l'Atelier sur un entier de
 * trois millions de chiffres (V369).
 */
export function groupIntegerDigits(
	digits: string,
	separator: string,
	minDigits = MIN_DIGITS_FOR_GROUPING
): string {
	if (digits.length < minDigits) return digits;
	return digits.replace(/\d+/g, (run) => groupDigitRun(run, separator));
}

/** Partie décimale groupée depuis la virgule : `12345` → `123 45`, `1234` inchangé. */
export function groupDecimalDigits(
	digits: string,
	separator: string,
	minDigits = MIN_DIGITS_FOR_GROUPING
): string {
	if (digits.length < minDigits) return digits;
	return digits.replace(/(\d{3})(?=\d)/g, `$1${separator}`);
}

/**
 * Les nombres d'un texte en français, écrits sans groupement (`12345,6 %`,
 * `-1048576`), groupés selon la règle : `12 345,6 %`, `-1 048 576`.
 */
export function groupNumberText(text: string, separator: string): string {
	return text.replace(
		/(\d+)(?:,(\d+))?/g,
		(_, integer: string, decimals: string | undefined) =>
			groupIntegerDigits(integer, separator) +
			(decimals === undefined ? '' : `,${groupDecimalDigits(decimals, separator)}`)
	);
}

/** Une espace entre deux groupes : simple, insécable, fine, ou celle du LaTeX (`\,`, `~`). */
const GROUP_SPACE = String.raw`(?:[ \u00a0\u2009\u202f~]|\\,)`;

/**
 * Un nombre tapé en groupes : un à trois chiffres puis des groupes de trois
 * (`123 450`), et des décimales groupées depuis la virgule, au moins cinq
 * (`0,123 45`). Ni derrière une lettre, une puissance ou un indice (`x^2 345`),
 * ni voisin d'un autre nombre (`1 2 345`, `12 345 6`).
 */
const GROUPED_NUMBER = new RegExp(
	String.raw`(?<![\p{L}\d,.^_])(?<!\d${GROUP_SPACE})` +
		String.raw`(?:\d{1,3}(?:${GROUP_SPACE}\d{3})+|\d+)` +
		String.raw`(?:(?:,|\{,\}|\.)(?:\d{3}(?:(?:${GROUP_SPACE}\d{3})+(?:${GROUP_SPACE}\d{1,2})?|${GROUP_SPACE}\d{2})|\d+))?` +
		String.raw`(?!\d|${GROUP_SPACE}\d|[,.]\d)`,
	'gu'
);

/**
 * Le sens inverse, à la SAISIE (V353) : les nombres groupés d'une ligne,
 * réécrits sans espace (`123 450 + 1` → `123450 + 1`). À ne pas appliquer là où
 * l'espace sépare deux nombres (`.binomiale X 10 500`).
 */
export function ungroupNumbers(text: string): string {
	return text.replace(GROUPED_NUMBER, (number) => number.replace(new RegExp(GROUP_SPACE, 'g'), ''));
}

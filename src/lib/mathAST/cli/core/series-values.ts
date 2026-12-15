/**
 * Les valeurs d'une série, lues par le registre (registre-reference, étape C,
 * PR C8a).
 *
 * Dans une série (`.stats a ; 3 ; 4`, `.linreg L : M en x = a`), tout ce qui a
 * une valeur compte : une valeur nommée, un calcul (`2a`, `1/2`, `sqrt(2)`),
 * l'image d'un nombre (`f(2)`), un terme (`u(3)`) — Q-C8-1 (a), David,
 * 2026-12-03. Chaque valeur qui n'est pas un nombre écrit est calculée par
 * l'appelant (`valueOf`) et remplacée par son écriture décimale ; la commande
 * lit ensuite une série de nombres, comme avant.
 *
 * Une lettre seule sans valeur est refusée d'une phrase ; tout le reste (un
 * mot, un calcul sans valeur, une liste de mots) est laissé tel quel : la
 * commande dit elle-même que ce ne sont pas des nombres.
 *
 * @module mathAST/cli/core/series-values
 */

// =============================================================================
// Types
// =============================================================================

/** Ce que vaut un élément de série : son écriture décimale, ou rien. */
export type ItemValue =
	| {
			readonly valued: true;
			readonly text: string;
			/** `false` : `text` n'est qu'une valeur approchée (`sqrt(2)`, `ln(2)/5`, π). */
			readonly exact?: boolean;
	  }
	/** `unvalued` : un nom seul, libre, qui n'a pas de valeur (`z`) — le refus d'une phrase. */
	| {
			readonly valued: false;
			readonly unvalued: boolean;
			/** Un nom qui n'est pas une valeur (fonction, suite) : la phrase qui dit quoi écrire. */
			readonly refusal?: string;
	  };

/**
 * `approximate` (PR C8a bis) : les rangs (à partir de 0, parmi les éléments non
 * vides de leur côté) des valeurs calculées seulement approchées (`sqrt(2)`),
 * avant « : » (`values`) et après (`counts`) — la commande n'en tire pas de fraction.
 */
export type SeriesValuesRead =
	| {
			readonly ok: true;
			readonly text: string;
			readonly approximate: {
				readonly values: readonly number[];
				readonly counts: readonly number[];
			};
	  }
	| { readonly ok: false; readonly message: string };

// =============================================================================
// Constantes
// =============================================================================

/** Un nombre écrit, au point ou à la virgule : rien à calculer. */
const WRITTEN_NUMBER = /^[-−+]?\d+(?:[.,]\d+)?$/;

/** Les séparateurs d'une série, et le mot-clé des prévisions de `.linreg`. */
const SEPARATORS = /(;|:)/;
const SEPARATORS_AND_KEYWORDS = /(;|:|\s(?:en|pour)\s)/i;

/** `x = 10`, `y = 7` : une prévision — on calcule son membre de droite. */
const PREDICTION = /^([xy]\s*=\s*)(.+)$/is;

// =============================================================================
// Functions
// =============================================================================

/** « « z » n’a pas de valeur. » */
export function unvaluedSentence(name: string): string {
	return `« ${name} » n’a pas de valeur.`;
}

/**
 * L'argument d'une commande de séries, chaque valeur calculée remplacée par son
 * écriture décimale.
 *
 * @param command `stats` ou `linreg` : seule `.linreg` lit des prévisions après `en`
 * @param valueOf la valeur d'un élément, calculée avec le contexte de l'appelant
 */
export function seriesWithValues(
	command: 'stats' | 'linreg',
	typed: string,
	valueOf: (item: string) => ItemValue
): SeriesValuesRead {
	// L'ancienne écriture (`.stats 12,15,9`, `.linreg 1,2,3 : 4,5,6`) sépare par des
	// virgules : elle ne lit que des nombres, et on ne devine pas où coupe `max(1,2)`
	const head = command === 'linreg' ? typed.slice(0, Math.max(0, typed.indexOf(':'))) : typed;
	if (!head.includes(';') && head.includes(',')) {
		return { ok: true, text: typed, approximate: { values: [], counts: [] } };
	}
	const approximate: { values: number[]; counts: number[] } = { values: [], counts: [] };
	const seen = { values: 0, counts: 0 };

	const parts = typed.split(command === 'linreg' ? SEPARATORS_AND_KEYWORDS : SEPARATORS);
	for (let index = 0; index < parts.length; index += 2) {
		// Les morceaux impairs sont les séparateurs capturés
		const part = parts[index];
		const item = part.trim();
		if (item === '') continue;
		// Après « : », les effectifs (`.stats`) ou les ordonnées (`.linreg`)
		const side = parts.slice(0, index).includes(':') ? 'counts' : 'values';
		const rank = seen[side]++;
		const prediction = command === 'linreg' ? PREDICTION.exec(item) : null;
		// `z = ln(y)` parmi les ordonnées : un changement de variable, pas une valeur ;
		// dans `.stats`, une égalité n'est pas un nombre
		if (prediction === null && item.includes('=')) continue;
		// Le moins typographique d'un nombre recopié (`−b`) se calcule comme `-b`
		const expression = (prediction === null ? item : prediction[2].trim()).replaceAll('−', '-');
		if (WRITTEN_NUMBER.test(expression)) continue;
		const value = valueOf(expression);
		if (!value.valued) {
			if (value.unvalued) {
				return { ok: false, message: value.refusal ?? unvaluedSentence(expression) };
			}
			continue;
		}
		if (value.exact !== true) approximate[side].push(rank);
		const lead = part.slice(0, part.length - part.trimStart().length);
		const trail = part.slice(part.trimEnd().length);
		parts[index] = `${lead}${prediction === null ? '' : prediction[1]}${value.text}${trail}`;
	}
	return { ok: true, text: parts.join(''), approximate };
}

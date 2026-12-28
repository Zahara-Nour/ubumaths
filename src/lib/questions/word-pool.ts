/**
 * Mots proposés pendant la frappe dans une case de texte (`pool`)
 * ==============================================================
 *
 * L'élève retrouve le mot, la liste l'aide à l'écrire (phase 0 du chantier
 * `mots-proposes`, 2026-12-28) : rien avant 2 lettres, et la liste ne restreint
 * jamais la correction. Pur, sans dépendance au navigateur ni au générateur.
 */

import { isFuzzyTextMatch, normalizeForFuzzy } from '#lib/utils/text-answer.ts';

// Constantes
/** Une seule lettre, tapée au hasard, montrerait une bonne partie de la liste */
const MIN_TYPED_LENGTH = 2;
/** Bonne réponse comprise : en dessous, voir un mot s'afficher donne la réponse */
const MIN_WORDS = 3;
export const NOT_ENOUGH_WORDS_MESSAGE =
	'Mots proposés : il faut au moins 3 mots différents, bonne réponse comprise (sinon la liste donne la réponse)';

// Fonctions
/** Clé de recherche : sans casse ni accents, mais les espaces séparent encore les mots */
function searchKey(text: string): string {
	return text
		.trim()
		.toLowerCase()
		.replace(/œ/gu, 'oe')
		.replace(/æ/gu, 'ae')
		.replace(/’/gu, "'")
		.normalize('NFD')
		.replace(/[\u0300-\u036f]/gu, '')
		.replace(/\s+/gu, ' ');
}

/** « prisme droit » se trouve par « pr » comme par « dr » ; « l'axe » par « ax » */
function hasWordStartingWith(key: string, typed: string): boolean {
	return [' ', '-', "'"].some((separator) => key.includes(separator + typed));
}

/** Mots à montrer pour ce que l'élève a tapé, dans l'ordre de la liste */
export function suggestWords(typed: string, pool: readonly string[]): string[] {
	const typedKey = searchKey(typed);
	if (typedKey.length < MIN_TYPED_LENGTH) return [];
	const matches = pool.filter((word) => {
		const key = searchKey(word);
		return key.startsWith(typedKey) || hasWordStartingWith(key, typedKey);
	});
	// Mot déjà écrit en entier : la liste n'apporte plus rien
	if (matches.length === 1 && searchKey(matches[0]) === typedKey) return [];
	return matches;
}

/**
 * Liste d'un tirage : la bonne réponse ajoutée d'office, chaque mot une seule fois
 * (au sens du juge), par ordre alphabétique pour que la bonne ne se repère pas.
 */
export function buildWordPool(pool: readonly string[], expectedAnswer: string): string[] {
	const words = new Map<string, string>();
	// L'écriture du prof d'abord : « cône » parmi « Boule ; Cube » désignerait la réponse
	for (const entry of [...pool, expectedAnswer]) {
		const word = entry.trim();
		const key = normalizeForFuzzy(word);
		if (key !== '' && !words.has(key)) words.set(key, word);
	}
	return [...words.values()].sort((a, b) => a.localeCompare(b, 'fr'));
}

/** Mot que le juge accepterait ; un texte à tirer (`{{…}}`) n'est comparé qu'à l'identique */
function isRightWord(word: string, answers: readonly string[]): boolean {
	return answers.some((answer) =>
		word.includes('{{') || answer.includes('{{') ? word === answer : isFuzzyTextMatch(word, answer)
	);
}

/**
 * Assez de mots différents pour que la liste ne donne pas la réponse ? Les mots jugés
 * justes (« pavé » et « pavé droit ») comptent pour un seul.
 */
export function hasEnoughWords(
	pool: readonly string[],
	expectedAnswer: string,
	alsoAccepted: readonly string[] = []
): boolean {
	const answers = [expectedAnswer.trim(), ...alsoAccepted];
	const wrong = buildWordPool(pool, expectedAnswer).filter((word) => !isRightWord(word, answers));
	return wrong.length + 1 >= MIN_WORDS;
}

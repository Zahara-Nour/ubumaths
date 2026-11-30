// Réponse d'une case texte : normalisation commune au juge (`answer-validator.ts`)
// et au générateur (doublons des autres réponses justes, `alsoAccepted` ; erreurs prévues
// qu'il jugerait justes, outil 103)

/**
 * Normalize string for fuzzy comparison: lowercase + strip accents.
 * Le bruit de saisie n'est pas une faute : espaces supprimés, ponctuation finale
 * retirée, virgule décimale lue comme un point (« 3cm » = « 3 cm », « oui. » = « Oui »).
 */
export function normalizeForFuzzy(s: string): string {
	return s
		.trim()
		.toLowerCase()
		.normalize('NFD')
		.replace(/[\u0300-\u036f]/g, '')
		.replace(/[.!?;:]+$/u, '')
		.replace(/\s+/gu, '')
		.replace(/,/g, '.');
}

/**
 * Compute Levenshtein distance between two strings
 */
function levenshteinDistance(a: string, b: string): number {
	const m = a.length;
	const n = b.length;
	const dp: number[][] = Array.from({ length: m + 1 }, () => Array<number>(n + 1).fill(0));

	for (let i = 0; i <= m; i++) dp[i][0] = i;
	for (let j = 0; j <= n; j++) dp[0][j] = j;

	for (let i = 1; i <= m; i++) {
		for (let j = 1; j <= n; j++) {
			if (a[i - 1] === b[j - 1]) {
				dp[i][j] = dp[i - 1][j - 1];
			} else {
				dp[i][j] = 1 + Math.min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]);
			}
		}
	}

	return dp[m][n];
}

/**
 * Nombre minimal de lettres du mot attendu pour tolérer une faute de frappe.
 * En dessous, une faute change le mot (« A » / « B », « pair » / « paire »).
 */
const FUZZY_MIN_LETTERS = 5;

/**
 * Fuzzy text matching: case insensitive, accents ignored ; Levenshtein distance
 * <= 1 only when the expected word has at least FUZZY_MIN_LETTERS letters.
 */
export function isFuzzyTextMatch(userAnswer: string, expected: string): boolean {
	const normalizedUser = normalizeForFuzzy(userAnswer);
	const normalizedExpected = normalizeForFuzzy(expected);

	// Empty answers must match exactly (prevent "" fuzzy-matching "a")
	if (!normalizedUser || !normalizedExpected) {
		return normalizedUser === normalizedExpected;
	}

	if (normalizedUser === normalizedExpected) return true;
	// Mot court : égalité exigée (casse et accents mis à part)
	const letterCount = normalizedExpected.match(/\p{L}/gu)?.length ?? 0;
	if (letterCount < FUZZY_MIN_LETTERS) return false;
	return levenshteinDistance(normalizedUser, normalizedExpected) <= 1;
}

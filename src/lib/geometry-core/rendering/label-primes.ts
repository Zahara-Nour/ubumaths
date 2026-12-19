/**
 * Primes d'un nom de figure (M', d'', A″) : le nom s'écrit avec l'apostrophe
 * droite (seul caractère accepté par un identifiant du langage), que la police
 * des figures (KaTeX_Main) dessine comme une apostrophe typographique, peu
 * lisible. À l'écran, les primes de fin de nom deviennent de vrais signes
 * prime « ′ », plus petits et remontés comme en mathématiques
 * (`PrimedLabel.svelte`). Le nom lui-même ne change pas.
 */

/** Nombre de primes que vaut chaque caractère reconnu en fin de nom. */
const PRIME_WEIGHT: Record<string, number> = {
	"'": 1,
	'’': 1,
	'′': 1,
	'″': 2,
	'‴': 3
};

/** Plus de primes que ça : on laisse le nom tel quel (cas d'auteur exotique). */
const MAX_PRIMES = 4;

export interface PrimedLabel {
	/** Le nom sans ses primes de fin. */
	base: string;
	/** Les primes, en vrais signes « ′ » (chaîne vide s'il n'y en a pas). */
	primes: string;
}

/** Sépare le nom de ses primes de fin : `d'` → `{ base: 'd', primes: '′' }`. */
export function splitPrimes(label: string): PrimedLabel {
	let end = label.length;
	let count = 0;
	while (end > 0 && PRIME_WEIGHT[label[end - 1]] !== undefined) {
		count += PRIME_WEIGHT[label[end - 1]];
		end--;
	}
	// Un nom fait seulement de primes, ou trop de primes : rien à changer
	if (end === 0 || count === 0 || count > MAX_PRIMES) return { base: label, primes: '' };
	return { base: label.slice(0, end), primes: '′'.repeat(count) };
}

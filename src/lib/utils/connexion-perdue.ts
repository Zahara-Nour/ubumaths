/**
 * Connexion perdue
 * ================
 *
 * Quand la connexion tombe pendant un envoi de formulaire ou un changement de
 * page, `fetch` n'obtient aucune réponse et lève une `TypeError`. SvelteKit la
 * range alors en erreur sans code HTTP et affiche sa page d'erreur avec 500 :
 * le prof croyait à une panne du serveur alors que sa demande n'était jamais
 * partie (2026-12-11).
 *
 * `handleError` (hooks.client.ts) reconnaît ce cas et le marque
 * `connexionPerdue: true` ; le `enhance` du projet (`#lib/forms/enhance.ts`)
 * garde alors la page et la saisie, la page d'erreur dit « Connexion perdue ».
 *
 * Le navigateur ne sait pas si le serveur a reçu la demande avant la coupure :
 * le message dit donc « peut-être », pour éviter un doublon en réessayant.
 *
 * Doc : docs/systeme/page-erreur.md
 *
 * @module utils/connexion-perdue
 */

// ============================================================================
// CONSTANTS
// ============================================================================

/** Ce qu'il faut savoir et faire : sous le titre « Connexion perdue » de la page d'erreur. */
export const CONNEXION_PERDUE_EXPLANATION =
	'Ta demande n’a peut-être pas abouti. Vérifie ta connexion, puis réessaie.';

/** Le toast d'un formulaire envoyé pendant une coupure : la même phrase, précédée du titre. */
export const CONNEXION_PERDUE_MESSAGE =
	'Connexion perdue : ta demande n’a peut-être pas abouti. Vérifie ta connexion, puis réessaie.';

/**
 * Messages de `fetch` sans réponse, selon le navigateur : Chrome et Edge,
 * Safari, Firefox, puis certains navigateurs mobiles.
 */
const NETWORK_ERROR_MESSAGES = [
	'failed to fetch',
	'load failed',
	'networkerror when attempting to fetch resource',
	'network request failed'
];

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Vrai pour un `fetch` qui n'a obtenu aucune réponse : coupure réseau, serveur
 * injoignable. Une erreur rendue par le serveur (500…) n'en est pas une.
 */
export function isNetworkError(error: unknown): boolean {
	if (!(error instanceof TypeError)) return false;
	const message = error.message.trim().toLowerCase().replace(/\.$/, '');
	return NETWORK_ERROR_MESSAGES.includes(message);
}

/** Vrai pour une erreur de SvelteKit que `handleError` a marquée « connexion perdue ». */
export function isConnexionPerdue(error: unknown): boolean {
	return (
		typeof error === 'object' &&
		error !== null &&
		'connexionPerdue' in error &&
		error.connexionPerdue === true
	);
}

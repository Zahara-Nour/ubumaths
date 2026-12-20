/**
 * En-têtes de cache des listes publiques de modèles publiés
 * (`/api/questions/templates/all` et `/api/questions/templates/series`).
 *
 * - Navigateur : relit à chaque fois (le cache de Vercel répond vite). Rien
 *   d'autre : un `stale-while-revalidate` dans `Cache-Control` lui resservait
 *   une liste périmée (E85).
 * - Vercel seul (il ne transmet pas cet en-tête) : 5 min, puis servie périmée
 *   (5 min au plus) pendant la relecture ; un modèle dépublié disparaît en
 *   10 min au pire. Relecture en échec (500, base saturée : V318) : Vercel
 *   resservit la dernière liste bonne, 24 h au plus, au lieu de l'erreur ;
 *   un modèle dépublié pendant une panne reste visible jusqu'à son retour.
 *
 * ⚠️ Une réponse gardée par Vercel est servie à TOUS : la lire par un client
 * anonyme, jamais par la session de l'appelant ; un échec ne pose pas ces en-têtes.
 */
export const PUBLIC_TEMPLATES_CACHE_HEADERS = {
	'cache-control': 'public, max-age=0',
	'vercel-cdn-cache-control': 'max-age=300, stale-while-revalidate=300, stale-if-error=86400'
} as const;

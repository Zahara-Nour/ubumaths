# Lot d'écarts `auth-redirection` (V332)

## Reprendre ici

_Mis à jour le 2026-12-21, après #4395 : lot fini, journal archivé._

- **État** : lot fini. V332 corrigé par #4395, barré au registre. Défaut voisin de la garde partagée inscrit : V350.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : le formulaire poste sur `?/login` : le navigateur remplace la query, `redirectTo` est perdu avant même d'arriver au serveur. Il faut le porter dans le formulaire (champ caché) ou dans l'`action`. `validateRedirectUrl` retombe sur `/`, pas sur `/dashboard`.
- **Worktree / branche** : `../ubumaths-wt-ecarts-auth-redirection`, `fix/ecarts-auth-redirection`.

## Journal

### 2026-12-21

- **V332 vérifié** : l'action `login` (`src/routes/(public)/auth/login/+page.server.ts`) finit
  toujours sur `redirect(303, '/dashboard')` ; elle ne lit aucun `redirectTo`. Et même si elle le
  lisait : `action="?/login"` dans `+page.svelte` remplace la query de la page, le paramètre
  n'arrive pas. Pages qui envoient `redirectTo` : duel de cache-cache (`/games/cache-cache/duel/[id]`),
  défi du Polonais masqué (`DuelChallenge.svelte`), exercices Blockly, Père Ubu.
- Garde existante contre la redirection ouverte : `#lib/server/validateRedirectUrl.ts` (déjà
  utilisée par `/auth/callback` et `/auth/confirm`).
- **Phase 0 posée** :
  1. Destination refusée (autre site) : tableau de bord, ou accueil `/` comme le fait la garde ?
  2. Élève déjà connecté qui ouvre `/auth/login?redirectTo=…` : tableau de bord (aujourd'hui) ou
     la destination ?
- **Phase 0 tranchée par David** : lien piégé → `/dashboard` ; déjà connecté → page demandée.
- Correctif : champ caché `redirectTo` dans le formulaire, `destinationAfterLogin` dans
  `+page.server.ts` (Zod, `validateRedirectUrl`, repli `/dashboard`), même règle dans `load`.
  Tests `login-redirection.test.ts` rouges avant (3), verts après. Vu dans Chrome (Playwright,
  serveur 5177, `student@local.test`) : retour sur `/games/cache-cache` ; lien piégé → `/dashboard`.
- `code-reviewer` : un saut de ligne dans `redirectTo` passait la garde puis cassait l'en-tête
  `Location` (500) → caractères de contrôle refusés. Le test ajouté pour l'adresse absolue du même
  site a montré une autre 500 (`redirect()` de SvelteKit 3 refuse une URL absolue) → ramenée à son
  chemin. Limite connue, gardée : sans JavaScript, un échec de mot de passe perd `redirectTo`
  (l'action `?/login` efface la query).
- #4395 mergée. Un rouge d'infrastructure en CI (conteneur Supabase qui ne démarre pas, job
  « Garde SECURITY DEFINER ») relancé : vert. Lot clos.

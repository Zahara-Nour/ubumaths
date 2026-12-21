# Lot d'écarts `auth-redirection` (V332)

## Reprendre ici

_Mis à jour le 2026-12-21, à l'ouverture du lot._

- **État** : V332 vérifié, toujours vrai. Phase 0 posée à David, rien codé.
- **Prochaine action** : à la réponse de David, test rouge sur l'action `login` (`login-redirection.test.ts`), puis correctif.
- **En attente de David** : la phase 0 (questions 1 et 2 ci-dessous).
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

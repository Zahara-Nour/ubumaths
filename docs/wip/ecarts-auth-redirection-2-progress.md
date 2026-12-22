# Lot d'écarts `auth-redirection-2` (V350)

## Reprendre ici

_Mis à jour le 2026-12-22, phase 0 posée._

- **État** : V350 vérifié (vrai), rien de codé.
- **Prochaine action** : après la réponse de David, tests rouges (`validateRedirectUrl.test.ts`, `confirm.server.test.ts`), puis correctif dans `src/lib/server/validateRedirectUrl.ts`.
- **En attente de David** : les deux questions de la phase 0 ci-dessous.
- **Pièges** : `/auth/callback` répond 403 avant tout (`GOOGLE_LOGIN_ENABLED = false`) : seul `/auth/confirm` montre le défaut aujourd'hui. `redirect()` appelé hors d'une requête (test unitaire) refuse aussi une adresse absolue du même site ; il compare à l'origine de la requête quand il la connaît : ne pas en conclure un défaut en prod.
- **Worktree / branche** : `../ubumaths-wt-ecarts-auth-redirection-2`, `fix/ecarts-auth-redirection-2`.

## Journal

### 2026-12-22

- **V350 vérifié** par une sonde sur le `GET` de `/auth/confirm` (jeton accepté, `next` piégé) :
  - `/⇥/x`, `/↵/x`, `/⇥/evil.com` : `redirect()` lève (lu comme un autre site) → 500 ;
  - `/a↵b`, `/a` + octet nul : `redirect()` lève (caractère interdit dans l'en-tête) → 500 ;
  - `/€` : même refus, même cause (caractère hors latin-1 non encodé) ;
  - `/a⇥b`, `/é`, `/a b`, `/dashboard` : passent.
- Pas de redirection ouverte : SvelteKit refuse, l'élève voit une erreur. Son adresse est déjà
  confirmée à ce moment-là (jeton consommé).
- Aucun lien du dépôt n'envoie de `next` à `/auth/confirm` : le cas vient d'un lien abîmé ou trafiqué.
- **Phase 0 posée** :
  1. Adresse refusée après la confirmation : accueil `/` (aujourd'hui pour un autre site) ou
     tableau de bord (choix de David pour la connexion, V332) ?
  2. Caractère non encodé comme `€` : traité comme une adresse refusée, même règle ?

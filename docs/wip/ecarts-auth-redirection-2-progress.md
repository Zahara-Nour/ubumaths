# Lot d'écarts `auth-redirection-2` (V350)

## Reprendre ici

_Mis à jour le 2026-12-22, correctif écrit._

- **État** : correctif, tests et revues faits ; PR ouverte, à merger dès que la CI est verte.
- **Prochaine action** : après le merge, clore V350 au registre et le lot, archiver ce journal.
- **En attente de David** : rien.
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
- **Phase 0 tranchée par David** (« je te suis », les deux recommandations) : adresse refusée →
  tableau de bord, avec la bienvenue après une inscription ; `€` non encodé → même règle.
- Correctif : `validateRedirectUrl` refuse les caractères interdits dans `Location` et reçoit la
  page de repli de l'appelant ; `/auth/confirm`, `/auth/callback` et la connexion la donnent. Le
  filtre Zod de la connexion, devenu un doublon, est retiré. 22 tests rouges avant, verts après.
- Vu sur un serveur local (5179) avec de vrais jetons de `student@local.test` : tabulation, saut de
  ligne, `€`, autre site → `/dashboard?bienvenue=1` (`/dashboard` pour un `magiclink`) ; `next`
  permis et absence de `next` inchangés.
- `code-reviewer` : rien à corriger dans le code. `security-auditor` : aucune faille ajoutée ;
  `blob:https://<site>/x` donnait la même 500 → corrigé (protocole et hôte comparés).

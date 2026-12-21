# Lot d'écarts `consentement-jeton`

## Reprendre ici

- **État** : phase 0 posée à David le 2026-12-21, rien codé.
- **Prochaine action** : selon sa réponse, tests d'intégration rouges, puis migration additive (empreinte du jeton), puis code.
- **En attente de David** : les trois questions de la phase 0 ci-dessous.
- **Pièges** : le renvoi du lien réutilise aujourd'hui le même jeton (`send-email/+server.ts`, plan `reuse`) ; haché, il ne peut plus être renvoyé tel quel. Retirer la colonne en clair = destructive, seulement après le `deploy:prod` du code qui ne la lit plus.
- **Worktree** : `../ubumaths-wt-ecarts-consentement-jeton`, branche `fix/ecarts-consentement-jeton`.

## Écarts

- T52 : jeton du lien d'accord des parents (`parental_consents.consent_token`) gardé en clair, lisible par le prof et l'admin.

## Phase 0 (question à David, 2026-12-21)

Aujourd'hui, le lien envoyé au parent (`/consent/<jeton>`) contient un jeton gardé tel quel dans la base. Le carnet et les invitations ne gardent que son empreinte (SHA-256) : la base seule ne permet pas de refaire le lien.

Question d'accès : personne ne gagne de lecture ; le prof et l'admin **perdent** la lecture du jeton (qu'aucun écran ne montre).

1. **Liens déjà envoyés et en attente** : la migration calcule l'empreinte des jetons existants, donc ces liens continuent de marcher (proposé), ou bien on les coupe et le prof renvoie ?
2. **« Renvoyer le lien »** : le jeton n'étant plus lisible, chaque renvoi fabrique un lien neuf. Le lien du courriel précédent cesse de marcher (proposé), ou les deux restent valides ?
3. **Découpage** : PR 1 additive (colonne d'empreinte, fonctions et code qui ne lisent plus le jeton en clair) ; PR 2, après le `deploy:prod` de la PR 1, retire la colonne en clair (destructive, ton go à ce moment-là).

## Journal

- 2026-12-21 : lot pris (session lancée par `pnpm ecarts lancer`). Usages du jeton relevés : `send-email/+server.ts`, `child-registration.ts`, `get_consent_info`, `grant_parental_consent`, page `/consent/[token]`, `private-lessons/redeem.ts`, seed riche, 7 tests d'intégration.

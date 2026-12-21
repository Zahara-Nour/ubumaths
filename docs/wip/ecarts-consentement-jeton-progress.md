# Lot d'écarts `consentement-jeton`

## Reprendre ici

- **État** : PR 1 (#4411) mergée le 2026-12-21 (empreinte du lien, garde Q76 étendue). Migration `20261221163158` en prod (poussée avec les autres par la session annales-bac, sur décision de David « tout d'un coup » ; vérifiée par `supabase migration list`).
- **Prochaine action** : PR 2 (destructive), **seulement après le `deploy:prod`** qui livre la PR 1 et le go de David : retirer `consent_token` ; recréer `guard_parental_consent_proof` sans `consent_token` (sinon tout UPDATE/INSERT du prof plante) ; retirer le trigger `parental_consents_fill_token_hash` ; T53 (demande créée par le serveur seul, garde qui refuse l'empreinte à l'insertion aux rôles de l'API) ; seed riche (`scripts/db-seed-riche/echanges.ts`, `unique: ['consent_token']`) ; tests qui créent par l'aide `insert` (`securite-points-mineurs`, `anon-preparation`) ou lisent `consent_token` (`securite-points-mineurs`).
- **En attente de David** : `deploy:prod` de la PR 1, puis son go pour la PR 2 (perte : les codes en clair des demandes créées avant le 2026-12-21, déjà doublés par leur empreinte).
- **Pièges** : T52 reste ouvert jusqu'à la PR 2 ; `db:migrate` pousse TOUTES les migrations en attente.
- **Worktree** : retiré ; nouveau worktree `../ubumaths-wt-ecarts-consentement-jeton`, branche `fix/ecarts-consentement-jeton-2`.

## Écarts

- T52 : jeton du lien d'accord des parents (`parental_consents.consent_token`) gardé en clair, lisible par le prof et l'admin.

## Phase 0 (validée par David le 2026-12-21)

Aujourd'hui, le lien envoyé au parent (`/consent/<jeton>`) contient un jeton gardé tel quel dans la base. Le carnet et les invitations ne gardent que son empreinte (SHA-256) : la base seule ne permet pas de refaire le lien.

Question d'accès : personne ne gagne de lecture ; le prof et l'admin **perdent** la lecture du jeton (qu'aucun écran ne montre).

1. **Liens déjà envoyés et en attente** : la migration calcule l'empreinte des jetons existants, donc ces liens continuent de marcher (proposé), ou bien on les coupe et le prof renvoie ?
2. **« Renvoyer le lien »** : le jeton n'étant plus lisible, chaque renvoi fabrique un lien neuf. Le lien du courriel précédent cesse de marcher (proposé), ou les deux restent valides ?
3. **Découpage** : PR 1 additive (colonne d'empreinte, fonctions et code qui ne lisent plus le jeton en clair) ; PR 2, après le `deploy:prod` de la PR 1, retire la colonne en clair (destructive, ton go à ce moment-là).

## Journal

- 2026-12-21 : lot pris (session lancée par `pnpm ecarts lancer`). Usages du jeton relevés : `send-email/+server.ts`, `child-registration.ts`, `get_consent_info`, `grant_parental_consent`, page `/consent/[token]`, `private-lessons/redeem.ts`, seed riche, 7 tests d'intégration.
- 2026-12-21 : phase 0 validée. Tests rouges (5, colonne absente) → migration → verts ; 12 fichiers d'intégration du consentement verts (690 tests), tests serveur verts, `check:incremental` 0, cliquet tenu, `lint:fast` propre. Vu à l'écran (`pnpm voir`, base locale) : lien neuf → page d'accord ; code en clair → « Lien invalide ».
- 2026-12-21 : revues. Corrigé : envoi Brevo qui lève une exception → réservation et ancien lien remis ; garde Q76 étendue à `consent_token_hash` (un lien ne se déplace plus d'un élève à l'autre), renvoi par le client service ; test de l'ancien code (client du prof, sans empreinte). Accepté : course rare de deux envois lents qui échouent tous deux (empreinte d'un lien non envoyé remise). Inscrit : T53 (le prof choisit l'empreinte à la création, donc peut accorder lui-même ; statu quo d'avant), rangé dans ce lot pour la PR 2.
- 2026-12-21 : PR #4411 mergée. `db:migrate` attendu : une autre migration (`20261221163636`, chantier series-4e-milieux) était aussi en attente ; attente qu'elle soit poussée par sa session.
- 2026-12-21 18:36 : `db:migrate` PAS fait. Après 25 min d'attente, trois migrations en attente en prod (`20261221163158` la nôtre, `20261221163636` series-4e-milieux, `20261221170102`) : `db:migrate` les pousserait toutes ; décision laissée à David.
- 2026-12-21 : migration `20261221163158` en prod, poussée par la session annales-bac (décision de David). Vérifié en lecture seule : plus aucune migration en attente.

# Lot d'écarts `consentement-jeton`

## Reprendre ici

- **État** : PR 1 (#4411) en prod (v0.166.0). PR 2 découpée en deux (la migration destructive ne se merge pas avant son `db:migrate`, qui doit suivre le `deploy:prod` du code) : **PR 2a** (code seul : demande créée par le client service, `send-email` refuse après l'accord ; seed, e2e, tests compatibles avec la base actuelle) ouverte ; **PR 2b** (migration `20261221204718_consentement_jeton_retrait_clair` : colonne `consent_token`, trigger, garde T53 ; `database.ts`, tests qui exigent la migration) sur la branche `fix/ecarts-consentement-jeton-2`, à rebaser sur `main` après la 2a.
- **Prochaine action** : merger la 2a (CI verte) ; puis, sur demande de David, `deploy:prod` ; puis rebaser la 2b, CI verte, merger, `db:migrate` aussitôt (vérifier d'abord qu'aucune autre migration n'attend).
- **En attente de David** : `deploy:prod` de la PR 2a (le go pour la PR 2 est donné, 2026-12-21).
- **Pièges** : T52/T53 ouverts jusqu'au `db:migrate` de la 2b ; `db:migrate` pousse TOUTES les migrations en attente ; ne pas merger la 2b avant le `deploy:prod` de la 2a.
- **Worktrees** : `../ubumaths-wt-ecarts-consentement-jeton-2a` (branche `fix/ecarts-consentement-jeton-2a`), `../ubumaths-wt-ecarts-consentement-jeton` (branche `fix/ecarts-consentement-jeton-2`, PR 2b).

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
- 2026-12-21 : `deploy:prod` v0.166.0 (PR 1 en prod), go de David pour la PR 2. Migration `20261221204718_consentement_jeton_retrait_clair` écrite (branche `fix/ecarts-consentement-jeton-2`) : colonne et index retirés, trigger de remplissage retiré, garde Q76 qui refuse toute création aux rôles de l'API (T53). Preuve rouge sans la migration (4/8 de `consentement-jeton-empreinte`), vert avec (25 fichiers, 917 tests). Création par le client service dans `updateParentEmail` et `send-email` ; test de la vraie action (`consentement-creation-serveur`, rouge avec le client du prof).
- 2026-12-21 : revues. `code-reviewer` : rien de bloquant ; corrigé : `compteur-envois` distingue le client du prof du client service. `security-auditor` : rien de bloquant pour la migration ; corrigé : `send-email` créait une nouvelle demande vers n'importe quelle adresse après un accord déjà donné (redirection du lien « Mot de passe oublié » de l'enfant), élargi aux élèves hors classe par le client service → 409. Registre : T54 (garde sans `parent_email` d'une demande accordée ni réouverture), T55 (prof sans UPDATE sur les demandes des élèves hors classe). Doc : T53 protège la preuve, pas l'issue. Écart accepté : l'ancienne policy INSERT exigeait une classe ; le client service non (mono-prof, comme l'admin et `createParentRequest`).
- 2026-12-21 : découpage en 2a / 2b (règle : migration destructive non mergée avant son `db:migrate`, et ici `db:migrate` seulement après le `deploy:prod` du code). 2a : 26 fichiers d'intégration verts sur la base actuelle (918 tests).

# Lot d'écarts `consentement-gardes`

## Reprendre ici

- **État** : phase 0 posée à David le 2026-12-22, rien de codé.
- **Prochaine action** : à sa réponse, tests d'intégration rouges, puis PR 1 (code).
- **En attente de David** : la question de la phase 0 ci-dessous.
- **Pièges** : la migration refuse des écritures que le code en prod fait encore avec le client du prof ; elle ne part qu'après le `deploy:prod` de la PR 1.
- **Worktree** : `../ubumaths-wt-ecarts-consentement-gardes`, branche `fix/ecarts-consentement-gardes`.

## Écarts (vérifiés par lecture du code le 2026-12-22, toujours vrais)

- T54 : `guard_parental_consent_proof` ne protège ni `parent_email`, ni `expires_at`, ni les changements de `status` autres que le passage à `granted`. En écrivant directement dans la base (sans l'interface), le prof ou l'admin peut réécrire l'adresse d'une demande accordée, ou rouvrir une demande fermée. Même trou, non cité au registre : réécrire l'adresse d'une demande **en attente** (le lien déjà reçu par A accorderait B), ou retirer le statut `granted`.
- T55 : la policy UPDATE du prof exige une ligne `class_members`. Élève hors classe : `closePendingConsentRequest` touche zéro ligne → 409 (« L'adresse n'a pas pu être changée. ») ; `last_email_sent_at` n'est pas écrit, sans erreur.

## Phase 0 (en attente de validation)

**Proposition : seul le serveur modifie une demande**, comme il est déjà seul à la créer (T53).

- Nominal : le prof change l'adresse d'une demande en attente ou expirée depuis sa page, élève en classe ou hors classe : ça marche (T55).
- Limite : demande accordée → toujours refusé par l'interface (409), et désormais aussi par la base (T54).
- Erreur : écriture directe dans la base par le prof ou l'admin, sur n'importe quel champ → refusée (42501).

Question d'accès : personne ne gagne de lecture ni d'écriture directe. Le prof et l'admin perdent la modification directe d'une demande ; la page du prof garde les mêmes gestes, faits par le serveur après vérification du rôle et de l'élève.

Autre voie : ouvrir la policy UPDATE à tous les élèves (T55) et ajouter à la garde une liste de cas interdits (T54). Donne un droit direct de plus au prof, et chaque champ oublié dans la liste reste ouvert.

Découpage si la proposition est retenue :

1. PR 1 : le code écrit par le client service (`closePendingConsentRequest`, `updateParentEmail`, `last_email_sent_at`). Corrige T55, sans migration.
2. PR 2 : migration, la garde refuse toute modification aux rôles de l'API. Corrige T54. Poussée après le `deploy:prod` de la PR 1.

## Journal

- 2026-12-22 : lot pris (session lancée par `pnpm ecarts lancer`). Lu : garde Q76, policies, `send-email/+server.ts`, page `teacher/consent`, `parental-consent-requests.ts`. Phase 0 écrite.

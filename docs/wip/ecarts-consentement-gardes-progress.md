# Lot d'écarts `consentement-gardes`

## Reprendre ici

- **État** : PR 1 (#4449, T55) en prod le 2026-12-22 (v0.170.0). PR 2 (#4454, T54, migration `20261222151115`) ouverte, CI verte, pas mergée.
- **Prochaine action** : relire en prod, par le MCP Supabase, les droits de `parental_consents`, les policies DELETE/ALL de `profiles` et `cron.job` ; puis merger la PR 2, `db:migrate`, barrer T54 et T55 et clore le lot.
- **En attente de David** : rien. Le jeton du MCP Supabase est valide ; « Unauthorized » venait de la session, lancée par `zsh -lc` qui ne lit pas `~/.zshrc` (variable `SUPABASE_ACCESS_TOKEN` absente). Même erreur → relancer la session par `zsh -ilc`.
- **Pièges** : ne pas merger la PR 2 avant cette relecture : une fois sur `main`, sa migration part au prochain `db:migrate` de n'importe quelle session.
- **Worktree** : `../ubumaths-wt-ecarts-consentement-gardes`, branche `fix/ecarts-consentement-gardes-2`.

## Écarts (vérifiés par lecture du code le 2026-12-22, toujours vrais)

- T54 : `guard_parental_consent_proof` ne protège ni `parent_email`, ni `expires_at`, ni les changements de `status` autres que le passage à `granted`. En écrivant directement dans la base (sans l'interface), le prof ou l'admin peut réécrire l'adresse d'une demande accordée, ou rouvrir une demande fermée. Même trou, non cité au registre : réécrire l'adresse d'une demande **en attente** (le lien déjà reçu par A accorderait B), ou retirer le statut `granted`.
- T55 : la policy UPDATE du prof exige une ligne `class_members`. Élève hors classe : `closePendingConsentRequest` touche zéro ligne → 409 (« L'adresse n'a pas pu être changée. ») ; `last_email_sent_at` n'est pas écrit, sans erreur.

## Phase 0 (validée par David le 2026-12-22)

**Proposition : seul le serveur modifie une demande**, comme il est déjà seul à la créer (T53).

- Nominal : le prof change l'adresse d'une demande en attente ou expirée depuis sa page, élève en classe ou hors classe : ça marche (T55).
- Limite : demande accordée → toujours refusé par l'interface (409), et désormais aussi par la base (T54).
- Erreur : écriture directe dans la base par le prof ou l'admin, sur n'importe quel champ → refusée (42501).

Question d'accès : personne ne gagne de lecture ni d'écriture directe. Le prof et l'admin perdent la modification directe d'une demande ; la page du prof garde les mêmes gestes, faits par le serveur après vérification du rôle et de l'élève.

Autre voie : ouvrir la policy UPDATE à tous les élèves (T55) et ajouter à la garde une liste de cas interdits (T54). Donne un droit direct de plus au prof, et chaque champ oublié dans la liste reste ouvert.

Découpage si la proposition est retenue :

1. PR 1 : le code écrit par le client service (`closePendingConsentRequest`, `updateParentEmail`, `last_email_sent_at`). Corrige T55, sans migration.
2. PR 2 : migration, la garde refuse toute modification aux rôles de l'API. Corrige T54. Poussée après le `deploy:prod` de la PR 1.

## PR 2 : ce que les revues de la PR 1 demandent

- La garde refuse tout UPDATE aux rôles de l'API. Un trigger ne joue que sur les lignes que la policy laisse passer : le prof, sur un élève hors classe, aurait zéro ligne et non 42501. Un `revoke update` rend le refus uniforme (garde conservée en seconde barrière).
- `grant_parental_consent` lit sans `FOR UPDATE` puis écrit sans condition de statut : un clic du parent pendant la fermeture accorde l'ancienne demande. À corriger dans la même migration.
- `tests/integration/securite-points-mineurs.test.ts` (« le professeur change toujours l'e-mail du parent d'une demande en attente ») affirme le trou T54 : à inverser. Voir aussi `anon-preparation.test.ts` (UPDATE de `parent_email`).
- **Tranché par David le 2026-12-22 (oui)** : l'admin perd aussi la suppression directe (`revoke delete`, dans la migration de la PR 2). Avant, il pouvait **supprimer** une demande directement dans la base (policy « Admins can manage all consents »), donc effacer une preuve d'accord. Aucun code de l'appli ne le fait ; la suppression d'un compte passe par une cascade, qui n'en dépend pas.

## Journal

- 2026-12-22 : lot pris (session lancée par `pnpm ecarts lancer`). Lu : garde Q76, policies, `send-email/+server.ts`, page `teacher/consent`, `parental-consent-requests.ts`. Phase 0 écrite.
- 2026-12-22 : PR 1. Rouges puis verts : tests unitaires des deux points d'entrée et `consentement-creation-serveur` (élève hors classe, 409 reproduit). Revues : rien de bloquant en sécurité. `code-reviewer` : la page ne listait aucun élève hors classe, donc l'exemple donné à David était faux ; rubrique « Non assignés » ajoutée. Corrigé aussi : accord porté par une demande plus ancienne ignoré par `updateParentEmail`, envoi réservé sur une demande accordée ou fermée entre-temps, adresse du parent dans les journaux, onglets et bouton « Envoyer » qui débordaient sur téléphone. Vu à l'écran (iPhone et ordi, élève fictif créé puis supprimé) : adresse changée depuis « Non assignés ».
- 2026-12-22 : PR 2. 17 tests rouges sans la migration (dont la course du clic du parent pendant la fermeture, reproduite avec deux connexions), verts avec : 14 fichiers d'intégration, 723 tests. Deux anciens tests affirmaient le trou T54 (`securite-points-mineurs`, `anon-preparation`) : inversés.
- 2026-12-22 : revues de la PR 2, rien de bloquant. Corrigé : garde prouvée seule (droit rendu dans une transaction annulée), droits vérifiés rôle par rôle, attente de verrou ciblée sur la fermeture, commentaires périmés. Laissé : `get_consent_info` ne regarde que l'échéance, sans effet (le serveur pose toujours statut et échéance ensemble). Après `db:migrate`, relire en prod `has_any_column_privilege(…, 'UPDATE')`. PR 2 en brouillon jusqu'au `deploy:prod`.

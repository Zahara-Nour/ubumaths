# Chantier `ecarts-evaluation-dernier-cours`

## Reprendre ici

_Mis à jour le 2026-12-27, aucune PR._

- **État** : L281 vérifié dans le code, toujours vrai ; rien codé
- **Prochaine action** : réponse de David à Q1, puis tests d'intégration rouges, puis migration
- **En attente de David** : Q1 (jusqu'à quand le sujet attend), qui vaut aussi question d'accès
- **Pièges** : `skipped` est posé par la base seule ; repartir du corps de `journal_session_end_at` de `20261227102225` ; `horaires-cours-particuliers` (PR 5) a une migration en cours, lister avant `db:migrate`
- **Worktree / branche** : `ubumaths-wt-ecarts-evaluation-dernier-cours`, `fix/ecarts-evaluation-dernier-cours`

## Écart L281, vérifié

`journal_session_end_at` : aucun cours prévu ce jour-là → fin du prochain cours prévu ; aucun
prochain cours → règle d'origine (créneau hebdomadaire, grille de l'école, sinon lendemain 0 h).
Le sujet s'ouvre alors, énoncé et correction, sans que l'évaluation ait eu lieu.

## Phase 0

**Q1 (posée le 2026-12-27)** : sans cours suivant, jusqu'à quand le sujet attend-il ?

- **A (recommandée)** : jusqu'à la fin du prochain cours que David ajoutera, sans date limite. Pour
  le montrer avant, David retire l'encadré Évaluation ou corrige la séance. Contrepartie : une
  évaluation notée un jour où aucun cours n'est inscrit reste cachée elle aussi.
- **B** : pareil, mais il s'ouvre de lui-même après un délai (par exemple 30 jours).

Inchangé dans les deux cas : cours qui a lieu (ouverture à sa fin), cours suivant déjà prévu
(ouverture à la fin de celui-ci), séances d'avant la saisie des cours, classes d'école.

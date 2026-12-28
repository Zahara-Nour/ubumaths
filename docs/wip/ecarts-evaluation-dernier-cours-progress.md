# Chantier `ecarts-evaluation-dernier-cours`

## Reprendre ici

_Mis à jour le 2026-12-28, aucune PR._

- **État** : migration `20261228050538` écrite, tests rouges sans elle puis verts (70), typecheck à 0
- **Prochaine action** : revues (code, sécurité), PR, merge, `db:migrate`, clôture du lot
- **En attente de David** : rien
- **Pièges** : `skipped` est posé par la base seule ; repartir du corps de `journal_session_end_at` de `20261227102225` ; lister les migrations en attente avant `db:migrate` (`horaires-cours-particuliers` PR 5)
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

**Réponse de David (2026-12-28) : A**, sans limite. Question d'accès tranchée du même coup :
personne ne lit rien de plus, l'élève et le lien public lisent plus tard.

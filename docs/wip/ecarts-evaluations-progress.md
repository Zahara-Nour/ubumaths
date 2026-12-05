# Lot d'écarts `evaluations` : D22, D23

## Reprendre ici

_Mis à jour le 2026-12-05, à l'ouverture du lot._

- **État** : phase 0 posée à David (D22 archiver, D23 donner à des élèves), rien de codé.
- **Prochaine action** : réponse de David → tests rouges → code → revue (`code-reviewer` +
  `security-auditor` : affectation à des élèves = données d'élèves) → PR.
- **En attente de David** : les questions de la phase 0 ci-dessous.
- **Pièges en cours** : un contrôle archivé disparaît pour l'élève (`student_can_read_evaluation`
  exige `published`), notes comprises ; `notifyNewAssessment` ne prévient que les classes si on
  lui passe classes ET élèves ; la policy d'insertion n'accepte qu'un élève présent dans
  `class_members` (n'importe quel statut).
- **Worktree / branche** : `../ubumaths-wt-ecarts-evaluations` · `fix/ecarts-evaluations`.

## Constat (2026-12-05)

- **D22** : `setEvaluationStatus` sait écrire `archived`, mais seule l'action `publish` de
  `dashboard/teacher/assessments/+page.server.ts` l'appelle. La carte (`EvaluationCard.svelte`)
  n'a de boutons que pour `draft` (Modifier, Publier) et `published` (Assigner, Résultats) : un
  contrôle archivé n'a plus aucun bouton, pas même « Résultats ».
- **D23** : la base et `assignEvaluation` savent déjà donner un contrôle à un élève
  (`evaluation_assignments.student_id`, policy `evaluation_assignments_insert_owner`) ; la page
  `[id]/assign` sait même afficher une affectation « élève individuel ». Seuls manquent le choix
  des élèves à l'écran et l'action `assign` qui ne lit que `class_ids`. Pas de migration a priori.

## Phase 0

Voir le message à David du 2026-12-05 (questions reprises ici à sa réponse).

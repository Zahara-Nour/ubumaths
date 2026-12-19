---
title: Lot d'écarts exercices-3
date: 2026-12-19
status: en cours
---

## Reprendre ici

_Mis à jour le 2026-12-19, phase 0 posée._

- **État** : lot pris (L222, L223, L225), écarts vérifiés dans le code, rien codé.
- **Prochaine action** : réponses de David à la phase 0, puis tests rouges.
- **En attente de David** : phase 0 (L222 accents ; L223 question d'accès ; L225 corriger ou
  ranger).
- **Pièges** : pile de test partagée (exit 2 = attendre).
- **Worktree / branche** : `ubumaths-wt-ecarts-exercices-3` · `fix/ecarts-exercices-3`.

## Journal

### 2026-12-19 : vérification des écarts

- **L222** confirmé dans le code : `getExercises` et `getTeacherExercises`
  (`src/lib/server/exercises.ts`) passent l'expression `to_tsvector(…)` comme nom de colonne à
  `textSearch` ; PostgREST la refuse. Le champ dit « Titre ou source... ».
- **L223** confirmé : les policies d'écriture de `exercise_completions`
  (`20260912150000_archived_members_lose_exercise_access.sql`) ne contrôlent que `student_id` et
  l'accès à l'exercice, jamais `assignment_id`.
- **L225** : `view_count` n'est affiché nulle part (ni élève, ni prof) ; seul l'export RGPD le
  rend.

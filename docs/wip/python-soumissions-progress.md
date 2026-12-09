# Chantier « python-soumissions » — les soumissions des exercices Python échouent

## Reprendre ici

_Mis à jour le 2026-12-09, PR du correctif ouverte._

- **État** : phase 0 validée par David (piste A). Migration `20261209224228_python_maitrise_trigger_definer` (déclencheur SECURITY DEFINER + garde `student_id = auth.uid()`), test `python-soumission-maitrise.test.ts` (rouge sans la migration, vert avec), test archivé retourné. Revue `code-reviewer` + `security-auditor` : aucun bloquant. Vu à l'écran (Chromium, base locale) : deux soumissions 201, badge « Maîtrisé ».
- **Prochaine action** : CI verte → merge → `db:migrate` (4 conditions réunies) depuis le dépôt principal à jour.
- **En attente de David** : deux défauts PRÉEXISTANTS relevés par l'audit, hors de ce correctif (section « Suites possibles »).
- **Pièges en cours** : `db:migrate` pousse tout ce qui est en attente → `migration list --linked` avant.
- **Worktree / branche** : `../ubumaths-wt-python-soumissions`, `fix/python-soumissions`.

## Le défaut

`python_exercise_mastery` n'a **aucune policy INSERT**, et le trigger
`update_python_mastery_on_submission` qui l'alimente est **SECURITY INVOKER** : toute soumission
d'exercice Python échoue, pour tout élève. Signalé (abstention) dans la migration
`supabase/migrations/20260912170000_archived_members_lose_python_access.sql` ; la prod comptait
alors zéro soumission depuis l'origine. Aucune migration plus récente ne touche ce trigger
(vérifié le 2026-12-09). Contexte : [exercices Python](../systeme/python/README.md).

## Phase 0 (posée le 2026-12-09)

Piste A (recommandée) : le trigger passe en SECURITY DEFINER (`search_path` avec `pg_temp`), aucune policy ajoutée. Il n'écrit que pour `NEW.student_id`, et les deux policies INSERT de `python_exercise_submissions` exigent `student_id = auth.uid()`.
Piste B (écartée) : policy INSERT/UPDATE élève sur sa ligne de maîtrise → l'élève pourrait se déclarer « maîtrisé » sans rien rendre.

## Phase 0 validée (2026-12-09)

David a validé les cinq comportements et la piste A.

## Suites possibles (relevées par `security-auditor`, préexistantes, non traitées)

1. Un élève peut forger `is_correct: true` par un POST direct à PostgREST et obtenir « maîtrisé » ; ce chemin contourne aussi `requireConsent` et la validation Zod de l'endpoint. Assumé par l'[ADR 0010](../adr/0010-pas-de-reverification-serveur-python.md) (pas de revérification serveur).
2. `max_attempts` se contourne : la policy `_insert` accepte `assignment_id IS NULL` sur un exercice distribué, et `check_max_attempts` ne compte que les soumissions avec distribution.

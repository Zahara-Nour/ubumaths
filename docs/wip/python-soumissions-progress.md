# Chantier « python-soumissions » — les soumissions des exercices Python échouent

## Reprendre ici

_Mis à jour le 2026-12-09 : défaut constaté, phase 0 posée à David._

- **État** : défaut confirmé (prod en lecture seule, 2026-12-09) : 0 soumission, 0 ligne de maîtrise, 36 exercices tous publics, 0 distribution ; trigger `update_python_mastery_on_submission` SECURITY INVOKER (`prosecdef = false`), `python_exercise_mastery` n'a que deux policies SELECT.
- **Prochaine action** : réponse de David à la phase 0 (section « Phase 0 » ci-dessous), puis tests d'intégration rouges, migration, `security-auditor`.
- **En attente de David** : phase 0 (comportements + question d'accès, piste A recommandée).
- **Pièges en cours** : `tests/integration/archived-member-python-access.test.ts` asserte aujourd'hui le défaut (lignes ~226-256, TODO) → à retourner dans la même PR ; nouvelle fonction DEFINER → liste blanche `tests/integration/fixtures/fonctions-definer-verifiees.ts`.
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

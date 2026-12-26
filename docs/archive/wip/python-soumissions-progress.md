# Chantier « python-soumissions » — les soumissions des exercices Python échouent

## Reprendre ici

_Mis à jour le 2026-12-10 : chantier CLOS._

- **État** : clos. Correctif #3823 mergé, migration `20261209224228` en prod. Durable versé dans `docs/systeme/python/README.md` (Mastery automatique, Lacunes connues) et `docs/systeme/base-de-donnees.md` (§ Python).
- **Suites** (décision de David le 2026-12-10, sur recommandation) : verdict client falsifiable → rien (ADR 0010) ; consentement non vérifié par la base → futur chantier transversal ; `max_attempts` → plus tard, quand la limite servira.

## Le défaut

`python_exercise_mastery` n'a **aucune policy INSERT**, et le trigger
`update_python_mastery_on_submission` qui l'alimente est **SECURITY INVOKER** : toute soumission
d'exercice Python échoue, pour tout élève. Signalé (abstention) dans la migration
`supabase/migrations/20260912170000_archived_members_lose_python_access.sql` ; la prod comptait
alors zéro soumission depuis l'origine. Aucune migration plus récente ne touche ce trigger
(vérifié le 2026-12-09). Contexte : [exercices Python](../../systeme/python/README.md).

## Phase 0 (posée le 2026-12-09)

Piste A (recommandée) : le trigger passe en SECURITY DEFINER (`search_path` avec `pg_temp`), aucune policy ajoutée. Il n'écrit que pour `NEW.student_id`, et les deux policies INSERT de `python_exercise_submissions` exigent `student_id = auth.uid()`.
Piste B (écartée) : policy INSERT/UPDATE élève sur sa ligne de maîtrise → l'élève pourrait se déclarer « maîtrisé » sans rien rendre.

## Phase 0 validée (2026-12-09)

David a validé les cinq comportements et la piste A.

## Suites possibles (relevées par `security-auditor`, préexistantes, non traitées)

1. Un élève peut forger `is_correct: true` par un POST direct à PostgREST et obtenir « maîtrisé » ; ce chemin contourne aussi `requireConsent` et la validation Zod de l'endpoint. Assumé par l'[ADR 0010](../../adr/0010-pas-de-reverification-serveur-python.md) (pas de revérification serveur).
2. `max_attempts` se contourne : la policy `_insert` accepte `assignment_id IS NULL` sur un exercice distribué, et `check_max_attempts` ne compte que les soumissions avec distribution.

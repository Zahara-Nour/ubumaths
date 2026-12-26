-- ============================================================================
-- Exercices Blocs : totaux des essais par élève, agrégés en base
-- ============================================================================
-- Chantier blockly-playground, PR 3a (docs/wip/blockly-playground-progress.md, § 12, revue 2).
-- Le tableau des résultats du prof relisait tous les essais d'un exercice : PostgREST coupe
-- à 1 000 lignes (`max_rows`), un exercice très essayé était donc compté faux. La fonction
-- rend une ligne par élève : nombre d'essais, au moins un réussi, date du dernier.
--
-- ── QUESTION D'ACCÈS ────────────────────────────────────────────────────────
-- Personne ne lit rien de neuf : SECURITY INVOKER, la RLS de l'appelant s'applique aux essais
-- (le prof : tous ; l'élève : les siens ; l'admin et anon : rien). Seuls des totaux de lignes
-- déjà lisibles sortent.
--
-- ── ADDITIVE ────────────────────────────────────────────────────────────────
-- Une fonction neuve, aucune donnée touchée.
--
-- ── ROLLBACK ────────────────────────────────────────────────────────────────
--   DROP FUNCTION IF EXISTS public.blockly_exercise_attempt_totals(uuid);

CREATE FUNCTION public.blockly_exercise_attempt_totals(p_exercise_id uuid)
RETURNS TABLE (student_id uuid, attempts integer, any_correct boolean, last_attempt_at timestamptz)
LANGUAGE sql
STABLE
SECURITY INVOKER
SET search_path = public, pg_temp
AS $$
  SELECT a.student_id, count(*)::integer, bool_or(a.is_correct), max(a.created_at)
  FROM public.blockly_exercise_attempts a
  WHERE a.exercise_id = p_exercise_id
  GROUP BY a.student_id;
$$;

COMMENT ON FUNCTION public.blockly_exercise_attempt_totals(uuid) IS
  'Totaux des essais Blocs d''un exercice, par élève. SECURITY INVOKER : la RLS des essais s''applique.';

REVOKE ALL ON FUNCTION public.blockly_exercise_attempt_totals(uuid) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.blockly_exercise_attempt_totals(uuid) TO authenticated;

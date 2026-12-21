-- Validation d'une énigme à la main : la tentative est verrouillée (écart L216)
-- ============================================================================
--
-- Deux validations simultanées de la même tentative (double clic du prof, deux onglets)
-- lisaient toutes les deux « en attente » et passaient : la seconde écrasait le verdict
-- (« faux » après « juste », gidouille versée) et `gidouilles_awarded`. La lecture de la
-- tentative prend maintenant `FOR UPDATE` : la seconde attend la première, relit la
-- tentative déjà validée et échoue sur « Attempt not found or already validated ».
-- (La gidouille en double du même registre est déjà fermée par le verrou consultatif de
-- `credit_daily_game_reward`, 20261219210445.)
--
-- Phase 0 : proposition acceptée par David le 2026-12-21
-- (docs/wip/ecarts-gidouille-concurrence-progress.md).
--
-- Qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
--   Rien de neuf : aucune table, aucune policy, aucun droit ; même garde de l'appelant.
-- Prouvé par tests/integration/enigme-validee-a-la-main.test.ts (test L216).
--
-- Additive : une fonction réécrite ; aucune donnée touchée.
--
-- Rollback : remettre `validate_riddle_attempt` telle que dans
--   20261218233308_enigme_validee_a_la_main_plafond_du_jour.sql (sans le FOR UPDATE).

-- Copie de 20261218233308 ; un seul changement : FOR UPDATE sur la lecture de la tentative
CREATE OR REPLACE FUNCTION public.validate_riddle_attempt(
  p_attempt_id uuid,
  p_is_correct boolean
)
 RETURNS TABLE(success boolean, theoretical_reward numeric, actual_reward numeric, is_first_win boolean, week_best_reward numeric)
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $function$
DECLARE
  v_student_id UUID;
  v_riddle_id UUID;
  v_difficulty INTEGER;
  v_attempt_number INTEGER;
  v_answered_at TIMESTAMPTZ;
  v_theoretical_gidouilles NUMERIC(10,2);
  v_actual_gidouilles NUMERIC(10,2) := 0;
  v_is_first_win BOOLEAN;
  v_week_best NUMERIC(10,2) := 0;
  v_school_id UUID;
  v_reward RECORD;
BEGIN
  -- SECURITY: only a teacher or admin may validate riddle attempts.
  IF NOT public.is_teacher_or_admin() THEN
    RAISE EXCEPTION 'unauthorized' USING ERRCODE = '42501';
  END IF;

  SELECT ra.student_id, ra.riddle_id, ra.attempt_number, ra.created_at
  INTO v_student_id, v_riddle_id, v_attempt_number, v_answered_at
  FROM riddle_attempts ra
  WHERE ra.id = p_attempt_id AND ra.is_correct IS NULL -- Only validate pending attempts
  -- L216 : une validation simultanée de la même tentative attend celle-ci, puis ne la
  -- trouve plus en attente
  FOR UPDATE;

  IF v_student_id IS NULL THEN
    RAISE EXCEPTION 'Attempt not found or already validated';
  END IF;

  -- Mono-teacher: the sole teacher teaches any enrolled student.
  IF NOT EXISTS (
    SELECT 1 FROM class_members cm
    WHERE cm.student_id = v_student_id
  ) THEN
    RAISE EXCEPTION 'Unauthorized: You do not teach this student';
  END IF;

  SELECT difficulty INTO v_difficulty FROM riddles WHERE id = v_riddle_id;
  IF v_difficulty IS NULL THEN
    RAISE EXCEPTION 'Riddle not found';
  END IF;

  IF NOT p_is_correct THEN
    UPDATE riddle_attempts
    SET is_correct = FALSE, validated_at = NOW(), validated_by = auth.uid()
    WHERE id = p_attempt_id;
    RETURN QUERY SELECT TRUE, 0::NUMERIC(10,2), 0::NUMERIC(10,2), FALSE, 0::NUMERIC(10,2);
    RETURN;
  END IF;

  v_theoretical_gidouilles := public.calculate_riddle_gidouilles(v_difficulty, v_attempt_number)::NUMERIC(10,2);

  -- Première victoire de l'élève sur CETTE énigme ?
  SELECT NOT EXISTS (
    SELECT 1 FROM riddle_attempts ra2
    WHERE ra2.student_id = v_student_id AND ra2.riddle_id = v_riddle_id
      AND ra2.is_correct = TRUE AND ra2.id != p_attempt_id
  ) INTO v_is_first_win;

  UPDATE riddle_attempts
  SET is_correct = TRUE, validated_at = NOW(), validated_by = auth.uid(), gidouilles_awarded = 0
  WHERE id = p_attempt_id;

  -- École de la classe active de l'élève (comme submit_riddle_attempt)
  SELECT DISTINCT c.school_id INTO v_school_id
  FROM class_members cm
  JOIN classes c ON c.id = cm.class_id
  WHERE cm.student_id = v_student_id
    AND cm.status = 'active'
  LIMIT 1;

  -- L203 : plafond du jour et journal, comme une réponse jugée automatiquement. Un
  -- compte qui n'est pas élève (compte de test) ne gagne rien, sans faire échouer la
  -- validation (la fonction interne lèverait une exception).
  IF v_is_first_win AND v_theoretical_gidouilles > 0 AND v_school_id IS NOT NULL
     AND EXISTS (SELECT 1 FROM profiles p WHERE p.id = v_student_id AND p.role = 'student') THEN
    SELECT * INTO v_reward
    FROM public.credit_daily_game_reward(
      v_student_id, 'riddle', p_attempt_id, v_theoretical_gidouilles, v_school_id,
      v_answered_at  -- jour de la réponse, pas de la validation
    );

    v_actual_gidouilles := COALESCE(v_reward.actual_reward, 0);
    v_week_best := COALESCE(v_reward.week_best_reward, v_theoretical_gidouilles);

    UPDATE riddle_attempts
    SET gidouilles_awarded = v_actual_gidouilles
    WHERE id = p_attempt_id;
  END IF;

  RETURN QUERY SELECT TRUE, v_theoretical_gidouilles, v_actual_gidouilles, v_is_first_win, v_week_best;
END;
$function$;
REVOKE EXECUTE ON FUNCTION public.validate_riddle_attempt(uuid, boolean) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.validate_riddle_attempt(uuid, boolean) TO authenticated, service_role;

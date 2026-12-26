-- Énigme validée à la main : même récompense qu'en automatique (écart L203)
-- ========================================================================
--
-- Constat : `validate_riddle_attempt` (le prof valide à la main la réponse d'un élève)
-- versait toute la valeur théorique de l'énigme (difficulté × 3/2/1, jusqu'à 9) par
-- `update_student_gidouilles` à deux arguments : ni le plafond « 1 gidouille par jour
-- et par jeu » de `record_game_reward`, ni ligne au journal de l'élève
-- (`gidouilles_activity`). Une réponse jugée automatiquement rapporte au plus 1.
--
-- Décision de David (2026-12-19) : même règle qu'en automatique.
--
-- `record_game_reward` ne peut pas être appelée depuis `validate_riddle_attempt` : sa
-- garde n'admet que le client service ou l'élève lui-même, et l'appelant est ici le
-- prof. Son corps passe donc, sans la garde de l'appelant, dans une fonction INTERNE,
-- `credit_daily_game_reward`, qu'aucun rôle d'API n'exécute ; les deux fonctions
-- l'appellent (le propriétaire `postgres` garde le droit d'exécution).
--
-- Question d'accès (tranchée par David le 2026-12-19) : personne ne gagne d'accès. La
-- fonction interne n'est exécutable ni par anon, ni par un compte connecté, ni par le
-- client service. Le prof perd le pouvoir de verser jusqu'à 9 gidouilles par
-- validation ; un élève sans classe active dans une école ne touche rien, comme en
-- automatique.
--
-- Nouveau, conséquence de « même règle » (revue du 2026-12-19, signalé à David) :
-- l'ancienne validation n'écrivait rien dans `weekly_best_rewards` ; désormais la valeur
-- théorique (jusqu'à 9) y entre, et `award_weekly_best_bonuses` la verse en fin de
-- semaine si c'est la meilleure de l'élève pour les énigmes, comme en automatique.
-- Jour compté : celui de la RÉPONSE de l'élève (`riddle_attempts.created_at`), pas celui
-- de la validation (décision de David, 2026-12-19) : un prof qui valide en retard ne fait
-- pas perdre la gidouille de chaque jour. Le record va à la semaine de la réponse ; si le
-- bonus de cette semaine est déjà versé, il n'est pas recalculé (validation très tardive).
--
-- Additive : une fonction de plus, deux fonctions réécrites, aucune donnée touchée.
--
-- Rollback :
--   1. remettre `record_game_reward` telle que dans
--      20261016100200_recompenses_jeux_par_le_serveur.sql (corps complet, garde comprise) ;
--   2. remettre `validate_riddle_attempt` telle que dans
--      20260902091000_security_rpc_caller_guards.sql, puis
--      ALTER FUNCTION public.validate_riddle_attempt(uuid, boolean)
--        SET search_path = public, pg_temp;  -- (20261003210000_rpc_lot4_hygiene)
--   3. DROP FUNCTION public.credit_daily_game_reward(uuid, text, uuid, numeric, uuid, timestamptz);

-- ============================================================================
-- 1. Fonction interne : le cœur de record_game_reward, sans garde de l'appelant
-- ============================================================================

CREATE FUNCTION public.credit_daily_game_reward(
  p_student_id uuid,
  p_game_type text,
  p_game_id uuid,
  p_theoretical_reward numeric,
  p_school_id uuid,
  -- Moment de la partie (jour compté) ; NULL = maintenant
  p_played_at timestamptz DEFAULT NULL
)
 RETURNS TABLE(actual_reward numeric, is_first_win boolean, week_best_reward numeric)
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $function$
DECLARE
  v_timezone TEXT;
  v_first_day INTEGER;
  v_game_date DATE;
  v_week_start DATE;
  v_week_end DATE;
  v_is_first_win BOOLEAN;
  v_actual_reward NUMERIC(10,2);
  v_best_reward NUMERIC(10,2);
  v_student_role TEXT;
  v_class_id UUID;
BEGIN
  -- Aucune garde de l'appelant ICI : aucun rôle d'API n'exécute cette fonction
  -- (REVOKE plus bas). Les appelants la gardent : record_game_reward (client service
  -- ou l'élève lui-même), validate_riddle_attempt (prof ou admin).

  -- Seul un élève gagne des récompenses de jeu
  SELECT role INTO v_student_role FROM profiles WHERE id = p_student_id;
  IF v_student_role != 'student' THEN
    RAISE EXCEPTION 'Unauthorized: Only students can earn game rewards';
  END IF;

  IF p_game_type NOT IN ('minesweeper', 'riddle', '2048', 'mathemo') THEN
    RAISE EXCEPTION 'Invalid game_type: must be minesweeper, riddle, 2048, or mathemo, got %', p_game_type;
  END IF;

  IF p_theoretical_reward < 0 OR p_theoretical_reward > 1000 THEN
    RAISE EXCEPTION 'Invalid theoretical_reward: must be between 0 and 1000, got %', p_theoretical_reward;
  END IF;

  -- Classe active de l'élève, pour que le prof voie la ligne du journal
  SELECT cm.class_id INTO v_class_id
  FROM class_members cm
  WHERE cm.student_id = p_student_id
    AND cm.status = 'active'
  LIMIT 1;

  SELECT timezone, COALESCE((timetable->'week_config'->>'first_day')::INTEGER, 1)
  INTO v_timezone, v_first_day
  FROM schools
  WHERE id = p_school_id;

  IF v_timezone IS NULL THEN
    RAISE EXCEPTION 'School % not found', p_school_id;
  END IF;

  -- Jour du jeu dans le fuseau de l'école (celui de la partie, à défaut maintenant)
  v_game_date := (COALESCE(p_played_at, NOW()) AT TIME ZONE v_timezone)::DATE;

  SELECT w.week_start, w.week_end
  INTO v_week_start, v_week_end
  FROM calculate_week_boundaries(v_game_date, COALESCE(v_first_day, 1)) w;

  -- Première victoire du jour POUR CE JEU ? (verrou sur les lignes du jour)
  SELECT NOT EXISTS (
    SELECT 1
    FROM daily_game_rewards
    WHERE student_id = p_student_id
      AND game_date = v_game_date
      AND game_type = p_game_type
      AND is_first_win_of_day = TRUE
    FOR UPDATE
  ) INTO v_is_first_win;

  v_actual_reward := CASE WHEN v_is_first_win THEN 1 ELSE 0 END;

  INSERT INTO daily_game_rewards (
    student_id, game_date, game_type, game_id,
    theoretical_reward, actual_reward, is_first_win_of_day, week_start
  ) VALUES (
    p_student_id, v_game_date, p_game_type, p_game_id,
    p_theoretical_reward, v_actual_reward, v_is_first_win, v_week_start
  );

  -- Meilleure récompense théorique de la semaine, par jeu
  INSERT INTO weekly_best_rewards (
    student_id, week_start, week_end,
    best_theoretical_reward, best_reward_game_type, best_reward_game_id
  ) VALUES (
    p_student_id, v_week_start, v_week_end,
    p_theoretical_reward, p_game_type, p_game_id
  )
  ON CONFLICT (student_id, week_start, best_reward_game_type)
  DO UPDATE SET
    best_theoretical_reward = GREATEST(
      weekly_best_rewards.best_theoretical_reward,
      EXCLUDED.best_theoretical_reward
    ),
    best_reward_game_id = CASE
      WHEN EXCLUDED.best_theoretical_reward > weekly_best_rewards.best_theoretical_reward
      THEN EXCLUDED.best_reward_game_id
      ELSE weekly_best_rewards.best_reward_game_id
    END,
    updated_at = NOW()
  RETURNING best_theoretical_reward INTO v_best_reward;

  IF v_is_first_win THEN
    UPDATE profiles
    SET gidouilles = gidouilles + v_actual_reward
    WHERE id = p_student_id;

    -- Journal de l'élève, avec sa classe pour que le prof le voie
    INSERT INTO gidouilles_activity (
      student_id, class_id, delta, reason, created_by
    ) VALUES (
      p_student_id, v_class_id, v_actual_reward::INTEGER,
      'daily_game_reward:' || p_game_type, NULL
    );
  END IF;

  RETURN QUERY SELECT v_actual_reward, v_is_first_win, v_best_reward;
END;
$function$;

-- Aucun rôle d'API : seuls record_game_reward et validate_riddle_attempt (propriétaire
-- postgres) l'appellent. Supabase donne EXECUTE à anon, authenticated et service_role
-- sur toute fonction neuve : on le retire explicitement à chacun.
REVOKE ALL ON FUNCTION public.credit_daily_game_reward(uuid, text, uuid, numeric, uuid, timestamptz)
  FROM PUBLIC, anon, authenticated, service_role;

-- ============================================================================
-- 2. record_game_reward : sa garde, puis la fonction interne
-- ============================================================================
-- Même signature, même garde, même résultat qu'avant ; CREATE OR REPLACE garde ses
-- droits (client service seulement depuis 20261016100200).

CREATE OR REPLACE FUNCTION public.record_game_reward(p_student_id uuid, p_game_type text, p_game_id uuid, p_theoretical_reward numeric, p_school_id uuid)
 RETURNS TABLE(actual_reward numeric, is_first_win boolean, week_best_reward numeric)
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $function$
BEGIN
  -- Appelant : le client service (routes des jeux) ou l'élève lui-même
  IF coalesce((SELECT auth.role()), '') <> 'service_role'
     AND (SELECT auth.uid()) IS DISTINCT FROM p_student_id THEN
    RAISE EXCEPTION 'Unauthorized: You can only record rewards for yourself';
  END IF;

  RETURN QUERY
  SELECT r.actual_reward, r.is_first_win, r.week_best_reward
  FROM public.credit_daily_game_reward(
    p_student_id, p_game_type, p_game_id, p_theoretical_reward, p_school_id
  ) r;
END;
$function$;

-- ============================================================================
-- 3. validate_riddle_attempt : la récompense passe par la fonction interne
-- ============================================================================
-- Garde inchangée (prof ou admin, élève inscrit dans une classe). Ce qui change :
-- une bonne réponse, première victoire de l'élève sur CETTE énigme, est récompensée
-- comme en automatique (submit_riddle_attempt) : école de la classe active, plafond
-- du jour, journal. Sans école : rien, comme en automatique.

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
  WHERE ra.id = p_attempt_id AND ra.is_correct IS NULL; -- Only validate pending attempts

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

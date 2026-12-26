-- Bonus de la semaine : un compte connecté sans profil est refusé (écart L269)
-- ============================================================================
--
-- Question d'accès validée par David le 2026-12-25
-- (docs/wip/ecarts-bonus-semaine-garde-progress.md).
--
-- La garde de `award_weekly_best_bonuses` comparait le rôle par `!=`. Pour un compte connecté
-- resté sans profil, le rôle est NULL, la comparaison aussi, et l'appel passait : ce compte
-- pouvait verser à tous les élèves les bonus de la semaine en cours.
--
-- Qui pourra faire quoi, qu'il ne pouvait pas faire avant ?
--   Personne ne gagne rien. Un compte sans profil ne peut plus déclencher les bonus. L'admin et
--   la tâche planifiée (appel sans utilisateur) le peuvent toujours ; élèves et prof restent
--   refusés. Aucune lecture ne change.
-- Prouvé par tests/integration/bonus-semaine-garde.test.ts.
--
-- Additive : une fonction réécrite, droits EXECUTE inchangés ; aucune donnée touchée.
--
-- Rollback : remettre `award_weekly_best_bonuses` telle que dans
--   20261223215719_epures_achras_gidouilles.sql.

-- Copie de 20261223215719 ; un seul changement : la garde de l'appelant
CREATE OR REPLACE FUNCTION public.award_weekly_best_bonuses(p_week_start date, p_week_end date)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $function$
DECLARE
  v_caller_role TEXT;
  v_bonus_count INTEGER := 0;
  v_record RECORD;
  v_class_id UUID;
  -- Notification grouping
  v_notif_data JSONB := '{}'::JSONB;
  v_student_id UUID;
  v_game_entry RECORD;
  v_total_reward NUMERIC;
  v_game_label TEXT;
  v_message TEXT;
BEGIN
  SELECT role INTO v_caller_role FROM profiles WHERE id = auth.uid();

  -- IS DISTINCT FROM, pas != : sans profil, le rôle est NULL et != laisserait passer.
  -- auth.uid() NULL = tâche planifiée (anon n'a pas EXECUTE).
  IF auth.uid() IS NOT NULL AND v_caller_role IS DISTINCT FROM 'admin' THEN
    RAISE EXCEPTION 'Unauthorized: Only admins can award weekly bonuses';
  END IF;

  IF p_week_end <= p_week_start THEN
    RAISE EXCEPTION 'Invalid week boundaries: end (%) must be after start (%)', p_week_end, p_week_start;
  END IF;

  FOR v_record IN
    SELECT student_id, best_reward_game_type, best_theoretical_reward
    FROM weekly_best_rewards
    WHERE week_start = p_week_start
      AND week_end = p_week_end
      AND bonus_awarded_at IS NULL
      AND best_theoretical_reward > 0
      -- Lecture seule (décision du 2026-10-10) : pas de bonus automatique.
      AND public.has_full_access(student_id)
    ORDER BY student_id, best_reward_game_type
    FOR UPDATE
  LOOP
    SELECT cm.class_id INTO v_class_id
    FROM class_members cm
    WHERE cm.student_id = v_record.student_id
      AND cm.status = 'active'
    LIMIT 1;

    UPDATE profiles
    SET gidouilles = gidouilles + v_record.best_theoretical_reward
    WHERE id = v_record.student_id;

    INSERT INTO gidouilles_activity (
      student_id, class_id, delta, reason, created_by
    ) VALUES (
      v_record.student_id, v_class_id,
      v_record.best_theoretical_reward,
      'weekly_best_game_bonus:' || v_record.best_reward_game_type, NULL
    );

    UPDATE weekly_best_rewards
    SET bonus_awarded = v_record.best_theoretical_reward,
        bonus_awarded_at = NOW(),
        updated_at = NOW()
    WHERE student_id = v_record.student_id
      AND week_start = p_week_start
      AND best_reward_game_type = v_record.best_reward_game_type;

    IF NOT v_notif_data ? v_record.student_id::TEXT THEN
      v_notif_data := v_notif_data || jsonb_build_object(
        v_record.student_id::TEXT,
        jsonb_build_array(jsonb_build_object(
          'game', v_record.best_reward_game_type,
          'reward', v_record.best_theoretical_reward
        ))
      );
    ELSE
      v_notif_data := jsonb_set(
        v_notif_data,
        ARRAY[v_record.student_id::TEXT],
        (v_notif_data -> v_record.student_id::TEXT) || jsonb_build_array(jsonb_build_object(
          'game', v_record.best_reward_game_type,
          'reward', v_record.best_theoretical_reward
        ))
      );
    END IF;

    v_bonus_count := v_bonus_count + 1;
  END LOOP;

  FOR v_student_id IN
    SELECT key::UUID FROM jsonb_each(v_notif_data) AS kv(key, value)
  LOOP
    v_total_reward := 0;
    v_message := E'Récompenses hebdomadaires pour tes jeux :\n\n';

    FOR v_game_entry IN
      SELECT value FROM jsonb_array_elements(v_notif_data -> v_student_id::TEXT) AS value
    LOOP
      v_game_label := CASE (v_game_entry.value ->> 'game')
        WHEN 'minesweeper' THEN 'Démineur'
        WHEN 'riddle' THEN 'Énigme'
        WHEN '2048' THEN '2048'
        WHEN 'mathemo' THEN 'Mathémo'
        WHEN 'comptes' THEN 'Comptes de Mère Ubu'
        WHEN 'cache_cache' THEN 'Cache-cache'
        WHEN 'epures' THEN 'Épures d’Achras'
        ELSE (v_game_entry.value ->> 'game')
      END;
      v_message := v_message || format(
        E'  • %s : %s gidouille(s)\n',
        v_game_label,
        ROUND((v_game_entry.value ->> 'reward')::NUMERIC, 2)
      );
      v_total_reward := v_total_reward + (v_game_entry.value ->> 'reward')::NUMERIC;
    END LOOP;

    v_message := v_message || format(
      E'\nTotal : %s gidouille(s) pour la semaine du %s au %s.\nContinue comme ça !',
      ROUND(v_total_reward, 2),
      TO_CHAR(p_week_start, 'DD/MM/YYYY'),
      TO_CHAR(p_week_end, 'DD/MM/YYYY')
    );

    INSERT INTO notifications (
      title, message, type, is_system,
      system_event_type, target_type, target_user_ids
    ) VALUES (
      'Récompense hebdomadaire Jeux',
      v_message,
      'info',
      true,
      'weekly_best_bonus',
      'users',
      ARRAY[v_student_id]
    );
  END LOOP;

  RETURN v_bonus_count;
END;
$function$;

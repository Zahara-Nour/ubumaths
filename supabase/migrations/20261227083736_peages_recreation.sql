-- Les Péages d'Empoche-les-Bains : gidouille, grilles du jour et classement (chantier peages, PR 3)
-- ================================================================================================
--
-- Phase 0 et question d'accès validées par David le 2026-12-27
-- (docs/wip/peages-progress.md, § PR 3).
--
-- 1. Le type de jeu `peages` rapporte comme les autres : 1 gidouille à la première grille réussie
--    du jour, et la meilleure de la semaine (valeur 1 à 6). Liste blanche, contraintes et
--    libellés élargis. Seul le serveur l'appelle, après avoir refait le calcul du chemin.
-- 2. `peages_daily_wins` : les jours où l'élève a réussi le Péage ou l'Écluse du jour (une ligne
--    par jour, sans dire lequel des deux). Écrite par le serveur seul.
-- 3. `peages_school_leaderboard` : le classement de l'école, jours réussis dans le mois (Paris).
--    Même forme que `epures_school_leaderboard` (20261224015157).
--
-- Qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
--   - un élève : ses propres jours réussis ; pour les élèves de SON école qui en ont ce mois-ci
--     (hors comptes de test), rang, prénom, nombre et `is_me` : ni identifiant ni date ;
--   - tout compte connecté rattaché à l'école (`my_school()`), prof compris : ce même
--     classement ; aucune policy de lecture de la table pour lui ;
--   - personne d'une autre école ; anon : rien.
-- Prouvé par tests/integration/peages-recreation.test.ts.
--
-- Additive : une table et une fonction neuves, trois fonctions réécrites, deux contraintes CHECK
-- élargies ; aucune donnée touchée.
--
-- Rollback :
--   1. DROP FUNCTION public.peages_school_leaderboard(integer);
--      DROP TABLE public.peages_daily_wins;
--   2. remettre `credit_daily_game_reward` et `generate_reward_event_description` telles que dans
--      20261223215719, `award_weekly_best_bonuses` telle que dans 20261225153130 ;
--   3. supprimer les lignes `peages` de daily_game_rewards et weekly_best_rewards, puis remettre
--      les deux contraintes sans 'peages'.

-- ============================================================================
-- 1. Type de jeu `peages`
-- ============================================================================

ALTER TABLE public.daily_game_rewards
  DROP CONSTRAINT daily_game_rewards_game_type_check,
  ADD CONSTRAINT daily_game_rewards_game_type_check
    CHECK (game_type = ANY (ARRAY['minesweeper', 'riddle', '2048', 'mathemo', 'comptes', 'cache_cache', 'epures', 'peages']));

ALTER TABLE public.weekly_best_rewards
  DROP CONSTRAINT weekly_best_rewards_best_reward_game_type_check,
  ADD CONSTRAINT weekly_best_rewards_best_reward_game_type_check
    CHECK (best_reward_game_type = ANY (ARRAY['minesweeper', 'riddle', '2048', 'mathemo', 'comptes', 'cache_cache', 'epures', 'peages']));

-- Copie de 20261223215719 ; un seul changement : liste blanche élargie à `peages`
CREATE OR REPLACE FUNCTION public.credit_daily_game_reward(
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

  IF p_game_type NOT IN ('minesweeper', 'riddle', '2048', 'mathemo', 'comptes', 'cache_cache', 'epures', 'peages') THEN
    RAISE EXCEPTION 'Invalid game_type: must be minesweeper, riddle, 2048, mathemo, comptes, cache_cache, epures or peages, got %', p_game_type;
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

  -- Un appel à la fois par élève, jeu et jour : sans lui, des appels simultanés lisaient
  -- tous « aucune victoire aujourd'hui » (le FOR UPDATE ci-dessous ne verrouille rien
  -- quand aucune ligne n'existe encore) et versaient chacun leur gidouille (audit du
  -- 2026-12-19 : 12 appels simultanés, 12 gidouilles). Verrou relâché à la fin de la
  -- transaction.
  PERFORM pg_advisory_xact_lock(
    hashtextextended(p_student_id::text || ':' || p_game_type || ':' || v_game_date::text, 0)
  );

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

-- Aucun rôle d'API (comme dans 20261218233308) ; CREATE OR REPLACE garde ces droits,
-- répété ici pour ne pas en dépendre.
REVOKE ALL ON FUNCTION public.credit_daily_game_reward(uuid, text, uuid, numeric, uuid, timestamptz)
  FROM PUBLIC, anon, authenticated, service_role;

-- Copie de 20261223215719, deux libellés de plus (seul changement)
CREATE OR REPLACE FUNCTION "public"."generate_reward_event_description"("p_source_table" "text", "p_reason" "text", "p_delta" numeric DEFAULT NULL::numeric) RETURNS "text"
    LANGUAGE "plpgsql" IMMUTABLE
    SET "search_path" TO 'public', 'extensions', 'pg_temp'
    AS $$
BEGIN
    IF p_source_table IN ('gidouilles_history', 'gidouilles_activity') THEN
        IF p_reason IS NULL OR p_reason = '' THEN
            IF p_delta IS NOT NULL AND p_delta > 0 THEN
                RETURN 'Gidouilles gagnées';
            ELSIF p_delta IS NOT NULL AND p_delta < 0 THEN
                RETURN 'Gidouilles dépensées';
            ELSE
                RETURN 'Modification de gidouilles';
            END IF;
        END IF;

        CASE p_reason
            WHEN 'weekly_no_warning' THEN RETURN 'Récompense hebdomadaire (0 avertissement)';
            WHEN 'weekly_best_game_bonus' THEN RETURN 'Récompense hebdomadaire pour les jeux';
            -- Per-game weekly bonus
            WHEN 'weekly_best_game_bonus:minesweeper' THEN RETURN 'Démineur : récompense hebdomadaire';
            WHEN 'weekly_best_game_bonus:riddle' THEN RETURN 'Énigme : récompense hebdomadaire';
            WHEN 'weekly_best_game_bonus:2048' THEN RETURN '2048 : récompense hebdomadaire';
            WHEN 'weekly_best_game_bonus:mathemo' THEN RETURN 'Mathémo : récompense hebdomadaire';
            WHEN 'weekly_best_game_bonus:comptes' THEN RETURN 'Comptes de Mère Ubu : récompense hebdomadaire';
            WHEN 'weekly_best_game_bonus:cache_cache' THEN RETURN 'Cache-cache : récompense hebdomadaire';
            WHEN 'weekly_best_game_bonus:epures' THEN RETURN 'Épures d’Achras : récompense hebdomadaire';
            WHEN 'weekly_best_game_bonus:peages' THEN RETURN 'Péages d’Empoche-les-Bains : récompense hebdomadaire';
            -- Daily rewards
            WHEN 'minesweeper_victory' THEN RETURN 'Victoire au démineur';
            WHEN 'minesweeper_hint' THEN RETURN 'Indice démineur';
            WHEN 'daily_game_reward:minesweeper' THEN RETURN 'Démineur : récompense quotidienne';
            WHEN 'daily_game_reward:riddle' THEN RETURN 'Énigme : récompense quotidienne';
            WHEN 'daily_game_reward:2048' THEN RETURN '2048 : récompense quotidienne';
            WHEN 'daily_game_reward:mathemo' THEN RETURN 'Mathémo : récompense quotidienne';
            WHEN 'daily_game_reward:comptes' THEN RETURN 'Comptes de Mère Ubu : récompense quotidienne';
            WHEN 'daily_game_reward:cache_cache' THEN RETURN 'Cache-cache : récompense quotidienne';
            WHEN 'daily_game_reward:epures' THEN RETURN 'Épures d’Achras : récompense quotidienne';
            WHEN 'daily_game_reward:peages' THEN RETURN 'Péages d’Empoche-les-Bains : récompense quotidienne';
            -- Other
            WHEN 'shop_purchase' THEN RETURN 'Achat en boutique';
            WHEN 'Modifié par professeur' THEN RETURN 'Modifié par professeur';
            ELSE RETURN p_reason;
        END CASE;
    END IF;

    IF p_source_table = 'bonus_history' THEN
        IF p_reason IS NULL OR p_reason = '' THEN
            IF p_delta IS NOT NULL AND p_delta > 0 THEN
                RETURN 'Bonus gagné';
            ELSIF p_delta IS NOT NULL AND p_delta < 0 THEN
                RETURN 'Bonus utilisé';
            ELSE
                RETURN 'Modification de bonus';
            END IF;
        END IF;
        RETURN p_reason;
    END IF;

    IF p_source_table = 'vip_cards_activity' THEN
        CASE p_reason
            WHEN 'drawn' THEN RETURN 'Carte VIP obtenue';
            WHEN 'used' THEN RETURN 'Carte VIP utilisée';
            WHEN 'traded' THEN RETURN 'Carte VIP échangée';
            WHEN 'gained' THEN RETURN 'Carte VIP reçue';
            ELSE RETURN COALESCE(p_reason, 'Activité carte VIP');
        END CASE;
    END IF;

    RETURN COALESCE(p_reason, 'Événement de récompense');
END;
$$;

-- Copie de 20261225153130, libellé `peages` de plus (seul changement)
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
        WHEN 'peages' THEN 'Péages d’Empoche-les-Bains'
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

-- ============================================================================
-- 2. Jours réussis
-- ============================================================================

CREATE TABLE public.peages_daily_wins (
  student_id uuid NOT NULL REFERENCES public.profiles(id) ON DELETE CASCADE,
  -- Date des grilles du jour, à Paris (elles sont tirées de cette date)
  played_on date NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (student_id, played_on)
);

COMMENT ON TABLE public.peages_daily_wins IS
  'Péages d''Empoche-les-Bains : jours où l''élève a réussi le Péage ou l''Écluse du jour (date de Paris). Écrite par le serveur seul (POST /api/games/peages, client service).';

ALTER TABLE public.peages_daily_wins ENABLE ROW LEVEL SECURITY;

-- L'élève lit ses lignes ; aucune policy d'écriture : seul le client service écrit.
CREATE POLICY "Students read own peages daily wins" ON public.peages_daily_wins
  FOR SELECT TO authenticated
  USING (student_id = (SELECT auth.uid()));

REVOKE ALL ON TABLE public.peages_daily_wins FROM anon, authenticated;
GRANT SELECT ON TABLE public.peages_daily_wins TO authenticated;
GRANT ALL ON TABLE public.peages_daily_wins TO service_role;

-- ============================================================================
-- 3. Classement de l'école : jours réussis dans le mois
-- ============================================================================

CREATE FUNCTION public.peages_school_leaderboard(p_limit integer DEFAULT 50)
RETURNS TABLE (
  rank integer,
  firstname text,
  wins bigint,
  is_me boolean
)
LANGUAGE plpgsql
STABLE
SECURITY DEFINER
SET search_path TO 'public', 'pg_temp'
AS $function$
DECLARE
  v_uid    uuid := auth.uid();
  v_school uuid := public.my_school();
  v_limit  int  := least(greatest(coalesce(p_limit, 50), 1), 200);  -- borné à [1, 200]
  -- Premier jour du mois en cours, à Paris (comme les dates des grilles du jour)
  v_month  date := date_trunc('month', (now() AT TIME ZONE 'Europe/Paris'))::date;
BEGIN
  IF v_uid IS NULL OR v_school IS NULL THEN
    RETURN;
  END IF;

  RETURN QUERY
  WITH scores AS (
    SELECT p.id, p.firstname, count(*)::bigint AS n
    FROM public.peages_daily_wins w
    JOIN public.profiles p ON p.id = w.student_id
    WHERE p.role = 'student'
      AND coalesce(p.is_test, false) = false
      AND p.school_id = v_school
      AND w.played_on >= v_month
    GROUP BY p.id, p.firstname
  )
  SELECT rank() OVER (ORDER BY s.n DESC)::int,
         s.firstname,
         s.n,
         s.id = v_uid
  FROM scores s
  ORDER BY s.n DESC, s.firstname
  LIMIT v_limit;
END;
$function$;

REVOKE ALL ON FUNCTION public.peages_school_leaderboard(integer) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.peages_school_leaderboard(integer) TO authenticated, service_role;

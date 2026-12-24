-- =============================================================================
-- Bilan quotidien des élèves réparé (écart V375)
-- =============================================================================
--
-- Décision de David du 2026-12-24 : on répare (Q159, « on n'y touche pas », est levée).
--
-- `run_daily_summaries` (pg_cron, chaque heure ; agit à 18 h dans le fuseau de l'école)
-- n'a jamais envoyé un bilan :
--   1. elle filtrait sur `class_members.is_test`, colonne inexistante → `profiles.is_test` ;
--   2. elle insérait `message = NULL` dans `notifications` (NOT NULL) → un texte court ;
--   3. son `RAISE` final annulait la ligne « failed » de `background_job_runs`
--      → avertissement dans le journal Postgres, la ligne reste ;
--   4. elle arrondissait les gidouilles, qui sont en numeric(10,2) → décimales gardées ;
--   5. relancée à la main dans la même heure, elle aurait échoué sur l'index unique
--      → ON CONFLICT DO NOTHING, sans deuxième notification.
--   6. elle annonçait « 1 reçu » pour un avertissement retiré le jour même → ignoré.
--
-- Accès : inchangé. L'élève lit son bilan ; prof et admin lisent `daily_summaries` par leurs
-- policies d'origine. EXECUTE reste au seul service_role (CREATE OR REPLACE garde les droits,
-- ils sont réaffirmés plus bas). Aucun rattrapage des jours passés.
--
-- `daily_summaries` est vide en prod (lu le 2026-12-24) : élargir integer en numeric(10,2)
-- ne perd rien.
--
-- ROLLBACK : rejouer le corps de `run_daily_summaries` de 20260616220000_baseline_schema.sql
-- (search_path = public, pg_temp), puis
--   ALTER TABLE public.daily_summaries
--     ALTER COLUMN gidouilles_gained TYPE integer,
--     ALTER COLUMN gidouilles_lost TYPE integer;  -- arrondit les décimales
-- =============================================================================

ALTER TABLE public.daily_summaries
	ALTER COLUMN gidouilles_gained TYPE numeric(10, 2),
	ALTER COLUMN gidouilles_lost TYPE numeric(10, 2);

CREATE OR REPLACE FUNCTION public.run_daily_summaries() RETURNS void
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path = public, pg_temp
    AS $$
DECLARE
    v_run_id UUID;
    v_school RECORD;
    v_class RECORD;
    v_summary RECORD;
    v_current_hour INTEGER;
    v_yesterday DATE;
    v_day_of_week INTEGER;
    v_day_start TIMESTAMPTZ;
    v_day_end TIMESTAMPTZ;
    v_has_schedule BOOLEAN;
    v_processed_schools INTEGER := 0;
    v_skipped_schools INTEGER := 0;
    v_processed_classes INTEGER := 0;
    v_total_summaries INTEGER := 0;
    v_class_summaries INTEGER;
BEGIN
    -- Start job run tracking
    v_run_id := start_job_run('daily_summaries', '{}'::jsonb);

    BEGIN
        -- Process each school with distinct timezone
        FOR v_school IN
            SELECT DISTINCT ON (s.id)
                s.id,
                s.name,
                s.timezone
            FROM schools s
            WHERE s.timezone IS NOT NULL
        LOOP
            -- Get current hour in school's timezone
            v_current_hour := EXTRACT(HOUR FROM NOW() AT TIME ZONE v_school.timezone)::INTEGER;

            -- Only process if it's 18:00 local time
            IF v_current_hour != 18 THEN
                v_skipped_schools := v_skipped_schools + 1;
                CONTINUE;
            END IF;

            v_processed_schools := v_processed_schools + 1;

            -- Calculate yesterday in school's timezone
            v_yesterday := ((NOW() AT TIME ZONE v_school.timezone) - INTERVAL '1 day')::DATE;
            v_day_of_week := EXTRACT(DOW FROM v_yesterday)::INTEGER;

            -- Calculate day boundaries for yesterday (timezone-aware)
            v_day_start := (v_yesterday::TIMESTAMP AT TIME ZONE v_school.timezone);
            v_day_end := ((v_yesterday + 1)::TIMESTAMP AT TIME ZONE v_school.timezone) - INTERVAL '1 microsecond';

            -- Process each active class in this school
            FOR v_class IN
                SELECT c.id, c.name
                FROM classes c
                WHERE c.school_id = v_school.id
                  AND c.is_active = true
            LOOP
                -- Check if class had a scheduled lesson yesterday
                SELECT EXISTS (
                    SELECT 1 FROM class_schedules cs
                    WHERE cs.class_id = v_class.id
                      AND cs.day_of_week = v_day_of_week
                ) INTO v_has_schedule;

                IF NOT v_has_schedule THEN
                    CONTINUE;
                END IF;

                v_class_summaries := 0;

                -- ============================================================
                -- OPTIMIZED AGGREGATION: 5 queries per class (not per student)
                -- ============================================================
                FOR v_summary IN
                    WITH students AS (
                        SELECT cm.student_id
                        FROM class_members cm
                        JOIN profiles p ON p.id = cm.student_id
                        WHERE cm.class_id = v_class.id
                          AND cm.status = 'active'
                          -- `is_test` vit sur `profiles`, pas sur `class_members` (V375)
                          AND p.is_test = false
                    ),
                    gidouilles_agg AS (
                        SELECT
                            ga.student_id,
                            COALESCE(SUM(CASE WHEN ga.delta > 0 THEN ga.delta ELSE 0 END), 0) as gained,
                            COALESCE(SUM(CASE WHEN ga.delta < 0 THEN ABS(ga.delta) ELSE 0 END), 0) as lost
                        FROM gidouilles_activity ga
                        WHERE ga.class_id = v_class.id
                          AND ga.created_at >= v_day_start
                          AND ga.created_at <= v_day_end
                        GROUP BY ga.student_id
                    ),
                    bonus_agg AS (
                        SELECT
                            bh.student_id,
                            COALESCE(SUM(CASE WHEN bh.delta > 0 THEN bh.delta ELSE 0 END), 0)::INTEGER as gained,
                            COALESCE(SUM(CASE WHEN bh.delta < 0 THEN ABS(bh.delta) ELSE 0 END), 0)::INTEGER as lost
                        FROM bonus_history bh
                        WHERE bh.class_id = v_class.id
                          AND bh.created_at >= v_day_start
                          AND bh.created_at <= v_day_end
                        GROUP BY bh.student_id
                    ),
                    vip_agg AS (
                        SELECT
                            vca.student_id,
                            COUNT(*) FILTER (WHERE vca.action = 'gained')::INTEGER as gained,
                            COUNT(*) FILTER (WHERE vca.action = 'used')::INTEGER as used
                        FROM vip_cards_activity vca
                        WHERE vca.created_at >= v_day_start
                          AND vca.created_at <= v_day_end
                        GROUP BY vca.student_id
                    ),
                    warnings_issued_agg AS (
                        SELECT
                            sw.student_id,
                            COUNT(*)::INTEGER as issued
                        FROM student_warnings sw
                        WHERE sw.class_id = v_class.id
                          AND sw.created_at >= v_day_start
                          AND sw.created_at <= v_day_end
                          -- Donné par erreur et retiré le jour même : jamais annoncé
                          AND (sw.deleted_at IS NULL OR sw.deleted_at > v_day_end)
                        GROUP BY sw.student_id
                    ),
                    warnings_removed_agg AS (
                        SELECT
                            sw.student_id,
                            COUNT(*)::INTEGER as removed
                        FROM student_warnings sw
                        WHERE sw.class_id = v_class.id
                          AND sw.deleted_at IS NOT NULL
                          AND sw.created_at < v_day_start
                          AND sw.deleted_at >= v_day_start
                          AND sw.deleted_at <= v_day_end
                        GROUP BY sw.student_id
                    )
                    SELECT
                        s.student_id,
                        COALESCE(g.gained, 0) as gidouilles_gained,
                        COALESCE(g.lost, 0) as gidouilles_lost,
                        COALESCE(b.gained, 0) as bonus_gained,
                        COALESCE(b.lost, 0) as bonus_used,
                        COALESCE(v.gained, 0) as vip_cards_gained,
                        COALESCE(v.used, 0) as vip_cards_used,
                        COALESCE(wi.issued, 0) as warnings_issued,
                        COALESCE(wr.removed, 0) as warnings_removed
                    FROM students s
                    LEFT JOIN gidouilles_agg g ON g.student_id = s.student_id
                    LEFT JOIN bonus_agg b ON b.student_id = s.student_id
                    LEFT JOIN vip_agg v ON v.student_id = s.student_id
                    LEFT JOIN warnings_issued_agg wi ON wi.student_id = s.student_id
                    LEFT JOIN warnings_removed_agg wr ON wr.student_id = s.student_id
                    -- Only include students with at least one change
                    WHERE COALESCE(g.gained, 0) > 0
                       OR COALESCE(g.lost, 0) > 0
                       OR COALESCE(b.gained, 0) > 0
                       OR COALESCE(b.lost, 0) > 0
                       OR COALESCE(v.gained, 0) > 0
                       OR COALESCE(v.used, 0) > 0
                       OR COALESCE(wi.issued, 0) > 0
                       OR COALESCE(wr.removed, 0) > 0
                LOOP
                    -- Insert into daily_summaries
                    INSERT INTO daily_summaries (
                        student_id,
                        class_id,
                        summary_date,
                        gidouilles_gained,
                        gidouilles_lost,
                        bonus_gained,
                        bonus_used,
                        warnings_issued,
                        warnings_removed,
                        vip_cards_gained,
                        vip_cards_used
                    ) VALUES (
                        v_summary.student_id,
                        v_class.id,
                        v_yesterday,
                        v_summary.gidouilles_gained,
                        v_summary.gidouilles_lost,
                        v_summary.bonus_gained,
                        v_summary.bonus_used,
                        v_summary.warnings_issued,
                        v_summary.warnings_removed,
                        v_summary.vip_cards_gained,
                        v_summary.vip_cards_used
                    )
                    ON CONFLICT (student_id, class_id, summary_date) DO NOTHING;

                    -- Bilan déjà parti (tâche relancée dans l'heure) : pas de deuxième notification
                    IF NOT FOUND THEN
                        CONTINUE;
                    END IF;

                    -- Create notification with raw metadata (client formats at display)
                    INSERT INTO notifications (
                        title,
                        message,
                        type,
                        is_system,
                        system_event_type,
                        target_type,
                        target_user_ids,
                        metadata
                    ) VALUES (
                        '📊 Bilan quotidien',
                        -- `message` est NOT NULL ; la page affiche le détail tiré de `metadata`
                        'Bilan du ' || TO_CHAR(v_yesterday, 'DD/MM/YYYY') || ' - ' || v_class.name,
                        'info',
                        true,
                        'daily_summary',
                        'users',
                        ARRAY[v_summary.student_id],
                        jsonb_build_object(
                            'class_name', v_class.name,
                            'summary_date', v_yesterday,
                            'gidouilles_gained', v_summary.gidouilles_gained,
                            'gidouilles_lost', v_summary.gidouilles_lost,
                            'bonus_gained', v_summary.bonus_gained,
                            'bonus_used', v_summary.bonus_used,
                            'warnings_issued', v_summary.warnings_issued,
                            'warnings_removed', v_summary.warnings_removed,
                            'vip_cards_gained', v_summary.vip_cards_gained,
                            'vip_cards_used', v_summary.vip_cards_used
                        )
                    );

                    v_class_summaries := v_class_summaries + 1;
                END LOOP;

                IF v_class_summaries > 0 THEN
                    v_processed_classes := v_processed_classes + 1;
                    v_total_summaries := v_total_summaries + v_class_summaries;
                    RAISE NOTICE 'Class %: generated % summaries', v_class.name, v_class_summaries;
                END IF;
            END LOOP;
        END LOOP;

        -- Complete job run with success
        PERFORM complete_job_run(
            v_run_id,
            'success',
            NULL,
            jsonb_build_object(
                'schools_processed', v_processed_schools,
                'schools_skipped', v_skipped_schools,
                'classes_processed', v_processed_classes,
                'total_summaries', v_total_summaries
            )
        );

        RAISE NOTICE 'Daily summaries complete: % schools processed, % skipped, % classes, % summaries',
            v_processed_schools, v_skipped_schools, v_processed_classes, v_total_summaries;

    EXCEPTION WHEN OTHERS THEN
        -- Le bloc est annulé : aucun bilan de ce passage n'est parti
        PERFORM complete_job_run(
            v_run_id,
            'failed',
            SQLERRM,
            jsonb_build_object(
                'schools_processed', v_processed_schools,
                'schools_skipped', v_skipped_schools,
                'classes_processed', 0,
                'total_summaries', 0
            )
        );
        -- Pas de RAISE : il annulerait aussi la ligne « failed » écrite juste au-dessus
        RAISE WARNING 'run_daily_summaries : %', SQLERRM;
    END;
END;
$$;

REVOKE EXECUTE ON FUNCTION public.run_daily_summaries() FROM PUBLIC, anon, authenticated;
GRANT EXECUTE ON FUNCTION public.run_daily_summaries() TO service_role;

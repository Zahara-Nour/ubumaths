-- ============================================================================
-- Grand Prix — effacement nocturne en échec = tâche de nuit « failed »
-- (chantier course-chevaux, suite de 20261210123758 ; choix de David le 2026-12-10)
-- ============================================================================
--
-- Jusqu'ici, run_cleanup_all() se notait « success » dès qu'une de ses étapes
-- réussissait : un échec de l'effacement des courses du Grand Prix (données
-- d'élèves mineurs) ne se voyait qu'à grand_prix_success = false dans les
-- métadonnées. Désormais, si l'étape 4 échoue, le run est noté « failed » avec
-- son message (error_message), donc visible dans l'historique des tâches
-- (/dashboard/admin/cron) et dans la vue admin_job_failures. Les autres étapes
-- tournent toujours (un bloc d'exception par étape) ; la règle des étapes 1 à 3
-- ne change pas.
--
-- Accès : rien de neuf ; run_cleanup_all garde ses droits (service_role seul) et
-- son search_path ; aucune policy touchée. Ni lecture ni effacement de plus.
--
-- ROLLBACK (dans une transaction) : remettre le corps de 20261210123758 :
--   BEGIN;
--   create or replace function public.run_cleanup_all()
--   returns void
--   language plpgsql
--   security definer
--   set search_path = public, pg_temp
--   as $$
--   DECLARE
--       v_run_id UUID;
--       v_cache_deleted INTEGER := 0;
--       v_notifications_deleted INTEGER := 0;
--       v_rate_limits_deleted INTEGER := 0;
--       v_grand_prix_deleted INTEGER := 0;
--       v_total_deleted INTEGER := 0;
--       v_cache_success BOOLEAN := false;
--       v_notifications_success BOOLEAN := false;
--       v_rate_limits_success BOOLEAN := false;
--       v_grand_prix_success BOOLEAN := false;
--   BEGIN
--       v_run_id := start_job_run('cleanup_all', '{}'::jsonb);
--
--       BEGIN
--           -- ============================================================
--           -- CLEANUP 1: Expired cache entries
--           -- ============================================================
--           BEGIN
--               v_cache_deleted := cleanup_expired_cache();
--               v_cache_success := true;
--               RAISE NOTICE 'Cache cleanup: % entries deleted', v_cache_deleted;
--           EXCEPTION WHEN OTHERS THEN
--               RAISE NOTICE 'Cache cleanup failed: %', SQLERRM;
--               v_cache_success := false;
--           END;
--
--           -- ============================================================
--           -- CLEANUP 2: Expired notifications (hard delete)
--           -- ============================================================
--           BEGIN
--               DELETE FROM notifications
--               WHERE expires_at < NOW();
--
--               GET DIAGNOSTICS v_notifications_deleted = ROW_COUNT;
--               v_notifications_success := true;
--               RAISE NOTICE 'Notifications cleanup: % entries deleted', v_notifications_deleted;
--           EXCEPTION WHEN OTHERS THEN
--               RAISE NOTICE 'Notifications cleanup failed: %', SQLERRM;
--               v_notifications_success := false;
--           END;
--
--           -- ============================================================
--           -- CLEANUP 3: Expired rate_limits entries
--           -- ============================================================
--           BEGIN
--               DELETE FROM rate_limits
--               WHERE expires_at < NOW();
--
--               GET DIAGNOSTICS v_rate_limits_deleted = ROW_COUNT;
--               v_rate_limits_success := true;
--               RAISE NOTICE 'Rate limits cleanup: % entries deleted', v_rate_limits_deleted;
--           EXCEPTION WHEN OTHERS THEN
--               RAISE NOTICE 'Rate limits cleanup failed: %', SQLERRM;
--               v_rate_limits_success := false;
--           END;
--
--           -- ============================================================
--           -- CLEANUP 4: Grand Prix — courses finies (> 2 h) ou jamais finies (> 4 h)
--           -- ============================================================
--           BEGIN
--               v_grand_prix_deleted := purge_grand_prix_races();
--               v_grand_prix_success := true;
--               RAISE NOTICE 'Grand Prix cleanup: % races deleted', v_grand_prix_deleted;
--           EXCEPTION WHEN OTHERS THEN
--               RAISE NOTICE 'Grand Prix cleanup failed: %', SQLERRM;
--               v_grand_prix_success := false;
--           END;
--
--           -- ============================================================
--           -- Complete job run with results
--           -- ============================================================
--           v_total_deleted := v_cache_deleted + v_notifications_deleted + v_rate_limits_deleted
--               + v_grand_prix_deleted;
--
--           PERFORM complete_job_run(
--               v_run_id,
--               CASE
--                   WHEN v_cache_success OR v_notifications_success OR v_rate_limits_success
--                       OR v_grand_prix_success THEN 'success'  -- Partial success = success
--                   ELSE 'failed'
--               END,
--               NULL,
--               jsonb_build_object(
--                   'cache_deleted', v_cache_deleted,
--                   'notifications_deleted', v_notifications_deleted,
--                   'rate_limits_deleted', v_rate_limits_deleted,
--                   'grand_prix_races_deleted', v_grand_prix_deleted,
--                   'total_deleted', v_total_deleted,
--                   'cache_success', v_cache_success,
--                   'notifications_success', v_notifications_success,
--                   'rate_limits_success', v_rate_limits_success,
--                   'grand_prix_success', v_grand_prix_success
--               )
--           );
--
--           RAISE NOTICE 'Cleanup complete: % total entries deleted (cache: %, notifications: %, rate_limits: %, grand_prix: %)',
--               v_total_deleted, v_cache_deleted, v_notifications_deleted, v_rate_limits_deleted,
--               v_grand_prix_deleted;
--
--       EXCEPTION WHEN OTHERS THEN
--           PERFORM complete_job_run(
--               v_run_id,
--               'failed',
--               SQLERRM,
--               jsonb_build_object(
--                   'cache_deleted', v_cache_deleted,
--                   'notifications_deleted', v_notifications_deleted,
--                   'rate_limits_deleted', v_rate_limits_deleted,
--                   'grand_prix_races_deleted', v_grand_prix_deleted,
--                   'cache_success', v_cache_success,
--                   'notifications_success', v_notifications_success,
--                   'rate_limits_success', v_rate_limits_success,
--                   'grand_prix_success', v_grand_prix_success
--               )
--           );
--           RAISE;
--       END;
--   END;
--   $$;
--   comment on function public.run_cleanup_all() is
--   	'pg_cron job « cleanup-all », chaque jour à 02:00 UTC. Efface : cache expiré, notifications expirées, rate_limits expirés, courses du Grand Prix finies depuis plus de 2 h ou jamais finies créées depuis plus de 4 h (purge_grand_prix_races).';
--   COMMIT;
-- ============================================================================

create or replace function public.run_cleanup_all()
returns void
language plpgsql
security definer
set search_path = public, pg_temp
as $$
DECLARE
    v_run_id UUID;
    v_cache_deleted INTEGER := 0;
    v_notifications_deleted INTEGER := 0;
    v_rate_limits_deleted INTEGER := 0;
    v_grand_prix_deleted INTEGER := 0;
    v_total_deleted INTEGER := 0;
    v_cache_success BOOLEAN := false;
    v_notifications_success BOOLEAN := false;
    v_rate_limits_success BOOLEAN := false;
    v_grand_prix_success BOOLEAN := false;
    v_grand_prix_error TEXT;
BEGIN
    v_run_id := start_job_run('cleanup_all', '{}'::jsonb);

    BEGIN
        -- ============================================================
        -- CLEANUP 1: Expired cache entries
        -- ============================================================
        BEGIN
            v_cache_deleted := cleanup_expired_cache();
            v_cache_success := true;
            RAISE NOTICE 'Cache cleanup: % entries deleted', v_cache_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Cache cleanup failed: %', SQLERRM;
            v_cache_success := false;
        END;

        -- ============================================================
        -- CLEANUP 2: Expired notifications (hard delete)
        -- ============================================================
        BEGIN
            DELETE FROM notifications
            WHERE expires_at < NOW();

            GET DIAGNOSTICS v_notifications_deleted = ROW_COUNT;
            v_notifications_success := true;
            RAISE NOTICE 'Notifications cleanup: % entries deleted', v_notifications_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Notifications cleanup failed: %', SQLERRM;
            v_notifications_success := false;
        END;

        -- ============================================================
        -- CLEANUP 3: Expired rate_limits entries
        -- ============================================================
        BEGIN
            DELETE FROM rate_limits
            WHERE expires_at < NOW();

            GET DIAGNOSTICS v_rate_limits_deleted = ROW_COUNT;
            v_rate_limits_success := true;
            RAISE NOTICE 'Rate limits cleanup: % entries deleted', v_rate_limits_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Rate limits cleanup failed: %', SQLERRM;
            v_rate_limits_success := false;
        END;

        -- ============================================================
        -- CLEANUP 4: Grand Prix — courses finies (> 2 h) ou jamais finies (> 4 h)
        -- ============================================================
        BEGIN
            v_grand_prix_deleted := purge_grand_prix_races();
            v_grand_prix_success := true;
            RAISE NOTICE 'Grand Prix cleanup: % races deleted', v_grand_prix_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Grand Prix cleanup failed: %', SQLERRM;
            v_grand_prix_success := false;
            v_grand_prix_error := 'Grand Prix cleanup failed: ' || SQLERRM;
        END;

        -- ============================================================
        -- Complete job run with results
        -- ============================================================
        v_total_deleted := v_cache_deleted + v_notifications_deleted + v_rate_limits_deleted
            + v_grand_prix_deleted;

        PERFORM complete_job_run(
            v_run_id,
            CASE
                -- Effacement de données d'élèves en échec : toujours visible (failed)
                WHEN NOT v_grand_prix_success THEN 'failed'
                WHEN v_cache_success OR v_notifications_success OR v_rate_limits_success
                    THEN 'success'  -- Partial success = success
                ELSE 'failed'
            END,
            v_grand_prix_error,
            jsonb_build_object(
                'cache_deleted', v_cache_deleted,
                'notifications_deleted', v_notifications_deleted,
                'rate_limits_deleted', v_rate_limits_deleted,
                'grand_prix_races_deleted', v_grand_prix_deleted,
                'total_deleted', v_total_deleted,
                'cache_success', v_cache_success,
                'notifications_success', v_notifications_success,
                'rate_limits_success', v_rate_limits_success,
                'grand_prix_success', v_grand_prix_success
            )
        );

        RAISE NOTICE 'Cleanup complete: % total entries deleted (cache: %, notifications: %, rate_limits: %, grand_prix: %)',
            v_total_deleted, v_cache_deleted, v_notifications_deleted, v_rate_limits_deleted,
            v_grand_prix_deleted;

    EXCEPTION WHEN OTHERS THEN
        PERFORM complete_job_run(
            v_run_id,
            'failed',
            SQLERRM,
            jsonb_build_object(
                'cache_deleted', v_cache_deleted,
                'notifications_deleted', v_notifications_deleted,
                'rate_limits_deleted', v_rate_limits_deleted,
                'grand_prix_races_deleted', v_grand_prix_deleted,
                'cache_success', v_cache_success,
                'notifications_success', v_notifications_success,
                'rate_limits_success', v_rate_limits_success,
                'grand_prix_success', v_grand_prix_success
            )
        );
        RAISE;
    END;
END;
$$;

comment on function public.run_cleanup_all() is
	'pg_cron job « cleanup-all », chaque jour à 02:00 UTC. Efface : cache expiré, notifications expirées, rate_limits expirés, courses du Grand Prix finies depuis plus de 2 h ou jamais finies créées depuis plus de 4 h (purge_grand_prix_races). Run « failed » si l''effacement du Grand Prix échoue ; sinon « success » dès qu''une étape réussit.';

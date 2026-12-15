-- ============================================================================
-- Grand Prix de Phynances — effacement nocturne des courses (chantier course-chevaux, PR 4)
-- ============================================================================
--
-- ADR 0052 point 4 : la course est effacée quelques heures après la fin ; seules
-- restent les traces des réponses. Décisions de David (2026-12-10, journal
-- docs/wip/course-chevaux-progress.md § Architecture) :
--   B — chaque nuit, les courses FINIES depuis plus de 2 h ;
--   D — chaque nuit, les courses JAMAIS FINIES (salle d'attente ou en cours)
--       créées depuis plus de 4 h.
-- Pas de nouveau cron : l'effacement devient la 4e étape de run_cleanup_all()
-- (pg_cron « cleanup-all », 0 2 * * *, programmé hors migrations). Une étape qui
-- échoue n'empêche pas les autres.
--
-- ⚠️ MIGRATION DESTRUCTIVE DANS LA DURÉE : elle n'efface rien au moment où elle est
-- appliquée, mais chaque nuit ensuite, pour les courses visées :
--   grand_prix_races, et par cascade grand_prix_teams, grand_prix_riders,
--   grand_prix_questions (réussite par question comprise).
-- Gardées : les traces des réponses (skill_attempts au lieu grand_prix), sans lien
-- vers la course.
-- Qui ne pourra plus lire ce qu'il lisait : le prof de la course (tableau, podium,
-- questions difficiles) et ses cavaliers (bilan de fin), à partir de la nuit qui
-- suit. Les écrans le savent déjà (prof : « Course introuvable » ; élève : retour à
-- « Rejoindre »).
--
-- Accès : purge_grand_prix_races est SECURITY DEFINER, exécutable par le serveur
-- seul (REVOKE PUBLIC, anon, authenticated) ; run_cleanup_all garde ses droits
-- (service_role seul, 20261003180000) ; aucune policy touchée.
--
-- ROLLBACK (dans une transaction) :
--   (corps du baseline 20260616220000, search_path du lot 4 ; run_cleanup_all d'abord,
--   sinon son étape 4 échouerait chaque nuit en silence)
--   BEGIN;
--   CREATE OR REPLACE FUNCTION "public"."run_cleanup_all"() RETURNS "void"
--       LANGUAGE "plpgsql" SECURITY DEFINER
--       SET "search_path" TO 'public', 'pg_temp'
--       AS $$
--   DECLARE
--       v_run_id UUID;
--       v_cache_deleted INTEGER := 0;
--       v_notifications_deleted INTEGER := 0;
--       v_rate_limits_deleted INTEGER := 0;
--       v_total_deleted INTEGER := 0;
--       v_cache_success BOOLEAN := false;
--       v_notifications_success BOOLEAN := false;
--       v_rate_limits_success BOOLEAN := false;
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
--           -- Complete job run with results
--           -- ============================================================
--           v_total_deleted := v_cache_deleted + v_notifications_deleted + v_rate_limits_deleted;
--
--           PERFORM complete_job_run(
--               v_run_id,
--               CASE
--                   WHEN v_cache_success AND v_notifications_success AND v_rate_limits_success THEN 'success'
--                   WHEN v_cache_success OR v_notifications_success OR v_rate_limits_success THEN 'success'  -- Partial success = success
--                   ELSE 'failed'
--               END,
--               NULL,
--               jsonb_build_object(
--                   'cache_deleted', v_cache_deleted,
--                   'notifications_deleted', v_notifications_deleted,
--                   'rate_limits_deleted', v_rate_limits_deleted,
--                   'total_deleted', v_total_deleted,
--                   'cache_success', v_cache_success,
--                   'notifications_success', v_notifications_success,
--                   'rate_limits_success', v_rate_limits_success
--               )
--           );
--
--           RAISE NOTICE 'Cleanup complete: % total entries deleted (cache: %, notifications: %, rate_limits: %)',
--               v_total_deleted, v_cache_deleted, v_notifications_deleted, v_rate_limits_deleted;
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
--                   'cache_success', v_cache_success,
--                   'notifications_success', v_notifications_success,
--                   'rate_limits_success', v_rate_limits_success
--               )
--           );
--           RAISE;
--       END;
--   END;
--   $$;
--   DROP FUNCTION public.purge_grand_prix_races();
--   COMMIT;
-- Le rollback ne rend pas les courses déjà effacées.
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 1. L'effacement
-- ----------------------------------------------------------------------------

create or replace function public.purge_grand_prix_races()
returns integer
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
	v_deleted integer := 0;
begin
	delete from public.grand_prix_races
	where (status = 'finished' and finished_at < now() - interval '2 hours')
		or (status <> 'finished' and created_at < now() - interval '4 hours');
	get diagnostics v_deleted = row_count;
	return v_deleted;
end;
$$;

revoke execute on function public.purge_grand_prix_races() from public, anon, authenticated;
grant execute on function public.purge_grand_prix_races() to service_role;

comment on function public.purge_grand_prix_races() is
	'Grand Prix (ADR 0052) : efface les courses finies depuis plus de 2 h et les courses jamais finies créées depuis plus de 4 h (écuries, cavaliers, questions par cascade ; les traces restent). Appelée chaque nuit par run_cleanup_all ; serveur seul. Rend le nombre de courses effacées.';

-- ----------------------------------------------------------------------------
-- 2. La tâche de nuit : 4e étape
-- ----------------------------------------------------------------------------
-- Corps du baseline, inchangé pour les étapes 1 à 3.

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
        END;

        -- ============================================================
        -- Complete job run with results
        -- ============================================================
        v_total_deleted := v_cache_deleted + v_notifications_deleted + v_rate_limits_deleted
            + v_grand_prix_deleted;

        PERFORM complete_job_run(
            v_run_id,
            CASE
                WHEN v_cache_success OR v_notifications_success OR v_rate_limits_success
                    OR v_grand_prix_success THEN 'success'  -- Partial success = success
                ELSE 'failed'
            END,
            NULL,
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
	'pg_cron job « cleanup-all », chaque jour à 02:00 UTC. Efface : cache expiré, notifications expirées, rate_limits expirés, courses du Grand Prix finies depuis plus de 2 h ou jamais finies créées depuis plus de 4 h (purge_grand_prix_races).';

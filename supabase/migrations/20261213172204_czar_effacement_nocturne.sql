-- ============================================================================
-- Bataille contre le Czar — effacement nocturne des batailles (chantier boss, PR 5)
-- ============================================================================
--
-- ADR 0056 point 11 : la bataille est effacée la nuit, comme le Grand Prix ; seules
-- restent les traces des réponses. Phase 0 validée par David le 2026-12-13
-- (docs/wip/boss-progress.md § Phase 0 de la PR 5), mêmes délais que le Grand Prix :
--   - chaque nuit, les batailles FINIES depuis plus de 2 h (victoire, sablier, arrêt) ;
--   - chaque nuit, les batailles JAMAIS FINIES (attente ou en cours) créées depuis
--     plus de 4 h (attente oubliée, sablier vide que personne n'a constaté).
-- Pas de nouveau cron : l'effacement devient la 5e étape de run_cleanup_all()
-- (pg_cron « cleanup-all », 0 2 * * *, programmé hors migrations). Une étape qui
-- échoue n'empêche pas les autres ; un échec de l'effacement des batailles (données
-- d'élèves mineurs) note le run « failed », comme celui du Grand Prix.
--
-- ⚠️ MIGRATION DESTRUCTIVE DANS LA DURÉE : elle n'efface rien au moment où elle est
-- appliquée, mais chaque nuit ensuite, pour les batailles visées :
--   czar_battles, et par cascade czar_fighters, czar_questions (réussite par
--   question comprise), czar_flags.
-- Gardés : les traces des réponses (skill_attempts au lieu czar), sans lien vers la
-- bataille ; les rapports de bug des signalements (bug_reports : czar_questions
-- n'en porte que la référence).
-- Qui ne pourra plus lire ce qu'il lisait : le prof de la bataille (tableau,
-- questions difficiles) et ses combattants (bilan de fin), à partir de la nuit qui
-- suit. Les écrans le savent déjà (bataille introuvable, comme après « Abandonner »).
-- Personne ne gagne d'accès.
--
-- Accès : purge_czar_battles est SECURITY DEFINER, exécutable par le serveur seul
-- (REVOKE PUBLIC, anon, authenticated) ; run_cleanup_all garde ses droits
-- (service_role seul, 20261003180000) et son search_path ; aucune policy touchée.
--
-- ROLLBACK (dans une transaction ; run_cleanup_all d'abord, sinon son étape 5
-- échouerait chaque nuit) : corps de 20261210140238, puis la fonction retirée :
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
--       v_grand_prix_error TEXT;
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
--               v_grand_prix_error := 'Grand Prix cleanup failed: ' || SQLERRM;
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
--                   -- Effacement de données d'élèves en échec : toujours visible (failed)
--                   WHEN NOT v_grand_prix_success THEN 'failed'
--                   WHEN v_cache_success OR v_notifications_success OR v_rate_limits_success
--                       THEN 'success'  -- Partial success = success
--                   ELSE 'failed'
--               END,
--               v_grand_prix_error,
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
--
--   comment on function public.run_cleanup_all() is
--   	'pg_cron job « cleanup-all », chaque jour à 02:00 UTC. Efface : cache expiré, notifications expirées, rate_limits expirés, courses du Grand Prix finies depuis plus de 2 h ou jamais finies créées depuis plus de 4 h (purge_grand_prix_races). Run « failed » si l''effacement du Grand Prix échoue ; sinon « success » dès qu''une étape réussit.';
--   DROP FUNCTION public.purge_czar_battles();
--   COMMIT;
-- Le rollback ne rend pas les batailles déjà effacées.
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 1. L'effacement
-- ----------------------------------------------------------------------------

create or replace function public.purge_czar_battles()
returns integer
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
	v_deleted integer := 0;
begin
	delete from public.czar_battles
	where (status = 'finished' and finished_at < now() - interval '2 hours')
		or (status <> 'finished' and created_at < now() - interval '4 hours');
	get diagnostics v_deleted = row_count;
	return v_deleted;
end;
$$;

revoke execute on function public.purge_czar_battles() from public, anon, authenticated;
grant execute on function public.purge_czar_battles() to service_role;

comment on function public.purge_czar_battles() is
	'Bataille contre le Czar (ADR 0056) : efface les batailles finies depuis plus de 2 h et les batailles jamais finies créées depuis plus de 4 h (combattants, questions, signalements par cascade ; les traces restent). Appelée chaque nuit par run_cleanup_all ; serveur seul. Rend le nombre de batailles effacées.';

-- ----------------------------------------------------------------------------
-- 2. La tâche de nuit : 5e étape
-- ----------------------------------------------------------------------------
-- Corps de 20261210140238, inchangé pour les étapes 1 à 4.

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
    v_czar_deleted INTEGER := 0;
    v_total_deleted INTEGER := 0;
    v_cache_success BOOLEAN := false;
    v_notifications_success BOOLEAN := false;
    v_rate_limits_success BOOLEAN := false;
    v_grand_prix_success BOOLEAN := false;
    v_czar_success BOOLEAN := false;
    v_grand_prix_error TEXT;
    v_czar_error TEXT;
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
        -- CLEANUP 5: Czar — batailles finies (> 2 h) ou jamais finies (> 4 h)
        -- ============================================================
        BEGIN
            v_czar_deleted := purge_czar_battles();
            v_czar_success := true;
            RAISE NOTICE 'Czar cleanup: % battles deleted', v_czar_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Czar cleanup failed: %', SQLERRM;
            v_czar_success := false;
            v_czar_error := 'Czar cleanup failed: ' || SQLERRM;
        END;

        -- ============================================================
        -- Complete job run with results
        -- ============================================================
        v_total_deleted := v_cache_deleted + v_notifications_deleted + v_rate_limits_deleted
            + v_grand_prix_deleted + v_czar_deleted;

        PERFORM complete_job_run(
            v_run_id,
            CASE
                -- Effacement de données d'élèves en échec : toujours visible (failed)
                WHEN NOT v_grand_prix_success OR NOT v_czar_success THEN 'failed'
                WHEN v_cache_success OR v_notifications_success OR v_rate_limits_success
                    THEN 'success'  -- Partial success = success
                ELSE 'failed'
            END,
            -- Les deux messages s'il y a lieu (concat_ws saute les NULL ; NULL si aucun)
            nullif(concat_ws(' ; ', v_grand_prix_error, v_czar_error), ''),
            jsonb_build_object(
                'cache_deleted', v_cache_deleted,
                'notifications_deleted', v_notifications_deleted,
                'rate_limits_deleted', v_rate_limits_deleted,
                'grand_prix_races_deleted', v_grand_prix_deleted,
                'czar_battles_deleted', v_czar_deleted,
                'total_deleted', v_total_deleted,
                'cache_success', v_cache_success,
                'notifications_success', v_notifications_success,
                'rate_limits_success', v_rate_limits_success,
                'grand_prix_success', v_grand_prix_success,
                'czar_success', v_czar_success
            )
        );

        RAISE NOTICE 'Cleanup complete: % total entries deleted (cache: %, notifications: %, rate_limits: %, grand_prix: %, czar: %)',
            v_total_deleted, v_cache_deleted, v_notifications_deleted, v_rate_limits_deleted,
            v_grand_prix_deleted, v_czar_deleted;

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
                'czar_battles_deleted', v_czar_deleted,
                'cache_success', v_cache_success,
                'notifications_success', v_notifications_success,
                'rate_limits_success', v_rate_limits_success,
                'grand_prix_success', v_grand_prix_success,
                'czar_success', v_czar_success
            )
        );
        RAISE;
    END;
END;
$$;

comment on function public.run_cleanup_all() is
	'pg_cron job « cleanup-all », chaque jour à 02:00 UTC. Efface : cache expiré, notifications expirées, rate_limits expirés, courses du Grand Prix (purge_grand_prix_races) et batailles contre le Czar (purge_czar_battles) finies depuis plus de 2 h ou jamais finies créées depuis plus de 4 h. Run « failed » si l''un de ces deux effacements échoue ; sinon « success » dès qu''une étape réussit.';

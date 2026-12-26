-- ============================================================================
-- Le Polonais masqué — effacement nocturne des duels (lot 3b du chantier qui-est-ce)
-- ============================================================================
--
-- D15 (David, 2026-12-19, docs/wip/qui-est-ce-progress.md) : les parties finies sont
-- effacées au bout de 30 jours, la nuit. `polonais_duels_purge()` existe depuis le
-- lot 3a (20261219143731_polonais_duel_base.sql) : elle termine les parties sans coup
-- depuis 5 minutes (D12), puis efface les parties finies depuis 30 jours et les
-- invitations expirées. Cette migration l'appelle chaque nuit : 6e étape de
-- run_cleanup_all() (pg_cron « cleanup-all », 0 2 * * *, programmé hors migrations),
-- comme le Grand Prix et le Czar. Pas de nouveau cron.
--
-- ⚠️ DESTRUCTIVE DANS LA DURÉE (décidé par D15) : rien n'est effacé au moment où elle
-- est appliquée ; chaque nuit ensuite, polonais_duels visés, et par cascade
-- polonais_duel_players (trappes) et polonais_duel_secrets.
-- Qui pourra lire quoi, qu'il ne pouvait pas lire avant : PERSONNE.
-- Qui ne pourra plus lire ce qu'il lisait : les deux joueurs et le prof, une partie
-- finie depuis plus de 30 jours ; une invitation expirée (déjà fermée).
-- Un échec de l'effacement (données d'élèves mineurs) note le run « failed », comme
-- ceux du Grand Prix et du Czar.
--
-- Accès : run_cleanup_all garde ses droits (service_role seul, 20261003180000), son
-- propriétaire et son search_path ; polonais_duels_purge reste exécutable par le
-- serveur seul ; aucune policy touchée.
--
-- Tests : tests/integration/polonais-duel-serveur.test.ts (§ 9)
--
-- ROLLBACK : rejouer run_cleanup_all de 20261213172204_czar_effacement_nocturne.sql
-- (étapes 1 à 5), et son commentaire.
-- ============================================================================

-- Corps de 20261213172204, inchangé pour les étapes 1 à 5.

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
    v_polonais_deleted INTEGER := 0;
    v_total_deleted INTEGER := 0;
    v_cache_success BOOLEAN := false;
    v_notifications_success BOOLEAN := false;
    v_rate_limits_success BOOLEAN := false;
    v_grand_prix_success BOOLEAN := false;
    v_czar_success BOOLEAN := false;
    v_polonais_success BOOLEAN := false;
    v_grand_prix_error TEXT;
    v_czar_error TEXT;
    v_polonais_error TEXT;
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
        -- CLEANUP 6: Polonais masqué — duels finis depuis 30 jours (D15)
        --            et invitations expirées
        -- ============================================================
        BEGIN
            v_polonais_deleted := polonais_duels_purge();
            v_polonais_success := true;
            RAISE NOTICE 'Polonais cleanup: % duels deleted', v_polonais_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Polonais cleanup failed: %', SQLERRM;
            v_polonais_success := false;
            v_polonais_error := 'Polonais cleanup failed: ' || SQLERRM;
        END;

        -- ============================================================
        -- Complete job run with results
        -- ============================================================
        v_total_deleted := v_cache_deleted + v_notifications_deleted + v_rate_limits_deleted
            + v_grand_prix_deleted + v_czar_deleted + v_polonais_deleted;

        PERFORM complete_job_run(
            v_run_id,
            CASE
                -- Effacement de données d'élèves en échec : toujours visible (failed)
                WHEN NOT v_grand_prix_success OR NOT v_czar_success OR NOT v_polonais_success
                    THEN 'failed'
                WHEN v_cache_success OR v_notifications_success OR v_rate_limits_success
                    THEN 'success'  -- Partial success = success
                ELSE 'failed'
            END,
            -- Les deux messages s'il y a lieu (concat_ws saute les NULL ; NULL si aucun)
            nullif(concat_ws(' ; ', v_grand_prix_error, v_czar_error, v_polonais_error), ''),
            jsonb_build_object(
                'cache_deleted', v_cache_deleted,
                'notifications_deleted', v_notifications_deleted,
                'rate_limits_deleted', v_rate_limits_deleted,
                'grand_prix_races_deleted', v_grand_prix_deleted,
                'czar_battles_deleted', v_czar_deleted,
                'polonais_duels_deleted', v_polonais_deleted,
                'total_deleted', v_total_deleted,
                'cache_success', v_cache_success,
                'notifications_success', v_notifications_success,
                'rate_limits_success', v_rate_limits_success,
                'grand_prix_success', v_grand_prix_success,
                'czar_success', v_czar_success,
                'polonais_success', v_polonais_success
            )
        );

        RAISE NOTICE 'Cleanup complete: % total entries deleted (cache: %, notifications: %, rate_limits: %, grand_prix: %, czar: %, polonais: %)',
            v_total_deleted, v_cache_deleted, v_notifications_deleted, v_rate_limits_deleted,
            v_grand_prix_deleted, v_czar_deleted, v_polonais_deleted;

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
                'polonais_duels_deleted', v_polonais_deleted,
                'cache_success', v_cache_success,
                'notifications_success', v_notifications_success,
                'rate_limits_success', v_rate_limits_success,
                'grand_prix_success', v_grand_prix_success,
                'czar_success', v_czar_success,
                'polonais_success', v_polonais_success
            )
        );
        RAISE;
    END;
END;
$$;

comment on function public.run_cleanup_all() is
	'pg_cron job « cleanup-all », chaque jour à 02:00 UTC. Efface : cache expiré, notifications expirées, rate_limits expirés, courses du Grand Prix (purge_grand_prix_races) et batailles contre le Czar (purge_czar_battles) finies depuis plus de 2 h ou jamais finies créées depuis plus de 4 h, duels du Polonais masqué (polonais_duels_purge) finis depuis 30 jours et invitations expirées. Run « failed » si l''un de ces trois effacements échoue ; sinon « success » dès qu''une étape réussit.';

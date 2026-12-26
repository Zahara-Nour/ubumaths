-- ============================================================================
-- Purges de conformité (écarts D48, D50, D51)
-- ============================================================================
--
-- Décisions de David du 2026-12-19 (docs/wip/ecarts-conformite-conservation-progress.md) :
--   D50 — à la suppression d'un compte, ses lignes d'audit_logs (son profil, ce qu'il a
--         fait, ses lignes d'exercices) gardent date, action, table, auteur et ligne
--         visée ; elles perdent les valeurs copiées, l'IP et le navigateur ;
--   D51 — la purge du dimanche (run_cleanup_expired_data) écrit « partial » quand une
--         étape échoue et qu'une autre réussit ; background_job_runs gardé 1 an (au lieu
--         de 7 jours) ; account_deletion_audit purgée à 1 an, sauf les lignes dont les
--         fichiers ne sont pas encore retirés du stockage ;
--   D48 — signalement effacé 90 jours après son traitement, 1 an au plus après son
--         envoi. Le SQL ne peut pas effacer le stockage (protect_objects_delete) : la
--         fonction ne fait que LISTER (signalements et fichiers de leur dossier) ; la
--         tâche planifiée du site (src/routes/api/cron/bug-reports-retention) retire les
--         fichiers puis la ligne.
--
-- Qui pourra lire quoi, qu'il ne pouvait pas lire avant : PERSONNE.
--   list_expired_bug_reports est exécutable par le serveur (service_role) seul.
-- Qui ne pourra plus lire ce qu'il lisait : l'admin perd
--   - les signalements traités depuis plus de 90 jours et ceux envoyés il y a plus d'un
--     an (effacés par la tâche du site, pas par cette migration) ;
--   - les traces de suppression de compte de plus d'un an dont les fichiers sont retirés ;
--   - les valeurs copiées, l'IP et le navigateur des lignes d'audit d'un compte supprimé.
--   Il GAGNE en durée : les passages des tâches restent visibles 1 an au lieu de 7 jours.
--
-- Ce qui est effacé, et quand (rien au moment où la migration est appliquée) :
--   - au premier dimanche suivant : account_deletion_audit de plus d'un an sans fichier
--     à retirer ; background_job_runs de plus d'un an (au lieu de 7 jours : on en
--     efface MOINS qu'avant) ;
--   - à chaque suppression de compte : les colonnes old_values, new_values, ip_address,
--     user_agent des lignes d'audit de l'élève (les lignes restent).
--
-- Droits : CREATE OR REPLACE garde ceux de run_cleanup_expired_data,
--   cleanup_account_deletion_audit et delete_user_account (service_role seul,
--   20261003180000, 20261014100000). La nouvelle fonction est fermée à PUBLIC, anon,
--   authenticated.
--
-- Définitions reprises de la dernière migration de chacune :
--   run_cleanup_expired_data : 20261121205833_mesures_web_vitals.sql ;
--   cleanup_account_deletion_audit : baseline (search_path de 20261003210000) ;
--   delete_user_account : 20261128162608_suppression_compte_dossier_captures.sql.
--
-- Tests : tests/integration/purges-conformite.test.ts
--
-- ROLLBACK :
--   1. rejouer run_cleanup_expired_data de 20261121205833_mesures_web_vitals.sql ;
--   2. rejouer delete_user_account de 20261128162608_suppression_compte_dossier_captures.sql ;
--   3. CREATE OR REPLACE FUNCTION public.cleanup_account_deletion_audit() RETURNS integer
--        LANGUAGE plpgsql SECURITY DEFINER SET search_path = public, pg_temp AS $$
--        DECLARE deleted_count INTEGER; BEGIN
--          DELETE FROM account_deletion_audit WHERE requested_at < NOW() - INTERVAL '1 year';
--          GET DIAGNOSTICS deleted_count = ROW_COUNT; RETURN deleted_count; END; $$;
--   4. DROP FUNCTION public.list_expired_bug_reports(integer);
--   5. UPDATE public.background_job_runs SET status = 'failed' WHERE status = 'partial';
--      ALTER TABLE public.background_job_runs DROP CONSTRAINT background_job_runs_status_check;
--      ALTER TABLE public.background_job_runs ADD CONSTRAINT background_job_runs_status_check
--        CHECK (status = ANY (ARRAY['running', 'success', 'failed', 'timeout']));
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 1. Statut « partial » des passages de tâches (D51)
-- ----------------------------------------------------------------------------

ALTER TABLE public.background_job_runs DROP CONSTRAINT background_job_runs_status_check;
ALTER TABLE public.background_job_runs ADD CONSTRAINT background_job_runs_status_check
	CHECK (status = ANY (ARRAY['running'::text, 'success'::text, 'failed'::text, 'timeout'::text,
		'partial'::text]));

COMMENT ON FUNCTION public.complete_job_run(uuid, text, text, jsonb) IS
	'Completes a job run with status (success/partial/failed/timeout). partial : au moins une '
	'étape a échoué, au moins une a réussi.';

-- ----------------------------------------------------------------------------
-- 2. Traces de suppression de compte : 1 an, sauf fichiers encore à retirer (D51)
-- ----------------------------------------------------------------------------

CREATE OR REPLACE FUNCTION public.cleanup_account_deletion_audit()
RETURNS integer
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, pg_temp
AS $$
DECLARE
	v_effacees integer;
BEGIN
	-- Une ligne dont storage_removed_at est nul et dont cleanup_result nomme des fichiers
	-- est la SEULE liste des fichiers encore à retirer du stockage
	-- (src/lib/server/deleted-account-files.ts) : elle est gardée, quel que soit son âge.
	-- Effaçable : fichiers retirés, ou aucun fichier nommé (pas de cleanup_result, ou
	-- toutes ses listes vides). Un cleanup_result illisible est gardé.
	DELETE FROM account_deletion_audit a
	WHERE a.requested_at < now() - interval '1 year'
	  AND (
		a.storage_removed_at IS NOT NULL
		OR a.cleanup_result IS NULL
		OR (
			jsonb_typeof(a.cleanup_result -> 'storage_paths') = 'object'
			AND NOT EXISTS (
				SELECT 1
				FROM jsonb_each(a.cleanup_result -> 'storage_paths') AS f(bucket, chemins)
				WHERE CASE WHEN jsonb_typeof(f.chemins) = 'array'
					THEN jsonb_array_length(f.chemins) > 0
					ELSE true END
			)
		)
	  );
	GET DIAGNOSTICS v_effacees = ROW_COUNT;
	RETURN v_effacees;
END;
$$;

COMMENT ON FUNCTION public.cleanup_account_deletion_audit() IS
	'D51 (2026-12-19) : efface les traces de suppression de compte de plus d''un an, sauf '
	'celles dont les fichiers ne sont pas encore retirés du stockage. Appelée par '
	'run_cleanup_expired_data (hebdomadaire).';

-- ----------------------------------------------------------------------------
-- 3. Signalements expirés : liste pour la tâche du site (D48)
-- ----------------------------------------------------------------------------

CREATE OR REPLACE FUNCTION public.list_expired_bug_reports(p_limit integer DEFAULT 100)
RETURNS TABLE (id uuid, user_id uuid, screenshot_path text, storage_paths text[])
LANGUAGE sql
STABLE
SECURITY INVOKER
SET search_path = public, pg_temp
AS $$
	-- Traité (resolved_at posé par « résolu », « ne sera pas corrigé », « doublon » ;
	-- effacé à la réouverture) depuis plus de 90 jours, ou envoyé il y a plus d'un an.
	-- storage_paths : TOUS les fichiers du dossier <auteur>/<rapport>/ du bucket des
	-- captures, lus dans storage.objects, pas seulement screenshot_path : une ancienne
	-- capture dont le retrait « au mieux » a échoué (api/bug-reports/[reportId]/screenshot)
	-- ou un fichier déposé par l'élève par l'API du stockage (écart T34) y restent. Même
	-- règle de dossier que delete_user_account (20261128162608). SECURITY INVOKER : seul
	-- le serveur l'exécute, et service_role lit storage.objects (BYPASSRLS + droits de
	-- Supabase sur le schéma storage) ; aucun droit de plus n'est prêté à quiconque.
	SELECT b.id, b.user_id, b.screenshot_path,
		coalesce((
			SELECT array_agg(o.name ORDER BY o.name)
			FROM storage.objects o
			WHERE o.bucket_id = 'bug-report-screenshots'
			  AND (storage.foldername(o.name))[1] = b.user_id::text
			  AND (storage.foldername(o.name))[2] = b.id::text
		), '{}'::text[])
	FROM bug_reports b
	WHERE b.resolved_at < now() - interval '90 days'
	   OR b.created_at < now() - interval '1 year'
	ORDER BY coalesce(b.resolved_at, b.created_at), b.id
	LIMIT least(greatest(coalesce(p_limit, 100), 1), 1000);
$$;

COMMENT ON FUNCTION public.list_expired_bug_reports(integer) IS
	'D48 (2026-12-19) : signalements à effacer (traités depuis plus de 90 jours, ou envoyés '
	'il y a plus d''un an), 1000 au plus, avec tous les fichiers de leur dossier '
	'<auteur>/<rapport>/ du bucket bug-report-screenshots. Serveur seul. L''effacement '
	'(fichiers puis ligne) est fait par src/lib/server/bug-reports-retention.ts.';

REVOKE EXECUTE ON FUNCTION public.list_expired_bug_reports(integer) FROM PUBLIC, anon, authenticated;
GRANT EXECUTE ON FUNCTION public.list_expired_bug_reports(integer) TO service_role;

-- ----------------------------------------------------------------------------
-- 4. Purge du dimanche : « partial », passages gardés 1 an, traces de suppression (D51)
-- ----------------------------------------------------------------------------

CREATE OR REPLACE FUNCTION public.run_cleanup_expired_data()
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $function$
DECLARE
    v_run_id UUID;
    v_periods JSONB := jsonb_build_object(
        'error_logs_days', 30,
        'audit_logs_days', 60,
        'error_occurrences_days', 30,
        'background_job_runs_days', 365,
        'account_deletion_audit_days', 365,
        'presence_days', 30,
        'friendships_years', 2,
        'messages_years', 3,
        'private_messages_years', 3
    );
    v_c11_result JSONB;
    v_trace_answers_result INTEGER;
    v_web_vitals_result INTEGER;
    v_c11_success BOOLEAN := false;
    v_trace_answers_success BOOLEAN := false;
    v_web_vitals_success BOOLEAN := false;
    v_error_logs_deleted INTEGER := 0;
    v_presence_deleted INTEGER := 0;
    v_friendships_deleted INTEGER := 0;
    v_messages_deleted INTEGER := 0;
    v_private_messages_deleted INTEGER := 0;
    v_audit_logs_deleted INTEGER := 0;
    v_error_occurrences_deleted INTEGER := 0;
    v_background_jobs_deleted INTEGER := 0;
    v_account_deletion_audit_deleted INTEGER := 0;
    v_total_deleted INTEGER := 0;
    v_error_logs_success BOOLEAN := false;
    v_presence_success BOOLEAN := false;
    v_friendships_success BOOLEAN := false;
    v_messages_success BOOLEAN := false;
    v_private_messages_success BOOLEAN := false;
    v_audit_logs_success BOOLEAN := false;
    v_error_occurrences_success BOOLEAN := false;
    v_background_jobs_success BOOLEAN := false;
    v_account_deletion_audit_success BOOLEAN := false;
    v_all_success BOOLEAN;
    v_any_success BOOLEAN;
BEGIN
    -- C11 (décisions de David, 2026-10-11) : durées de conservation promises par la page
    -- de confidentialité. Isolée : un échec ne doit pas empêcher les purges ci-dessous.
    -- Réussie seulement sans aucun échec compté (student_accounts_failed compte tous
    -- ceux de la fonction).
    BEGIN
        v_c11_result := public.run_retention_c11();
        v_c11_success := coalesce((v_c11_result ->> 'student_accounts_failed')::int, 0) = 0;
    EXCEPTION WHEN OTHERS THEN
        RAISE NOTICE 'Retention C11 failed: %', SQLERRM;
    END;

    -- L6 (chantier formes-de-serie, décisions de David du 2026-11-11) : réponses et
    -- verdicts par case des traces des années scolaires passées. Isolée, comme C11.
    -- Rend NULL quand elle échoue (journalisé failed par elle-même).
    BEGIN
        v_trace_answers_result := public.purge_trace_answers();
        v_trace_answers_success := v_trace_answers_result IS NOT NULL;
    EXCEPTION WHEN OTHERS THEN
        RAISE NOTICE 'Trace answers purge failed: %', SQLERRM;
    END;

    -- Mesures de performance (chantier amelioration, décisions de David du 2026-11-21) :
    -- lignes de plus de 90 jours. Isolée, comme C11 et L6. NULL quand elle échoue.
    BEGIN
        v_web_vitals_result := public.purge_web_vital_samples();
        v_web_vitals_success := v_web_vitals_result IS NOT NULL;
    EXCEPTION WHEN OTHERS THEN
        RAISE NOTICE 'Web vital samples purge failed: %', SQLERRM;
    END;

    -- Start job run tracking
    v_run_id := start_job_run('retention_cleanup', jsonb_build_object(
        'retention_periods', v_periods
    ));

    BEGIN
        -- ============================================================
        -- CLEANUP 1: Error logs (30 days, ALL — resolved or not)
        -- ============================================================
        BEGIN
            DELETE FROM error_logs
            WHERE created_at < NOW() - INTERVAL '30 days';
            GET DIAGNOSTICS v_error_logs_deleted = ROW_COUNT;
            v_error_logs_success := true;
            RAISE NOTICE 'Error logs cleanup: % entries deleted', v_error_logs_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Error logs cleanup failed: %', SQLERRM;
            v_error_logs_success := false;
        END;

        -- ============================================================
        -- CLEANUP 2: User presence (30 days)
        -- ============================================================
        BEGIN
            DELETE FROM user_presence
            WHERE updated_at < NOW() - INTERVAL '30 days';
            GET DIAGNOSTICS v_presence_deleted = ROW_COUNT;
            v_presence_success := true;
            RAISE NOTICE 'User presence cleanup: % entries deleted', v_presence_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'User presence cleanup failed: %', SQLERRM;
            v_presence_success := false;
        END;

        -- ============================================================
        -- CLEANUP 3: Rejected friendships (2 years)
        -- ============================================================
        BEGIN
            DELETE FROM friendships
            WHERE status = 'rejected'
              AND updated_at < NOW() - INTERVAL '2 years';
            GET DIAGNOSTICS v_friendships_deleted = ROW_COUNT;
            v_friendships_success := true;
            RAISE NOTICE 'Friendships cleanup: % entries deleted', v_friendships_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Friendships cleanup failed: %', SQLERRM;
            v_friendships_success := false;
        END;

        -- ============================================================
        -- CLEANUP 4: Chat messages (3 years) - HARD DELETE
        -- Per RGPD Art. 17, must be hard delete, not soft delete
        -- ============================================================
        BEGIN
            DELETE FROM messages
            WHERE created_at < NOW() - INTERVAL '3 years';
            GET DIAGNOSTICS v_messages_deleted = ROW_COUNT;
            v_messages_success := true;
            RAISE NOTICE 'Messages cleanup (HARD DELETE): % entries deleted', v_messages_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Messages cleanup failed: %', SQLERRM;
            v_messages_success := false;
        END;

        -- ============================================================
        -- CLEANUP 5: Private messages (3 years) - HARD DELETE
        -- Cascades to message_inbox and message_attachments_v2
        -- ============================================================
        BEGIN
            DELETE FROM private_messages
            WHERE sent_at < NOW() - INTERVAL '3 years';
            GET DIAGNOSTICS v_private_messages_deleted = ROW_COUNT;
            v_private_messages_success := true;
            RAISE NOTICE 'Private messages cleanup (HARD DELETE): % entries deleted', v_private_messages_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Private messages cleanup failed: %', SQLERRM;
            v_private_messages_success := false;
        END;

        -- ============================================================
        -- CLEANUP 6: Audit logs (60 days)
        -- TOAST-heavy table (JSONB before/after snapshots).
        -- ============================================================
        BEGIN
            DELETE FROM audit_logs
            WHERE created_at < NOW() - INTERVAL '60 days';
            GET DIAGNOSTICS v_audit_logs_deleted = ROW_COUNT;
            v_audit_logs_success := true;
            RAISE NOTICE 'Audit logs cleanup: % entries deleted', v_audit_logs_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Audit logs cleanup failed: %', SQLERRM;
            v_audit_logs_success := false;
        END;

        -- ============================================================
        -- CLEANUP 7: Error occurrences (30 days)
        -- ============================================================
        BEGIN
            DELETE FROM error_occurrences
            WHERE last_seen < NOW() - INTERVAL '30 days';
            GET DIAGNOSTICS v_error_occurrences_deleted = ROW_COUNT;
            v_error_occurrences_success := true;
            RAISE NOTICE 'Error occurrences cleanup: % entries deleted', v_error_occurrences_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Error occurrences cleanup failed: %', SQLERRM;
            v_error_occurrences_success := false;
        END;

        -- ============================================================
        -- CLEANUP 8: Background job runs (1 year, D51 : l'admin voit
        -- l'historique des passages, échecs compris, sur l'année)
        -- ============================================================
        BEGIN
            DELETE FROM background_job_runs
            WHERE started_at < NOW() - INTERVAL '1 year';
            GET DIAGNOSTICS v_background_jobs_deleted = ROW_COUNT;
            v_background_jobs_success := true;
            RAISE NOTICE 'Background job runs cleanup: % entries deleted', v_background_jobs_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Background job runs cleanup failed: %', SQLERRM;
            v_background_jobs_success := false;
        END;

        -- ============================================================
        -- CLEANUP 9: Account deletion audit (1 year, D51), sauf les
        -- lignes dont les fichiers ne sont pas encore retirés
        -- ============================================================
        BEGIN
            v_account_deletion_audit_deleted := public.cleanup_account_deletion_audit();
            v_account_deletion_audit_success := true;
            RAISE NOTICE 'Account deletion audit cleanup: % entries deleted', v_account_deletion_audit_deleted;
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Account deletion audit cleanup failed: %', SQLERRM;
            v_account_deletion_audit_success := false;
        END;

        -- ============================================================
        -- Complete job run with results
        -- ============================================================
        v_total_deleted := COALESCE(v_error_logs_deleted, 0) +
                           COALESCE(v_presence_deleted, 0) +
                           COALESCE(v_friendships_deleted, 0) +
                           COALESCE(v_messages_deleted, 0) +
                           COALESCE(v_private_messages_deleted, 0) +
                           COALESCE(v_audit_logs_deleted, 0) +
                           COALESCE(v_error_occurrences_deleted, 0) +
                           COALESCE(v_background_jobs_deleted, 0) +
                           COALESCE(v_account_deletion_audit_deleted, 0);

        -- D51 : une étape en échec et une autre réussie = « partial », compté avec les
        -- échecs par la page admin (avant : « success », l'échec ne se voyait pas).
        v_all_success := v_c11_success AND v_trace_answers_success AND v_web_vitals_success
            AND v_error_logs_success AND v_presence_success AND v_friendships_success
            AND v_messages_success AND v_private_messages_success
            AND v_audit_logs_success AND v_error_occurrences_success
            AND v_background_jobs_success AND v_account_deletion_audit_success;
        v_any_success := v_c11_success OR v_trace_answers_success OR v_web_vitals_success
            OR v_error_logs_success OR v_presence_success OR v_friendships_success
            OR v_messages_success OR v_private_messages_success
            OR v_audit_logs_success OR v_error_occurrences_success
            OR v_background_jobs_success OR v_account_deletion_audit_success;

        PERFORM complete_job_run(
            v_run_id,
            CASE
                WHEN v_all_success THEN 'success'
                WHEN v_any_success THEN 'partial'
                ELSE 'failed'
            END,
            CASE
                WHEN v_all_success THEN NULL
                ELSE 'Au moins une étape a échoué (voir *_success dans les métadonnées)'
            END,
            jsonb_build_object(
                'retention_periods', v_periods,
                'retention_c11_success', v_c11_success,
                'retention_c11', v_c11_result,
                'trace_answers_success', v_trace_answers_success,
                'trace_answers_purged', v_trace_answers_result,
                'web_vital_samples_success', v_web_vitals_success,
                'web_vital_samples_deleted', v_web_vitals_result,
                'error_logs_deleted', COALESCE(v_error_logs_deleted, 0),
                'error_logs_success', v_error_logs_success,
                'presence_deleted', COALESCE(v_presence_deleted, 0),
                'presence_success', v_presence_success,
                'friendships_deleted', COALESCE(v_friendships_deleted, 0),
                'friendships_success', v_friendships_success,
                'messages_deleted', COALESCE(v_messages_deleted, 0),
                'messages_success', v_messages_success,
                'private_messages_deleted', COALESCE(v_private_messages_deleted, 0),
                'private_messages_success', v_private_messages_success,
                'audit_logs_deleted', COALESCE(v_audit_logs_deleted, 0),
                'audit_logs_success', v_audit_logs_success,
                'error_occurrences_deleted', COALESCE(v_error_occurrences_deleted, 0),
                'error_occurrences_success', v_error_occurrences_success,
                'background_jobs_deleted', COALESCE(v_background_jobs_deleted, 0),
                'background_jobs_success', v_background_jobs_success,
                'account_deletion_audit_deleted', COALESCE(v_account_deletion_audit_deleted, 0),
                'account_deletion_audit_success', v_account_deletion_audit_success,
                'total_deleted', v_total_deleted,
                'rgpd_compliance', 'Art. 5(1)(e) - Storage limitation'
            )
        );

        RAISE NOTICE 'RGPD Retention cleanup complete: % total entries deleted', v_total_deleted;
        RAISE NOTICE '  - Error logs: %, Presence: %, Friendships: %',
            v_error_logs_deleted, v_presence_deleted, v_friendships_deleted;
        RAISE NOTICE '  - Messages: %, Private messages: %',
            v_messages_deleted, v_private_messages_deleted;
        RAISE NOTICE '  - Audit logs: %, Error occurrences: %, Background jobs: %, Account deletion audit: %',
            v_audit_logs_deleted, v_error_occurrences_deleted, v_background_jobs_deleted,
            v_account_deletion_audit_deleted;

    EXCEPTION WHEN OTHERS THEN
        PERFORM complete_job_run(
            v_run_id,
            'failed',
            SQLERRM,
            jsonb_build_object(
                'retention_periods', v_periods,
                'retention_c11_success', v_c11_success,
                'trace_answers_success', v_trace_answers_success,
                'web_vital_samples_success', v_web_vitals_success,
                'error_logs_deleted', COALESCE(v_error_logs_deleted, 0),
                'presence_deleted', COALESCE(v_presence_deleted, 0),
                'friendships_deleted', COALESCE(v_friendships_deleted, 0),
                'messages_deleted', COALESCE(v_messages_deleted, 0),
                'private_messages_deleted', COALESCE(v_private_messages_deleted, 0),
                'audit_logs_deleted', COALESCE(v_audit_logs_deleted, 0),
                'error_occurrences_deleted', COALESCE(v_error_occurrences_deleted, 0),
                'background_jobs_deleted', COALESCE(v_background_jobs_deleted, 0),
                'account_deletion_audit_deleted', COALESCE(v_account_deletion_audit_deleted, 0),
                'error_logs_success', v_error_logs_success,
                'presence_success', v_presence_success,
                'friendships_success', v_friendships_success,
                'messages_success', v_messages_success,
                'private_messages_success', v_private_messages_success,
                'audit_logs_success', v_audit_logs_success,
                'error_occurrences_success', v_error_occurrences_success,
                'background_jobs_success', v_background_jobs_success,
                'account_deletion_audit_success', v_account_deletion_audit_success
            )
        );
        RAISE;
    END;
END;
$function$;

COMMENT ON FUNCTION public.run_cleanup_expired_data() IS
	'Purge RGPD hebdomadaire (pg_cron rgpd-retention-cleanup, dimanche 03:00 UTC). Appelle '
	'run_retention_c11, purge_trace_answers, purge_web_vital_samples, puis efface error_logs '
	'(30 j), user_presence (30 j), friendships refusées (2 ans), messages et private_messages '
	'(3 ans), audit_logs (60 j), error_occurrences (30 j), background_job_runs (1 an), '
	'account_deletion_audit (1 an, sauf fichiers encore à retirer). Passage journalisé '
	'success, partial (au moins une étape en échec) ou failed.';

-- ----------------------------------------------------------------------------
-- 5. Suppression de compte : journal d'audit sans valeurs, IP ni navigateur (D50)
-- ----------------------------------------------------------------------------

CREATE OR REPLACE FUNCTION public.delete_user_account(p_user_id uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $$
DECLARE
	v_result jsonb := '{}';
	v_count integer;
	v_role text;
	v_fk record;
	v_blocked boolean;
	v_paths jsonb;
BEGIN
	IF p_user_id IS NULL THEN
		RAISE EXCEPTION 'User ID cannot be NULL';
	END IF;

	SELECT role INTO v_role FROM profiles WHERE id = p_user_id;
	IF v_role IS DISTINCT FROM 'student' THEN
		-- Profil absent, prof ou admin : rien n'est touché.
		RAISE EXCEPTION 'delete_user_account: student accounts only (role %)', coalesce(v_role, 'none')
			USING ERRCODE = '42501';
	END IF;

	-- 0. Fichiers à retirer du storage, collectés avant que la cascade n'efface
	--    les lignes qui portent leur chemin. La route fait le remove().
	v_paths := jsonb_build_object(
		'chat-attachments', coalesce((
			SELECT jsonb_agg(DISTINCT ma.storage_path)
			FROM message_attachments ma
			WHERE ma.storage_path IS NOT NULL
			  AND (ma.uploaded_by = p_user_id
			       OR ma.message_id IN (SELECT id FROM messages WHERE sender_id = p_user_id)
			       -- conversations créées par l'élève : la cascade emporte aussi les
			       -- messages (et pièces jointes) des autres participants
			       OR ma.message_id IN (
			            SELECT m.id FROM messages m
			            JOIN conversations c ON c.id = m.conversation_id
			            WHERE c.created_by = p_user_id))
		), '[]'::jsonb),
		-- L'élève écrit lui-même storage_path et screenshot_path : seul un chemin rangé
		-- comme l'application range SES fichiers est rendu (sinon il ferait retirer, par le
		-- client service, le fichier d'un camarade). Rangements : file-upload.ts
		-- (messages/<message>/…) et api/bug-reports/[reportId]/screenshot (<élève>/<rapport>/…).
		'message-attachments', coalesce((
			SELECT jsonb_agg(DISTINCT ma.storage_path)
			FROM message_attachments_v2 ma
			JOIN private_messages pm ON pm.id = ma.message_id
			WHERE ma.uploaded_by = p_user_id
			  AND pm.sender_id = p_user_id
			  AND ma.storage_path IS NOT NULL
			  AND starts_with(lower(ma.storage_path), 'messages/' || ma.message_id::text || '/')
			  AND ('/' || ma.storage_path || '/') NOT LIKE '%/../%'
		), '[]'::jsonb),
		-- Captures : TOUT le dossier <élève>/ du bucket, lu dans storage.objects (écart
		-- T34). L'élève y dépose aussi, par l'API du stockage, des fichiers qu'aucun
		-- rapport ne nomme ; lire bug_reports.screenshot_path les oubliait. Même règle
		-- de dossier que les policies du bucket (20261126060050) : seul l'élève (ou
		-- l'admin) écrit dans ce dossier. Pas de filtre « .. » ici (il reste pour les
		-- chemins écrits par l'élève ci-dessus) : le nom vient de storage.objects, que
		-- l'API du stockage range normalisé (<élève>/a/../b.png devient <élève>/b.png,
		-- mesuré le 2026-11-28), et le retrait se fait au nom exact.
		'bug-report-screenshots', coalesce((
			SELECT jsonb_agg(o.name ORDER BY o.name)
			FROM storage.objects o
			WHERE o.bucket_id = 'bug-report-screenshots'
			  AND (storage.foldername(o.name))[1] = p_user_id::text
		), '[]'::jsonb)
	);

	-- 0 bis. Journal d'audit (D50, décision de David du 2026-12-19) : les lignes de
	--    l'élève gardent date, action, table, auteur et ligne visée ; elles perdent les
	--    valeurs copiées, l'IP et le navigateur. Lignes de l'élève = même définition que
	--    la policy « Users can view audit logs for their own data » : ce qu'il a fait
	--    (user_id), son profil (record_id, quel que soit l'auteur), les lignes qui le
	--    nomment (student_id) ; plus les lignes d'exercices à lui, dont l'audit ne
	--    nomme que la ligne (record_id) quand une modification ne touche pas student_id.
	--    Fait AVANT les effacements : ils lisent exercise_completions et
	--    student_exercise_mastery. Les lignes que la suite écrit (effacement ici, cascade
	--    de auth.admin.deleteUser ensuite) sont des DELETE, que audit_trigger_func
	--    écrit déjà sans valeurs (20260902107000), avec l'auteur de l'appel (aucun
	--    pour le serveur) et jamais d'IP ni de navigateur.
	--    Limites acceptées : le vidage a lieu ici, dans le RPC, AVANT auth.admin.deleteUser
	--    (route de suppression, run_retention_c11) ; si deleteUser échoue ensuite, le compte
	--    reste mais son journal est déjà vidé. Une ligne écrite par l'élève entre ce RPC et
	--    deleteUser (session encore ouverte) n'est pas vidée (écart L218 du registre).
	UPDATE audit_logs
	SET old_values = NULL, new_values = NULL, ip_address = NULL, user_agent = NULL
	WHERE (user_id = p_user_id
	       OR (table_name = 'profiles' AND record_id = p_user_id)
	       OR old_values ->> 'student_id' = p_user_id::text
	       OR new_values ->> 'student_id' = p_user_id::text
	       OR (table_name = 'exercise_completions' AND record_id IN (
	            SELECT ec.id FROM exercise_completions ec WHERE ec.student_id = p_user_id))
	       OR (table_name = 'student_exercise_mastery' AND record_id IN (
	            SELECT sem.id FROM student_exercise_mastery sem WHERE sem.student_id = p_user_id)))
	  AND (old_values IS NOT NULL OR new_values IS NOT NULL
	       OR ip_address IS NOT NULL OR user_agent IS NOT NULL);
	GET DIAGNOSTICS v_count = ROW_COUNT;
	v_result := v_result || jsonb_build_object('audit_logs_minimized', v_count);

	-- 1. Messages de l'élève : le texte disparaît pour tout le monde. L'aperçu de
	--    conversation recopie le texte du dernier message ; la clé étrangère n'en
	--    efface que l'identifiant, l'aperçu doit être vidé ici.
	UPDATE conversations
	SET last_message_preview = NULL
	WHERE last_message_id IN (SELECT id FROM messages WHERE sender_id = p_user_id);

	DELETE FROM messages WHERE sender_id = p_user_id;
	GET DIAGNOSTICS v_count = ROW_COUNT;
	v_result := v_result || jsonb_build_object('messages_deleted', v_count);

	-- 2. Clés étrangères vers profiles SANS ON DELETE : sans ce nettoyage,
	--    auth.admin.deleteUser échoue sur la cascade.
	DELETE FROM exercise_completions WHERE student_id = p_user_id;
	GET DIAGNOSTICS v_count = ROW_COUNT;
	v_result := v_result || jsonb_build_object('exercise_completions_deleted', v_count);

	DELETE FROM exercise_assignments WHERE student_id = p_user_id;
	GET DIAGNOSTICS v_count = ROW_COUNT;
	v_result := v_result || jsonb_build_object('exercise_assignments_deleted', v_count);

	UPDATE student_achievements SET unlocked_by = NULL WHERE unlocked_by = p_user_id;
	GET DIAGNOSTICS v_count = ROW_COUNT;
	v_result := v_result || jsonb_build_object('student_achievements_unlocked_by_nullified', v_count);

	-- reviewed_by est inscriptible par un autre élève sur son propre signalement :
	-- il ne doit pas pouvoir empêcher cette suppression.
	UPDATE worksheet_error_reports SET reviewed_by = NULL WHERE reviewed_by = p_user_id;
	GET DIAGNOSTICS v_count = ROW_COUNT;
	v_result := v_result || jsonb_build_object('worksheet_error_reports_reviewed_by_nullified', v_count);

	-- 3. Garde d'atomicité : plus AUCUNE référence sans ON DELETE ne doit viser le
	--    compte, sinon auth.admin.deleteUser échouerait APRÈS nos effacements.
	--    On lève : la transaction est annulée, l'élève n'a rien perdu.
	-- Une clé composite ne serait vérifiée que sur sa première colonne : on refuse
	-- de conclure plutôt que de laisser passer (aucune n'existe au 2026-10-10).
	IF EXISTS (
		SELECT 1 FROM pg_constraint c
		WHERE c.contype = 'f' AND c.confdeltype IN ('a', 'r')
		  AND c.confrelid IN ('public.profiles'::regclass, 'auth.users'::regclass)
		  AND array_length(c.conkey, 1) > 1
	) THEN
		RAISE EXCEPTION 'delete_user_account: composite foreign key to the account, guard must be extended';
	END IF;

	FOR v_fk IN
		SELECT c.conrelid::regclass AS tbl, a.attname AS col
		FROM pg_constraint c
		JOIN pg_attribute a ON a.attrelid = c.conrelid AND a.attnum = c.conkey[1]
		WHERE c.contype = 'f'
		  AND c.confdeltype IN ('a', 'r')
		  AND c.confrelid IN ('public.profiles'::regclass, 'auth.users'::regclass)
	LOOP
		EXECUTE format('SELECT EXISTS (SELECT 1 FROM %s WHERE %I = $1)', v_fk.tbl, v_fk.col)
			INTO v_blocked USING p_user_id;
		IF v_blocked THEN
			RAISE EXCEPTION 'delete_user_account: % still references the account', v_fk.tbl || '.' || v_fk.col
				USING ERRCODE = '23503';
		END IF;
	END LOOP;

	-- Le reste (économie, jeux, SRS, conversations privées, consentements…) part
	-- avec la cascade de profiles lors de auth.admin.deleteUser.
	RETURN v_result || jsonb_build_object('storage_paths', v_paths);
END;
$$;

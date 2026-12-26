-- ============================================================================
-- Purges de conformité, suite (écarts L217, L218, L219, L220)
-- ============================================================================
--
-- Phase 0 validée par David le 2026-12-21 (docs/wip/ecarts-conformite-purges-progress.md) :
--   L217 (B) — une trace de suppression de compte gardée plus d'un an (fichiers pas encore
--         retirés) perd son IP et son navigateur ; la ligne reste. Le volet A (la tâche des
--         fichiers reprend les suppressions en échec dont le compte n'existe plus) est
--         dans src/lib/server/deleted-account-files.ts, sans SQL ;
--   L218 — (1) minimize_account_audit_logs : le vidage des lignes d'audit d'un élève,
--         sorti de delete_user_account pour que la route de suppression le rejoue APRÈS
--         auth.admin.deleteUser (une ligne écrite par l'élève entre les deux) ;
--         (2) delete_user_account efface lui-même profiles.status_changed_by quand il vaut
--         l'élève (au lieu de la cascade SET NULL de deleteUser), et vide la ligne d'audit
--         que cet effacement écrit (elle copiait son identifiant dans old_values) ;
--   L219 — run_cleanup_all écrit « partial » quand une étape échoue et une autre réussit
--         (avant : « success ») ; un effacement de données d'élèves en échec reste « failed » ;
--   L220 — index sur audit_logs pour chaque branche du vidage : il ne relit plus toute la
--         table, pour chaque compte expiré de run_retention_c11.
--
-- Qui pourra lire quoi, qu'il ne pouvait pas lire avant : PERSONNE.
--   minimize_account_audit_logs est exécutable par le serveur (service_role) seul.
-- Qui ne pourra plus lire ce qu'il lisait : l'admin perd
--   - l'IP et le navigateur des traces de suppression de plus d'un an encore gardées ;
--   - les valeurs copiées d'une ligne d'audit écrite par l'élève pendant sa suppression, et
--     de celle qui efface son identifiant d'un profil dont il avait changé le statut.
--   Aucune ligne n'est effacée par cette migration ni par ses fonctions.
--
-- Ce qui change dans les données, et quand (rien au moment où la migration est appliquée,
-- hors construction des index) :
--   - au premier dimanche suivant : colonnes ip_address, user_agent vidées sur les traces
--     de suppression de plus d'un an ;
--   - à chaque suppression de compte : old_values, new_values, ip_address, user_agent vidés
--     sur les lignes décrites ci-dessus ; profiles.status_changed_by remis à NULL (ce que
--     la cascade faisait déjà, un instant plus tard).
--
-- Droits : CREATE OR REPLACE garde ceux de delete_user_account,
--   cleanup_account_deletion_audit (service_role seul) et run_cleanup_all (service_role
--   seul, 20261003180000). La nouvelle fonction est fermée à PUBLIC, anon, authenticated.
--
-- Définitions reprises de la dernière migration de chacune :
--   delete_user_account, cleanup_account_deletion_audit : 20261218235423_purges_conformite.sql ;
--   run_cleanup_all : 20261219155650_polonais_effacement_nocturne.sql.
--
-- Tests : tests/integration/purges-conformite-suite.test.ts
--
-- ROLLBACK :
--   1. rejouer delete_user_account et cleanup_account_deletion_audit de
--      20261218235423_purges_conformite.sql ;
--   2. rejouer run_cleanup_all (et son commentaire) de
--      20261219155650_polonais_effacement_nocturne.sql ;
--   3. DROP FUNCTION public.minimize_account_audit_logs(uuid);
--   4. DROP INDEX public.idx_audit_logs_user_id, public.idx_audit_logs_table_record,
--      public.idx_audit_logs_old_student_id, public.idx_audit_logs_new_student_id;
--   Les colonnes vidées ne reviennent pas.
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 1. Index du vidage (L220)
-- ----------------------------------------------------------------------------
-- Une branche par index : le OR du vidage devient un BitmapOr au lieu d'un parcours de
-- toute la table. Index partiels sur student_id : la plupart des lignes n'en ont pas
-- (« = valeur » implique « IS NOT NULL », le planificateur les prend).

CREATE INDEX IF NOT EXISTS idx_audit_logs_user_id
	ON public.audit_logs (user_id);
CREATE INDEX IF NOT EXISTS idx_audit_logs_table_record
	ON public.audit_logs (table_name, record_id);
CREATE INDEX IF NOT EXISTS idx_audit_logs_old_student_id
	ON public.audit_logs ((old_values ->> 'student_id'))
	WHERE (old_values ->> 'student_id') IS NOT NULL;
CREATE INDEX IF NOT EXISTS idx_audit_logs_new_student_id
	ON public.audit_logs ((new_values ->> 'student_id'))
	WHERE (new_values ->> 'student_id') IS NOT NULL;

-- ----------------------------------------------------------------------------
-- 2. Vidage des lignes d'audit d'un élève, rejouable (L218 (1))
-- ----------------------------------------------------------------------------

CREATE OR REPLACE FUNCTION public.minimize_account_audit_logs(p_user_id uuid)
RETURNS integer
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, pg_temp
AS $$
DECLARE
	v_count integer;
BEGIN
	IF p_user_id IS NULL THEN
		RAISE EXCEPTION 'User ID cannot be NULL';
	END IF;

	-- D50 (David, 2026-12-19) : les lignes de l'élève gardent date, action, table, auteur
	-- et ligne visée ; elles perdent les valeurs copiées, l'IP et le navigateur. Lignes de
	-- l'élève = même définition que la policy « Users can view audit logs for their own
	-- data » : ce qu'il a fait (user_id), son profil (record_id, quel que soit l'auteur),
	-- les lignes qui le nomment (student_id) ; plus les lignes d'exercices à lui, dont
	-- l'audit ne nomme que la ligne (record_id) quand une modification ne touche pas
	-- student_id. Ces deux dernières branches ne trouvent plus rien une fois ses
	-- exercices effacés : delete_user_account l'appelle AVANT ses effacements.
	-- Appelée deux fois pour une suppression par la route (avant et après
	-- auth.admin.deleteUser) : la seconde vide une ligne que l'élève aurait écrite entre
	-- les deux (écart L218). Elle ne la trouve que par son profil ou par student_id :
	-- deleteUser a déjà remis user_id à NULL (audit_logs_user_id_fkey, SET NULL).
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
	RETURN v_count;
END;
$$;

COMMENT ON FUNCTION public.minimize_account_audit_logs(uuid) IS
	'D50, L218 (2026-12-21) : vide valeurs, IP et navigateur des lignes d''audit d''un élève '
	'supprimé (lignes gardées). Appelée par delete_user_account, puis par la route de '
	'suppression après auth.admin.deleteUser. Serveur seul.';

REVOKE EXECUTE ON FUNCTION public.minimize_account_audit_logs(uuid) FROM PUBLIC, anon, authenticated;
GRANT EXECUTE ON FUNCTION public.minimize_account_audit_logs(uuid) TO service_role;

-- ----------------------------------------------------------------------------
-- 3. Suppression de compte : vidage partagé, statut d'un autre profil (L218 (2))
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
	v_status_profiles uuid[];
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

	-- 0 bis. Journal d'audit (D50, décision de David du 2026-12-19) : voir
	--    minimize_account_audit_logs. Fait AVANT les effacements : il lit
	--    exercise_completions et student_exercise_mastery. Les lignes que la suite écrit
	--    (effacement ici, cascade de auth.admin.deleteUser ensuite) sont des DELETE, que
	--    audit_trigger_func écrit déjà sans valeurs (20260902107000), avec l'auteur de
	--    l'appel (aucun pour le serveur) et jamais d'IP ni de navigateur.
	--    Limite acceptée : si deleteUser échoue ensuite, le compte reste mais son journal
	--    est déjà vidé. La route rejoue le vidage après deleteUser (écart L218) ;
	--    run_retention_c11 efface auth.users dans la même transaction, sans fenêtre.
	v_count := public.minimize_account_audit_logs(p_user_id);
	v_result := v_result || jsonb_build_object('audit_logs_minimized', v_count);

	-- 0 ter. Profils dont l'élève a changé le statut (écart L218) : la cascade
	--    profiles_status_changed_by_fkey (SET NULL) de deleteUser écrivait une ligne
	--    d'audit UPDATE avec son identifiant dans old_values. On remet la colonne à NULL
	--    ici, puis on vide la ligne que cette modification vient d'écrire, et celles qui
	--    avaient posé son identifiant dans ces profils (les autres modifications de ces
	--    profils gardent leurs valeurs).
	--    Limites acceptées (revues de la PR) : si deleteUser échoue ensuite, le compte
	--    reste mais ces profils ont perdu « qui a changé leur statut » ; une ligne d'un
	--    profil dont status_changed_by a changé depuis (plus dans v_status_profiles) et
	--    qui garde l'identifiant de l'élève en old_values n'est pas vidée.
	--    La garde guard_profile_reserved_fields laisse passer : current_user n'est ni
	--    authenticated ni anon dans cette fonction SECURITY DEFINER.
	WITH changed AS (
		UPDATE profiles SET status_changed_by = NULL
		WHERE status_changed_by = p_user_id
		RETURNING id
	)
	SELECT coalesce(array_agg(id), '{}') INTO v_status_profiles FROM changed;

	UPDATE audit_logs
	SET old_values = NULL, new_values = NULL, ip_address = NULL, user_agent = NULL
	WHERE table_name = 'profiles'
	  AND record_id = ANY (v_status_profiles)
	  AND (old_values ->> 'status_changed_by' = p_user_id::text
	       OR new_values ->> 'status_changed_by' = p_user_id::text);
	v_result := v_result || jsonb_build_object(
		'profiles_status_changed_by_nullified', cardinality(v_status_profiles));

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

-- ----------------------------------------------------------------------------
-- 4. Traces de suppression gardées plus d'un an : sans IP ni navigateur (L217 B)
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

	-- L217 (B, David, 2026-12-21) : une ligne gardée plus d'un an (fichiers pas encore
	-- retirés : suppression en échec d'un compte qui existe toujours, retrait en panne)
	-- perd l'IP et le navigateur ; la liste des fichiers et l'empreinte de l'adresse
	-- restent, elles servent à finir le retrait.
	UPDATE account_deletion_audit
	SET ip_address = NULL, user_agent = NULL
	WHERE requested_at < now() - interval '1 year'
	  AND (ip_address IS NOT NULL OR user_agent IS NOT NULL);

	RETURN v_effacees;
END;
$$;

COMMENT ON FUNCTION public.cleanup_account_deletion_audit() IS
	'D51 (2026-12-19) : efface les traces de suppression de compte de plus d''un an, sauf '
	'celles dont les fichiers ne sont pas encore retirés du stockage ; L217 (2026-12-21) : '
	'celles-ci perdent leur IP et leur navigateur. Appelée par run_cleanup_expired_data '
	'(hebdomadaire). Rend le nombre de lignes effacées.';

-- ----------------------------------------------------------------------------
-- 5. Purge de chaque nuit : « partial » (L219)
-- ----------------------------------------------------------------------------
-- Corps de 20261219155650, seul le statut du passage change.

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
                WHEN v_cache_success AND v_notifications_success AND v_rate_limits_success
                    THEN 'success'
                -- L219 : une étape en échec, d'autres réussies (les trois effacements
                -- d'élèves au moins) = « partial », compté avec les échecs par la page
                -- admin, comme la purge du dimanche (D51)
                ELSE 'partial'
            END,
            -- Les messages s'il y a lieu (concat_ws saute les NULL ; NULL si aucun)
            nullif(concat_ws(' ; ',
                v_grand_prix_error, v_czar_error, v_polonais_error,
                CASE WHEN NOT (v_cache_success AND v_notifications_success AND v_rate_limits_success)
                    THEN 'Au moins une étape a échoué (voir *_success dans les métadonnées)' END
            ), ''),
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
	'pg_cron job « cleanup-all », chaque jour à 02:00 UTC. Efface : cache expiré, notifications expirées, rate_limits expirés, courses du Grand Prix (purge_grand_prix_races) et batailles contre le Czar (purge_czar_battles) finies depuis plus de 2 h ou jamais finies créées depuis plus de 4 h, duels du Polonais masqué (polonais_duels_purge) finis depuis 30 jours et invitations expirées. Run « failed » si l''un de ces trois effacements échoue ; « success » si tout réussit ; « partial » sinon (L219).';

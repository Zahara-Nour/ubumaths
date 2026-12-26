-- ============================================================================
-- Traces de suppression de compte déjà en base : réduites comme les neuves (PR 3 bis)
-- ============================================================================
--
-- Suite de 20261226134357 (docs/wip/admin-suppression-eleve-progress.md, réponse B de David) :
-- les suppressions neuves ne gardent plus ni IP, ni navigateur, ni noms de fichiers ; celle-ci
-- ramène les anciennes traces à la même forme.
--
-- ⛔ DESTRUCTIVE, accordée par David le 2026-12-26. Perdu pour de bon :
--   1. l'IP et le navigateur des suppressions réussies ;
--   2. l'identifiant du compte sur les suppressions en échec dont le compte a disparu ;
--   3. les noms des fichiers déjà retirés du stockage.
-- Restent : dates, statut, empreinte de l'adresse, demandeur, compteurs du nettoyage.
-- Relevé en prod le 2026-12-26 : une seule ligne, « completed » : IP et navigateur perdus (1) ;
-- ses listes de fichiers, déjà vides, sont mises en forme (3), aucun nom perdu. Aucune pour 2.
--
-- À appliquer APRÈS le deploy:prod qui livre la PR 3 (#4687) : avant, l'ancien code écrirait
-- encore des traces « completed » avec IP et navigateur, qui échapperaient à cette passe.
--
-- Une trace en échec qui nomme encore des fichiers à retirer n'est pas touchée : la tâche du
-- dimanche s'en sert, puis la vide elle-même (src/lib/server/deleted-account-files.ts).
--
-- Les demandes refusées (« rate_limited ») ne sont pas touchées : hors de l'accord, aucune en prod
-- au relevé, et strip_deleted_profile_traces les traite depuis 20261226134357.
--
-- Qui pourra lire quoi, qu'il ne pouvait pas lire avant : personne ne gagne d'accès.
-- Qui ne pourra plus lire ce qu'il lisait : le serveur seul lisait cette table.
--
-- Rejouable : une trace déjà réduite ne correspond plus aux filtres.
-- Tests : tests/integration/suppression-traces-en-base.test.ts
-- ROLLBACK : impossible (données perdues).
-- ============================================================================

-- 1. Suppressions réussies : ni IP, ni navigateur.
UPDATE public.account_deletion_audit
SET ip_address = NULL, user_agent = NULL
WHERE status = 'completed'
  AND (ip_address IS NOT NULL OR user_agent IS NOT NULL);

-- 2. Suppressions en échec d'un compte disparu, sans fichier à retirer : plus d'identifiant.
--    Datées si leurs listes sont vides, comme par strip_deleted_profile_traces.
UPDATE public.account_deletion_audit a
SET user_id = NULL,
	storage_removed_at = CASE WHEN a.cleanup_result IS NULL
		THEN a.storage_removed_at ELSE coalesce(a.storage_removed_at, now()) END
WHERE a.status = 'failed'
  AND a.user_id IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM public.profiles p WHERE p.id = a.user_id)
  AND NOT public.account_deletion_files_pending(a.cleanup_result, a.storage_removed_at);

-- 3. Fichiers retirés : leurs noms ne servent plus.
UPDATE public.account_deletion_audit
SET cleanup_result = jsonb_set(cleanup_result, '{storage_paths}', '{}'::jsonb)
WHERE storage_removed_at IS NOT NULL
  AND jsonb_typeof(cleanup_result) = 'object'
  AND cleanup_result ? 'storage_paths'
  AND cleanup_result -> 'storage_paths' <> '{}'::jsonb;

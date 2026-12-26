-- ============================================================================
-- Suppression d'un élève : trace réduite et preuve de l'accord des parents (PR 3)
-- ============================================================================
--
-- Phase 0 validée par David le 2026-12-26 (docs/wip/admin-suppression-eleve-progress.md) :
--   B  — la trace d'une suppression garde le moins possible. L'IP, le navigateur et les noms de
--        fichiers sont vidés par le serveur (src/lib/server/account-deletion.ts et
--        deleted-account-files.ts) ; ici, l'identifiant de l'élève sur ses traces en échec ;
--   D  — un accord parental DONNÉ laisse une preuve d'un an : date de l'accord, date de la
--        suppression, empreinte de l'adresse du parent, rien d'autre ;
--   et l'identifiant de l'élève quitte les metadata des récompenses des autres (échanges, retraits).
--
-- Qui pourra lire quoi, qu'il ne pouvait pas lire avant : PERSONNE parmi les comptes.
--   parental_consent_proofs : RLS active, aucune policy, lecture par le serveur seul.
-- Qui ne pourra plus lire ce qu'il lisait : personne à l'application de la migration. Ensuite,
--   à chaque suppression de compte, l'identifiant (sans nom) disparaît des endroits ci-dessus.
--
-- Additive : aucune ligne existante n'est modifiée ni effacée par cette migration. Les traces
-- déjà en base sont traitées par une migration à part (accord de David demandé à part).
--
-- Déclencheurs sur profiles : ils couvrent toutes les portes (page Profil, page Users, purge de
-- conservation run_retention_c11), dans la transaction qui efface le compte.
--
-- Définition reprise de sa dernière version : cleanup_account_deletion_audit,
--   20261221111602_purges_conformite_suite.sql. CREATE OR REPLACE garde ses droits.
--
-- Tests : tests/integration/suppression-trace-preuve.test.ts
--
-- ROLLBACK :
--   1. rejouer cleanup_account_deletion_audit de 20261221111602 ;
--   2. drop trigger trg_keep_parental_consent_proof on public.profiles;
--      drop trigger trg_strip_deleted_profile_traces on public.profiles;
--   3. drop function public.keep_parental_consent_proof();
--      drop function public.strip_deleted_profile_traces();
--      drop function public.account_deletion_files_pending(jsonb, timestamptz);
--   4. drop table public.parental_consent_proofs;  -- les preuves gardées sont perdues
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 1. Preuve de l'accord des parents, gardée un an après la suppression
-- ----------------------------------------------------------------------------

CREATE TABLE public.parental_consent_proofs (
	id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
	consent_given_at timestamptz NOT NULL,
	-- Le jour seul : à l'instant près, la date désignerait la ligne d'audit_logs de l'élève.
	account_deleted_at date NOT NULL DEFAULT current_date,
	parent_email_hash text NOT NULL
		CONSTRAINT parental_consent_proofs_hash CHECK (parent_email_hash ~ '^[0-9a-f]{64}$')
);

COMMENT ON TABLE public.parental_consent_proofs IS
	'Preuve minimale de l''accord des parents d''un élève supprimé, gardée 1 an '
	'(cleanup_account_deletion_audit). Ni nom ni identifiant de l''élève. Serveur seul.';
COMMENT ON COLUMN public.parental_consent_proofs.parent_email_hash IS
	'SHA-256 (hex) de l''adresse du parent, en minuscules et sans espaces autour.';

ALTER TABLE public.parental_consent_proofs ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.parental_consent_proofs FROM PUBLIC, anon, authenticated, service_role;
GRANT SELECT ON public.parental_consent_proofs TO service_role;

-- BEFORE DELETE : la cascade n'a pas encore effacé parental_consents.
CREATE FUNCTION public.keep_parental_consent_proof()
RETURNS trigger
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, pg_temp
AS $$
BEGIN
	INSERT INTO parental_consent_proofs (consent_given_at, parent_email_hash)
	SELECT pc.consent_given_at,
		encode(extensions.digest(lower(trim(pc.parent_email)), 'sha256'), 'hex')
	FROM parental_consents pc
	WHERE pc.student_id = OLD.id
	  AND pc.status = 'granted'
	  AND pc.consent_given_at IS NOT NULL;
	RETURN OLD;
END;
$$;

REVOKE EXECUTE ON FUNCTION public.keep_parental_consent_proof() FROM PUBLIC, anon, authenticated;

COMMENT ON FUNCTION public.keep_parental_consent_proof() IS
	'Garde la preuve minimale d''un accord parental donné quand le compte de l''élève est effacé.';

CREATE TRIGGER trg_keep_parental_consent_proof
	BEFORE DELETE ON public.profiles
	FOR EACH ROW EXECUTE FUNCTION public.keep_parental_consent_proof();

-- ----------------------------------------------------------------------------
-- 2. Fichiers encore à retirer ? (règle partagée par la purge et le déclencheur)
-- ----------------------------------------------------------------------------
-- Vrai si la trace est la SEULE liste de fichiers encore à retirer du stockage. Un
-- cleanup_result illisible compte comme « oui » : on garde.

CREATE FUNCTION public.account_deletion_files_pending(
	p_cleanup_result jsonb,
	p_storage_removed_at timestamptz
)
RETURNS boolean
LANGUAGE sql
IMMUTABLE
SET search_path = public, pg_temp
AS $$
	SELECT CASE
		WHEN p_storage_removed_at IS NOT NULL OR p_cleanup_result IS NULL THEN false
		WHEN jsonb_typeof(p_cleanup_result -> 'storage_paths') IS DISTINCT FROM 'object' THEN true
		ELSE EXISTS (
			SELECT 1
			FROM jsonb_each(p_cleanup_result -> 'storage_paths') AS f(bucket, chemins)
			WHERE CASE WHEN jsonb_typeof(f.chemins) = 'array'
				THEN jsonb_array_length(f.chemins) > 0
				ELSE true END
		)
	END;
$$;

REVOKE EXECUTE ON FUNCTION public.account_deletion_files_pending(jsonb, timestamptz)
	FROM PUBLIC, anon, authenticated;
GRANT EXECUTE ON FUNCTION public.account_deletion_files_pending(jsonb, timestamptz) TO service_role;

COMMENT ON FUNCTION public.account_deletion_files_pending(jsonb, timestamptz) IS
	'Une trace de suppression nomme-t-elle encore des fichiers à retirer du stockage ?';

-- ----------------------------------------------------------------------------
-- 3. Identifiant du compte effacé : traces en échec, metadata des partenaires
-- ----------------------------------------------------------------------------

CREATE FUNCTION public.strip_deleted_profile_traces()
RETURNS trigger
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, pg_temp
AS $$
DECLARE
	v_cles constant text[] := ARRAY['traded_to', 'received_from', 'partner_id', 'removed_by'];
BEGIN
	-- Une trace qui nomme encore des fichiers garde l'identifiant : la tâche hebdomadaire
	-- s'en sert pour savoir que le compte a disparu, puis l'efface avec les fichiers.
	-- La ligne « requested » de la suppression en cours est finie par le serveur.
	-- Datée aussi quand ses listes de fichiers sont vides : sans date ni identifiant, la
	-- tâche hebdomadaire la relirait à chaque passage sans pouvoir conclure.
	UPDATE account_deletion_audit
	SET user_id = NULL,
		storage_removed_at = CASE WHEN cleanup_result IS NULL
			THEN storage_removed_at ELSE coalesce(storage_removed_at, now()) END
	WHERE user_id = OLD.id
	  AND status IN ('failed', 'rate_limited')
	  AND NOT account_deletion_files_pending(cleanup_result, storage_removed_at);

	-- Récompenses des autres : partenaire d'échange (partner_id dans les lignes d'avant février
	-- 2026) ou auteur d'un retrait. Seules les clés qui portent CET identifiant partent.
	UPDATE vip_cards_activity
	SET metadata = metadata - ARRAY(
		SELECT cle FROM unnest(v_cles) AS cle WHERE metadata ->> cle = OLD.id::text)
	WHERE OLD.id::text IN (metadata ->> 'traded_to', metadata ->> 'received_from',
		metadata ->> 'partner_id', metadata ->> 'removed_by');
	UPDATE reward_events
	SET metadata = metadata - ARRAY(
		SELECT cle FROM unnest(v_cles) AS cle WHERE metadata ->> cle = OLD.id::text)
	WHERE OLD.id::text IN (metadata ->> 'traded_to', metadata ->> 'received_from',
		metadata ->> 'partner_id', metadata ->> 'removed_by');
	RETURN NULL;
END;
$$;

REVOKE EXECUTE ON FUNCTION public.strip_deleted_profile_traces() FROM PUBLIC, anon, authenticated;

COMMENT ON FUNCTION public.strip_deleted_profile_traces() IS
	'Retire l''identifiant d''un compte effacé de ses traces de suppression en échec et des '
	'récompenses des autres : échanges, retraits (RGPD art. 17).';

CREATE TRIGGER trg_strip_deleted_profile_traces
	AFTER DELETE ON public.profiles
	FOR EACH ROW EXECUTE FUNCTION public.strip_deleted_profile_traces();

-- ----------------------------------------------------------------------------
-- 4. Purge à un an : les preuves aussi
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
	-- Une trace qui nomme encore des fichiers à retirer en est la SEULE liste
	-- (src/lib/server/deleted-account-files.ts) : gardée, quel que soit son âge.
	DELETE FROM account_deletion_audit a
	WHERE a.requested_at < now() - interval '1 year'
	  AND NOT account_deletion_files_pending(a.cleanup_result, a.storage_removed_at);
	GET DIAGNOSTICS v_effacees = ROW_COUNT;

	-- L217 (B, David, 2026-12-21) : une ligne gardée plus d'un an perd l'IP et le navigateur ;
	-- la liste des fichiers et l'empreinte de l'adresse restent, pour finir le retrait.
	UPDATE account_deletion_audit
	SET ip_address = NULL, user_agent = NULL
	WHERE requested_at < now() - interval '1 year'
	  AND (ip_address IS NOT NULL OR user_agent IS NOT NULL);

	-- D (David, 2026-12-26) : preuve de l'accord des parents, un an après la suppression.
	DELETE FROM parental_consent_proofs
	WHERE account_deleted_at < current_date - interval '1 year';

	RETURN v_effacees;
END;
$$;

COMMENT ON FUNCTION public.cleanup_account_deletion_audit() IS
	'D51 (2026-12-19) : efface les traces de suppression de compte de plus d''un an, sauf '
	'celles dont les fichiers ne sont pas encore retirés du stockage ; L217 (2026-12-21) : '
	'celles-ci perdent leur IP et leur navigateur. Efface aussi les preuves d''accord parental '
	'(parental_consent_proofs) de plus d''un an. Appelée par run_cleanup_expired_data '
	'(hebdomadaire). Rend le nombre de traces effacées.';

COMMENT ON COLUMN public.account_deletion_audit.requested_by IS
	'Personne qui a demandé la suppression depuis la page Users (son propre compte, même en mode '
	'administration) ; null = l''élève lui-même, la purge de conservation, ou un compte disparu.';

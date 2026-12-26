-- Accord des parents : une demande n'est modifiée ou supprimée que par le serveur (T54)
-- ====================================================================================
--
-- L'adresse d'une demande accordée est celle où part le lien « Mot de passe oublié » de
-- l'enfant. Par PostgREST direct, le prof ou l'admin pouvait la réécrire, ou rouvrir une
-- demande fermée ; la garde Q76 ne protégeait que la preuve et l'empreinte du lien. L'admin
-- pouvait aussi supprimer une demande, donc effacer la preuve d'un accord.
--
-- À pousser (db:migrate) seulement APRÈS le deploy:prod qui livre la PR #4449 : avant, la page
-- du prof modifie encore la demande avec le client de l'utilisateur, refusé désormais.
--
-- Après :
--   - les rôles de l'API (authenticated, anon) n'ont plus le droit UPDATE sur la table : 42501
--     pour toute ligne, élève hors classe compris (un trigger ne joue que sur les lignes que la
--     policy laisse passer) ;
--   - ils n'ont plus non plus le droit DELETE. Une seule barrière ici, pas de garde : la policy
--     « Admins can manage all consents » reste, donc rendre ce droit rouvrirait la suppression
--     à l'admin (un test d'intégration lit les droits de chaque rôle) ;
--   - la garde Q76 refuse aussi toute modification, si ce droit était rendu un jour ;
--   - grant_parental_consent verrouille la demande avant de la lire et refuse une demande
--     fermée : un clic du parent pendant la fermeture accordait l'ancienne demande.
--
-- Question d'accès (validée par David le 2026-12-22) : personne ne gagne rien. Le prof et
-- l'admin perdent la modification directe d'une demande, et l'admin sa suppression ; la page
-- du prof garde les mêmes gestes, faits par le serveur. La lecture ne change pas.
--
-- Additive : aucune donnée, table, colonne ni policy supprimée.
--
-- ROLLBACK :
--   grant update, delete on public.parental_consents to authenticated, anon;
--   recréer guard_parental_consent_proof telle que dans
--   20261221204718_consentement_jeton_retrait_clair.sql et grant_parental_consent telle que
--   dans 20261221163158_consentement_jeton_empreinte.sql.

-- ---------------------------------------------------------------------------
-- 1. Plus de modification ni de suppression par les rôles de l'API
-- ---------------------------------------------------------------------------

revoke update, delete on public.parental_consents from authenticated, anon;

-- ---------------------------------------------------------------------------
-- 2. La garde Q76 : seconde barrière
-- ---------------------------------------------------------------------------

create or replace function public.guard_parental_consent_proof()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
	if current_user not in ('authenticated', 'anon') then
		return new;
	end if;

	-- T53 : celui qui crée la demande choisit l'empreinte, donc connaît le lien qui l'accorde.
	-- Seul le serveur la crée (client service), et n'envoie le lien qu'au parent.
	if tg_op = 'INSERT' then
		raise exception 'Une demande de consentement n''est créée que par le serveur.'
			using errcode = '42501';
	end if;

	-- T54 : adresse, statut, échéance, élève, lien, preuve : rien ne change par l'API.
	raise exception 'Une demande de consentement n''est modifiée que par le serveur.'
		using errcode = '42501';
end;
$$;

comment on function public.guard_parental_consent_proof() is
	'Q76, T53, T54 : refuse aux rôles de l''API toute création et toute modification d''une demande de consentement parental. Seul le serveur (client service) et le lien envoyé au parent (grant_parental_consent) écrivent.';

-- ---------------------------------------------------------------------------
-- 3. Le lien du parent face à une fermeture en cours
-- ---------------------------------------------------------------------------
-- Corps de 20261221163158_consentement_jeton_empreinte.sql ; changent : FOR UPDATE, et le
-- refus d'une demande fermée. CREATE OR REPLACE garde les droits (service_role seul).

CREATE OR REPLACE FUNCTION "public"."grant_parental_consent"("p_token" "uuid", "p_ip" "inet" DEFAULT NULL::"inet", "p_user_agent" "text" DEFAULT NULL::"text") RETURNS "jsonb"
    LANGUAGE "plpgsql" SECURITY DEFINER
    SET "search_path" TO 'public', 'pg_temp'
    AS $$
DECLARE
    v_consent_id UUID;
    v_student_id UUID;
    v_status consent_status;
    v_expires_at TIMESTAMPTZ;
    v_student_name TEXT;
BEGIN
    -- Find the consent record by token
    SELECT id, student_id, status, expires_at
    INTO v_consent_id, v_student_id, v_status, v_expires_at
    FROM parental_consents
    WHERE consent_token_hash = encode(extensions.digest(p_token::text, 'sha256'), 'hex')
    FOR UPDATE;

    -- Token not found
    IF v_consent_id IS NULL THEN
        RETURN jsonb_build_object(
            'success', false,
            'error', 'TOKEN_NOT_FOUND',
            'message', 'Lien de consentement invalide.'
        );
    END IF;

    -- Already granted
    IF v_status = 'granted' THEN
        RETURN jsonb_build_object(
            'success', false,
            'error', 'ALREADY_GRANTED',
            'message', 'Ce consentement a déjà été accordé.'
        );
    END IF;

    -- Lien expiré, ou demande fermée par le serveur (changement d'adresse) : NOW() est l'heure
    -- de début de la transaction, l'échéance seule laisserait passer un clic commencé avant.
    IF v_status = 'expired' OR v_expires_at < NOW() THEN
        -- Update status to expired
        UPDATE parental_consents
        SET status = 'expired'
        WHERE id = v_consent_id;

        RETURN jsonb_build_object(
            'success', false,
            'error', 'TOKEN_EXPIRED',
            'message', 'Ce lien a expiré. Contactez l''enseignant pour recevoir un nouveau lien.'
        );
    END IF;

    -- Grant consent - update parental_consents
    UPDATE parental_consents
    SET
        status = 'granted',
        consent_given_at = NOW(),
        consent_ip = p_ip,
        consent_user_agent = p_user_agent
    WHERE id = v_consent_id;

    -- Update student profile
    UPDATE profiles
    SET
        consent_granted_at = NOW(),
        consent_grace_period_ends = NULL -- Clear grace period once consent is granted
    WHERE id = v_student_id;

    -- Get student name for confirmation
    SELECT COALESCE(firstname || ' ' || lastname, firstname, 'L''élève')
    INTO v_student_name
    FROM profiles
    WHERE id = v_student_id;

    RETURN jsonb_build_object(
        'success', true,
        'message', 'Consentement accordé avec succès.',
        'student_name', v_student_name
    );
END;
$$;

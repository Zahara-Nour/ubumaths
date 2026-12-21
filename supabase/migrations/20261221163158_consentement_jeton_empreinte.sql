-- Accord des parents : le lien n'est plus cherché que par son empreinte (T52)
-- ==========================================================================
--
-- Avant : parental_consents.consent_token, le code du lien envoyé au parent
-- (/consent/<code>), était gardé en clair, lisible par le prof et l'admin. Une
-- copie de la base suffisait à donner l'accord à la place du parent tant que la
-- demande était en attente. Le carnet (parent_notifications.access_token_hash)
-- et les invitations (private_lesson_invitations.token_hash) ne gardent que
-- l'empreinte SHA-256 de leur lien.
--
-- Après :
--   - colonne consent_token_hash (empreinte SHA-256, hex, unique, obligatoire),
--     remplie pour toutes les demandes existantes : les liens déjà envoyés et en
--     attente continuent de marcher (décision de David, 2026-12-21) ;
--   - get_consent_info et grant_parental_consent cherchent la demande par
--     l'empreinte du code reçu, plus par le code en clair ;
--   - une demande insérée sans empreinte reçoit celle de son code (trigger) :
--     l'ancien code du serveur, encore en prod entre ce db:migrate et le
--     deploy:prod, continue de fonctionner ;
--   - le serveur fabrique désormais le code du lien et n'écrit que son
--     empreinte ; chaque renvoi du lien change l'empreinte, l'ancien lien cesse
--     de marcher (décision de David, 2026-12-21).
--
--   - la garde Q76 (guard_parental_consent_proof) protège aussi l'empreinte :
--     les rôles de l'API ne la changent plus (sinon un lien reçu par le parent
--     d'un élève pourrait être déplacé sur la demande d'un autre élève) ; le
--     renvoi du lien la change par le client service.
--
-- Question d'accès : personne ne gagne de lecture. La colonne en clair reste
-- pour l'instant (lisible comme avant) ; elle sera retirée par une migration
-- destructive après le deploy:prod du code qui ne la lit plus.
--
-- ROLLBACK :
--   recréer guard_parental_consent_proof telle que dans 20261001220000_securite_points_mineurs.sql ;
--   drop trigger if exists parental_consents_token_hash_trg on public.parental_consents;
--   drop function if exists public.parental_consents_fill_token_hash();
--   puis recréer get_consent_info et grant_parental_consent telles que dans
--   20260620090000_drop_class_teacher_id_mono_teacher.sql et 20260616220000_baseline_schema.sql
--   (where consent_token = p_token ; search_path public, pg_temp) ;
--   alter table public.parental_consents drop column if exists consent_token_hash;
--   ⚠️ les demandes créées par le nouveau code après ce db:migrate n'ont pas de
--   code en clair correspondant à leur lien : leurs liens cesseraient de marcher.

-- ---------------------------------------------------------------------------
-- 1. La colonne d'empreinte, remplie pour l'existant
-- ---------------------------------------------------------------------------

alter table public.parental_consents
	add column if not exists consent_token_hash text
		constraint parental_consents_consent_token_hash
		check (consent_token_hash ~ '^[0-9a-f]{64}$');

update public.parental_consents
	set consent_token_hash = encode(extensions.digest(consent_token::text, 'sha256'), 'hex')
	where consent_token_hash is null;

alter table public.parental_consents
	alter column consent_token_hash set not null,
	add constraint parental_consents_consent_token_hash_key unique (consent_token_hash);

comment on column public.parental_consents.consent_token_hash is
	'Empreinte SHA-256 (hex) du code du lien envoyé au parent. Le code lui-même n''est jamais gardé (T52).';

comment on column public.parental_consents.consent_token is
	'Ancien code du lien, gardé en clair. Plus lu par le code ni par les fonctions (T52) ; à retirer après le deploy:prod.';

-- ---------------------------------------------------------------------------
-- 2. Une demande insérée sans empreinte reçoit celle de son code
-- ---------------------------------------------------------------------------

create or replace function public.parental_consents_fill_token_hash()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
	if new.consent_token_hash is null then
		new.consent_token_hash := encode(extensions.digest(new.consent_token::text, 'sha256'), 'hex');
	end if;
	return new;
end;
$$;

comment on function public.parental_consents_fill_token_hash() is
	'Demande insérée sans empreinte (ancien code, seed) : empreinte calculée depuis consent_token. À retirer avec la colonne en clair.';

drop trigger if exists parental_consents_token_hash_trg on public.parental_consents;
create trigger parental_consents_token_hash_trg
	before insert on public.parental_consents
	for each row execute function public.parental_consents_fill_token_hash();

-- ---------------------------------------------------------------------------
-- 3. Les fonctions de la page /consent/<code> cherchent par l'empreinte
-- ---------------------------------------------------------------------------
-- Corps inchangés, sauf la recherche. search_path repris de 20261003210000_rpc_lot4_hygiene.
-- Droits inchangés (create or replace les garde).

CREATE OR REPLACE FUNCTION "public"."get_consent_info"("p_token" "uuid") RETURNS "jsonb"
    LANGUAGE "plpgsql" SECURITY DEFINER
    SET "search_path" TO 'public', 'pg_temp'
    AS $$
DECLARE
    v_consent_id UUID;
    v_student_id UUID;
    v_status consent_status;
    v_expires_at TIMESTAMPTZ;
    v_parent_email TEXT;
    v_student RECORD;
    v_teacher_name TEXT;
    v_school_name TEXT;
BEGIN
    -- Find the consent record by token
    SELECT id, student_id, status, expires_at, parent_email
    INTO v_consent_id, v_student_id, v_status, v_expires_at, v_parent_email
    FROM parental_consents
    WHERE consent_token_hash = encode(extensions.digest(p_token::text, 'sha256'), 'hex');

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

    -- Token expired
    IF v_expires_at < NOW() THEN
        RETURN jsonb_build_object(
            'success', false,
            'error', 'TOKEN_EXPIRED',
            'message', 'Ce lien a expiré. Contactez l''enseignant pour recevoir un nouveau lien.'
        );
    END IF;

    -- Get student info (limited fields for privacy)
    SELECT firstname, lastname, grade
    INTO v_student
    FROM profiles
    WHERE id = v_student_id;

    -- Mono-teacher: the consenting student's teacher is the sole teacher.
    SELECT p.firstname || ' ' || p.lastname
    INTO v_teacher_name
    FROM profiles p
    WHERE p.role = 'teacher'
    LIMIT 1;

    -- Try to get school name
    SELECT s.name
    INTO v_school_name
    FROM class_members cm
    JOIN classes c ON cm.class_id = c.id
    JOIN schools s ON c.school_id = s.id
    WHERE cm.student_id = v_student_id
    LIMIT 1;

    RETURN jsonb_build_object(
        'success', true,
        'student', jsonb_build_object(
            'firstname', v_student.firstname,
            'lastname', v_student.lastname,
            'grade', v_student.grade
        ),
        'teacher_name', v_teacher_name,
        'school_name', v_school_name,
        'parent_email', v_parent_email,
        'expires_at', v_expires_at
    );
END;
$$;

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
    WHERE consent_token_hash = encode(extensions.digest(p_token::text, 'sha256'), 'hex');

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

    -- Token expired
    IF v_expires_at < NOW() THEN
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

-- ---------------------------------------------------------------------------
-- 4. La garde Q76 protège aussi l'empreinte du lien
-- ---------------------------------------------------------------------------
-- Corps de 20261001220000_securite_points_mineurs.sql, plus la ligne consent_token_hash.

create or replace function public.guard_parental_consent_proof()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
	if current_user not in ('authenticated', 'anon') then
		return new;
	end if;

	if tg_op = 'INSERT' then
		if new.status is distinct from 'pending'::public.consent_status
			or new.consent_ip is not null
			or new.consent_user_agent is not null
			or new.consent_given_at is not null then
			raise exception 'Une demande de consentement se crée en attente, sans preuve : seul le lien envoyé au parent l''accorde.'
				using errcode = '42501';
		end if;
		return new;
	end if;

	-- Une demande reste attachée à son élève et à son lien : sinon une preuve réelle
	-- pourrait être déplacée vers un autre élève. Le lien, c'est désormais son empreinte :
	-- seul le serveur la change (renvoi du lien, client service).
	if new.consent_ip is distinct from old.consent_ip
		or new.student_id is distinct from old.student_id
		or new.consent_token is distinct from old.consent_token
		or new.consent_token_hash is distinct from old.consent_token_hash
		or new.consent_user_agent is distinct from old.consent_user_agent
		or new.consent_given_at is distinct from old.consent_given_at
		or (new.status = 'granted'::public.consent_status
			and old.status is distinct from 'granted'::public.consent_status) then
		raise exception 'La preuve du consentement n''est écrite que par le lien envoyé au parent.'
			using errcode = '42501';
	end if;

	return new;
end;
$$;

-- ============================================================================
-- Cours particuliers : passage d'un élève qui a déjà un compte
-- ============================================================================
-- Chantier `parcours-inscription` (docs/wip/parcours-inscription-progress.md), PR 4 (S3, D7).
--
-- L'admin demande le passage depuis la fiche de l'élève ; le parent reçoit un lien (7 jours,
-- usage unique) et donne son accord. ALORS seulement, d'un seul coup : école, niveau, classe,
-- anciennes classes archivées, accord enregistré. Avant son clic, rien ne change.
--
-- 1. `private_lesson_invitations.transfer_student_id` : une demande de passage est une
--    invitation qui vise un compte existant (mêmes lien haché, plafonds, purge à 30 jours).
--    `student_email` : nouvelle adresse de l'élève, demandée après l'accord (S4).
-- 2. `get_private_lesson_invitation` dit en plus si le lien est un passage.
-- 3. `apply_private_lesson_transfer` : le passage, dans UNE transaction (échec : rien n'a
--    changé, le lien reste valable). Service role seul ; la garde est le jeton.
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-27) : l'adresse du parent et celle de
-- l'élève sont lues par le prof et l'admin seulement (policy de la table, inchangée) ;
-- `student_email` n'est même pas lisible par un compte connecté (serveur seul). Le parent voit,
-- par son lien : prénom, niveau, école, échéance, et que c'est un passage. Après l'accord,
-- l'élève change d'école : il voit les élèves d'Akadada, plus ceux de son ancienne école (D7).
--
-- ADDITIVE : deux colonnes, un index, une fonction neuve, un corps de fonction.
--
-- ROLLBACK :
--   (retour arrière du CODE seul : annuler d'abord les passages ouverts, sinon l'ancienne page
--   du parent créerait un second compte)
--   update public.private_lesson_invitations set cancelled_at = now()
--     where transfer_student_id is not null and used_at is null and cancelled_at is null;
--   drop function if exists public.apply_private_lesson_transfer(text, boolean, inet, text);
--   delete from public.private_lesson_invitations where transfer_student_id is not null;
--     (AVANT de retirer la colonne : une demande de passage deviendrait une invitation
--     ordinaire, qui crée un second compte)
--   alter table public.private_lesson_invitations
--     drop column if exists student_email, drop column if exists transfer_student_id;
--   rejouer `get_private_lesson_invitation` de 20261124224822.
-- ============================================================================

-- ---------------------------------------------------------------------------
-- 1. Demande de passage
-- ---------------------------------------------------------------------------
alter table public.private_lesson_invitations
	add column if not exists transfer_student_id uuid references public.profiles(id) on delete cascade,
	add column if not exists student_email text;

alter table public.private_lesson_invitations
	drop constraint if exists private_lesson_invitations_student_email;
alter table public.private_lesson_invitations
	add constraint private_lesson_invitations_student_email check (
		student_email is null
		or (
			transfer_student_id is not null
			and char_length(student_email) <= 254
			and student_email = lower(student_email)
		)
	);

comment on column public.private_lesson_invitations.transfer_student_id is
	'Passage en cours particulier d''un élève qui a déjà un compte ; null = invitation qui crée le compte.';
comment on column public.private_lesson_invitations.student_email is
	'Passage : nouvelle adresse de l''élève, à confirmer après l''accord du parent. Serveur seul.';

-- Une seule demande ouverte par élève ; la suivante passe par « Renvoyer » ou « Annuler ».
create unique index if not exists idx_private_lesson_invitations_one_transfer
	on public.private_lesson_invitations (transfer_student_id)
	where transfer_student_id is not null and used_at is null and cancelled_at is null;

-- Droits par colonne : `student_email` reste fermée aux comptes connectés.
grant select (transfer_student_id) on public.private_lesson_invitations to authenticated;

-- ---------------------------------------------------------------------------
-- 2. Lecture par le lien : dire si c'est un passage
-- ---------------------------------------------------------------------------
-- Signature identique : `create or replace` garde les droits (service_role seul).
create or replace function public.get_private_lesson_invitation(p_token text)
returns jsonb
language plpgsql
stable
security definer
set search_path = public, pg_temp
as $$
declare
	v_result jsonb;
begin
	if p_token is null or char_length(p_token) not between 32 and 128 then
		return null;
	end if;

	select jsonb_build_object(
		'firstname', i.firstname,
		'grade', i.grade,
		'school_name', s.name,
		'expires_at', i.expires_at,
		'is_transfer', i.transfer_student_id is not null
	) into v_result
	from public.private_lesson_invitations i
	join public.schools s on s.id = i.school_id
	where i.token_hash = encode(extensions.digest(p_token, 'sha256'), 'hex')
		and i.cancelled_at is null
		and i.used_at is null
		and i.expires_at > now();

	return v_result;
end;
$$;

comment on function public.get_private_lesson_invitation(text) is
	'Invitation de cours particulier lue par son lien (page du parent) : prénom, niveau, école, échéance, passage ou non ; null si plus valable. Service role seul.';

-- ---------------------------------------------------------------------------
-- 3. Le passage, au clic du parent
-- ---------------------------------------------------------------------------
-- Rend null si le lien n'est plus valable (inconnu, expiré, annulé, utilisé, ou invitation
-- ordinaire) ou si le compte n'est plus celui d'un élève approuvé. Toute autre impossibilité
-- lève : la transaction est défaite. Le verrou sur l'invitation fait passer un seul de deux
-- clics simultanés ; « Annuler » et « Renvoyer » attendent, puis ne trouvent plus rien.
create or replace function public.apply_private_lesson_transfer(
	p_token text,
	-- Faux : la classe choisie n'est plus proposable (règle du serveur) → classe neuve.
	p_use_target_class boolean,
	p_ip inet default null,
	p_user_agent text default null
)
returns jsonb
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
	v_invitation record;
	v_profile record;
	v_year_id uuid;
	v_class_id uuid;
	v_consent_token uuid := gen_random_uuid();
	v_consent_id uuid;
	v_grant jsonb;
begin
	if p_token is null or char_length(p_token) not between 32 and 128 then
		return null;
	end if;

	select i.id, i.school_id, i.firstname, i.parent_email, i.grade, i.target_class_id,
		i.transfer_student_id, i.student_email, i.created_at
	into v_invitation
	from public.private_lesson_invitations i
	where i.token_hash = encode(extensions.digest(p_token, 'sha256'), 'hex')
		and i.transfer_student_id is not null
		and i.cancelled_at is null
		and i.used_at is null
		and i.expires_at > now()
	for update;
	if not found then
		return null;
	end if;

	select p.id, p.firstname, p.lastname into v_profile
	from public.profiles p
	where p.id = v_invitation.transfer_student_id
		and p.role = 'student'
		and p.status = 'approved'
	for update;
	if not found then
		return null;
	end if;

	select y.id into v_year_id from public.current_school_year(v_invitation.school_id) y;
	if v_year_id is null then
		raise exception 'Annee scolaire absente' using errcode = 'P0001';
	end if;

	-- École et niveau d'abord : la règle de consentement par niveau peut poser un délai de
	-- grâce, que l'accord (dernier) retire.
	update public.profiles
	set school_id = v_invitation.school_id, grade = v_invitation.grade, updated_at = now()
	where id = v_profile.id;

	-- Déjà mis dans une classe de cette école depuis la demande : il y reste.
	select c.id into v_class_id
	from public.class_members m
	join public.classes c on c.id = m.class_id
	where m.student_id = v_profile.id
		and m.status = 'active'
		and c.school_id = v_invitation.school_id
		and c.is_active
	order by m.joined_at desc
	limit 1;

	if v_class_id is null and p_use_target_class then
		select c.id into v_class_id
		from public.classes c
		where c.id = v_invitation.target_class_id
			and c.school_id = v_invitation.school_id
			and c.is_active;
	end if;

	if v_class_id is null then
		-- « JADE L. » : jamais l'identifiant de connexion, qu'un futur camarade lirait.
		insert into public.classes
			(name, school_id, grade, join_code, school_year_id, is_active, registration_open)
		values (
			upper(v_invitation.firstname)
				|| coalesce(' ' || upper(left(nullif(btrim(v_profile.lastname), ''), 1)) || '.', ''),
			v_invitation.school_id, v_invitation.grade, public.generate_join_code(), v_year_id,
			true, false
		)
		returning id into v_class_id;
	end if;

	-- Classes des autres écoles : archivées, jamais supprimées (l'élève garde ce qu'il y a reçu).
	update public.class_members m
	set status = 'archived'
	from public.classes c
	where c.id = m.class_id
		and m.student_id = v_profile.id
		and m.status = 'active'
		and c.school_id is distinct from v_invitation.school_id;

	insert into public.class_members (class_id, student_id, status)
	values (v_class_id, v_profile.id, 'active')
	on conflict (class_id, student_id) do update set status = 'active';

	-- L'adhésion recopie le niveau de la classe dans le profil (trigger) : celui de la demande,
	-- que le parent a lu, l'emporte.
	update public.profiles
	set grade = v_invitation.grade
	where id = v_profile.id and grade is distinct from v_invitation.grade;

	-- L'accord du parent, avec sa preuve ; le jeton ne quitte pas cette transaction.
	insert into public.parental_consents (student_id, parent_email, status, consent_token_hash)
	values (
		v_profile.id, v_invitation.parent_email, 'pending',
		encode(extensions.digest(v_consent_token::text, 'sha256'), 'hex')
	)
	returning id into v_consent_id;

	v_grant := public.grant_parental_consent(v_consent_token, p_ip, p_user_agent);
	if (v_grant ->> 'success')::boolean is distinct from true then
		raise exception 'Consentement refuse' using errcode = 'P0001';
	end if;

	update public.private_lesson_invitations
	-- L'adresse de l'élève ne sert plus ici : rendue au serveur, puis effacée.
	set used_at = now(), student_id = v_profile.id, class_id = v_class_id, student_email = null
	where id = v_invitation.id;

	return jsonb_build_object(
		'invitation_id', v_invitation.id,
		'student_id', v_profile.id,
		'class_id', v_class_id,
		'consent_id', v_consent_id,
		'firstname', v_invitation.firstname,
		'parent_email', v_invitation.parent_email,
		'student_email', v_invitation.student_email,
		'requested_at', v_invitation.created_at
	);
end;
$$;

comment on function public.apply_private_lesson_transfer(text, boolean, inet, text) is
	'Passage en cours particulier d''un compte existant, au clic du parent : école, niveau, classe, anciennes classes archivées, accord, en une transaction ; null si le lien n''est plus valable. Service role seul.';

revoke execute on function public.apply_private_lesson_transfer(text, boolean, inet, text)
	from public, anon, authenticated;
grant execute on function public.apply_private_lesson_transfer(text, boolean, inet, text)
	to service_role;

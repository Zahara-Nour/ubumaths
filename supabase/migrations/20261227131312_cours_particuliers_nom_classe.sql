-- ============================================================================
-- Cours particuliers : l'admin choisit le nom de la classe neuve
-- ============================================================================
-- Chantier `parcours-inscription` (docs/wip/parcours-inscription-progress.md), PR 5 (S5).
--
-- 1. `private_lesson_invitations.class_name` : nom de la classe neuve (« Jade 4e »), gardé
--    jusqu'à l'accord du parent. Le serveur l'écrit toujours : si un groupe est choisi, il sert
--    seulement si ce groupe n'est plus disponible.
-- 2. `apply_private_lesson_transfer` : même corps, la classe neuve prend ce nom.
--
-- QUESTION D'ACCÈS : personne ne lit rien de neuf. Les droits de la table sont par colonne :
-- `class_name` n'est ouverte à aucun compte connecté, le serveur la montre à l'admin.
--
-- ADDITIVE : une colonne facultative, un corps de fonction (signature et droits inchangés).
--
-- ROLLBACK (revenir d'abord au code précédent : le nouveau lit `class_name` partout) :
--   rejouer `apply_private_lesson_transfer` de 20261227123721 ;
--   alter table public.private_lesson_invitations drop column if exists class_name;
-- ============================================================================

alter table public.private_lesson_invitations
	add column if not exists class_name text;

alter table public.private_lesson_invitations
	drop constraint if exists private_lesson_invitations_class_name;
alter table public.private_lesson_invitations
	add constraint private_lesson_invitations_class_name check (
		class_name is null
		or (class_name = btrim(class_name) and char_length(class_name) between 1 and 80)
	);

comment on column public.private_lesson_invitations.class_name is
	'Nom de la classe neuve (« Jade 4e »), choisi par l''admin ; null = invitation d''avant cette colonne. Serveur seul.';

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
		i.transfer_student_id, i.student_email, i.class_name, i.created_at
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
		-- Nom choisi par l'admin (« Jade 4e ») ; demande d'avant cette colonne : « JADE L. ».
		insert into public.classes
			(name, school_id, grade, join_code, school_year_id, is_active, registration_open)
		values (
			coalesce(
				v_invitation.class_name,
				upper(v_invitation.firstname)
					|| coalesce(' ' || upper(left(nullif(btrim(v_profile.lastname), ''), 1)) || '.', '')
			),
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

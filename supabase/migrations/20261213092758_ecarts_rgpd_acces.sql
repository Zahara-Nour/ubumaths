-- ============================================================================
-- Lot d'écarts `rgpd-acces` : T39, T40, L163, L174
-- ============================================================================
-- Questions d'accès tranchées par David le 2026-12-13 (journal :
-- docs/wip/ecarts-rgpd-acces-progress.md).
--
-- T39 — modération :
--   `get_message_context_for_moderation` ne rend plus le fil que d'un message
--   SIGNALÉ (une ligne dans `message_reports`) ; avant, un prof ou l'admin lisait
--   toute conversation entre élèves en donnant l'identifiant d'un message.
--   Le nombre de messages précédents est borné à 1..50 par la fonction (avant :
--   par la route seulement).
--   `review_report` : avec `p_delete_message`, un prof ne supprime qu'un message
--   écrit par un ÉLÈVE ; l'admin supprime tout. Refus = exception, rien n'est
--   écrit (le signalement n'est pas marqué traité).
--   Un signalement traité (dismissed, actioned) garde sa ligne : son fil reste
--   lisible au modérateur.
--   Un signalement ne se réécrit pas : trigger `guard_message_report_immutable`
--   (message_id, reported_by, reason, details, created_at figés pour tout compte
--   connecté) ; sans lui, le prof faisait pointer un signalement existant sur
--   n'importe quel message et en lisait le fil. Seuls le statut et les champs de
--   traitement changent.
--   Qui perd quoi : seule la fenêtre de traitement d'un signalement appelle la
--   lecture du fil, toujours sur un message signalé ; personne ne réécrivait un
--   signalement (seule écriture de src/ : `review_report`).
--
-- T40 — profils :
--   la policy « Teachers and admins can update user status » ne laisse plus le
--   prof écrire que des profils d'ÉLÈVES. L'admin garde tout par « Admins can
--   update any profile ». Approuver le compte d'un prof = admin seul.
--
-- L163 — exercices :
--   `student_has_exercise_access(uuid, uuid)` (garde d'insert / update de
--   `exercise_completions`) suit la règle d'assignation de la version à un
--   argument (20261126091954), hors branche fiche (que la version à deux
--   arguments n'a jamais eue) : une assignation ne compte que posée par l'AUTEUR de
--   l'exercice ; une assignation « public » n'ouvre rien. La branche
--   « exercice public » (`exercises.is_public`) reste : la lecture l'ouvre aussi
--   (« Anyone can read public exercises »).
--   La policy d'insert « Students can insert completions for accessible
--   exercises » recopiait l'ancienne règle en dur (assignation « public » ou
--   posée par n'importe qui) et, combinée en OU, annulait la garde : elle appelle
--   désormais `student_has_exercise_access`. Qui perd quoi : l'élève n'enregistre
--   plus une réponse à un exercice qu'il ne peut pas lire (même règle que la
--   lecture) ; le prof et l'admin gardent « exercise_completions_insert ».
--
-- L174 — journal d'audit :
--   la policy « Teachers can view audit logs for their students » (qui ne
--   testait que is_teacher_or_admin) disparaît. Restent « Admins can view all
--   audit logs » et « Users can view audit logs for their own data ».
--   Qui perd quoi : aucun fichier de src/ ne lit `audit_logs` (grep du
--   2026-12-13).
--
-- Additive au sens du déploiement : aucune colonne ni donnée touchée ; le code
-- livré avant cette migration n'en dépend pas.
--
-- Rollback (dans une transaction) :
--   1. rejouer `get_message_context_for_moderation` et `review_report` du
--      baseline (20260616220000), puis `alter function … set search_path =
--      public, pg_temp` (20261003210000) ;
--   1 bis. drop trigger guard_message_report_immutable on public.message_reports;
--      drop function public.guard_message_report_immutable();
--   2. drop policy "Teachers and admins can update user status" on public.profiles;
--      create policy "Teachers and admins can update user status" on public.profiles
--        for update to authenticated
--        using (auth.uid() <> id and public.is_teacher_or_admin())
--        with check (auth.uid() <> id and public.is_teacher_or_admin());
--   3. rejouer `student_has_exercise_access(uuid, uuid)` de 20261003230000, et
--      la policy « Students can insert completions for accessible exercises »
--      de 20260912150000 ;
--   4. create policy "Teachers can view audit logs for their students"
--        on public.audit_logs for select to authenticated
--        using (public.is_teacher_or_admin());
-- ============================================================================

-- ---------------------------------------------------------------------------
-- T39 — fil d'un message signalé seulement
-- ---------------------------------------------------------------------------
create or replace function public.get_message_context_for_moderation(
	p_message_id uuid,
	p_before_count integer default 10
)
returns table (
	id uuid,
	conversation_id uuid,
	sender_id uuid,
	sender_firstname text,
	sender_lastname text,
	sender_avatar_url text,
	content jsonb,
	plain_text text,
	created_at timestamp with time zone,
	is_reported_message boolean
)
language plpgsql
security definer
set search_path to 'public', 'pg_temp'
as $function$
declare
	v_conversation_id uuid;
	v_message_created_at timestamptz;
	v_count integer := least(greatest(coalesce(p_before_count, 10), 1), 50);
begin
	if not is_teacher_or_admin() then
		raise exception 'Permission denied: teachers only' using errcode = '42501';
	end if;

	-- T39 : seul un message signalé ouvre son fil au modérateur. Vérifié AVANT de
	-- chercher le message : un identifiant inconnu et un message non signalé
	-- rendent le même refus (rien n'apprend qu'un message existe).
	if not exists (select 1 from message_reports r where r.message_id = p_message_id) then
		raise exception 'Permission denied: message not reported' using errcode = '42501';
	end if;

	select m.conversation_id, m.created_at
	into v_conversation_id, v_message_created_at
	from messages m
	where m.id = p_message_id;

	if v_conversation_id is null then
		raise exception 'Message not found';
	end if;

	return query
	with context_messages as (
		select
			m.id,
			m.conversation_id,
			m.sender_id,
			p.firstname as sender_firstname,
			p.lastname as sender_lastname,
			p.avatar_url as sender_avatar_url,
			m.content,
			m.plain_text,
			m.created_at,
			false as is_reported_message
		from messages m
		left join profiles p on p.id = m.sender_id
		where m.conversation_id = v_conversation_id
			and m.created_at < v_message_created_at
			and m.deleted_at is null
		order by m.created_at desc
		limit v_count
	),
	reported_message as (
		-- Le message signalé lui-même, même supprimé
		select
			m.id,
			m.conversation_id,
			m.sender_id,
			p.firstname as sender_firstname,
			p.lastname as sender_lastname,
			p.avatar_url as sender_avatar_url,
			m.content,
			m.plain_text,
			m.created_at,
			true as is_reported_message
		from messages m
		left join profiles p on p.id = m.sender_id
		where m.id = p_message_id
	)
	select * from context_messages
	union all
	select * from reported_message
	order by created_at asc;
end;
$function$;

comment on function public.get_message_context_for_moderation(uuid, integer) is
	'Moderation : le message SIGNALE (message_reports) et jusqu''a 50 messages qui le precedent dans sa conversation. Prof ou admin ; un message non signale est refuse (T39).';

-- ---------------------------------------------------------------------------
-- T39 — le prof ne supprime que des messages d'élèves
-- ---------------------------------------------------------------------------
create or replace function public.review_report(
	p_report_id uuid,
	p_new_status text,
	p_review_notes text default null,
	p_delete_message boolean default false
)
returns void
language plpgsql
security definer
set search_path to 'public', 'pg_temp'
as $function$
declare
	v_message_id uuid;
begin
	if not is_teacher_or_admin() then
		raise exception 'Permission denied: teachers only' using errcode = '42501';
	end if;

	if p_new_status not in ('reviewed', 'dismissed', 'actioned') then
		raise exception 'Invalid status. Must be: reviewed, dismissed, or actioned';
	end if;

	select message_id into v_message_id
	from message_reports
	where id = p_report_id;

	-- T39 : hors admin, seul le message d'un élève se supprime. Vérifié AVANT
	-- d'écrire : un refus ne marque pas le signalement traité.
	if p_delete_message and not is_admin() and not exists (
		select 1
		from messages m
		join profiles p on p.id = m.sender_id
		where m.id = v_message_id
			and p.role = 'student'
	) then
		raise exception 'Permission denied: only student messages' using errcode = '42501';
	end if;

	update message_reports
	set
		status = p_new_status,
		reviewed_by = auth.uid(),
		reviewed_at = now(),
		review_notes = p_review_notes
	where id = p_report_id;

	if p_delete_message then
		update messages
		set deleted_at = now()
		where id = v_message_id;
	end if;
end;
$function$;

comment on function public.review_report(uuid, text, text, boolean) is
	'Le prof ou l''admin traite un signalement ; avec p_delete_message, le prof ne supprime qu''un message d''eleve, l''admin tout (T39).';

-- ---------------------------------------------------------------------------
-- T39 — un signalement ne se réécrit pas
-- ---------------------------------------------------------------------------
create or replace function public.guard_message_report_immutable()
returns trigger
language plpgsql
set search_path to 'public', 'pg_temp'
as $function$
begin
	-- auth.uid() NULL = client service ou migration : libre.
	if auth.uid() is not null and (
		new.message_id is distinct from old.message_id
		or new.reported_by is distinct from old.reported_by
		or new.reason is distinct from old.reason
		or new.details is distinct from old.details
		or new.created_at is distinct from old.created_at
	) then
		raise exception 'Permission denied: report is immutable' using errcode = '42501';
	end if;
	return new;
end;
$function$;

comment on function public.guard_message_report_immutable() is
	'Un signalement ne change que de statut et de champs de traitement : message, auteur, motif, details et date figes pour tout compte connecte (T39).';

drop trigger if exists guard_message_report_immutable on public.message_reports;
create trigger guard_message_report_immutable
	before update on public.message_reports
	for each row
	execute function public.guard_message_report_immutable();

-- ---------------------------------------------------------------------------
-- T40 — le prof n'écrit que des profils d'élèves
-- ---------------------------------------------------------------------------
drop policy if exists "Teachers and admins can update user status" on public.profiles;
create policy "Teachers and admins can update user status"
	on public.profiles
	for update
	to authenticated
	using (auth.uid() <> id and public.is_teacher_or_admin() and role = 'student')
	with check (auth.uid() <> id and public.is_teacher_or_admin() and role = 'student');

comment on policy "Teachers and admins can update user status" on public.profiles is
	'Le prof approuve ou rejette les comptes d''ELEVES (statut, nom, ecole). Les autres profils : admin seul, par « Admins can update any profile » (T40).';

-- ---------------------------------------------------------------------------
-- L163 — même règle que la lecture
-- ---------------------------------------------------------------------------
create or replace function public.student_has_exercise_access(p_exercise_id uuid, p_student_id uuid)
returns boolean
language plpgsql
stable
security definer
set search_path to 'public', 'extensions', 'pg_temp'
as $function$
begin
	-- Garde (lot 5, Q143) : SON compte ou prof/admin ; policies exercise_completions et
	-- /api/exercises/[id]/access : toujours auth.uid().
	-- auth.uid() NULL = client service (anon n'a pas EXECUTE).
	if auth.uid() is not null and p_student_id is distinct from auth.uid()
		and not public.is_teacher_or_admin() then
		raise exception 'Accès refusé : compte d''un autre utilisateur' using errcode = '42501';
	end if;

	return (
		-- Exercice public (lisible par tous : « Anyone can read public exercises »)
		exists (
			select 1 from exercises
			where id = p_exercise_id
				and is_public = true
		)
		-- Assignation active, posée par l'AUTEUR de l'exercice, à l'élève ou à une
		-- classe dont il est membre actif. « public » n'ouvre rien (L163).
		or exists (
			select 1
			from exercise_assignments ea
			join exercises e on e.id = ea.exercise_id and e.created_by = ea.assigned_by
			where ea.exercise_id = p_exercise_id
				and ea.is_active = true
				and (
					(ea.assigned_to_type = 'student' and ea.student_id = p_student_id)
					or (
						ea.assigned_to_type = 'class'
						and ea.class_id in (
							select cm.class_id
							from class_members cm
							where cm.student_id = p_student_id
								and cm.status = 'active'
						)
					)
				)
		)
	);
end;
$function$;

comment on function public.student_has_exercise_access(uuid, uuid) is
	'Cet eleve a-t-il acces a cet exercice (ecriture de exercise_completions, route d''acces) ? Exercice public, ou assignation active posee par l''auteur, a lui ou a une classe dont il est membre actif. Une assignation public n''ouvre rien (L163).';

-- L163 — la policy d'insert de l'élève passe par la même garde
drop policy if exists "Students can insert completions for accessible exercises"
	on public.exercise_completions;
create policy "Students can insert completions for accessible exercises"
	on public.exercise_completions
	for insert
	to authenticated
	with check (
		student_id = auth.uid()
		and (select profiles.role from profiles where profiles.id = auth.uid()) = 'student'::user_role
		and public.student_has_exercise_access(exercise_id, auth.uid())
	);

-- ---------------------------------------------------------------------------
-- L174 — audit_logs lisible par l'admin seul
-- ---------------------------------------------------------------------------
drop policy if exists "Teachers can view audit logs for their students" on public.audit_logs;

-- ============================================================================
-- La base ne donne plus la correction d'une fiche (chantier corrections-fiches, PR 2)
-- ============================================================================
--
-- ⚠️ NE PAS APPLIQUER avant la mise en prod du code de la PR 1 (#4439) : le code d'avant lit le
-- contenu d'une fiche avec les droits de l'élève, qui verrait ses fiches vides.
--
-- Constat (2026-12-22) : la page d'une fiche filtre la correction, mais un appel direct à l'API de
-- la base la donnait à l'élève (`exercise_versions` suivait la lecture de l'exercice, donc de la
-- fiche) et au porteur d'un lien de cours ou de cahier.
--
-- Question d'accès (tranchée par David le 2026-12-22) :
--   - qui ne lit plus : l'élève, le contenu brut d'un exercice qu'il n'a que par une fiche (il
--     garde l'énoncé par la page, et la correction une fois libérée) ; le porteur d'un lien sans
--     compte, la correction, sauf sujet d'évaluation passée ;
--   - qui lit de plus : personne.
--
-- 1. `exercise_versions` : lisible si l'exercice est public, par son auteur, ou par l'élève à qui
--    il est donné SEUL. Le serveur lit le contenu des fiches (`worksheets/line-contents.ts`).
-- 2. Liens sans compte : `solution_md`, `solution_ast` et `answers_md` retirés à toute profondeur.
-- 3. `get_student_exercises` : assignation posée par l'auteur seulement, jamais « public ».
-- 4. Copies de la correction : `tutor_conversations.exercise_correction` (anciennes lignes) et
--    `worksheet_instances.instance_data` (table vide) ne se lisent plus par l'API. La RLS ne
--    masque pas une colonne : droit de lecture colonne par colonne, donc pour TOUT compte, prof
--    et admin compris (aucun écran ne les lit). Rien n'est effacé.
--    ⚠️ Une colonne ajoutée à ces deux tables demande son `grant select (colonne)`.
--
-- Aucune donnée touchée.
--
-- ROLLBACK:BEGIN
-- grant select on public.tutor_conversations, public.worksheet_instances to authenticated;
-- drop policy "Read versions of public exercises" on public.exercise_versions;
-- drop policy "Authors read versions of own exercises" on public.exercise_versions;
-- drop policy "Students read versions of exercises given alone" on public.exercise_versions;
-- create policy "Read versions of readable exercises" on public.exercise_versions
-- 	for select to anon, authenticated
-- 	using (exists (select 1 from public.exercises e where e.id = exercise_versions.exercise_id));
-- Rejouer `student_has_exercise_access(uuid)` et `get_course_worksheet_by_share_token` de
-- 20261204063208, `get_worksheet_by_share_token` de 20261209000829, `get_student_exercises` de
-- 20261125163605, puis :
-- drop function public.student_has_direct_exercise_access(uuid);
-- drop function public.without_corrections(jsonb);
-- ROLLBACK:END

-- ============================================================================
-- 1. LE CONTENU D'UN EXERCICE
-- ============================================================================

-- Corps repris tel quel de la deuxième branche de `student_has_exercise_access(uuid)`, qui
-- l'appelle désormais : une seule définition de « donné seul ».
create function public.student_has_direct_exercise_access(p_exercise_id uuid)
returns boolean
language sql
stable
security definer
set search_path to 'public', 'pg_temp'
as $function$
	select exists (
		select 1
		from exercise_assignments ea
		-- L'assignation ne compte que si elle vient de l'AUTEUR de l'exercice
		join exercises e on e.id = ea.exercise_id and e.created_by = ea.assigned_by
		where ea.exercise_id = p_exercise_id
			and ea.is_active = true
			and (
				(ea.assigned_to_type = 'student' and ea.student_id = auth.uid())
				or (
					ea.assigned_to_type = 'class'
					and ea.class_id in (
						select cm.class_id
						from class_members cm
						where cm.student_id = auth.uid()
							and cm.status = 'active'
					)
				)
			)
	);
$function$;

comment on function public.student_has_direct_exercise_access(uuid) is
	'L''exercice est-il donne SEUL (hors fiche) a cet eleve, par son auteur ? Ouvre son contenu, correction comprise ; une fiche ne l''ouvre pas.';

revoke all on function public.student_has_direct_exercise_access(uuid) from public, anon;
grant execute on function public.student_has_direct_exercise_access(uuid)
	to authenticated, service_role;

create or replace function public.student_has_exercise_access(p_exercise_id uuid)
returns boolean
language sql
stable
security definer
set search_path to 'public', 'pg_temp'
as $function$
	select
		-- Par une fiche distribuée à l'élève : une ligne de SA déclinaison (ADR 0050, B10)
		exists (
			select 1
			from worksheet_exercises we
			where we.exercise_id = p_exercise_id
				and public.student_has_worksheet_line_access(we.id)
		)
		-- Par une assignation hors fiche, active, à lui ou à sa classe
		or public.student_has_direct_exercise_access(p_exercise_id);
$function$;

drop policy "Read versions of readable exercises" on public.exercise_versions;

create policy "Read versions of public exercises" on public.exercise_versions
	for select to anon, authenticated
	using (
		exists (
			select 1 from public.exercises e
			where e.id = exercise_versions.exercise_id and e.is_public
		)
	);

create policy "Authors read versions of own exercises" on public.exercise_versions
	for select to authenticated
	using (
		exists (
			select 1 from public.exercises e
			where e.id = exercise_versions.exercise_id and e.created_by = (select auth.uid())
		)
	);

-- Jamais par une fiche : la correction se lirait avant sa libération.
create policy "Students read versions of exercises given alone" on public.exercise_versions
	for select to authenticated
	using (public.student_has_direct_exercise_access(exercise_id));

-- ============================================================================
-- 2. LES LIENS SANS COMPTE
-- ============================================================================

-- Mêmes clés que `CORRECTION_KEYS` (src/lib/server/worksheets/shared-worksheet.ts)
create function public.without_corrections(p_value jsonb)
returns jsonb
language plpgsql
immutable
set search_path = public, pg_temp
as $$
begin
	case jsonb_typeof(p_value)
		when 'object' then
			return coalesce((
				select jsonb_object_agg(f.key, public.without_corrections(f.value))
				from jsonb_each(p_value) f
				where f.key not in ('solution_md', 'solution_ast', 'answers_md')
			), '{}'::jsonb);
		when 'array' then
			return coalesce((
				select jsonb_agg(public.without_corrections(i.value) order by i.position)
				from jsonb_array_elements(p_value) with ordinality i (value, position)
			), '[]'::jsonb);
		else
			return p_value;
	end case;
end;
$$;

comment on function public.without_corrections(jsonb) is
	'La valeur sans aucune cle de correction (solution_md, solution_ast, answers_md), a toute profondeur.';

revoke all on function public.without_corrections(jsonb) from public, anon, authenticated;

-- Le contenu vient de `worksheet_reader_payload`, dont le corps était recopié ici à l'identique.
CREATE OR REPLACE FUNCTION public.get_course_worksheet_by_share_token(p_token text, p_worksheet_id uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $function$
declare
	v_class_id uuid;
	v_visible boolean;
	v_result jsonb;
begin
	-- Garde de forme avant toute lecture.
	if p_token is null or char_length(p_token) not between 16 and 64 then
		return null;
	end if;
	if p_worksheet_id is null then
		return null;
	end if;

	select t.class_id into v_class_id
	from public.class_course_share_tokens t
	join public.classes c on c.id = t.class_id
	where t.token = p_token
		and t.is_active
		and (t.expires_at is null or t.expires_at > now())
		and c.is_active;

	if not found then
		return null;
	end if;

	select exists (
		select 1
		from public.chapter_worksheets cw
		join public.class_chapters ch on ch.id = cw.chapter_id
		where cw.worksheet_id = p_worksheet_id
			and ch.class_id = v_class_id
			and ch.is_visible
			and cw.published_at <= now()
	)
	and exists (
		select 1
		from public.worksheet_assignments wa
		join public.worksheet_assignment_classes wac on wac.assignment_id = wa.id
		where wa.worksheet_id = p_worksheet_id
			and wac.class_id = v_class_id
			and wa.status = 'active'
			and (wa.available_from is null or wa.available_from <= now())
	) into v_visible;

	-- Même réponse qu'un jeton invalide : ne rien apprendre sur l'existence de
	-- la fiche à qui essaierait des identifiants au hasard.
	if not v_visible then
		return null;
	end if;

	v_result := public.worksheet_reader_payload(p_worksheet_id);
	if v_result is null then
		return null;
	end if;

	-- Un lien de cours ne donne jamais la correction.
	return public.without_corrections(v_result);
end;
$function$;

create or replace function public.get_worksheet_by_share_token(p_token text, p_worksheet_id uuid)
returns jsonb
language plpgsql
security definer
set search_path = public, pg_temp
as $function$
declare
	v_class_id uuid;
	v_cite boolean;
	v_release timestamptz;
	v_result jsonb;
begin
	-- Garde de forme avant toute lecture.
	if p_token is null or char_length(p_token) not between 16 and 64 then
		return null;
	end if;
	if p_worksheet_id is null then
		return null;
	end if;

	select t.class_id into v_class_id
	from public.class_journal_share_tokens t
	join public.classes c on c.id = t.class_id
	where t.token = p_token
		and t.is_active
		and (t.expires_at is null or t.expires_at > now())
		and c.is_active;

	if not found then
		return null;
	end if;

	-- La fiche est-elle CITÉE dans une séance visible de ce cahier ?
	-- Dans son contenu de cours, OU dans l'un de ses travaux à faire.
	select exists (
		select 1
		from public.class_journal_entries e
		where e.class_id = v_class_id
			and e.is_published
			and e.entry_date <= current_date
			and (
				position('[[worksheet:' || p_worksheet_id::text in lower(coalesce(e.lesson_content, ''))) > 0
				or exists (
					select 1
					from public.journal_entry_homework h
					where h.entry_id = e.id
						and position('[[worksheet:' || p_worksheet_id::text in lower(h.content)) > 0
				)
			)
	) into v_cite;

	-- Même réponse qu'un jeton invalide : ne rien apprendre sur l'existence de
	-- la fiche à qui essaierait des identifiants au hasard.
	if not v_cite then
		return null;
	end if;

	-- Sujet d'évaluation pas encore passée (toutes classes) : même réponse.
	v_release := public.assessment_release_at(p_worksheet_id);
	if v_release is not null and v_release > now() then
		return null;
	end if;

	v_result := public.worksheet_reader_payload(p_worksheet_id);
	if v_result is null then
		return null;
	end if;

	-- Correction transmise pour un sujet d'évaluation passée seulement (décision 10).
	if v_release is null then
		v_result := public.without_corrections(v_result);
	end if;
	return v_result || jsonb_build_object('correction_visible', v_release is not null);
end;
$function$;

-- ============================================================================
-- 3. LES EXERCICES D'UN ÉLÈVE
-- ============================================================================

CREATE OR REPLACE FUNCTION public.get_student_exercises(p_student_id uuid)
 RETURNS TABLE(exercise_id uuid, exercise_title text, variations jsonb, shared jsonb, variables jsonb, distribution_mode text, tags text[], grades text[], assignment_id uuid, assignment_type text, assigned_at timestamp with time zone, optional_deadline timestamp with time zone, notes text, assigned_by_name text, completed_at timestamp with time zone, last_viewed_at timestamp with time zone, view_count integer)
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public', 'extensions', 'pg_temp'
AS $function$
	-- Garde (lot 1) : soi-même, le professeur/admin, ou un appel service.
	select public.assert_can_read_student(p_student_id);
	select
		e.id as exercise_id,
		e.title as exercise_title,
		-- Hors fiche : la DERNIÈRE version (ADR 0044)
		dv.variations,
		dv.shared,
		e.variables,
		e.distribution_mode,
		coalesce(
			array(
				select t.name from resource_tags rt
				join tags t on t.id = rt.tag_id
				where rt.resource_id = e.id and rt.resource_kind = 'exercise'
				order by t.name
			),
			'{}'::text[]
		) as tags,
		e.grades,
		ea.id as assignment_id,
		ea.assigned_to_type as assignment_type,
		ea.assigned_at,
		ea.optional_deadline,
		ea.notes,
		p.full_name as assigned_by_name,
		ec.completed_at,
		ec.last_viewed_at,
		ec.view_count
	from exercises e
	left join lateral (
		select v.variations, v.shared
		from exercise_versions v
		where v.exercise_id = e.id
		order by v.number desc
		limit 1
	) dv on true
	left join exercise_assignments ea on e.id = ea.exercise_id
		-- Posée par l'AUTEUR, à l'élève ou à sa classe : mêmes règles que
		-- student_has_direct_exercise_access. Une assignation « public » n'ouvre rien.
		and ea.assigned_by = e.created_by
		and ea.is_active = true
		and (
			(ea.assigned_to_type = 'student' and ea.student_id = p_student_id)
			or (
				ea.assigned_to_type = 'class'
				and ea.class_id in (
					select class_id from class_members
					where student_id = p_student_id and status = 'active'
				)
			)
		)
	left join profiles p on ea.assigned_by = p.id
	left join exercise_completions ec on e.id = ec.exercise_id
		and ec.student_id = p_student_id
	where
		e.is_public = true
		or ea.id is not null
	order by
		case when ea.id is not null and ec.completed_at is null then 0 else 1 end,
		ec.last_viewed_at desc nulls last,
		ea.assigned_at desc nulls last;
$function$;

-- ============================================================================
-- 4. LES COPIES DE LA CORRECTION
-- ============================================================================

revoke select on public.tutor_conversations from authenticated;
grant select (
	id, student_id, class_id, exercise_id, assignment_id, exercise_statement, exercise_topic,
	started_at, ended_at, message_count, max_help_level_reached, effort_score, topics_covered,
	is_active, created_at, updated_at
) on public.tutor_conversations to authenticated;

comment on column public.tutor_conversations.exercise_correction is
	'Plus ecrite depuis le 2026-12-22, et illisible par l''API (droit par colonne) : l''eleve lirait la correction avant sa liberation.';

revoke select on public.worksheet_instances from authenticated;
grant select (
	id, worksheet_id, student_id, variant_seed, variant_version, status, generated_at, created_at,
	updated_at
) on public.worksheet_instances to authenticated;

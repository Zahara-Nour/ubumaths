-- Retrait de la colonne vide `exercises.variables` (écart L247, lot fiches-variables-2 ; accord de
-- David le 2026-12-24)
-- =============================================================================
-- DESTRUCTIVE. Partent : `exercises.variables`, ses deux index et sa contrainte, et
-- `is_exercise_parameterized`, que rien n'appelle. Les trois fonctions qui rendaient le champ
-- (`get_student_exercises`, `get_shared_exercise`, `worksheet_reader_payload`) ne le rendent plus ;
-- le reste de leur texte est inchangé.
--
-- Données : colonne à `[]` sur les 976 exercices de la prod (relevé du 2026-12-25). Les valeurs tirées
-- vivent dans la version de l'exercice (`shared.variables`, `variations[].variables`, ADR 0044). La
-- migration recompte elle-même et s'arrête si une seule ligne n'est plus vide.
--
-- Le site ne lit ni n'écrit plus la colonne depuis la version 0.177.0, en ligne (#4569).
--
-- QUESTION D'ACCÈS : personne ne lit rien de nouveau ; aucune policy ne change, et les fonctions
-- recréées gardent les mêmes appelants. Plus personne ne lit ce champ, vide partout.
--
-- Retour arrière : la forme entière ; il n'y a aucune valeur à reprendre. À jouer AVANT de revenir à une
-- version du site antérieure à la 0.177.0 : elle écrit encore la colonne.
-- ROLLBACK:BEGIN
-- alter table public.exercises add column if not exists variables jsonb not null default '[]'::jsonb;
-- alter table public.exercises drop constraint if exists exercises_variables_is_array;
-- alter table public.exercises add constraint exercises_variables_is_array
-- 	check (jsonb_typeof(variables) = 'array');
-- comment on column public.exercises.variables is
-- 	'Ancien format des valeurs tirées, vide : elles vivent dans exercise_versions.';
-- create index if not exists idx_exercises_has_variables on public.exercises
-- 	using btree ((jsonb_array_length(variables) > 0)) where jsonb_array_length(variables) > 0;
-- create index if not exists idx_exercises_public_parameterized on public.exercises
-- 	using btree (is_public, distribution_mode)
-- 	where is_public = true and jsonb_array_length(variables) > 0;
-- create or replace function public.is_exercise_parameterized(exercise_id uuid)
-- returns boolean
-- language sql
-- stable
-- set search_path = public, extensions, pg_temp
-- as $$
-- 	select jsonb_array_length(variables) > 0
-- 	from public.exercises
-- 	where id = exercise_id;
-- $$;
-- revoke all on function public.is_exercise_parameterized(uuid) from public, anon;
-- grant execute on function public.is_exercise_parameterized(uuid) to authenticated, service_role;
-- drop function public.get_student_exercises(uuid);
-- drop function public.get_shared_exercise(text);
-- create function public.get_student_exercises(p_student_id uuid)
--  RETURNS TABLE(exercise_id uuid, exercise_title text, variations jsonb, shared jsonb, variables jsonb, distribution_mode text, tags text[], grades text[], assignment_id uuid, assignment_type text, assigned_at timestamp with time zone, optional_deadline timestamp with time zone, notes text, assigned_by_name text, completed_at timestamp with time zone, last_viewed_at timestamp with time zone, view_count integer)
--  LANGUAGE sql
--  STABLE SECURITY DEFINER
--  SET search_path TO 'public', 'extensions', 'pg_temp'
-- AS $function$
-- 	-- Garde (lot 1) : soi-même, le professeur/admin, ou un appel service.
-- 	select public.assert_can_read_student(p_student_id);
-- 	select
-- 		e.id as exercise_id,
-- 		e.title as exercise_title,
-- 		-- Hors fiche : la DERNIÈRE version (ADR 0044)
-- 		dv.variations,
-- 		dv.shared,
-- 		e.variables,
-- 		e.distribution_mode,
-- 		coalesce(
-- 			array(
-- 				select t.name from resource_tags rt
-- 				join tags t on t.id = rt.tag_id
-- 				where rt.resource_id = e.id and rt.resource_kind = 'exercise'
-- 				order by t.name
-- 			),
-- 			'{}'::text[]
-- 		) as tags,
-- 		(
-- 			-- Niveau calculé et « possible aussi en… » (ADR 0058)
-- 			select coalesce(el.computed_grades, '{}') || coalesce(el.extra_grades, '{}')
-- 			from public.exercise_levels el
-- 			where el.exercise_id = e.id
-- 		) as grades,
-- 		ea.id as assignment_id,
-- 		ea.assigned_to_type as assignment_type,
-- 		ea.assigned_at,
-- 		ea.optional_deadline,
-- 		ea.notes,
-- 		p.full_name as assigned_by_name,
-- 		ec.completed_at,
-- 		ec.last_viewed_at,
-- 		ec.view_count
-- 	from exercises e
-- 	left join lateral (
-- 		select v.variations, v.shared
-- 		from exercise_versions v
-- 		where v.exercise_id = e.id
-- 		order by v.number desc
-- 		limit 1
-- 	) dv on true
-- 	left join exercise_assignments ea on e.id = ea.exercise_id
-- 		-- Posée par l'AUTEUR, à l'élève ou à sa classe : mêmes règles que
-- 		-- student_has_direct_exercise_access. Une assignation « public » n'ouvre rien.
-- 		and ea.assigned_by = e.created_by
-- 		and ea.is_active = true
-- 		and (
-- 			(ea.assigned_to_type = 'student' and ea.student_id = p_student_id)
-- 			or (
-- 				ea.assigned_to_type = 'class'
-- 				and ea.class_id in (
-- 					select class_id from class_members
-- 					where student_id = p_student_id and status = 'active'
-- 				)
-- 			)
-- 		)
-- 	left join profiles p on ea.assigned_by = p.id
-- 	left join exercise_completions ec on e.id = ec.exercise_id
-- 		and ec.student_id = p_student_id
-- 	where
-- 		e.is_public = true
-- 		or ea.id is not null
-- 	order by
-- 		case when ea.id is not null and ec.completed_at is null then 0 else 1 end,
-- 		ec.last_viewed_at desc nulls last,
-- 		ea.assigned_at desc nulls last;
-- $function$;
-- revoke all on function public.get_student_exercises(uuid) from public, anon;
-- grant execute on function public.get_student_exercises(uuid) to authenticated, service_role;
-- create function public.get_shared_exercise(p_token text)
-- returns table (
-- 	id uuid,
-- 	title text,
-- 	source text,
-- 	computed_grades text[],
-- 	extra_grades text[],
-- 	off_programme boolean,
-- 	themes jsonb,
-- 	created_at timestamptz,
-- 	updated_at timestamptz,
-- 	created_by uuid,
-- 	is_public boolean,
-- 	variables jsonb,
-- 	distribution_mode text,
-- 	slug text,
-- 	resources jsonb,
-- 	category text,
-- 	source_type_id uuid,
-- 	search_indexed boolean,
-- 	translations jsonb,
-- 	variations jsonb,
-- 	shared jsonb,
-- 	generic_functions text[]
-- )
-- language plpgsql
-- security definer
-- set search_path = public, pg_temp
-- as $$
-- #variable_conflict use_column
-- declare
-- 	v_exercise_id uuid;
-- begin
-- 	-- Le jeton exact, actif et non expiré, sinon rien.
-- 	select t.exercise_id into v_exercise_id
-- 	from public.exercise_share_tokens t
-- 	where t.token = p_token
-- 		and t.is_active = true
-- 		and (t.expires_at is null or t.expires_at > now());
--
-- 	if v_exercise_id is null then
-- 		return; -- aucune ligne : jeton inconnu, révoqué ou expiré
-- 	end if;
--
-- 	-- Comptage des accès (incrément atomique dans l'UPDATE).
-- 	update public.exercise_share_tokens t
-- 	set last_accessed_at = now(),
-- 		access_count = coalesce(t.access_count, 0) + 1
-- 	where t.token = p_token;
--
-- 	-- Hors fiche : le contenu de la DERNIÈRE version (ADR 0044).
-- 	return query
-- 	select
-- 		e.id, e.title, e.source,
-- 		el.computed_grades, e.extra_grades, e.off_programme,
-- 		coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object('name', th.name, 'group_key', g.key) order by g.position, th.position
-- 			)
-- 			from public.exercise_theme_links l
-- 			join public.exercise_themes th on th.id = l.theme_id
-- 			join public.exercise_theme_groups g on g.id = th.group_id
-- 			where l.exercise_id = e.id
-- 		), '[]'::jsonb),
-- 		e.created_at, e.updated_at, e.created_by,
-- 		e.is_public, e.variables, e.distribution_mode, e.slug, e.resources, e.category,
-- 		e.source_type_id, e.search_indexed, e.translations,
-- 		dv.variations, dv.shared, dv.generic_functions
-- 	from public.exercises e
-- 	left join public.exercise_levels el on el.exercise_id = e.id
-- 	left join lateral (
-- 		select v.variations, v.shared, v.generic_functions
-- 		from public.exercise_versions v
-- 		where v.exercise_id = e.id
-- 		order by v.number desc
-- 		limit 1
-- 	) dv on true
-- 	where e.id = v_exercise_id;
-- end $$;
-- revoke all on function public.get_shared_exercise(text) from public;
-- grant execute on function public.get_shared_exercise(text) to anon, authenticated, service_role;
-- create or replace function public.worksheet_reader_payload(p_worksheet_id uuid)
-- returns jsonb
-- language sql
-- stable
-- set search_path = public, pg_temp
-- as $function$
-- 	select jsonb_build_object(
-- 		'id', w.id,
-- 		'title', w.title,
-- 		-- Titre libre ou titre composé (ADR 0041) : le PDF en dépend.
-- 		'custom_title', w.custom_title,
-- 		'description', w.description,
-- 		'type', w.type,
-- 		'config', w.config,
-- 		'status', w.status,
-- 		'grades', w.grades,
-- 		-- Catégorie et notions de la fiche (ADR 0041) : imprimées sur le PDF.
-- 		'category', w.category,
-- 		'classifications', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'node_id', n.id,
-- 					'name', n.name,
-- 					-- Nom anglais du nœud (ADR 0043) : le PDF anglais l'imprime.
-- 					'translations', n.translations,
-- 					'kind', n.kind,
-- 					'position', wc.position
-- 				) order by wc.position, n.name
-- 			)
-- 			from public.worksheet_classifications wc
-- 			join public.classification_nodes n on n.id = wc.node_id
-- 			where wc.worksheet_id = w.id
-- 		), '[]'::jsonb),
-- 		'translations', w.translations,
-- 		'total_points', (
-- 			-- Total fixé à la main : celui de la version montrée (ADR 0050, Q6)
-- 			select wv.total_points from public.worksheet_versions wv
-- 			where wv.id = public.latest_ready_worksheet_version(w.id)
-- 		),
-- 		'estimated_duration_minutes', w.estimated_duration_minutes,
-- 		-- Le style de la fiche (ADR 0028, lot 4a, D11) : le PDF le suit. Un style
-- 		-- de Chiphre est dans le code ; seule la fiche d'un style de l'AUTEUR de la
-- 		-- fiche est transmise (jamais celle d'un autre compte).
-- 		'style_id', w.style_id,
-- 		'template', (
-- 			select jsonb_build_object(
-- 				'id', t.id,
-- 				'name', t.name,
-- 				'description', t.description,
-- 				'style_id', t.style_id,
-- 				'template_content', t.template_content
-- 			)
-- 			from public.worksheet_templates t
-- 			join public.worksheet_styles st on st.id = t.style_id
-- 			where t.style_id = w.style_id
-- 				and t.form = 'worksheet'
-- 				and st.owner_id = w.created_by
-- 		),
-- 		'sections', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'id', s.id,
-- 					-- Référence fixe de la section d'une version à l'autre (ADR 0050)
-- 					'line_id', s.line_id,
-- 					'worksheet_id', s.worksheet_id,
-- 					'title', s.title,
-- 					'instructions', s.instructions,
-- 					'position', s.position,
-- 					'points_total', s.points_total,
-- 					'translations', s.translations
-- 				) order by s.position
-- 			)
-- 			from public.worksheet_sections s
-- 			where s.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
-- 				-- Une section vide, ou avec une ligne de la principale (ADR 0050, Q17)
-- 				and (
-- 					not exists (select 1 from public.worksheet_exercises x where x.section_id = s.id)
-- 					or exists (
-- 						select 1 from public.worksheet_exercises x
-- 						where x.section_id = s.id
-- 							and not exists (
-- 								select 1
-- 								from public.worksheet_exercise_track_exclusions ex
-- 								join public.worksheet_tracks t on t.id = ex.track_id and t.is_main
-- 								where ex.worksheet_exercise_id = x.id
-- 							)
-- 					)
-- 				)
-- 		), '[]'::jsonb),
-- 		'exercises', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'id', we.id,
-- 					-- Référence fixe de la ligne d'une version à l'autre (ADR 0050) : la copie en dépend
-- 					'line_id', we.line_id,
-- 					'worksheet_id', we.worksheet_id,
-- 					'exercise_id', we.exercise_id,
-- 					'section_id', we.section_id,
-- 					'position', we.position,
-- 					'points', we.points,
-- 					'is_essential', we.is_essential,
-- 					'custom_instructions', we.custom_instructions,
-- 					'variant_mode', we.variant_mode,
-- 					'variant_config', we.variant_config,
-- 					'variation_index', we.variation_index,
-- 					'translations', we.translations,
-- 					-- Lignes des cadres de réponse réglées par le prof (ADR 0030, lot 4) : le
-- 					-- PDF du lien de partage a les mêmes cadres que celui du prof
-- 					'answer_frame_lines', we.answer_frame_lines,
-- 					'exercise', jsonb_build_object(
-- 						'id', e.id,
-- 						'title', e.title,
-- 						'variables', e.variables,
-- 						-- Contenu de la VERSION choisie par la fiche (ADR 0044), pas la dernière
-- 						'shared', v.shared,
-- 						'variations', v.variations,
-- 						-- Lettres déclarées comme fonctions (C'(x) dans le PDF)
-- 						'generic_functions', v.generic_functions
-- 					)
-- 				) order by we.position
-- 			)
-- 			from public.worksheet_exercises we
-- 			join public.exercises e on e.id = we.exercise_id
-- 			join public.exercise_versions v on v.id = we.exercise_version_id
-- 			where we.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
-- 				-- Les lignes de la principale (ADR 0050)
-- 				and not exists (
-- 					select 1
-- 					from public.worksheet_exercise_track_exclusions ex
-- 					join public.worksheet_tracks t on t.id = ex.track_id and t.is_main
-- 					where ex.worksheet_exercise_id = we.id
-- 				)
-- 		), '[]'::jsonb)
-- 	)
-- 	from public.worksheets w
-- 	where w.id = p_worksheet_id;
-- $function$;
-- ROLLBACK:END

set local lock_timeout = '10s';

-- 1. Rien à perdre : recompté sous verrou, pour qu'aucune écriture ne se glisse avant le retrait.
-- Dans le bloc : `supabase db push` joue le fichier en transaction implicite, où un `lock table` nu est
-- refusé (25P01).
do $$
declare
	v_filled integer;
begin
	lock table public.exercises in access exclusive mode;
	select count(*) into v_filled from public.exercises where variables is distinct from '[]'::jsonb;
	if v_filled > 0 then
		raise exception 'exercises.variables n''est plus vide : % exercice(s)', v_filled;
	end if;
end $$;

-- 2. Fonctions : leur forme change, il faut les recréer (et redonner leurs droits)
drop function public.is_exercise_parameterized(uuid);
drop function public.get_student_exercises(uuid);
drop function public.get_shared_exercise(text);

create function public.get_student_exercises(p_student_id uuid)
 RETURNS TABLE(exercise_id uuid, exercise_title text, variations jsonb, shared jsonb, distribution_mode text, tags text[], grades text[], assignment_id uuid, assignment_type text, assigned_at timestamp with time zone, optional_deadline timestamp with time zone, notes text, assigned_by_name text, completed_at timestamp with time zone, last_viewed_at timestamp with time zone, view_count integer)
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
		(
			-- Niveau calculé et « possible aussi en… » (ADR 0058)
			select coalesce(el.computed_grades, '{}') || coalesce(el.extra_grades, '{}')
			from public.exercise_levels el
			where el.exercise_id = e.id
		) as grades,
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
revoke all on function public.get_student_exercises(uuid) from public, anon;
grant execute on function public.get_student_exercises(uuid) to authenticated, service_role;

create function public.get_shared_exercise(p_token text)
returns table (
	id uuid,
	title text,
	source text,
	computed_grades text[],
	extra_grades text[],
	off_programme boolean,
	themes jsonb,
	created_at timestamptz,
	updated_at timestamptz,
	created_by uuid,
	is_public boolean,
	distribution_mode text,
	slug text,
	resources jsonb,
	category text,
	source_type_id uuid,
	search_indexed boolean,
	translations jsonb,
	variations jsonb,
	shared jsonb,
	generic_functions text[]
)
language plpgsql
security definer
set search_path = public, pg_temp
as $$
#variable_conflict use_column
declare
	v_exercise_id uuid;
begin
	-- Le jeton exact, actif et non expiré, sinon rien.
	select t.exercise_id into v_exercise_id
	from public.exercise_share_tokens t
	where t.token = p_token
		and t.is_active = true
		and (t.expires_at is null or t.expires_at > now());

	if v_exercise_id is null then
		return; -- aucune ligne : jeton inconnu, révoqué ou expiré
	end if;

	-- Comptage des accès (incrément atomique dans l'UPDATE).
	update public.exercise_share_tokens t
	set last_accessed_at = now(),
		access_count = coalesce(t.access_count, 0) + 1
	where t.token = p_token;

	-- Hors fiche : le contenu de la DERNIÈRE version (ADR 0044).
	return query
	select
		e.id, e.title, e.source,
		el.computed_grades, e.extra_grades, e.off_programme,
		coalesce((
			select jsonb_agg(
				jsonb_build_object('name', th.name, 'group_key', g.key) order by g.position, th.position
			)
			from public.exercise_theme_links l
			join public.exercise_themes th on th.id = l.theme_id
			join public.exercise_theme_groups g on g.id = th.group_id
			where l.exercise_id = e.id
		), '[]'::jsonb),
		e.created_at, e.updated_at, e.created_by,
		e.is_public, e.distribution_mode, e.slug, e.resources, e.category,
		e.source_type_id, e.search_indexed, e.translations,
		dv.variations, dv.shared, dv.generic_functions
	from public.exercises e
	left join public.exercise_levels el on el.exercise_id = e.id
	left join lateral (
		select v.variations, v.shared, v.generic_functions
		from public.exercise_versions v
		where v.exercise_id = e.id
		order by v.number desc
		limit 1
	) dv on true
	where e.id = v_exercise_id;
end;
$$;
revoke all on function public.get_shared_exercise(text) from public;
grant execute on function public.get_shared_exercise(text) to anon, authenticated, service_role;

create or replace function public.worksheet_reader_payload(p_worksheet_id uuid)
returns jsonb
language sql
stable
set search_path = public, pg_temp
as $function$
	select jsonb_build_object(
		'id', w.id,
		'title', w.title,
		-- Titre libre ou titre composé (ADR 0041) : le PDF en dépend.
		'custom_title', w.custom_title,
		'description', w.description,
		'type', w.type,
		'config', w.config,
		'status', w.status,
		'grades', w.grades,
		-- Catégorie et notions de la fiche (ADR 0041) : imprimées sur le PDF.
		'category', w.category,
		'classifications', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'node_id', n.id,
					'name', n.name,
					-- Nom anglais du nœud (ADR 0043) : le PDF anglais l'imprime.
					'translations', n.translations,
					'kind', n.kind,
					'position', wc.position
				) order by wc.position, n.name
			)
			from public.worksheet_classifications wc
			join public.classification_nodes n on n.id = wc.node_id
			where wc.worksheet_id = w.id
		), '[]'::jsonb),
		'translations', w.translations,
		'total_points', (
			-- Total fixé à la main : celui de la version montrée (ADR 0050, Q6)
			select wv.total_points from public.worksheet_versions wv
			where wv.id = public.latest_ready_worksheet_version(w.id)
		),
		'estimated_duration_minutes', w.estimated_duration_minutes,
		-- Le style de la fiche (ADR 0028, lot 4a, D11) : le PDF le suit. Un style
		-- de Chiphre est dans le code ; seule la fiche d'un style de l'AUTEUR de la
		-- fiche est transmise (jamais celle d'un autre compte).
		'style_id', w.style_id,
		'template', (
			select jsonb_build_object(
				'id', t.id,
				'name', t.name,
				'description', t.description,
				'style_id', t.style_id,
				'template_content', t.template_content
			)
			from public.worksheet_templates t
			join public.worksheet_styles st on st.id = t.style_id
			where t.style_id = w.style_id
				and t.form = 'worksheet'
				and st.owner_id = w.created_by
		),
		'sections', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'id', s.id,
					-- Référence fixe de la section d'une version à l'autre (ADR 0050)
					'line_id', s.line_id,
					'worksheet_id', s.worksheet_id,
					'title', s.title,
					'instructions', s.instructions,
					'position', s.position,
					'points_total', s.points_total,
					'translations', s.translations
				) order by s.position
			)
			from public.worksheet_sections s
			where s.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
				-- Une section vide, ou avec une ligne de la principale (ADR 0050, Q17)
				and (
					not exists (select 1 from public.worksheet_exercises x where x.section_id = s.id)
					or exists (
						select 1 from public.worksheet_exercises x
						where x.section_id = s.id
							and not exists (
								select 1
								from public.worksheet_exercise_track_exclusions ex
								join public.worksheet_tracks t on t.id = ex.track_id and t.is_main
								where ex.worksheet_exercise_id = x.id
							)
					)
				)
		), '[]'::jsonb),
		'exercises', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'id', we.id,
					-- Référence fixe de la ligne d'une version à l'autre (ADR 0050) : la copie en dépend
					'line_id', we.line_id,
					'worksheet_id', we.worksheet_id,
					'exercise_id', we.exercise_id,
					'section_id', we.section_id,
					'position', we.position,
					'points', we.points,
					'is_essential', we.is_essential,
					'custom_instructions', we.custom_instructions,
					'variant_mode', we.variant_mode,
					'variant_config', we.variant_config,
					'variation_index', we.variation_index,
					'translations', we.translations,
					-- Lignes des cadres de réponse réglées par le prof (ADR 0030, lot 4) : le
					-- PDF du lien de partage a les mêmes cadres que celui du prof
					'answer_frame_lines', we.answer_frame_lines,
					'exercise', jsonb_build_object(
						'id', e.id,
						'title', e.title,
						-- Contenu de la VERSION choisie par la fiche (ADR 0044), pas la dernière
						'shared', v.shared,
						'variations', v.variations,
						-- Lettres déclarées comme fonctions (C'(x) dans le PDF)
						'generic_functions', v.generic_functions
					)
				) order by we.position
			)
			from public.worksheet_exercises we
			join public.exercises e on e.id = we.exercise_id
			join public.exercise_versions v on v.id = we.exercise_version_id
			where we.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
				-- Les lignes de la principale (ADR 0050)
				and not exists (
					select 1
					from public.worksheet_exercise_track_exclusions ex
					join public.worksheet_tracks t on t.id = ex.track_id and t.is_main
					where ex.worksheet_exercise_id = we.id
				)
		), '[]'::jsonb)
	)
	from public.worksheets w
	where w.id = p_worksheet_id;
$function$;

-- 3. La colonne ; ses deux index et sa contrainte partent avec elle
alter table public.exercises drop column variables;

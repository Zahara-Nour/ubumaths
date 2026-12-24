-- Les lectures n'utilisent plus `exercises.topic`, `exercises.grades` (niveaux cochés à la main) ni
-- `exercise_classifications.is_primary` (ADR 0058, chantier annales-bac, PR 9a ; comportements
-- validés par David le 2026-12-24, journal § « PR 9a »). Les colonnes restent : leur retrait est la
-- PR 9b, après le `deploy:prod` de celle-ci.
--
-- - `resources` (recherche globale) : sous-titre = thèmes choisis, niveaux = niveau calculé et
--   « possible aussi en… » ;
-- - `search_exercise_bank`, `get_student_exercises` : niveau calculé, sans repli sur les cochés ;
-- - `get_shared_exercise` : remplace `get_exercise_by_share_token`, dont la forme porte `topic`. Un
--   nouveau nom : la prod appelle l'ancienne jusqu'au déploiement ; elle se retire en 9b.
--
-- Question d'accès : personne ne lit rien de nouveau. `resources` et `search_exercise_bank` lisent
-- sous la RLS de l'appelant ; thèmes et niveau d'un exercice se lisent déjà dès qu'on lit
-- l'exercice. Le porteur d'un lien valide recevait le thème et les niveaux, il reçoit les nouveaux.
-- Seul ajout : il sait aussi si l'exercice est « hors programme » (jamais la note du prof).
--
-- Additive. Rollback :
--   drop function if exists public.get_shared_exercise(text);
--   puis rejouer telles quelles les définitions précédentes :
--   `resources` (20261213084723), `search_exercise_bank` (20261224070502),
--   `get_student_exercises` (20261222131834).

create or replace view public.resources with (security_invoker = true) as
 SELECT 'exercise'::text AS kind,
    e.id,
    COALESCE(NULLIF(btrim(e.title), ''::text), e.slug, '(sans titre)'::text) AS title,
    -- Thèmes choisis, dans l'ordre de la liste
    ( SELECT string_agg(t.name, ' · '::text ORDER BY g.position, t.position)
        FROM public.exercise_theme_links l
        JOIN public.exercise_themes t ON t.id = l.theme_id
        JOIN public.exercise_theme_groups g ON g.id = t.group_id
       WHERE l.exercise_id = e.id) AS subtitle,
    -- Niveau calculé et « possible aussi en… » ; aucun : NULL, la recherche le garde visible
    ( SELECT NULLIF(COALESCE(el.computed_grades, '{}'::text[]) || COALESCE(el.extra_grades, '{}'::text[]), '{}'::text[])
        FROM public.exercise_levels el
       WHERE el.exercise_id = e.id) AS grades,
    NULL::text AS status,
    e.is_public,
    e.created_by AS owner_id,
    e.slug,
    e.updated_at
   FROM public.exercises e
UNION ALL
 SELECT 'worksheet'::text AS kind,
    w.id,
    COALESCE(NULLIF(btrim(w.title), ''::text), '(sans titre)'::text) AS title,
    w.description AS subtitle,
    w.grades,
    w.status,
    false AS is_public,
    w.created_by AS owner_id,
    NULL::text AS slug,
    w.updated_at
   FROM public.worksheets w
UNION ALL
 SELECT 'question'::text AS kind,
    q.id,
    COALESCE(NULLIF(btrim(q.title), ''::text), '(sans titre)'::text) AS title,
    NULLIF(concat_ws(' · '::text, g.name, p.name, n.name), ''::text) AS subtitle,
    q.grades,
    q.status,
    false AS is_public,
    q.created_by AS owner_id,
    NULL::text AS slug,
    COALESCE(q.updated_at, q.created_at) AS updated_at
   FROM public.question_templates q
     LEFT JOIN public.classification_nodes n ON n.id = q.classification_node_id
     LEFT JOIN public.classification_nodes p ON p.id = n.parent_id
     LEFT JOIN public.classification_nodes g ON g.id = p.parent_id
UNION ALL
 SELECT 'assessment'::text AS kind,
    ev.id,
    COALESCE(NULLIF(btrim(s.title), ''::text), '(sans titre)'::text) AS title,
    s.description AS subtitle,
    ARRAY[s.grade] AS grades,
    ev.status,
    false AS is_public,
    ev.created_by AS owner_id,
    NULL::text AS slug,
    GREATEST(ev.updated_at, s.updated_at) AS updated_at
   FROM public.evaluations ev
     JOIN public.series s ON s.id = ev.series_id
UNION ALL
 SELECT 'chapter'::text AS kind,
    c.id,
    COALESCE(NULLIF(btrim(c.title), ''::text), '(sans titre)'::text) AS title,
    c.description AS subtitle,
    NULL::text[] AS grades,
        CASE
            WHEN c.is_visible THEN 'visible'::text
            ELSE 'masque'::text
        END AS status,
    false AS is_public,
    NULL::uuid AS owner_id,
    NULL::text AS slug,
    c.updated_at
   FROM public.class_chapters c
UNION ALL
 SELECT 'python_exercise'::text AS kind,
    px.id,
    COALESCE(NULLIF(btrim(px.title), ''::text), '(sans titre)'::text) AS title,
    NULLIF(concat_ws(' · '::text, px.level, px.source), ''::text) AS subtitle,
    NULL::text[] AS grades,
    NULL::text AS status,
    px.is_public,
    px.author_id AS owner_id,
    NULL::text AS slug,
    px.updated_at
   FROM public.python_exercises px
UNION ALL
 SELECT 'python_notebook'::text AS kind,
    pn.id,
    COALESCE(NULLIF(btrim(pn.title), ''::text), '(sans titre)'::text) AS title,
    pn.description AS subtitle,
    NULL::text[] AS grades,
        CASE
            WHEN pn.is_template THEN 'modele'::text
            ELSE NULL::text
        END AS status,
    pn.is_public,
    pn.author_id AS owner_id,
    NULL::text AS slug,
    pn.updated_at
   FROM public.python_notebooks pn
UNION ALL
 SELECT 'construction'::text AS kind,
    cn.id,
    COALESCE(NULLIF(btrim(cn.title), ''::text), '(sans titre)'::text) AS title,
    NULLIF(concat_ws(' · '::text, cn.description, cn.format), ''::text) AS subtitle,
    NULL::text[] AS grades,
    NULL::text AS status,
    cn.is_public,
    NULL::uuid AS owner_id,
    NULL::text AS slug,
    cn.updated_at
   FROM public.constructions cn
UNION ALL
 SELECT 'document'::text AS kind,
    d.id,
    COALESCE(NULLIF(btrim(d.title), ''::text), '(sans titre)'::text) AS title,
    NULLIF(array_to_string(d.topics, ' · '::text), ''::text) AS subtitle,
    d.grades,
    NULL::text AS status,
    false AS is_public,
    d.teacher_id AS owner_id,
    NULL::text AS slug,
    d.updated_at
   FROM public.rag_documents d
UNION ALL
 SELECT 'series'::text AS kind,
    s.id,
    COALESCE(NULLIF(btrim(s.title), ''::text), '(sans titre)'::text) AS title,
    s.description AS subtitle,
    ARRAY[s.grade] AS grades,
    NULL::text AS status,
    false AS is_public,
    s.created_by AS owner_id,
    NULL::text AS slug,
    s.updated_at
   FROM public.series s
UNION ALL
 SELECT 'blockly_exercise'::text AS kind,
    bx.id,
    COALESCE(NULLIF(btrim(bx.title), ''::text), '(sans titre)'::text) AS title,
    bx.level AS subtitle,
    NULL::text[] AS grades,
        CASE
            WHEN bx.archived_at IS NOT NULL THEN 'archive'::text
            ELSE NULL::text
        END AS status,
    bx.is_public,
    bx.author_id AS owner_id,
    NULL::text AS slug,
    bx.updated_at
   FROM public.blockly_exercises bx;

create or replace function public.search_exercise_bank(
	p_only_mine boolean default false,
	p_search text default null,
	p_category text default null,
	p_format text default null,
	p_tags text[] default null,
	p_node_ids uuid[] default null,
	p_theme_ids uuid[] default null,
	-- Code de niveau, ou 'none' : les exercices sans aucun niveau
	p_level text default null,
	p_new_only boolean default false,
	-- Identifiant d'un type de source, ou 'none' : ni type, ni sujet, ni texte
	p_source_type text default null,
	p_year integer default null,
	p_centre text default null,
	-- 'with' : toutes les variantes ont une correction ; 'without' : au moins une n'en a pas
	p_correction text default null,
	p_unranked boolean default false,
	-- Classe : cache ce qui lui est déjà donné (inconnue ou inactive : sans effet)
	p_not_given_to uuid default null,
	-- 'updated_at' | 'created_at' | 'title'
	p_sort text default 'updated_at',
	p_ascending boolean default false,
	p_limit integer default 50,
	p_offset integer default 0
)
returns table (exercise_id uuid, total_count bigint)
language sql
stable
security invoker
set search_path = ''
as $$
	with recursive
		-- Bornes, même pour un appel direct (le serveur borne déjà) : 20 nœuds, 20 thèmes,
		-- 20 tags, 200 caractères. Un nœud inconnu est ignoré, comme un thème inconnu.
		picked_nodes (ids) as (
			select coalesce(array(
				select n
				from unnest((coalesce(p_node_ids, '{}'))[1:20]) as n
				where exists (select 1 from public.classification_nodes c where c.id = n)
			), '{}')
		),
		bounded (search, tags, theme_ids) as (
			select
				nullif(btrim(left(p_search, 200)), ''),
				(coalesce(p_tags, '{}'))[1:20],
				(coalesce(p_theme_ids, '{}'))[1:20]
		),
		-- Chaque nœud choisi et toute sa descendance
		node_trees (root_id, node_id) as (
			select n, n from picked_nodes, unnest(picked_nodes.ids) as n
			union
			select nt.root_id, c.id
			from node_trees nt
			join public.classification_nodes c on c.parent_id = nt.node_id
		),
		-- Thèmes choisis, rassemblés par groupe : OU dans un groupe, ET entre groupes
		theme_groups (group_id, theme_ids) as (
			select t.group_id, array_agg(t.id)
			from public.exercise_themes t, bounded b
			where t.id = any (b.theme_ids)
			group by t.group_id
		),
		-- Le niveau choisi et ceux qui le précèdent dans la filière
		level_seen (grades) as (
			select array[p_level] || coalesce(array(select public.grade_ancestors(p_level)), '{}')
		),
		search_pattern (pattern) as (
			select '%' || replace(replace(replace(
				public.search_fold((select b.search from bounded b)), '\', '\\'), '%', '\%'), '_', '\_') || '%'
		),
		-- Déjà donné à la classe choisie (David, 2026-12-22). Une classe inconnue ou inactive ne
		-- donne aucune ligne : rien n'est caché.
		given_exercises (exercise_id) as materialized (
			-- Fiche distribuée à la classe, d'après la VERSION distribuée ; programmée ou terminée
			-- compte, brouillon ou annulée non ; un exercice réservé à une déclinaison compte
			select we.exercise_id
			from public.classes cl
			join public.worksheet_assignment_classes wac on wac.class_id = cl.id
			join public.worksheet_assignments wa on wa.id = wac.assignment_id
			join public.worksheet_exercises we on we.worksheet_version_id = wa.worksheet_version_id
			where cl.id = p_not_given_to and cl.is_active
				and wa.status in ('active', 'completed')
			union
			-- Exercice donné seul à la classe
			select ea.exercise_id
			from public.classes cl
			join public.exercise_assignments ea on ea.class_id = cl.id
			where cl.id = p_not_given_to and cl.is_active
				and ea.assigned_to_type = 'class' and ea.is_active
			union
			-- Exercice publié (ou à publication programmée) dans un chapitre de la classe
			select ce.exercise_id
			from public.classes cl
			join public.class_chapters ch on ch.class_id = cl.id
			join public.chapter_exercises ce on ce.chapter_id = ch.id
			where cl.id = p_not_given_to and cl.is_active
				and ce.published_at is not null
		),
		candidates as (
			select
				e.id,
				e.title,
				e.updated_at,
				e.created_at,
				lv.grades as levels
			from public.exercises e
			left join public.exam_papers paper on paper.id = e.exam_paper_id
			-- Niveau affiché (comme les badges) : calculé, plus l'exception
			cross join lateral (
				select case when p_level is null then null::text[] else (
					select
						case
							-- Hors programme : seulement les niveaux choisis à la main (ci-dessous)
							when e.off_programme then '{}'::text[]
							else coalesce(el.computed_grades, '{}')
						end || coalesce(e.extra_grades, '{}')
					from public.exercise_levels el
					where el.exercise_id = e.id
				) end as grades
			) lv
			-- Dernière version, lue seulement pour la recherche et la correction
			left join lateral (
				select v.shared, v.variations
				from public.exercise_versions v
				where ((select b.search from bounded b) is not null or p_correction is not null)
					and v.exercise_id = e.id
				order by v.number desc
				limit 1
			) latest on true
			cross join lateral (
				select case
					when jsonb_typeof(latest.variations) = 'array' then latest.variations
					else '[]'::jsonb
				end as variations
			) vars
			where
				(not p_only_mine or e.created_by = (select auth.uid()))
				and (p_category is null or e.category = p_category)
				and (p_format is null or e.format = p_format)
				and (
					p_not_given_to is null
					or not exists (select 1 from given_exercises g where g.exercise_id = e.id)
				)
				and (
					not p_unranked
					or not exists (
						select 1 from public.exercise_classifications ec where ec.exercise_id = e.id
					)
				)
				and (
					cardinality((select b.tags from bounded b)) = 0
					or exists (
						select 1
						from bounded b, public.resource_tags rt
						join public.tags tg on tg.id = rt.tag_id
						where rt.resource_kind = 'exercise' and rt.resource_id = e.id
							and tg.name = any (b.tags)
					)
				)
				-- Notion : chaque nœud choisi (ET), descendance comprise
				and not exists (
					select 1
					from picked_nodes, unnest(picked_nodes.ids) as root (id)
					where not exists (
						select 1
						from public.exercise_classifications ec
						join node_trees nt on nt.node_id = ec.node_id and nt.root_id = root.id
						where ec.exercise_id = e.id
					)
				)
				and not exists (
					select 1
					from theme_groups g
					where not exists (
						select 1
						from public.exercise_theme_links l
						where l.exercise_id = e.id and l.theme_id = any (g.theme_ids)
					)
				)
				and (
					p_level is null
					or (p_level = 'none' and cardinality(lv.grades) = 0)
					or (p_level <> 'none' and (
						case
							when p_new_only then p_level = any (lv.grades)
							else lv.grades && (select ls.grades from level_seen ls)
						end
					))
				)
				and (
					p_source_type is null
					or (
						p_source_type = 'none'
						and e.exam_paper_id is null
						and e.source_type_id is null
						and coalesce(btrim(e.source), '') = ''
					)
					or (
						p_source_type <> 'none'
						and coalesce(paper.source_type_id, e.source_type_id)::text = p_source_type
					)
				)
				and (p_year is null or paper.year = p_year)
				and (p_centre is null or lower(paper.centre) = lower(btrim(p_centre)))
				and (
					(select b.search from bounded b) is null
					or e.search_text ilike (select sp.pattern from search_pattern sp)
					or public.search_fold(concat_ws(' ',
						latest.shared ->> 'statement_md',
						(select string_agg(x ->> 'statement_md', ' ')
							from jsonb_array_elements(vars.variations) x)
					)) ilike (select sp.pattern from search_pattern sp)
				)
				and (
					p_correction is null
					or (
						-- Toutes les variantes ont une correction (la leur, ou celle du tronc commun)
						case
							when latest.shared is null and latest.variations is null then false
							when jsonb_array_length(vars.variations) = 0 then
								coalesce(btrim(latest.shared ->> 'solution_md'), '') <> ''
							else not exists (
								select 1
								from jsonb_array_elements(vars.variations) x
								where coalesce(btrim(x ->> 'solution_md'), '') = ''
									and coalesce(btrim(latest.shared ->> 'solution_md'), '') = ''
							)
						end
					) = (p_correction = 'with')
				)
		)
	select c.id, count(*) over ()
	from candidates c
	order by
		-- Niveau choisi : ceux de ce niveau exactement d'abord
		case when p_level is null or p_level = 'none' then 0
			when p_level = any (c.levels) then 0 else 1 end,
		case when p_sort = 'title' and p_ascending then c.title end asc nulls last,
		case when p_sort = 'title' and not p_ascending then c.title end desc nulls last,
		case when p_sort = 'created_at' and p_ascending then c.created_at end asc,
		case when p_sort = 'created_at' and not p_ascending then c.created_at end desc,
		case when p_sort not in ('title', 'created_at') and p_ascending then c.updated_at end asc,
		case when p_sort not in ('title', 'created_at') and not p_ascending then c.updated_at end desc,
		c.id
	limit least(greatest(coalesce(p_limit, 50), 1), 100)
	offset greatest(coalesce(p_offset, 0), 0);
$$;

create or replace function public.get_student_exercises(p_student_id uuid)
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
	variables jsonb,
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
		e.is_public, e.variables, e.distribution_mode, e.slug, e.resources, e.category,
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

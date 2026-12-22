-- Filtres de la bibliothèque d'exercices et du sélecteur de fiche (ADR 0058 point 9, chantier
-- annales-bac, PR 5). Une seule fonction reçoit tous les filtres et rend la page (validé par
-- David le 2026-12-21, journal § « PR 5 — filtres », Q2) : elle seule sait descendre l'arbre,
-- lire les groupes de thèmes, mettre le niveau exact en tête et lire l'énoncé de la dernière
-- version.
--
-- Question d'accès : personne ne lit rien de nouveau. SECURITY INVOKER : la fonction ne voit
-- que ce que la RLS montre à l'appelant (exercices, versions, rangements, thèmes, tags, sujets,
-- niveau calculé) ; elle rend des identifiants et un total, rien d'autre. anon n'y a pas droit.
--
-- Additive. Rollback :
--   drop function if exists public.search_exercises(
--     boolean, text, text, text, text[], uuid[], uuid[], text, boolean, text, integer, text,
--     text, boolean, text, boolean, integer, integer);

create function public.search_exercises(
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
		candidates as (
			select
				e.id,
				e.title,
				e.updated_at,
				e.created_at,
				lv.grades as levels
			from public.exercises e
			left join public.exam_papers paper on paper.id = e.exam_paper_id
			-- Niveau affiché (comme les badges) : calculé, à défaut coché, plus l'exception
			cross join lateral (
				select case when p_level is null then null::text[] else (
					select
						case
							when cardinality(el.computed_grades) > 0 then el.computed_grades
							else coalesce(e.grades, '{}')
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

comment on function public.search_exercises(
	boolean, text, text, text, text[], uuid[], uuid[], text, boolean, text, integer, text,
	text, boolean, text, boolean, integer, integer
) is
	'Filtres de la banque d''exercices (ADR 0058 point 9) : rend les identifiants de la page et le total, sous la RLS de l''appelant. Notion : descendance comprise, ET entre nœuds ; thèmes : OU dans un groupe, ET entre groupes ; niveau : affiché (calculé, à défaut coché, plus l''exception), possible au niveau choisi, exact en tête.';

revoke all on function public.search_exercises(
	boolean, text, text, text, text[], uuid[], uuid[], text, boolean, text, integer, text,
	text, boolean, text, boolean, integer, integer
) from public, anon;
grant execute on function public.search_exercises(
	boolean, text, text, text, text[], uuid[], uuid[], text, boolean, text, integer, text,
	text, boolean, text, boolean, integer, integer
) to authenticated, service_role;

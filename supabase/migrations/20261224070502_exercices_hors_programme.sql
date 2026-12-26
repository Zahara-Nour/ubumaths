-- ============================================================================
-- Exercices hors programme (ADR 0058 amendé, chantier aller-plus-loin, PR 2)
-- ============================================================================
--
-- Comportements validés par David le 2026-12-24 :
--   exercises.off_programme          la case « Hors programme ». Aucun niveau calculé, aucune
--                                    notion signalée : ses niveaux sont ceux de « Possible aussi
--                                    en… » (`extra_grades`), au moins un exigé ;
--   exercise_off_programme_notes     la note facultative du prof (« programme de 2012 ») ;
--   deux déclencheurs                un exercice hors programme ne porte aucun point du
--                                    programme : refus de cocher la case tant qu'il en a, refus de
--                                    lui en poser un ;
--   exercise_levels                  une colonne de plus (`off_programme`), règle ci-dessus ;
--   search_exercise_bank             le filtre « Niveau » ne retombe pas sur les niveaux cochés
--                                    autrefois (`grades`) pour un exercice hors programme ;
--   tag « grand classique »          au catalogue, pour que l'éditeur le propose.
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-24) — qui pourra lire quoi, qu'il ne pouvait
-- pas lire avant ?
--   - la case se lit avec l'exercice, élève compris ;
--   - la note : l'auteur de l'exercice et l'admin SEULEMENT. Elle vit donc hors de la ligne
--     `exercises`, que les élèves lisent en entier ;
--   - rien d'autre ne change : vue toujours en `security_invoker`, recherche toujours en
--     `security invoker`, droits gardés par `create or replace`.
--
-- Messages d'erreur sans accent : PostgREST rend 500 sans code sur un message accentué.
--
-- Additive : une colonne à défaut faux, une table vide, deux déclencheurs, un tag.
--
-- ROLLBACK :
--   drop trigger exercise_curriculum_points_without_off_programme on public.exercise_curriculum_points;
--   drop trigger exercises_off_programme_without_points on public.exercises;
--   drop function public.exercise_curriculum_points_refuse_off_programme();
--   drop function public.exercises_off_programme_guard();
--   drop table public.exercise_off_programme_notes;
--   rejouer `create or replace function public.search_exercise_bank` de 20261222150345 ;
--   drop view public.exercise_levels, puis rejouer celle de 20261222171436 AVEC
--     `with (security_invoker = true)` et les droits de 20261221210556 ;
--   alter table public.exercises drop column off_programme;
--   (le tag « grand classique » peut rester : il a pu être posé)
-- ============================================================================

-- ============================================================================
-- 1. La case
-- ============================================================================

alter table public.exercises
	add column off_programme boolean not null default false,
	add constraint exercises_off_programme_requires_grade
		check (not off_programme or cardinality(extra_grades) > 0);

comment on column public.exercises.off_programme is
	'Hors programme (ADR 0058) : aucun niveau calcule, niveaux choisis dans extra_grades (un au moins), aucun point du programme.';

-- ============================================================================
-- 2. La note du prof
-- ============================================================================

create table public.exercise_off_programme_notes (
	exercise_id uuid primary key references public.exercises (id) on delete cascade,
	note text not null check (char_length(btrim(note)) between 1 and 500),
	updated_at timestamptz not null default now()
);

comment on table public.exercise_off_programme_notes is
	'Note du prof sur un exercice hors programme. Lue et ecrite par l''auteur de l''exercice et l''admin seulement : jamais sur la ligne exercises, que les eleves lisent.';

alter table public.exercise_off_programme_notes enable row level security;

revoke all on public.exercise_off_programme_notes from public, anon, authenticated;
grant select, insert, update, delete on public.exercise_off_programme_notes to authenticated;
grant all on public.exercise_off_programme_notes to service_role;

create policy "Author and admin manage off programme notes"
	on public.exercise_off_programme_notes
	for all
	to authenticated
	using (
		(select public.is_admin())
		or exists (
			select 1 from public.exercises e
			where e.id = exercise_off_programme_notes.exercise_id
				and e.created_by = (select auth.uid())
		)
	)
	with check (
		(select public.is_admin())
		or exists (
			select 1 from public.exercises e
			where e.id = exercise_off_programme_notes.exercise_id
				and e.created_by = (select auth.uid())
		)
	);

-- ============================================================================
-- 3. Hors programme ⇔ aucun point du programme
-- ============================================================================
-- DEFINER : un prof ne lit pas forcément l'exercice qu'il tague, la RLS ferait passer le refus
-- sous silence. Même verrou par exercice que les règles de tag (20261013120000) : cocher la case
-- et poser un point au même moment ne se croisent pas.

create function public.exercise_curriculum_points_refuse_off_programme()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $fn$
begin
	-- Garde d'appelant, avant toute lecture (un déclencheur BEFORE passe avant la RLS)
	if coalesce(auth.role(), '') in ('anon', 'authenticated') and not public.is_teacher_or_admin() then
		raise exception 'Not allowed' using errcode = 'insufficient_privilege';
	end if;
	perform pg_advisory_xact_lock(hashtextextended('exercise_curriculum_points:' || new.exercise_id::text, 0));
	if exists (select 1 from public.exercises e where e.id = new.exercise_id and e.off_programme) then
		raise exception 'off programme exercise takes no curriculum point' using errcode = 'check_violation';
	end if;
	return new;
end $fn$;

-- Nom rangé APRÈS `exercise_curriculum_points_rules` : les déclencheurs passent dans l'ordre
-- alphabétique, et c'est la garde des règles qui doit répondre la première (refus neutre).
create trigger exercise_curriculum_points_without_off_programme
	before insert or update on public.exercise_curriculum_points
	for each row execute function public.exercise_curriculum_points_refuse_off_programme();

create function public.exercises_off_programme_guard()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $fn$
begin
	if coalesce(auth.role(), '') in ('anon', 'authenticated') and not public.is_teacher_or_admin() then
		raise exception 'Not allowed' using errcode = 'insufficient_privilege';
	end if;
	perform pg_advisory_xact_lock(hashtextextended('exercise_curriculum_points:' || new.id::text, 0));
	if exists (select 1 from public.exercise_curriculum_points p where p.exercise_id = new.id) then
		raise exception 'exercise has curriculum points: remove them before off programme' using errcode = 'check_violation';
	end if;
	return new;
end $fn$;

create trigger exercises_off_programme_without_points
	before update of off_programme on public.exercises
	for each row
	when (new.off_programme and not old.off_programme)
	execute function public.exercises_off_programme_guard();

alter function public.exercise_curriculum_points_refuse_off_programme() owner to postgres;
revoke execute on function public.exercise_curriculum_points_refuse_off_programme() from public, anon, authenticated;
alter function public.exercises_off_programme_guard() owner to postgres;
revoke execute on function public.exercises_off_programme_guard() from public, anon, authenticated;

-- ============================================================================
-- 4. Niveau calculé (vue de 20261222171436, plus la case)
-- ============================================================================

create or replace view public.exercise_levels
with (security_invoker = true)
as
select
	e.id as exercise_id,
	lv.basis,
	lv.computed_grades,
	lv.unlinked_node_ids,
	e.extra_grades,
	e.off_programme
from public.exercises e
cross join lateral (
	with recursive
		grade_list (grade, rank) as (
			select t.g, t.r
			from unnest(array[
				'CP', 'CE1', 'CE2', 'CM1', 'CM2', '6', '5', '4', '3',
				'2', '1_GEN', '1_SPE', '1_TECHNO', 'T_GEN', 'T_SPE', 'T_COMP', 'T_EXP', 'T_TECHNO'
			]) with ordinality as t (g, r)
		),
		seen (grade, seen_grade) as (
			select grade, grade from grade_list
			union
			select s.grade, gp.previous_grade
			from seen s
			join public.grade_predecessors gp on gp.grade = s.seen_grade
		),
		subtree (root_id, node_id) as (
			select ec.node_id, ec.node_id
			from public.exercise_classifications ec
			-- Hors programme : ni nœud ni point, donc ni niveau calculé ni nœud signalé
			where ec.exercise_id = e.id and not e.off_programme
			union
			select st.root_id, c.id
			from subtree st
			join public.classification_nodes c on c.parent_id = st.node_id
		),
		point_items (item_id, grade) as (
			select ecp.point_id, cp.grade
			from public.exercise_curriculum_points ecp
			join public.curriculum_points cp on cp.id = ecp.point_id
			where ecp.exercise_id = e.id and not e.off_programme and cp.grade is not null and cp.archived_at is null
		),
		node_items (item_id, grade) as (
			select st.root_id, cp.grade
			from subtree st
			left join public.curriculum_points cp
				on cp.node_id = st.node_id and cp.grade is not null and cp.archived_at is null
			where not exists (select 1 from point_items)
		),
		possible (grade) as (
			-- Points : un programme parallèle ne gêne pas ; un point d'une année d'après, si.
			select distinct i.grade
			from point_items i
			where not exists (
				select 1
				from point_items later
				join seen s on s.grade = later.grade and s.seen_grade = i.grade
				where later.grade <> i.grade
			)
			union
			-- Nœuds : chacun doit avoir un point déjà vu (règle inchangée).
			select s.grade
			from node_items i
			join seen s on s.seen_grade = i.grade
			group by s.grade
			having count(distinct i.item_id) = (select count(distinct item_id) from node_items)
		)
	select
		case
			when exists (select 1 from point_items) then 'points'
			when exists (select 1 from subtree) then 'nodes'
		end as basis,
		coalesce((
			select array_agg(p.grade order by gl.rank)
			from possible p
			join grade_list gl on gl.grade = p.grade
			where not exists (
				select 1 from possible q
				join seen s on s.grade = p.grade and s.seen_grade = q.grade
				where q.grade <> p.grade
			)
		), '{}') as computed_grades,
		coalesce((
			select array_agg(u.item_id order by u.item_id)
			from (select item_id from node_items group by item_id having bool_and(grade is null)) u
		), '{}') as unlinked_node_ids
) lv;

comment on view public.exercise_levels is
	'Niveau calculé de chaque exercice lisible (ADR 0058) : basis = points | nodes | null ; computed_grades = niveaux possibles les plus tôt, plusieurs si les programmes sont parallèles (vide : sans niveau) ; unlinked_node_ids = nœuds sans aucun point ; extra_grades = « possible aussi en… » ; off_programme = hors programme, sans niveau calculé ni nœud signalé.';

-- ============================================================================
-- 5. Recherche filtrée (fonction de 20261222150345, une ligne de plus dans `lv`)
-- ============================================================================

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
			-- Niveau affiché (comme les badges) : calculé, à défaut coché, plus l'exception
			cross join lateral (
				select case when p_level is null then null::text[] else (
					select
						case
							-- Hors programme : seulement les niveaux choisis à la main (ci-dessous)
							when e.off_programme then '{}'::text[]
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

-- ============================================================================
-- 6. Tag « grand classique »
-- ============================================================================

insert into public.tags (name)
select 'grand classique'
where not exists (
	select 1 from public.tags t where t.slug = public.tag_slug('grand classique')
);

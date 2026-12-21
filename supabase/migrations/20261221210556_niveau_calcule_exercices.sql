-- ============================================================================
-- Niveau calculé des exercices (ADR 0058, chantier annales-bac, PR 4)
-- ============================================================================
--
-- Le niveau d'un exercice n'est plus coché à la main : il se CALCULE à la
-- lecture, jamais stocké (vue `exercise_levels`).
--
--   Les points archivés (sortis du programme) ne comptent pas.
--
--   Règle : un niveau G est possible si chaque point du programme de
--   l'exercice est vu au plus tard en G (G lui-même ou un niveau qui le
--   précède dans `grade_predecessors`). Repli, sans point : la même règle sur
--   ses nœuds, un nœud comptant les points de toute sa descendance (le plus
--   bas suffit). Niveau calculé = les niveaux possibles les plus tôt, en
--   liste (« 1re spé · 1re techno »). Un nœud sans aucun point est signalé
--   (« hors programme ou pas encore relié ») ; liste vide sans nœud signalé
--   = « aucun niveau commun ».
--
--   exercises.extra_grades     l'exception à la main « possible aussi en… » ;
--   grade_predecessors         + expertes après la Tle spé (décision de David,
--                              2026-12-21 : `grades.ts` corrigé de même) ;
--                              la ligne expertes ← 1re spé reste.
--   exercise_levels            la vue (security_invoker : les droits du
--                              lecteur s'appliquent à chaque table lue).
--
-- QUESTION D'ACCÈS (validée par David le 2026-12-21) — qui pourra lire quoi,
-- qu'il ne pouvait pas lire avant ?
--   - les points du programme d'un exercice (`exercise_curriculum_points`) se
--     lisent dès qu'on lit l'exercice : élève à qui il est donné, visiteur
--     d'un exercice public — comme ses nœuds (policy calquée sur « Read
--     classifications of readable exercises »). Ce sont des liens vers les
--     points des programmes officiels, déjà lisibles par tous ; aucune donnée
--     d'élève ;
--   - le niveau calculé et « possible aussi en… » : mêmes lecteurs que
--     l'exercice ;
--   - écriture inchangée : les points d'un exercice, prof et admin ;
--     `extra_grades`, sous les policies actuelles de `exercises`.
--
-- Additive : une colonne à défaut vide, une ligne de parcours, une policy de
-- lecture, une vue. Aucune ligne existante modifiée.
--
-- Mesure (base locale, 459 exercices) : 0,4 ms pour un exercice, 36 ms pour
-- tous.
--
-- ROLLBACK :
--   drop view if exists public.exercise_levels;
--   drop policy if exists "Read curriculum points of readable exercises"
--     on public.exercise_curriculum_points;
--   revoke select on public.exercise_curriculum_points from anon;
--   delete from public.grade_predecessors where grade = 'T_EXP' and previous_grade = 'T_SPE';
--   alter table public.exercises drop column if exists extra_grades;
-- ============================================================================

-- ============================================================================
-- 1. « Possible aussi en… »
-- ============================================================================

alter table public.exercises
	add column extra_grades text[] not null default '{}',
	add constraint exercises_extra_grades_valid check (
		extra_grades <@ array[
			'CP', 'CE1', 'CE2', 'CM1', 'CM2', '6', '5', '4', '3',
			'2', '1_GEN', '1_SPE', '1_TECHNO', 'T_GEN', 'T_SPE', 'T_COMP', 'T_EXP', 'T_TECHNO'
		]::text[]
		and cardinality(extra_grades) <= 18
	);

comment on column public.exercises.extra_grades is
	'Exception à la main « possible aussi en… » (ADR 0058) : niveaux ajoutés au niveau calculé (vue exercise_levels).';

-- ============================================================================
-- 2. Parcours : les expertes suivent la Tle spé
-- ============================================================================

insert into public.grade_predecessors (grade, previous_grade)
values ('T_EXP', 'T_SPE')
on conflict do nothing;

-- ============================================================================
-- 3. Lecture des points d'un exercice lisible
-- ============================================================================

grant select on public.exercise_curriculum_points to anon;

create policy "Read curriculum points of readable exercises"
	on public.exercise_curriculum_points
	for select
	to anon, authenticated
	using (
		exists (
			select 1 from public.exercises e
			where e.id = exercise_curriculum_points.exercise_id
		)
	);

-- ============================================================================
-- 4. La vue du niveau calculé
-- ============================================================================

create view public.exercise_levels
with (security_invoker = true)
as
select
	e.id as exercise_id,
	lv.basis,
	lv.computed_grades,
	lv.unlinked_node_ids,
	e.extra_grades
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
			where ec.exercise_id = e.id
			union
			select st.root_id, c.id
			from subtree st
			join public.classification_nodes c on c.parent_id = st.node_id
		),
		point_items (item_id, grade) as (
			select ecp.point_id, cp.grade
			from public.exercise_curriculum_points ecp
			join public.curriculum_points cp on cp.id = ecp.point_id
			where ecp.exercise_id = e.id and cp.grade is not null and cp.archived_at is null
		),
		node_items (item_id, grade) as (
			select st.root_id, cp.grade
			from subtree st
			left join public.curriculum_points cp
				on cp.node_id = st.node_id and cp.grade is not null and cp.archived_at is null
			where not exists (select 1 from point_items)
		),
		items (item_id, grade) as (
			select item_id, grade from point_items
			union all
			select item_id, grade from node_items
		),
		possible (grade) as (
			select s.grade
			from items i
			join seen s on s.seen_grade = i.grade
			group by s.grade
			having count(distinct i.item_id) = (select count(distinct item_id) from items)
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
	'Niveau calculé de chaque exercice lisible (ADR 0058) : basis = points | nodes | null ; computed_grades = niveaux possibles les plus tôt (vide : sans niveau) ; unlinked_node_ids = nœuds sans aucun point ; extra_grades = « possible aussi en… ».';

revoke all on public.exercise_levels from public, anon, authenticated;
grant select on public.exercise_levels to anon, authenticated, service_role;

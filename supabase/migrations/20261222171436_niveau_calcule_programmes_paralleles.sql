-- ============================================================================
-- Niveau calculé : points de programmes parallèles (ADR 0058 point 4, annales-bac, PR 7)
-- ============================================================================
--
-- Un exercice porte les points de TOUS les programmes qui le couvrent en entier
-- (convexité : un point de Tle spé et son jumeau de Tle complémentaires). La vue
-- `exercise_levels` demandait qu'un même élève ait vu tous les points : deux
-- programmes parallèles ne donnaient aucun niveau.
--
--   Règle (décision de David, 2026-12-22) : un niveau G est possible si l'exercice
--   a un point de G et aucun point d'un niveau qui vient APRÈS G dans
--   `grade_predecessors`. Tle spé + Tle comp → les deux ; 1re spé + Tle spé →
--   Tle spé. Repli sur les nœuds, points archivés, `extra_grades` : inchangés.
--
-- QUESTION D'ACCÈS — qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
--   Personne ne lit rien de plus : mêmes colonnes, mêmes tables, vue toujours en
--   `security_invoker`, droits inchangés (`create or replace` les garde).
--
-- Additive : la définition d'une vue ; aucune ligne modifiée. En prod, aucun exercice
-- n'a encore de point du programme (2026-12-22) : aucun niveau affiché ne change.
--
-- ROLLBACK : rejouer le `create view public.exercise_levels` de la migration
--   20261221210556 en `create or replace view`, AVEC sa clause
--   `with (security_invoker = true)` : sans elle, l'option est remise à zéro et la
--   vue contourne la RLS.
-- ============================================================================

create or replace view public.exercise_levels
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
	'Niveau calculé de chaque exercice lisible (ADR 0058) : basis = points | nodes | null ; computed_grades = niveaux possibles les plus tôt, plusieurs si les programmes sont parallèles (vide : sans niveau) ; unlinked_node_ids = nœuds sans aucun point ; extra_grades = « possible aussi en… ».';

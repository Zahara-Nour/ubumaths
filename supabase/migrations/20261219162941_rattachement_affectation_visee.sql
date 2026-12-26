-- L223 : un marquage d'exercice ne se rattache qu'à une affectation qui vise son élève.
--
-- Avant : les policies d'écriture de `exercise_completions` ne contrôlaient que `student_id`
-- (et l'accès à l'exercice). Un élève pouvait, par PostgREST, écrire n'importe quel
-- `assignment_id` sur sa ligne et gonfler le compte « X élèves ont terminé » d'une affectation
-- (publique surtout, comptée par `assignment_id` dans `get_assignment_completion_stats`).
-- Décision de David (2026-12-19) : la base refuse une affectation d'un autre exercice, ou qui
-- ne vise pas l'élève (lui, une de ses classes, ou publique). Contrôle seulement quand le
-- rattachement, l'exercice ou l'élève de la ligne CHANGE : une affectation désactivée plus tard ne bloque pas les vues suivantes.
--
-- Question d'accès (miroir) : personne ne lit rien de nouveau ; un élève ne pourra plus ÉCRIRE
-- un rattachement à une affectation qui ne le vise pas. L'appli n'en écrit jamais (le serveur
-- choisit l'affectation, `pickStudentAssignment`). Rattachements déjà en base : inchangés.
--
-- SECURITY DEFINER : le contrôle lit `exercise_assignments` et `class_members` au-delà de ce
-- que la RLS montre à l'élève (affectation d'une autre classe : il doit pouvoir être refusé
-- sans la voir). Fonction de déclencheur, non appelable en RPC.
--
-- Message d'erreur sans accent : PostgREST rend un 500 sans code sur un message accentué.
--
-- Additive. Rollback :
--   drop trigger if exists exercise_completions_assignment_targets_student on public.exercise_completions;
--   drop function if exists public.check_completion_assignment_targets_student();

create or replace function public.check_completion_assignment_targets_student()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
begin
	if new.assignment_id is null then
		return new;
	end if;
	-- La ligne garde le même rattachement, le même exercice et le même élève : rien à revoir.
	-- (Changer l'exercice seul en gardant l'affectation est contrôlé aussi, audit de L223.)
	if tg_op = 'UPDATE'
		and new.assignment_id is not distinct from old.assignment_id
		and new.exercise_id is not distinct from old.exercise_id
		and new.student_id is not distinct from old.student_id then
		return new;
	end if;

	if not exists (
		select 1
		from exercise_assignments ea
		where ea.id = new.assignment_id
		and ea.exercise_id = new.exercise_id
		and (
			ea.assigned_to_type = 'public'
			or ea.student_id = new.student_id
			or ea.class_id in (
				select cm.class_id from class_members cm where cm.student_id = new.student_id
			)
		)
	) then
		raise exception 'assignment does not target this student for this exercise'
			using errcode = '23514';
	end if;

	return new;
end;
$$;

revoke all on function public.check_completion_assignment_targets_student() from public, anon, authenticated;

comment on function public.check_completion_assignment_targets_student() is
	'L223 : exercise_completions.assignment_id doit viser l''élève de la ligne (lui, une de ses classes, ou publique) pour le même exercice. Contrôlé quand le rattachement change.';

drop trigger if exists exercise_completions_assignment_targets_student on public.exercise_completions;
create trigger exercise_completions_assignment_targets_student
	before insert or update of assignment_id, exercise_id, student_id on public.exercise_completions
	for each row
	execute function public.check_completion_assignment_targets_student();

-- Versions d'une fiche : les affectations (ADR 0050, PR 1c)
-- ========================================================
--
-- Chantier versions-fiches, PR 1c. Une affectation désigne une version de sa fiche depuis la 1a ;
-- cette migration tient les règles du changement de version, quel que soit le chemin d'écriture
-- (route ou PostgREST direct).
--
-- 1. Une affectation ne désigne qu'une version PRÊTE de sa fiche (A4, Q1), à la création comme
--    au changement de version (VF006). Une version en préparation ne se distribue pas.
-- 2. Changement de version d'une affectation (A7, D2) : les réglages « correction visible »
--    (`worksheet_assignment_exercise_settings`) suivent la ligne de même référence fixe
--    (`line_id`) dans la nouvelle version ; celui d'un exercice absent de la nouvelle version est
--    effacé (Q14 : l'élève ne voit plus l'exercice ; revenu, il reprend le réglage par défaut).
--    Les signalements restent sur la ligne de l'ancienne version (A10, Q2) : rien à faire ici.
-- 3. La référence fixe (`line_id`) et la version (`worksheet_version_id`) d'une ligne ou d'une
--    section ne changent plus après sa création (VF007) : la copie de l'élève est calculée sur la
--    référence (A12), et une ligne déplacée d'une version à l'autre changerait une version
--    distribuée.
--
-- Déclencheurs aux droits de l'appelant (invoker) : seuls l'auteur de l'affectation et l'admin la
-- modifient (RLS), et ce sont eux qui gèrent ses réglages ; la garde 1 lit la version, que
-- l'appelant (auteur de la fiche ou admin) lit déjà. Une version illisible est refusée.
--
-- Question d'accès (« qui pourra lire quoi, qu'il ne pouvait pas lire avant ? »), tranchée par
-- David le 2026-12-04 : PERSONNE. Un élève passé de la v1 à la v2 lit les lignes de la v2 au lieu
-- de celles de la v1 (fonction d'accès de la 1a, inchangée). En miroir, personne ne perd de
-- lecture ; l'auteur perd trois écritures directes qu'aucun écran ne faisait : affecter une
-- version en préparation, réécrire `line_id`, déplacer une ligne ou une section de version.
--
-- Additive (fonctions et déclencheurs seulement ; aucune donnée touchée). Les données en place
-- tiennent déjà les règles : toute affectation désigne une version prête (VF004 empêche une
-- version utilisée de repasser en préparation, et la 1b n'a créé d'affectation que sur une
-- version prête).
--
-- Rollback : retire déclencheurs et fonctions. Joué par
-- tests/integration/versions-fiche-affectations.test.ts.
--
-- ROLLBACK:BEGIN
-- drop trigger worksheet_assignments_guard_version on public.worksheet_assignments;
-- drop trigger worksheet_assignments_move_settings on public.worksheet_assignments;
-- drop trigger worksheet_exercises_fixed_reference on public.worksheet_exercises;
-- drop trigger worksheet_sections_fixed_reference on public.worksheet_sections;
-- drop function public.worksheet_assignment_guard_version();
-- drop function public.worksheet_assignment_move_settings();
-- drop function public.worksheet_line_fixed_reference();
-- ROLLBACK:END

-- ============================================================================
-- 1. UNE AFFECTATION DÉSIGNE UNE VERSION PRÊTE
-- ============================================================================

create function public.worksheet_assignment_guard_version()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	-- À l'insertion, `worksheet_assignments_default_version` (ordre alphabétique : avant celle-ci)
	-- a déjà mis la dernière version prête quand aucune n'était donnée
	if tg_op = 'UPDATE' and new.worksheet_version_id is not distinct from old.worksheet_version_id then
		return new;
	end if;
	if not exists (
		select 1 from public.worksheet_versions v
		where v.id = new.worksheet_version_id
			and v.worksheet_id = new.worksheet_id
			and v.status = 'ready'
	) then
		raise exception 'assignment version must be ready' using errcode = 'VF006';
	end if;
	return new;
end;
$$;

comment on function public.worksheet_assignment_guard_version() is
	'Une affectation ne designe qu''une version prete de sa fiche (ADR 0050, Q1). Refus VF006.';

create trigger worksheet_assignments_guard_version
	before insert or update of worksheet_version_id, worksheet_id on public.worksheet_assignments
	for each row execute function public.worksheet_assignment_guard_version();

-- ============================================================================
-- 2. LES RÉGLAGES DE CORRECTION SUIVENT LA RÉFÉRENCE FIXE
-- ============================================================================

create function public.worksheet_assignment_move_settings()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	-- Q14 : l'exercice n'existe pas dans la nouvelle version, son réglage est effacé
	delete from public.worksheet_assignment_exercise_settings s
	using public.worksheet_exercises ancienne
	where s.assignment_id = new.id
		and ancienne.id = s.worksheet_exercise_id
		and ancienne.worksheet_version_id <> new.worksheet_version_id
		and not exists (
			select 1 from public.worksheet_exercises nouvelle
			where nouvelle.worksheet_version_id = new.worksheet_version_id
				and nouvelle.line_id = ancienne.line_id
		);
	-- Les autres passent sur la ligne de même référence fixe
	update public.worksheet_assignment_exercise_settings s
	set worksheet_exercise_id = nouvelle.id, updated_at = now()
	from public.worksheet_exercises ancienne, public.worksheet_exercises nouvelle
	where s.assignment_id = new.id
		and ancienne.id = s.worksheet_exercise_id
		and ancienne.worksheet_version_id <> new.worksheet_version_id
		and nouvelle.worksheet_version_id = new.worksheet_version_id
		and nouvelle.line_id = ancienne.line_id;
	return null;
end;
$$;

comment on function public.worksheet_assignment_move_settings() is
	'Changement de version d''une affectation : reglages de correction deplaces vers la ligne de meme line_id, effaces si elle n''existe pas (ADR 0050, Q14).';

create trigger worksheet_assignments_move_settings
	after update of worksheet_version_id on public.worksheet_assignments
	for each row
	when (old.worksheet_version_id is distinct from new.worksheet_version_id)
	execute function public.worksheet_assignment_move_settings();

-- ============================================================================
-- 3. RÉFÉRENCE FIXE ET VERSION D'UNE LIGNE OU D'UNE SECTION
-- ============================================================================

create function public.worksheet_line_fixed_reference()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	if new.line_id is distinct from old.line_id
		or new.worksheet_version_id is distinct from old.worksheet_version_id then
		raise exception 'line reference and version are fixed' using errcode = 'VF007';
	end if;
	return new;
end;
$$;

comment on function public.worksheet_line_fixed_reference() is
	'La reference fixe et la version d''une ligne ou d''une section ne changent pas (ADR 0050). Refus VF007.';

create trigger worksheet_exercises_fixed_reference
	before update of line_id, worksheet_version_id on public.worksheet_exercises
	for each row execute function public.worksheet_line_fixed_reference();

create trigger worksheet_sections_fixed_reference
	before update of line_id, worksheet_version_id on public.worksheet_sections
	for each row execute function public.worksheet_line_fixed_reference();

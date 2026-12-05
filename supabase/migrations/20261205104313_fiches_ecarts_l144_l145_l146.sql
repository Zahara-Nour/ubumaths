-- Fiches : exercice cité par une version prête, réglages de l'ancien membre, affectation d'une
-- fiche d'autrui (lot d'écarts fiches-2, PR 2 : L144, L145, L146)
-- ===========================================================================================
--
-- Phase 0 tranchée par David le 2026-12-05 (« je te suis »).
--
-- L144. Un auteur qui supprimait un exercice cité par une version prête d'une fiche publiée le
-- faisait disparaître des copies de ses élèves (cascade `worksheet_exercises_exercise_id_fkey`),
-- signalements de ces copies compris ; VF012 laisse passer cette cascade. Désormais la base
-- refuse la suppression (VF014) ; le détail de l'erreur porte les identifiants des fiches de
-- l'auteur de l'exercice, que la route nomme. Même règle que VF012 : fiche au brouillon ou
-- version en préparation, la suppression passe (et sa cascade) ; le service et les migrations (suppression de compte par
-- `delete_user_account` et `auth.admin.deleteUser`, scripts de contenu) ne sont pas gardés.
--
-- L145. La policy élève des réglages « correction visible » passait par `can_access_assignment`,
-- fermée à l'ancien membre : une correction masquée par le prof lui réapparaissait. Elle passe par
-- `can_read_assignment` (= `can_access_assignment` ou `had_class_access_to_assignment`), le même
-- prédicat que sa lecture de l'affectation.
--
-- L146. La policy INSERT « Teachers can create assignments » ne vérifiait pas que la fiche est à
-- l'appelant. Désormais : la fiche est à l'appelant, ou l'appelant est admin. (Aujourd'hui la garde
-- de version VF006 refusait déjà ce cas, par accident : le prof ne lit pas la version d'une fiche
-- qui n'est pas à lui. La policy le dit explicitement.)
--
-- Accès (question posée à David en phase 0) :
-- - qui pourra lire ce qu'il ne pouvait pas ? L'ancien membre lit les réglages de correction des
--   affectations qu'il relit déjà, rien d'autre (L145) ;
-- - qui ne pourra plus faire ce qu'il faisait ? Un prof ne crée plus d'affectation sur une fiche
--   qui n'est pas à lui (L146) ; un auteur ne supprime plus un exercice cité par une version prête
--   d'une fiche publiée (L144).
--
-- Additive (deux policies remplacées, une fonction et un déclencheur ajoutés ; aucune donnée
-- touchée).
--
-- Tests : tests/integration/fiches-exercice-cite-et-affectations.test.ts (rollback ci-dessous
-- joué, preuve rouge sans la migration).
--
-- ROLLBACK:BEGIN
-- drop trigger exercises_guard_cited_by_ready_version on public.exercises;
-- drop function public.exercises_cited_by_ready_version_guard();
-- drop policy "Students can view exercise settings for their assignments"
-- 	on public.worksheet_assignment_exercise_settings;
-- create policy "Students can view exercise settings for their assignments"
-- 	on public.worksheet_assignment_exercise_settings
-- 	for select
-- 	to authenticated
-- 	using (public.can_access_assignment(assignment_id));
-- drop policy "Teachers can create assignments" on public.worksheet_assignments;
-- create policy "Teachers can create assignments"
-- 	on public.worksheet_assignments
-- 	for insert
-- 	to authenticated
-- 	with check (
-- 		exists (
-- 			select 1 from public.profiles
-- 			where profiles.id = auth.uid()
-- 				and profiles.role = any (array['teacher'::public.user_role, 'admin'::public.user_role])
-- 		)
-- 		and created_by = auth.uid()
-- 	);
-- ROLLBACK:END

-- ============================================================================
-- 1. L144 : UN EXERCICE CITÉ PAR UNE VERSION PRÊTE NE SE SUPPRIME PAS (VF014)
-- ============================================================================

-- BEFORE DELETE : passe avant la cascade vers `worksheet_exercises`. SECURITY DEFINER : une fiche
-- que la RLS cache à l'appelant (fiche d'un autre compte citant l'exercice) compte aussi ; la
-- fonction ne rend que les identifiants des fiches de l'auteur de l'exercice et ne s'appelle pas
-- hors d'un déclencheur.
create function public.exercises_cited_by_ready_version_guard()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
	v_citing integer;
	v_worksheets text;
begin
	-- Le service et les migrations ne sont pas gardés (suppression de compte, scripts), comme VF012
	if coalesce(auth.role(), '') not in ('anon', 'authenticated') then
		return old;
	end if;
	-- Garde d'appelant : seuls un prof ou un admin suppriment un exercice (RLS)
	if not public.is_teacher_or_admin() then
		raise exception 'exercise deletion refused' using errcode = 'insufficient_privilege';
	end if;
	-- Verrous sur les fiches et les versions qui citent l'exercice, dans l'ordre de VF012 (fiche,
	-- puis version) : une publication ou une version passée « prête » et cette suppression passent
	-- l'une après l'autre ; la seconde voit le statut de la première
	perform 1 from public.worksheets w
	where w.id in (
		select we.worksheet_id from public.worksheet_exercises we where we.exercise_id = old.id
	)
	order by w.id
	for no key update;
	perform 1 from public.worksheet_versions v
	where v.id in (
		select we.worksheet_version_id from public.worksheet_exercises we
		where we.exercise_id = old.id
	)
	order by v.id
	for no key update;
	-- Version prête d'une fiche publiée : ni fiche au brouillon, ni version en préparation (même
	-- règle que `worksheet_version_editable`, lue ici sans la RLS de l'appelant). Refus pour toute
	-- fiche ; le détail ne nomme que les fiches de l'auteur de l'exercice (le prof ne lit pas
	-- celles d'un autre compte)
	select
		count(*),
		string_agg(distinct w.id::text, ',') filter (where w.created_by = old.created_by)
	into v_citing, v_worksheets
	from public.worksheet_exercises we
	join public.worksheet_versions v on v.id = we.worksheet_version_id
	join public.worksheets w on w.id = we.worksheet_id
	where we.exercise_id = old.id
		and w.status <> 'draft'
		and v.status <> 'preparing';
	if v_citing > 0 then
		-- Message sans accent : PostgREST tronque un message accentué et perd le code
		raise exception 'exercise cited by a ready worksheet version'
			using errcode = 'VF014', detail = coalesce(v_worksheets, '');
	end if;
	return old;
end;
$$;

comment on function public.exercises_cited_by_ready_version_guard() is
	'Exercice cite par une version prete d''une fiche publiee : suppression refusee (L144, VF014), detail = identifiants des fiches de l''auteur.';

revoke execute on function public.exercises_cited_by_ready_version_guard() from public, anon, authenticated;

create trigger exercises_guard_cited_by_ready_version
	before delete on public.exercises
	for each row execute function public.exercises_cited_by_ready_version_guard();

-- ============================================================================
-- 2. L145 : L'ANCIEN MEMBRE LIT LES RÉGLAGES DES AFFECTATIONS QU'IL RELIT
-- ============================================================================

drop policy "Students can view exercise settings for their assignments"
	on public.worksheet_assignment_exercise_settings;
create policy "Students can view exercise settings for their assignments"
	on public.worksheet_assignment_exercise_settings
	for select
	to authenticated
	using (public.can_read_assignment(assignment_id));

-- ============================================================================
-- 3. L146 : SEULS L'AUTEUR DE LA FICHE ET L'ADMIN L'AFFECTENT
-- ============================================================================

drop policy "Teachers can create assignments" on public.worksheet_assignments;
create policy "Teachers can create assignments"
	on public.worksheet_assignments
	for insert
	to authenticated
	with check (
		exists (
			select 1 from public.profiles
			where profiles.id = auth.uid()
				and profiles.role = any (array['teacher'::public.user_role, 'admin'::public.user_role])
		)
		and created_by = auth.uid()
		and exists (
			select 1 from public.worksheets w
			where w.id = worksheet_id
				and (w.created_by = auth.uid() or public.is_admin())
		)
	);

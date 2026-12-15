-- Versions et déclinaisons d'une fiche : deux correctifs (ADR 0050, avant la PR 2b)
-- ==============================================================================
--
-- Chantier versions-fiches, défauts relevés par les revues de la 1c et de la 2a, corrections
-- validées par David le 2026-12-04.
--
-- 1. F1 — signalement d'une ligne hors de la déclinaison de l'élève. La policy INSERT des
--    signalements ne vérifiait que l'affectation (`can_access_assignment`) : un élève qui connaît
--    l'UUID d'une ligne réservée à une autre déclinaison (ou d'une autre version) y posait un
--    signalement, puis lisait sa position par `get_my_error_reports` (aucun contenu). La policy
--    exige désormais que la ligne soit dans la version ET la déclinaison de l'affectation citée
--    (`student_can_report_worksheet_line`, prédicat SECURITY DEFINER : l'élève ne lit pas les
--    exclusions). Une ligne lisible par une AUTRE de ses affectations ne suffit pas (revues du
--    2026-12-04) : le prof recevrait un signalement rattaché à une affectation qui n'a pas cet
--    exercice.
-- 2. Course « Passer à la v2 » contre « repasser en préparation » (1c, deux onglets du même
--    auteur) : VF006 voyait la v2 prête, VF004 ne voyait pas encore l'affectation, les deux
--    passaient et l'affectation désignait une version en préparation. Les deux gardes prennent le
--    même verrou consultatif de transaction sur la fiche : la seconde attend la fin de la première
--    et voit ce qu'elle a écrit. Verrou consultatif plutôt que de ligne : VF006 tourne avec les
--    droits de l'appelant, et un verrou de ligne sur `worksheets` passerait par sa RLS de
--    modification (une fiche qu'il ne peut pas modifier ne serait pas verrouillée, sans erreur).
--
-- Accès perdu (question en miroir posée à David et validée le 2026-12-04) : un élève ne signale
-- plus un exercice qu'il ne peut pas lire (hors de sa déclinaison, ou d'une autre version de la
-- fiche). Les signalements existants restent intacts (la policy ne vise que les créations).
-- Accès gagné : aucun.
--
-- Additive (une fonction ajoutée, une policy et deux fonctions remplacées ; aucune donnée touchée).
--
-- Tests : tests/integration/versions-fiche-correctifs.test.ts (rollback ci-dessous joué, preuve
-- rouge sans la migration).
--
-- ROLLBACK:BEGIN
-- drop policy "Students can create error reports" on public.worksheet_error_reports;
-- create policy "Students can create error reports" on public.worksheet_error_reports
-- 	for insert to authenticated
-- 	with check (auth.uid() = student_id and public.can_access_assignment(assignment_id));
-- drop function public.student_can_report_worksheet_line(uuid, uuid);
-- create or replace function public.worksheet_version_guard_update()
-- returns trigger
-- language plpgsql
-- security definer
-- set search_path = public, pg_temp
-- as $$
-- begin
-- 	if coalesce(auth.role(), '') in ('anon', 'authenticated') and not public.is_teacher_or_admin() then
-- 		raise exception 'version change refused' using errcode = 'insufficient_privilege';
-- 	end if;
-- 	if new.number <> old.number or new.worksheet_id <> old.worksheet_id then
-- 		raise exception 'version number and worksheet are fixed' using errcode = 'VF005';
-- 	end if;
-- 	if old.status = 'ready' and new.status = 'preparing' and exists (
-- 		select 1 from public.worksheet_assignments wa where wa.worksheet_version_id = old.id
-- 	) then
-- 		raise exception 'version used by an assignment' using errcode = 'VF004';
-- 	end if;
-- 	if old.status = 'ready' and new.status = 'preparing' and exists (
-- 		select 1 from public.worksheet_versions o
-- 		where o.worksheet_id = old.worksheet_id and o.id <> old.id and o.status = 'preparing'
-- 	) then
-- 		raise exception 'another version is preparing' using errcode = 'VF001';
-- 	end if;
-- 	return new;
-- end $$;
-- create or replace function public.worksheet_assignment_guard_version()
-- returns trigger
-- language plpgsql
-- set search_path = public, pg_temp
-- as $$
-- begin
-- 	if tg_op = 'UPDATE' and new.worksheet_version_id is not distinct from old.worksheet_version_id then
-- 		return new;
-- 	end if;
-- 	if not exists (
-- 		select 1 from public.worksheet_versions v
-- 		where v.id = new.worksheet_version_id
-- 			and v.worksheet_id = new.worksheet_id
-- 			and v.status = 'ready'
-- 	) then
-- 		raise exception 'assignment version must be ready' using errcode = 'VF006';
-- 	end if;
-- 	return new;
-- end $$;
-- ROLLBACK:END

-- ============================================================================
-- 1. F1 : UN ÉLÈVE NE SIGNALE QU'UNE LIGNE QU'IL PEUT LIRE
-- ============================================================================

-- Une ligne est signalable par l'élève dans une affectation : l'affectation lui parvient, désigne
-- la version de la ligne, et la déclinaison de l'affectation ne l'exclut pas. Rend un booléen,
-- jamais une donnée ; faux pour tout autre appelant (garde par student_reaches_worksheet_assignment).
create function public.student_can_report_worksheet_line(p_assignment_id uuid, p_line_id uuid)
returns boolean
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select exists (
		select 1
		from worksheet_assignments wa
		join worksheet_exercises we on we.worksheet_version_id = wa.worksheet_version_id
		where wa.id = p_assignment_id
			and we.id = p_line_id
			and not exists (
				select 1 from worksheet_exercise_track_exclusions x
				where x.worksheet_exercise_id = we.id and x.track_id = wa.worksheet_track_id
			)
			and public.student_reaches_worksheet_assignment(wa.id)
	);
$$;

revoke all on function public.student_can_report_worksheet_line(uuid, uuid) from public, anon;
grant execute on function public.student_can_report_worksheet_line(uuid, uuid) to authenticated, service_role;

drop policy "Students can create error reports" on public.worksheet_error_reports;
create policy "Students can create error reports" on public.worksheet_error_reports
	for insert to authenticated
	with check (
		auth.uid() = student_id
		and public.can_access_assignment(assignment_id)
		-- La ligne est dans la version et la déclinaison de CETTE affectation (B10)
		and public.student_can_report_worksheet_line(assignment_id, worksheet_exercise_id)
	);

-- ============================================================================
-- 2. VF004 ET VF006 : UN VERROU COMMUN SUR LA FICHE
-- ============================================================================

create or replace function public.worksheet_version_guard_update()
returns trigger
language plpgsql
-- DEFINER : la garde doit voir TOUTES les affectations et tous les signalements, pas seulement
-- ceux que la RLS montre à l'appelant (un prof ne lit que les affectations qu'il a créées). Elle ne
-- rend aucune donnée, seulement un refus.
security definer
set search_path = public, pg_temp
as $$
begin
	-- Garde d'appelant : seuls un prof ou un admin (ou le service, cascades comprises) arrivent ici
	if coalesce(auth.role(), '') in ('anon', 'authenticated') and not public.is_teacher_or_admin() then
		raise exception 'version change refused' using errcode = 'insufficient_privilege';
	end if;
	if new.number <> old.number or new.worksheet_id <> old.worksheet_id then
		raise exception 'version number and worksheet are fixed' using errcode = 'VF005';
	end if;
	if old.status = 'ready' and new.status = 'preparing' then
		-- Verrou sur la fiche (même clé que VF006) : une affectation passée à cette version en même
		-- temps est attendue, puis vue par le contrôle qui suit
		perform pg_advisory_xact_lock(hashtext('worksheet_version_status:' || old.worksheet_id::text));
		-- Q11 : une version prête redevient « en préparation » si aucune affectation ne l'utilise
		if exists (
			select 1 from public.worksheet_assignments wa where wa.worksheet_version_id = old.id
		) then
			raise exception 'version used by an assignment' using errcode = 'VF004';
		end if;
		-- Q10 : une seule version en préparation à la fois, retour en préparation compris
		if exists (
			select 1 from public.worksheet_versions o
			where o.worksheet_id = old.worksheet_id and o.id <> old.id and o.status = 'preparing'
		) then
			raise exception 'another version is preparing' using errcode = 'VF001';
		end if;
	end if;
	return new;
end;
$$;

create or replace function public.worksheet_assignment_guard_version()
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
	-- Verrou sur la fiche (même clé que VF004) : une version repassée en préparation en même temps
	-- est attendue, puis vue par le contrôle qui suit
	perform pg_advisory_xact_lock(hashtext('worksheet_version_status:' || new.worksheet_id::text));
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

-- Versions d'une fiche : l'ancien membre garde sa version (ADR 0050, point 3, Q30, PR 2c-1)
-- =========================================================================================
--
-- Chantier versions-fiches. Léa est partie de la 2de 3 quand l'affectation était en v1 ; le prof
-- la passe ensuite en v2 (D2), ou sur une autre déclinaison (B13). Jusqu'ici, un ancien membre
-- (`had_class_access_to_assignment`) relisait la version et la déclinaison ACTUELLES de
-- l'affectation. Point 3 et Q30 (validés par David le 2026-12-04) : il relit celles du jour de son
-- départ ; départ de date inconnue (adhésions archivées avant le 2026-09-13), les premières.
--
-- Rien ne gardait la version qu'avait une affectation à une date donnée :
-- `worksheet_assignment_history` la garde, écrite par un déclencheur (création, changement de
-- version ou de déclinaison) ; reprise : la version et la déclinaison actuelles de chaque
-- affectation, « depuis toujours ».
--
-- `student_assignment_view` dit ce qu'un élève lit d'une affectation (au plus une ligne) : élève
-- de la classe ou nommé, les actuelles ; ancien membre, celles de son départ. Les prédicats et
-- fonctions de l'élève passent par elle (version, lignes, sections, signalement, numéros) ;
-- `student_assignment_views` la rend aux routes de l'élève.
--
-- Accès (validé par David le 2026-12-04) : qui ne pourra plus lire ce qu'il lisait ? L'ancien
-- membre ne lit plus la version ni la déclinaison d'une affectation changées après son départ.
-- Qui pourra lire ce qu'il ne pouvait pas ? Ce même ancien membre relit celles de son départ, qu'il
-- lisait quand il était dans la classe. Personne d'autre ; l'historique n'est lu par personne
-- (ni prof ni élève : aucune policy).
--
-- Additive (une table, un déclencheur, trois fonctions ; six fonctions réécrites, le rollback
-- remet leur corps d'avant). Données touchées : une ligne d'historique par affectation.
--
-- Tests : tests/integration/versions-fiche-ancien-membre.test.ts (rollback ci-dessous joué, preuve
-- rouge sans la migration).
--
-- ROLLBACK:BEGIN
-- -- Les lectures reviennent à la version et à la déclinaison ACTUELLES de l'affectation
-- create or replace function public.had_class_access_to_assignment(p_assignment_id uuid)
-- returns boolean
-- language sql
-- stable
-- security definer
-- set search_path to 'public', 'pg_temp'
-- as $$
-- 	select exists (
-- 		select 1
-- 		from worksheet_assignment_classes wac
-- 		join class_members cm on cm.class_id = wac.class_id
-- 		join classes c on c.id = wac.class_id
-- 		join school_years sy on sy.id = c.school_year_id
-- 		join worksheet_assignments wa on wa.id = wac.assignment_id
-- 		where wac.assignment_id = p_assignment_id
-- 			and cm.student_id = auth.uid()
-- 			-- Ancien membre : l'adhésion est archivée, OU la classe est fermée.
-- 			-- Les deux disent la même chose — cet élève n'est plus en cours
-- 			-- d'année dans cette classe — et une clôture peut n'en produire
-- 			-- qu'une seule des deux.
-- 			and (cm.status = 'archived' or not c.is_active)
-- 			-- Distribuée pendant l'année de la classe…
-- 			and coalesce(wa.available_from, wa.assigned_at, wa.created_at)::date
-- 				between sy.start_date and sy.end_date
-- 			-- …et après l'arrivée de l'élève dans cette classe.
-- 			and coalesce(wa.available_from, wa.assigned_at, wa.created_at) >= cm.joined_at
-- 			-- …et pas après son départ.
-- 			--
-- 			-- `left_at is null` = départ inconnu (adhésion archivée avant cette
-- 			-- migration) : on conserve alors le comportement d'avant plutôt que
-- 			-- de retirer rétroactivement un accès qu'on ne sait pas dater.
-- 			and (
-- 				cm.left_at is null
-- 				or coalesce(wa.available_from, wa.assigned_at, wa.created_at) <= cm.left_at
-- 			)
-- 			-- …et la relecture s'éteint douze mois après la fin de l'année.
-- 			and sy.end_date >= (current_date - interval '12 months')
-- 	);
-- $$;
-- create or replace function public.student_has_worksheet_version_access(p_version_id uuid)
-- returns boolean
-- language sql
-- stable
-- security definer
-- set search_path = public, pg_temp
-- as $$
-- 	select exists (
-- 		select 1
-- 		from worksheet_assignments wa
-- 		where wa.worksheet_version_id = p_version_id
-- 			and wa.status = 'active'
-- 			and (wa.available_from is null or wa.available_from <= now())
-- 			and (
-- 				exists (
-- 					select 1
-- 					from worksheet_assignment_classes wac
-- 					join class_members cm on cm.class_id = wac.class_id
-- 					join classes c on c.id = wac.class_id
-- 					where wac.assignment_id = wa.id
-- 						and cm.student_id = auth.uid()
-- 						and cm.status = 'active'
-- 						and c.is_active
-- 				)
-- 				or exists (
-- 					select 1
-- 					from worksheet_assignment_students was
-- 					where was.assignment_id = wa.id
-- 						and was.student_id = auth.uid()
-- 				)
-- 				-- Lecture seule rétroactive de l'ancien membre, comme pour la fiche
-- 				or public.had_class_access_to_assignment(wa.id)
-- 			)
-- 	);
-- $$;
-- create or replace function public.student_has_worksheet_line_access(p_line_id uuid)
-- returns boolean
-- language sql
-- stable
-- security definer
-- set search_path = public, pg_temp
-- as $$
-- 	select exists (
-- 		select 1
-- 		from worksheet_exercises we
-- 		join worksheet_assignments wa on wa.worksheet_version_id = we.worksheet_version_id
-- 		where we.id = p_line_id
-- 			and not exists (
-- 				select 1 from worksheet_exercise_track_exclusions x
-- 				where x.worksheet_exercise_id = we.id and x.track_id = wa.worksheet_track_id
-- 			)
-- 			and public.student_reaches_worksheet_assignment(wa.id)
-- 	);
-- $$;
-- create or replace function public.student_has_worksheet_section_access(p_section_id uuid)
-- returns boolean
-- language sql
-- stable
-- security definer
-- set search_path = public, pg_temp
-- as $$
-- 	select exists (
-- 		select 1
-- 		from worksheet_sections s
-- 		join worksheet_assignments wa on wa.worksheet_version_id = s.worksheet_version_id
-- 		where s.id = p_section_id
-- 			and (
-- 				not exists (select 1 from worksheet_exercises we where we.section_id = s.id)
-- 				or exists (
-- 					select 1 from worksheet_exercises we
-- 					where we.section_id = s.id
-- 						and not exists (
-- 							select 1 from worksheet_exercise_track_exclusions x
-- 							where x.worksheet_exercise_id = we.id and x.track_id = wa.worksheet_track_id
-- 						)
-- 				)
-- 			)
-- 			and public.student_reaches_worksheet_assignment(wa.id)
-- 	);
-- $$;
-- create or replace function public.student_can_report_worksheet_line(p_assignment_id uuid, p_line_id uuid)
-- returns boolean
-- language sql
-- stable
-- security definer
-- set search_path = public, pg_temp
-- as $$
-- 	select exists (
-- 		select 1
-- 		from worksheet_assignments wa
-- 		join worksheet_exercises we on we.worksheet_version_id = wa.worksheet_version_id
-- 		where wa.id = p_assignment_id
-- 			and we.id = p_line_id
-- 			and not exists (
-- 				select 1 from worksheet_exercise_track_exclusions x
-- 				where x.worksheet_exercise_id = we.id and x.track_id = wa.worksheet_track_id
-- 			)
-- 			and public.student_reaches_worksheet_assignment(wa.id)
-- 	);
-- $$;
-- create or replace function public.student_worksheet_line_labels(p_assignment_id uuid)
-- returns table (worksheet_exercise_id uuid, label text)
-- language sql
-- stable
-- security definer
-- set search_path = public, pg_temp
-- as $$
-- 	select l.worksheet_exercise_id, l.label
-- 	from public.worksheet_assignments wa
-- 	cross join lateral public.worksheet_track_line_labels(wa.worksheet_version_id, wa.worksheet_track_id) l
-- 	where wa.id = p_assignment_id
-- 		and public.student_reaches_worksheet_assignment(p_assignment_id);
-- $$;
-- drop function public.student_assignment_views(uuid[]);
-- drop function public.student_assignment_view(uuid);
-- drop function public.student_former_departures(uuid);
-- drop trigger worksheet_assignments_history on public.worksheet_assignments;
-- drop function public.worksheet_assignment_history_write();
-- drop table public.worksheet_assignment_history;
-- ROLLBACK:END

-- ============================================================================
-- 1. L'HISTORIQUE D'UNE AFFECTATION
-- ============================================================================

create table public.worksheet_assignment_history (
	id uuid primary key default gen_random_uuid(),
	assignment_id uuid not null references public.worksheet_assignments (id) on delete cascade,
	-- Une version ou une déclinaison supprimée (inutilisée par toute affectation, A11 et B11)
	-- emporte ses lignes : l'ancien membre parti avec elle ne lit plus rien par l'affectation
	worksheet_version_id uuid not null references public.worksheet_versions (id) on delete cascade,
	worksheet_track_id uuid not null references public.worksheet_tracks (id) on delete cascade,
	-- '-infinity' : la version et la déclinaison de la création (ou de la reprise). Heure réelle
	-- (`clock_timestamp`), pas celle du début de la transaction : deux changements d'une même
	-- transaction restent ordonnés
	valid_from timestamptz not null default clock_timestamp()
);

comment on table public.worksheet_assignment_history is
	'Versions et déclinaisons successives d''une affectation (ADR 0050, Q30) : un ancien membre relit celles du jour de son départ. Écrite par le déclencheur seul ; lue par les prédicats élève seulement.';

create index worksheet_assignment_history_assignment
	on public.worksheet_assignment_history (assignment_id, valid_from);

alter table public.worksheet_assignment_history enable row level security;

-- Aucune policy : ni le prof ni l'élève ne lisent ni n'écrivent l'historique ; les prédicats
-- (DEFINER) le lisent, le déclencheur (DEFINER) l'écrit
revoke all on public.worksheet_assignment_history from public, anon, authenticated;
grant all on public.worksheet_assignment_history to service_role;

-- Reprise : la version et la déclinaison actuelles, depuis toujours (aucune trace d'avant)
insert into public.worksheet_assignment_history
	(assignment_id, worksheet_version_id, worksheet_track_id, valid_from)
select wa.id, wa.worksheet_version_id, wa.worksheet_track_id, '-infinity'
from public.worksheet_assignments wa;

-- DEFINER : écrit une table fermée à l'appelant. Ne lit rien, n'écrit que la ligne de
-- l'affectation que l'appelant vient d'écrire (sous SA RLS). Le service et les migrations
-- (scripts de contenu, décors) écrivent aussi leur historique : seuls `anon` et `authenticated`
-- sont gardés, comme VF012 et VF013
create function public.worksheet_assignment_history_write()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
begin
	-- Garde d'appelant : seuls un prof ou un admin écrivent une affectation (RLS)
	if coalesce(auth.role(), '') in ('anon', 'authenticated') and not public.is_teacher_or_admin() then
		raise exception 'assignment change refused' using errcode = 'insufficient_privilege';
	end if;
	if tg_op = 'INSERT' then
		insert into public.worksheet_assignment_history
			(assignment_id, worksheet_version_id, worksheet_track_id, valid_from)
		values (new.id, new.worksheet_version_id, new.worksheet_track_id, '-infinity');
	elsif new.worksheet_version_id is distinct from old.worksheet_version_id
		or new.worksheet_track_id is distinct from old.worksheet_track_id then
		insert into public.worksheet_assignment_history
			(assignment_id, worksheet_version_id, worksheet_track_id)
		values (new.id, new.worksheet_version_id, new.worksheet_track_id);
	end if;
	return null;
end;
$$;

revoke all on function public.worksheet_assignment_history_write() from public, anon, authenticated;

create trigger worksheet_assignments_history
	after insert or update of worksheet_version_id, worksheet_track_id
	on public.worksheet_assignments
	for each row execute function public.worksheet_assignment_history_write();

-- ============================================================================
-- 2. LES DÉPARTS D'UN ANCIEN MEMBRE
-- ============================================================================

-- Les adhésions par lesquelles auth.uid() relit l'affectation en ancien membre : sa date de
-- départ (null = inconnue) et s'il est parti (`departed` : adhésion archivée ; faux = toujours
-- inscrit dans une classe fermée, Q34). Mêmes conditions que `had_class_access_to_assignment`, qui
-- devient « il y en a une » : une seule source.
create function public.student_former_departures(p_assignment_id uuid)
returns table (left_at timestamptz, departed boolean)
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select cm.left_at, cm.status = 'archived'
	from worksheet_assignment_classes wac
	join class_members cm on cm.class_id = wac.class_id
	join classes c on c.id = wac.class_id
	join school_years sy on sy.id = c.school_year_id
	join worksheet_assignments wa on wa.id = wac.assignment_id
	where wac.assignment_id = p_assignment_id
		and cm.student_id = auth.uid()
		-- Ancien membre : l'adhésion est archivée, OU la classe est fermée
		and (cm.status = 'archived' or not c.is_active)
		-- Distribuée pendant l'année de la classe…
		and coalesce(wa.available_from, wa.assigned_at, wa.created_at)::date
			between sy.start_date and sy.end_date
		-- …et après l'arrivée de l'élève dans cette classe…
		and coalesce(wa.available_from, wa.assigned_at, wa.created_at) >= cm.joined_at
		-- …et pas après son départ (départ inconnu : comportement d'avant)…
		and (
			cm.left_at is null
			or coalesce(wa.available_from, wa.assigned_at, wa.created_at) <= cm.left_at
		)
		-- …et la relecture s'éteint douze mois après la fin de l'année.
		and sy.end_date >= (current_date - interval '12 months');
$$;

revoke all on function public.student_former_departures(uuid) from public, anon, authenticated;
grant execute on function public.student_former_departures(uuid) to service_role;

create or replace function public.had_class_access_to_assignment(p_assignment_id uuid)
returns boolean
language sql
stable
security definer
set search_path to 'public', 'pg_temp'
as $$
	select exists (select 1 from public.student_former_departures(p_assignment_id));
$$;

-- ============================================================================
-- 3. CE QUE L'ÉLÈVE LIT D'UNE AFFECTATION
-- ============================================================================

-- La version et la déclinaison qu'auth.uid() lit par l'affectation : au plus une ligne.
-- - Élève de la classe (membre actif d'une classe active) ou élève nommé : les actuelles.
-- - Sinon, inscrit dans une classe FERMÉE sans en être parti : les actuelles aussi (Q34, validée
--   par David le 2026-12-04 : une fermeture n'est pas un départ, la classe relit ce qu'elle lisait).
-- - Sinon, ancien membre : celles du jour de son départ (Q30) ; de son dernier départ s'il en a
--   plusieurs ; départ de date inconnue : les premières. Aucune ligne d'avant le départ (version
--   ou déclinaison du départ supprimée) : aucune vue, plutôt qu'une version d'après le départ.
create function public.student_assignment_view(p_assignment_id uuid)
returns table (worksheet_version_id uuid, worksheet_track_id uuid)
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select v.worksheet_version_id, v.worksheet_track_id
	from worksheet_assignments wa
	cross join lateral (
		select wa.worksheet_version_id, wa.worksheet_track_id, 0 as rang
		where exists (
				select 1
				from worksheet_assignment_classes wac
				join class_members cm on cm.class_id = wac.class_id
				join classes c on c.id = wac.class_id
				where wac.assignment_id = wa.id
					and cm.student_id = auth.uid()
					and cm.status = 'active'
					and c.is_active
			)
			or exists (
				select 1
				from worksheet_assignment_students was
				where was.assignment_id = wa.id
					and was.student_id = auth.uid()
			)
		union all
		select wa.worksheet_version_id, wa.worksheet_track_id, 1 as rang
		where exists (select 1 from public.student_former_departures(wa.id) d where not d.departed)
		union all
		select h.worksheet_version_id, h.worksheet_track_id, 2 as rang
		from (
			select d.left_at
			from public.student_former_departures(wa.id) d
			where d.departed
			order by d.left_at desc nulls last
			limit 1
		) d
		cross join lateral (
			select h.worksheet_version_id, h.worksheet_track_id
			from worksheet_assignment_history h
			where h.assignment_id = wa.id
				-- Départ daté : seulement une ligne d'avant le départ. Si elle a disparu (version ou
				-- déclinaison supprimée), aucune vue : l'accès se ferme, il ne passe jamais à une
				-- version ou une déclinaison d'après le départ
				and (d.left_at is null or h.valid_from <= d.left_at)
			-- La dernière d'avant le départ ; départ inconnu : la première
			order by case when d.left_at is not null then h.valid_from end desc nulls last,
				h.valid_from
			limit 1
		) h
		order by rang
		limit 1
	) v
	where wa.id = p_assignment_id
		and wa.status = 'active'
		and (wa.available_from is null or wa.available_from <= now());
$$;

revoke all on function public.student_assignment_view(uuid) from public, anon, authenticated;
grant execute on function public.student_assignment_view(uuid) to service_role;

-- Pour les routes de l'élève : la vue de chacune des affectations données (500 au plus) ; une
-- affectation qu'il n'atteint pas n'a pas de ligne
create function public.student_assignment_views(p_assignment_ids uuid[])
returns table (assignment_id uuid, worksheet_version_id uuid, worksheet_track_id uuid)
language plpgsql
stable
security definer
set search_path = public, pg_temp
as $$
begin
	if coalesce(cardinality(p_assignment_ids), 0) > 500 then
		raise exception 'trop d''affectations demandees' using errcode = '22023';
	end if;
	return query
	select a.id, v.worksheet_version_id, v.worksheet_track_id
	from unnest(p_assignment_ids) as a (id)
	cross join lateral public.student_assignment_view(a.id) v;
end;
$$;

revoke all on function public.student_assignment_views(uuid[]) from public, anon;
grant execute on function public.student_assignment_views(uuid[]) to authenticated, service_role;

-- ============================================================================
-- 4. LES LECTURES DE L'ÉLÈVE PASSENT PAR SA VUE
-- ============================================================================

create or replace function public.student_has_worksheet_version_access(p_version_id uuid)
returns boolean
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select exists (
		select 1
		from worksheet_versions ver
		join worksheet_assignments wa on wa.worksheet_id = ver.worksheet_id
		cross join lateral public.student_assignment_view(wa.id) s
		where ver.id = p_version_id
			and s.worksheet_version_id = ver.id
	);
$$;

create or replace function public.student_has_worksheet_line_access(p_line_id uuid)
returns boolean
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select exists (
		select 1
		from worksheet_exercises we
		join worksheet_assignments wa on wa.worksheet_id = we.worksheet_id
		cross join lateral public.student_assignment_view(wa.id) s
		where we.id = p_line_id
			and s.worksheet_version_id = we.worksheet_version_id
			and not exists (
				select 1 from worksheet_exercise_track_exclusions x
				where x.worksheet_exercise_id = we.id and x.track_id = s.worksheet_track_id
			)
	);
$$;

create or replace function public.student_has_worksheet_section_access(p_section_id uuid)
returns boolean
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select exists (
		select 1
		from worksheet_sections sec
		join worksheet_assignments wa on wa.worksheet_id = sec.worksheet_id
		cross join lateral public.student_assignment_view(wa.id) s
		where sec.id = p_section_id
			and s.worksheet_version_id = sec.worksheet_version_id
			and (
				not exists (select 1 from worksheet_exercises we where we.section_id = sec.id)
				or exists (
					select 1 from worksheet_exercises we
					where we.section_id = sec.id
						and not exists (
							select 1 from worksheet_exercise_track_exclusions x
							where x.worksheet_exercise_id = we.id and x.track_id = s.worksheet_track_id
						)
				)
			)
	);
$$;

create or replace function public.student_can_report_worksheet_line(p_assignment_id uuid, p_line_id uuid)
returns boolean
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select exists (
		select 1
		from public.student_assignment_view(p_assignment_id) s
		join worksheet_exercises we on we.worksheet_version_id = s.worksheet_version_id
		where we.id = p_line_id
			and not exists (
				select 1 from worksheet_exercise_track_exclusions x
				where x.worksheet_exercise_id = we.id and x.track_id = s.worksheet_track_id
			)
	);
$$;

create or replace function public.student_worksheet_line_labels(p_assignment_id uuid)
returns table (worksheet_exercise_id uuid, label text)
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select l.worksheet_exercise_id, l.label
	from public.student_assignment_view(p_assignment_id) s
	cross join lateral public.worksheet_track_line_labels(s.worksheet_version_id, s.worksheet_track_id) l;
$$;

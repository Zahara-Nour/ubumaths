-- ============================================================================
-- Cours particuliers : les vacances de chaque classe
-- ============================================================================
-- Chantier `horaires-cours-particuliers` (docs/wip/horaires-cours-particuliers-progress.md), PR 2.
--
-- Les vacances d'une classe de cours particuliers viennent d'une académie, sont écrites à la
-- main, ou n'existent pas. Un cours « chaque semaine » qui tombe dedans saute (`skipped`), sauf
-- si sa série est maintenue (`during_holidays`). Un cours ajouté une seule fois, ou déplacé à
-- part par le prof, a toujours lieu. La base recalcule elle-même : aucun écran ne peut l'oublier.
-- Un cours passé ou annulé ne change jamais.
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-27) : l'élève lit le nom et les dates des
-- vacances de sa classe ACTIVE, qu'il ne lisait pas. Ni un élève archivé, ni un autre élève, ni un
-- visiteur. L'académie choisie (`class_holiday_settings`) : le prof et l'admin seulement. Il ne
-- lit pas non plus les cours sautés. Le parent lira les vacances par le carnet (PR 3).
--
-- ADDITIVE : deux tables, une colonne, un statut de plus, trois fonctions neuves ;
-- `move_class_lesson` emporte aussi les cours sautés de la suite. La contrainte de statut est
-- remplacée par une plus large : aucune ligne n'est touchée.
--
-- ROLLBACK :
--   update public.class_lessons set status = 'planned' where status = 'skipped';  -- après les triggers
--   drop trigger if exists class_lessons_skip_holidays on public.class_lessons;
--   drop table if exists public.class_holidays, public.class_holiday_settings;  -- perd les vacances
--   drop function if exists public.set_class_holidays(uuid, text, text, jsonb),
--     public.add_class_holidays(uuid, text, jsonb),
--     public.class_lessons_skip_holidays(), public.class_holidays_refresh_lessons();
--   rejouer `move_class_lesson`, la policy élève et la contrainte de statut de 20261227102225 ;
--   alter table public.class_lessons drop column during_holidays;
-- ============================================================================

-- ---------------------------------------------------------------------------
-- 1. Tables
-- ---------------------------------------------------------------------------
create table if not exists public.class_holiday_settings (
	class_id uuid primary key references public.classes(id) on delete cascade,
	mode text not null default 'none' check (mode in ('none', 'academy', 'manual')),
	academy text check (char_length(academy) between 1 and 60),
	imported_periods text[] not null default '{}',
	updated_at timestamptz not null default now(),
	constraint class_holiday_settings_academy check ((mode = 'academy') = (academy is not null))
);

comment on table public.class_holiday_settings is
	'Vacances d''une classe de cours particuliers : académie, à la main ou aucune. Jamais lu par l''élève.';
comment on column public.class_holiday_settings.imported_periods is
	'Périodes officielles déjà reprises (« 2026-2027 Vacances de Noël ») : jamais reprises deux fois, ce que le prof a corrigé ou effacé reste.';

create table if not exists public.class_holidays (
	id uuid primary key default gen_random_uuid(),
	class_id uuid not null references public.classes(id) on delete cascade,
	name text not null check (char_length(name) between 1 and 80),
	start_date date not null,
	end_date date not null,
	created_at timestamptz not null default now(),
	updated_at timestamptz not null default now(),
	constraint class_holidays_range check (end_date between start_date and start_date + 366)
);

comment on table public.class_holidays is
	'Vacances d''une classe de cours particuliers ; les deux dates sont des jours de congé.';

create index if not exists class_holidays_class_idx on public.class_holidays (class_id, start_date);

drop trigger if exists class_holiday_settings_updated_at on public.class_holiday_settings;
create trigger class_holiday_settings_updated_at
	before update on public.class_holiday_settings
	for each row execute function public.update_updated_at_column();
drop trigger if exists class_holidays_updated_at on public.class_holidays;
create trigger class_holidays_updated_at
	before update on public.class_holidays
	for each row execute function public.update_updated_at_column();

alter table public.class_lessons
	add column if not exists during_holidays boolean not null default false;
comment on column public.class_lessons.during_holidays is
	'« Cours aussi pendant les vacances » : même valeur pour toute la série.';

alter table public.class_lessons drop constraint if exists class_lessons_status_check;
alter table public.class_lessons add constraint class_lessons_status_check
	check (status in ('planned', 'cancelled', 'skipped'));
comment on column public.class_lessons.status is
	'planned ; cancelled = annulé par le prof ; skipped = sauté pour vacances, posé par la base.';

-- ---------------------------------------------------------------------------
-- 2. Droits
-- ---------------------------------------------------------------------------
alter table public.class_holiday_settings enable row level security;
alter table public.class_holidays enable row level security;

revoke all on public.class_holiday_settings, public.class_holidays from anon, authenticated;
grant select, insert, update, delete on public.class_holiday_settings, public.class_holidays
	to authenticated;
grant all on public.class_holiday_settings, public.class_holidays to service_role;

create policy "Teachers and admins manage class holiday settings" on public.class_holiday_settings
	for all to authenticated
	using (public.is_teacher_or_admin())
	with check (public.is_teacher_or_admin());

create policy "Teachers and admins manage class holidays" on public.class_holidays
	for all to authenticated
	using (public.is_teacher_or_admin())
	with check (public.is_teacher_or_admin());

create policy "Students read the holidays of their active classes" on public.class_holidays
	for select to authenticated
	using (exists (
		select 1 from public.class_members cm
		where cm.class_id = class_holidays.class_id
			and cm.student_id = (select auth.uid())
			and cm.status = 'active'
	));

-- Un cours sauté n'est pas un cours : l'élève ne le lit pas.
alter policy "Students read the lessons of their active classes" on public.class_lessons
	using (status <> 'skipped' and exists (
		select 1 from public.class_members cm
		where cm.class_id = class_lessons.class_id
			and cm.student_id = (select auth.uid())
			and cm.status = 'active'
	));

-- ---------------------------------------------------------------------------
-- 3. Un cours saute-t-il ? Décidé à chaque écriture d'un cours ou de vacances
-- ---------------------------------------------------------------------------
create or replace function public.class_lessons_skip_holidays() returns trigger
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
begin
	if new.status = 'cancelled'
		or new.lesson_date + new.end_time <= now() at time zone 'Europe/Paris' then
		return new;
	end if;
	new.status := case
		when new.series_id is not null
			and new.original_date is null
			and not new.during_holidays
			and exists (
				select 1 from public.class_holidays h
				where h.class_id = new.class_id
					and new.lesson_date between h.start_date and h.end_date
			)
		then 'skipped'
		else 'planned'
	end;
	return new;
end;
$$;

drop trigger if exists class_lessons_skip_holidays on public.class_lessons;
create trigger class_lessons_skip_holidays
	before insert or update on public.class_lessons
	for each row execute function public.class_lessons_skip_holidays();

create or replace function public.class_holidays_refresh_lessons() returns trigger
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
begin
	-- Réécrire la ligne suffit : le trigger des cours redécide son statut.
	if tg_op <> 'INSERT' then
		update public.class_lessons cl set status = cl.status
		where cl.class_id = old.class_id
			and cl.series_id is not null
			and cl.lesson_date between old.start_date and old.end_date
			and cl.lesson_date + cl.end_time > now() at time zone 'Europe/Paris';
	end if;
	if tg_op <> 'DELETE' then
		update public.class_lessons cl set status = cl.status
		where cl.class_id = new.class_id
			and cl.series_id is not null
			and cl.lesson_date between new.start_date and new.end_date
			and cl.lesson_date + cl.end_time > now() at time zone 'Europe/Paris';
	end if;
	return null;
end;
$$;

drop trigger if exists class_holidays_refresh_lessons on public.class_holidays;
create trigger class_holidays_refresh_lessons
	after insert or update or delete on public.class_holidays
	for each row execute function public.class_holidays_refresh_lessons();

revoke all on function public.class_lessons_skip_holidays() from public, anon, authenticated;
revoke all on function public.class_holidays_refresh_lessons() from public, anon, authenticated;

-- ---------------------------------------------------------------------------
-- 4. Régler les vacances d'une classe, d'un seul tenant
-- ---------------------------------------------------------------------------
-- « academy » et « none » remplacent les vacances en cours et à venir ; « manual » garde la liste.
-- Les vacances finies restent. Aux droits de l'appelant : la RLS refuse un élève (42501).
create or replace function public.set_class_holidays(
	p_class_id uuid,
	p_mode text,
	p_academy text default null,
	p_holidays jsonb default '[]'
) returns void
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
begin
	insert into public.class_holiday_settings as s (class_id, mode, academy, imported_periods)
	select p_class_id, p_mode, p_academy, coalesce(array_agg(x.period), '{}')
	from jsonb_to_recordset(p_holidays) as x(period text)
	on conflict (class_id) do update
		set mode = excluded.mode,
			academy = excluded.academy,
			imported_periods = excluded.imported_periods;

	if p_mode <> 'manual' then
		delete from public.class_holidays h
		where h.class_id = p_class_id
			and h.end_date >= (now() at time zone 'Europe/Paris')::date;
	end if;

	insert into public.class_holidays (class_id, name, start_date, end_date)
	select p_class_id, x.name, x.start_date, x.end_date
	from jsonb_to_recordset(p_holidays) as x(name text, start_date date, end_date date);
end;
$$;

-- Périodes publiées depuis : chacune ajoutée une seule fois, sans toucher aux dates déjà là ni
-- faire revenir une période effacée par le prof. Rend le nombre d'ajouts (0 aussi si le réglage a
-- changé entre-temps). Tâche planifiée seulement.
create or replace function public.add_class_holidays(
	p_class_id uuid,
	p_academy text,
	p_holidays jsonb
) returns integer
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
declare
	v_known text[];
	v_new jsonb;
begin
	select s.imported_periods into v_known
	from public.class_holiday_settings s
	where s.class_id = p_class_id
		and s.mode = 'academy'
		and s.academy = p_academy
	for update;
	if not found then
		return 0;
	end if;

	select coalesce(jsonb_agg(h), '[]') into v_new
	from jsonb_array_elements(p_holidays) h
	where not ((h ->> 'period') = any (v_known));

	insert into public.class_holidays (class_id, name, start_date, end_date)
	select p_class_id, x.name, x.start_date, x.end_date
	from jsonb_to_recordset(v_new) as x(name text, start_date date, end_date date);

	update public.class_holiday_settings s
	set imported_periods = v_known || array(select h ->> 'period' from jsonb_array_elements(v_new) h)
	where s.class_id = p_class_id;

	return jsonb_array_length(v_new);
end;
$$;

revoke all on function public.set_class_holidays(uuid, text, text, jsonb) from public, anon;
grant execute on function public.set_class_holidays(uuid, text, text, jsonb)
	to authenticated, service_role;
revoke all on function public.add_class_holidays(uuid, text, jsonb)
	from public, anon, authenticated;
grant execute on function public.add_class_holidays(uuid, text, jsonb) to service_role;

-- ---------------------------------------------------------------------------
-- 5. Déplacer « celui-ci et les suivants » : corps de 20261227102225, cours sautés compris
-- ---------------------------------------------------------------------------
create or replace function public.move_class_lesson(
	p_lesson_id uuid,
	p_date date,
	p_start time,
	p_end time,
	p_following boolean default false
) returns integer
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
declare
	v_now timestamp := now() at time zone 'Europe/Paris';
	v_lesson public.class_lessons;
	v_anchor date;
	v_shift integer;
	v_count integer;
begin
	select * into v_lesson from public.class_lessons where id = p_lesson_id for update;
	if not found then
		return 0;
	end if;
	if v_lesson.lesson_date + v_lesson.end_time <= v_now then
		raise exception 'lesson_past' using errcode = '22023';
	end if;
	if v_lesson.status = 'cancelled' then
		raise exception 'lesson_cancelled' using errcode = '22023';
	end if;
	if p_date + p_end <= v_now then
		raise exception 'date_past' using errcode = '22023';
	end if;

	v_anchor := coalesce(v_lesson.original_date, v_lesson.lesson_date);

	if p_following and v_lesson.series_id is not null then
		-- La place habituelle change : rien n'est « déplacé ». Les cours déjà déplacés ou
		-- annulés à part gardent ce que le prof a décidé pour eux. Jour inchangé à l'écran :
		-- seules les heures changent, même si ce cours-ci avait été déplacé à part.
		v_shift := case when p_date = v_lesson.lesson_date then 0 else p_date - v_anchor end;
		update public.class_lessons cl
		set lesson_date = case when cl.id = v_lesson.id then p_date else cl.lesson_date + v_shift end,
			start_time = p_start,
			end_time = p_end,
			original_date = case when p_date = v_anchor + v_shift then null else cl.original_date end,
			original_start_time =
				case when p_date = v_anchor + v_shift then null else cl.original_start_time end
		where cl.id = v_lesson.id
			or (
				cl.series_id = v_lesson.series_id
				and cl.lesson_date > v_anchor
				and cl.lesson_date + cl.end_time > v_now
				and cl.original_date is null
				and cl.status in ('planned', 'skipped')
			);
	else
		update public.class_lessons cl
		set lesson_date = p_date,
			start_time = p_start,
			end_time = p_end,
			original_date = case
				when p_date = v_anchor and p_start = coalesce(cl.original_start_time, cl.start_time)
					then null
				else v_anchor
			end,
			original_start_time = case
				when p_date = v_anchor and p_start = coalesce(cl.original_start_time, cl.start_time)
					then null
				else coalesce(cl.original_start_time, cl.start_time)
			end
		where cl.id = v_lesson.id;
	end if;

	get diagnostics v_count = row_count;
	return v_count;
end;
$$;

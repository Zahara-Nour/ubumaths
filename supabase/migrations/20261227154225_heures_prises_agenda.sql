-- ============================================================================
-- Cours particuliers : heures prises dans l'agenda personnel du professeur
-- ============================================================================
-- Chantier `horaires-cours-particuliers` (docs/wip/horaires-cours-particuliers-progress.md), PR 5 (S6).
--
-- `busy_calendars` : liens « Calendrier public » d'iCloud collés par le professeur.
-- `add_busy_calendar` : seule voie d'ajout (5 liens au plus).
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-27) : le lien est gardé en base, lu par le
-- serveur seul, jamais réaffiché, pas même au professeur. Le professeur lit le nom et la date
-- d'ajout de SES liens, et les retire. Ni l'élève, ni le parent, ni un visiteur ne lisent rien de
-- neuf ; un autre professeur non plus. Aucun rendez-vous n'est enregistré.
--
-- ADDITIVE : une table, une fonction.
--
-- ROLLBACK :
--   drop function if exists public.add_busy_calendar(text, text);
--   drop table if exists public.busy_calendars;  -- les liens sont à recoller
-- ============================================================================

create table if not exists public.busy_calendars (
	id uuid primary key default gen_random_uuid(),
	teacher_id uuid not null references public.profiles(id) on delete cascade,
	name text not null check (char_length(btrim(name)) between 1 and 40),
	-- Secret : qui l'a lit tout le calendrier. Le serveur ne lit que cette forme d'adresse.
	url text not null check (
		char_length(url) <= 600
		and url ~ '^https://(p[0-9]{1,4}-)?(caldav|calendars)\.icloud\.com/published/[A-Za-z0-9/_.%=~+-]+$'
	),
	created_at timestamptz not null default now(),
	unique (teacher_id, url)
);

comment on table public.busy_calendars is
	'Liens « Calendrier public » d''iCloud du professeur ; `url` est un secret lu par le serveur seul.';

alter table public.busy_calendars enable row level security;
revoke all on public.busy_calendars from anon, authenticated;
-- Jamais `url`.
grant select (id, teacher_id, name, created_at), delete on public.busy_calendars to authenticated;
grant all on public.busy_calendars to service_role;

create policy "Teachers read their own busy calendars" on public.busy_calendars
	for select to authenticated
	using (teacher_id = (select auth.uid()) and public.is_teacher_or_admin());

create policy "Teachers remove their own busy calendars" on public.busy_calendars
	for delete to authenticated
	using (teacher_id = (select auth.uid()) and public.is_teacher_or_admin());

create or replace function public.add_busy_calendar(p_name text, p_url text)
returns void
language plpgsql
security definer
set search_path = public, pg_temp
as $$
begin
	if auth.uid() is null or not public.is_teacher_or_admin() then
		raise exception 'forbidden' using errcode = '42501';
	end if;
	-- Deux ajouts en même temps ne dépassent pas le plafond
	perform pg_advisory_xact_lock(hashtextextended('busy_calendars:' || auth.uid()::text, 0));
	if (select count(*) from public.busy_calendars where teacher_id = auth.uid()) >= 5 then
		raise exception 'too_many_calendars';
	end if;
	-- Tout est vérifié AVANT d'écrire : une contrainte violée recopierait le lien, secret, dans les
	-- journaux de PostgreSQL.
	if p_name is null or char_length(btrim(p_name)) not between 1 and 40
		or p_url is null or char_length(p_url) > 600
		or p_url !~ '^https://(p[0-9]{1,4}-)?(caldav|calendars)\.icloud\.com/published/[A-Za-z0-9/_.%=~+-]+$'
	then
		raise exception 'invalid_calendar';
	end if;
	insert into public.busy_calendars (teacher_id, name, url)
	values (auth.uid(), btrim(p_name), p_url)
	on conflict (teacher_id, url) do nothing;
	if not found then
		raise exception 'already_added';
	end if;
end;
$$;

revoke all on function public.add_busy_calendar(text, text) from public, anon;
grant execute on function public.add_busy_calendar(text, text) to authenticated;

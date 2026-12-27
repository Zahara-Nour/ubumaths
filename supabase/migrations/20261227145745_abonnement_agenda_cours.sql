-- ============================================================================
-- Cours particuliers : lien d'abonnement pour l'agenda du professeur (Calendrier d'Apple)
-- ============================================================================
-- Chantier `horaires-cours-particuliers` (docs/wip/horaires-cours-particuliers-progress.md), PR 4 (S5).
--
-- `lesson_calendar_links` : un lien par professeur, dont la base ne garde que l'empreinte.
-- `replace_lesson_calendar_link` : crée le lien ou remplace l'ancien, qui cesse de marcher.
-- `get_lesson_calendar` : les cours pour le détenteur du lien ; serveur seulement.
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-27) : quiconque a le lien lit les heures des
-- cours particuliers et le nom des classes, prénom de l'élève compris s'il y figure. Ni l'élève,
-- ni le parent, ni un visiteur sans le lien ne lisent quoi que ce soit de neuf.
--
-- ADDITIVE : une table, deux fonctions.
--
-- ROLLBACK :
--   drop function if exists public.get_lesson_calendar(text);
--   drop function if exists public.replace_lesson_calendar_link(text);
--   drop table if exists public.lesson_calendar_links;  -- les abonnements cessent de marcher
-- ============================================================================

create table if not exists public.lesson_calendar_links (
	teacher_id uuid primary key references public.profiles(id) on delete cascade,
	token_hash text not null unique check (token_hash ~ '^[0-9a-f]{64}$'),
	created_at timestamptz not null default now(),
	last_read_at timestamptz
);

comment on table public.lesson_calendar_links is
	'Lien d''abonnement d''agenda du professeur (cours particuliers) ; empreinte sha256 seulement.';

alter table public.lesson_calendar_links enable row level security;
revoke all on public.lesson_calendar_links from anon, authenticated;
-- Jamais l'empreinte : le professeur lit seulement les dates de son lien.
grant select (teacher_id, created_at, last_read_at) on public.lesson_calendar_links to authenticated;
grant all on public.lesson_calendar_links to service_role;

create policy "Teachers read their own calendar link" on public.lesson_calendar_links
	for select to authenticated
	using (teacher_id = (select auth.uid()) and public.is_teacher_or_admin());

create or replace function public.replace_lesson_calendar_link(p_token_hash text)
returns void
language plpgsql
security definer
set search_path = public, pg_temp
as $$
begin
	if auth.uid() is null or not public.is_teacher_or_admin() then
		raise exception 'forbidden' using errcode = '42501';
	end if;
	insert into public.lesson_calendar_links as l (teacher_id, token_hash)
	values (auth.uid(), p_token_hash)
	on conflict (teacher_id) do update
		set token_hash = excluded.token_hash, created_at = now(), last_read_at = null;
end;
$$;

-- `null` : lien inconnu ou remplacé, ou compte qui n'est plus professeur, sans distinguer.
-- Un an de cours passés : un abonnement efface de l'agenda ce qu'il ne reçoit plus.
create or replace function public.get_lesson_calendar(p_token_hash text)
returns jsonb
language plpgsql
security definer
set search_path = public, pg_temp
as $$
begin
	update public.lesson_calendar_links l
	set last_read_at = now()
	from public.profiles p
	where l.token_hash = p_token_hash
		and p.id = l.teacher_id
		and p.role in ('teacher', 'admin');
	if not found then
		return null;
	end if;

	return (
		select coalesce(jsonb_agg(jsonb_build_object(
			'id', cl.id,
			'class_name', c.name,
			'date', cl.lesson_date,
			'start', to_char(cl.start_time, 'HH24:MI'),
			'end', to_char(cl.end_time, 'HH24:MI'),
			'updated_at', cl.updated_at
		) order by cl.lesson_date, cl.start_time, cl.id), '[]'::jsonb)
		from public.class_lessons cl
		join public.classes c on c.id = cl.class_id
		join public.schools s on s.id = c.school_id
		where s.is_private_lessons
			-- Classe fermée : ses cours passés restent dans l'agenda, pas ceux à venir
			and (c.is_active or cl.lesson_date < (now() at time zone 'Europe/Paris')::date)
			and cl.status = 'planned'
			and cl.lesson_date >= (now() at time zone 'Europe/Paris')::date - 365
	);
end;
$$;

revoke all on function public.replace_lesson_calendar_link(text) from public, anon;
grant execute on function public.replace_lesson_calendar_link(text) to authenticated;
revoke all on function public.get_lesson_calendar(text) from public, anon, authenticated;
grant execute on function public.get_lesson_calendar(text) to service_role;

-- Groupes d'élèves d'une classe (« Autonomes », « Besoin d'aide »)
-- (ADR 0054, points 1 à 3 ; chantier groupes-eleves, PR 2).
--
-- Question d'accès (David, 2026-12-11) : personne ne lit rien de nouveau. Les groupes (noms,
-- membres) sont lus et écrits par le professeur et l'admin seulement ; un élève ne lit AUCUNE ligne
-- de groupe, pas même la sienne (le nom d'un groupe ne lui est jamais visible) ; `anon` rien.
--
-- Règles tenues en base, pour qu'aucun chemin (page, script, futur groupe automatique) ne les
-- contourne :
--   · un nom de 1 à 40 caractères, sans espace en bord, unique dans la classe (casse ignorée) ;
--   · 12 groupes au plus par classe (GR001) ;
--   · un élève est dans UN groupe au plus de sa classe (clé primaire (classe, élève)) ;
--   · seul un élève ACTIF de la classe entre dans un groupe (GR002) ;
--   · un élève qui quitte la classe (archivé, déplacé, retiré) sort de ses groupes.
-- Messages sans accent : PostgREST rend un 500 sans code sur un message accentué.
--
-- ADDITIVE : deux tables neuves, trois fonctions neuves, deux déclencheurs sur class_members
-- (qui ne touchent que les tables neuves). Aucune donnée existante touchée.
--
-- ROLLBACK :
-- drop trigger if exists class_members_quitte_ses_groupes on public.class_members;
-- drop trigger if exists class_members_supprime_quitte_ses_groupes on public.class_members;
-- drop function if exists public.set_class_group_members(uuid, uuid[]);
-- drop table if exists public.class_group_members;
-- drop table if exists public.class_groups;
-- drop function if exists public.class_member_quitte_ses_groupes();
-- drop function if exists public.class_group_members_eleve_actif();
-- drop function if exists public.class_groups_au_plus_douze();
-- (⚠️ perd les groupes créés par le professeur ; aucune donnée d'élève d'avant n'est touchée.)

-- ---------------------------------------------------------------------------
-- 1. Les groupes
-- ---------------------------------------------------------------------------
create table public.class_groups (
	id uuid primary key default gen_random_uuid(),
	class_id uuid not null references public.classes(id) on delete cascade,
	name text not null
		constraint class_groups_name_length check (char_length(name) between 1 and 40)
		constraint class_groups_name_trimmed check (name = btrim(name)),
	created_at timestamptz not null default now(),
	updated_at timestamptz not null default now(),
	-- Cible de la clé composite des membres : un membre et son groupe ont la même classe.
	constraint class_groups_id_class unique (id, class_id)
);

comment on table public.class_groups is
	'Groupes de référence d''une classe (ADR 0054) : nommés par le professeur, recopiés à la demande dans une distribution de fiche. Jamais lus par un élève.';

-- Deux groupes du même nom dans une classe : refusé (23505), casse ignorée.
create unique index class_groups_class_name on public.class_groups (class_id, lower(name));

create trigger class_groups_updated_at
	before update on public.class_groups
	for each row execute function public.update_updated_at_column();

-- 12 groupes au plus par classe. Le verrou consultatif sérialise deux créations concurrentes
-- (chacune passerait le compte) sans demander de droit sur `classes`.
create function public.class_groups_au_plus_douze()
returns trigger
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
begin
	perform pg_advisory_xact_lock(hashtextextended('class_groups:' || new.class_id::text, 0));
	if (select count(*) from class_groups where class_id = new.class_id and id <> new.id) >= 12 then
		raise exception 'a class has at most 12 groups' using errcode = 'GR001';
	end if;
	return new;
end;
$$;

revoke all on function public.class_groups_au_plus_douze() from public, anon, authenticated;

create trigger class_groups_au_plus_douze
	before insert or update of class_id on public.class_groups
	for each row execute function public.class_groups_au_plus_douze();

alter table public.class_groups enable row level security;

create policy "Teachers and admins manage class groups"
	on public.class_groups for all
	to authenticated
	using (public.is_teacher_or_admin())
	with check (public.is_teacher_or_admin());

-- Les DEUX révocations : le baseline pose des droits par défaut pour `anon` ET `authenticated` ;
-- `ALL` inclut TRUNCATE, qui ignore la RLS.
revoke all on public.class_groups from public, anon, authenticated;
grant select, insert, update, delete on public.class_groups to authenticated;

-- ---------------------------------------------------------------------------
-- 2. Les membres
-- ---------------------------------------------------------------------------
create table public.class_group_members (
	group_id uuid not null,
	class_id uuid not null,
	student_id uuid not null references public.profiles(id) on delete cascade,
	created_at timestamptz not null default now(),
	-- Un élève est dans UN groupe au plus de sa classe (ADR 0054 point 2).
	constraint class_group_members_pkey primary key (class_id, student_id),
	constraint class_group_members_group foreign key (group_id, class_id)
		references public.class_groups (id, class_id) on delete cascade
);

comment on table public.class_group_members is
	'Élèves d''un groupe de classe (ADR 0054) : un groupe au plus par élève et par classe, élèves actifs seulement. Jamais lus par un élève.';

create index class_group_members_group on public.class_group_members (group_id);
create index class_group_members_student on public.class_group_members (student_id);

-- Seul un élève ACTIF de la classe entre dans un groupe.
--
-- SECURITY INVOKER : un déclencheur BEFORE tourne avant le WITH CHECK de la RLS ; en INVOKER, un
-- élève qui tenterait l'écriture ne lirait de `class_members` que ce qu'il lit déjà, puis la RLS
-- refuse. Le professeur et l'admin lisent toutes les adhésions ; le service_role contourne la RLS.
create function public.class_group_members_eleve_actif()
returns trigger
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
begin
	if not exists (
		select 1
		from class_members cm
		where cm.class_id = new.class_id
			and cm.student_id = new.student_id
			and cm.status = 'active'
	) then
		raise exception 'student is not an active member of the class' using errcode = 'GR002';
	end if;
	return new;
end;
$$;

revoke all on function public.class_group_members_eleve_actif() from public, anon, authenticated;

create trigger class_group_members_eleve_actif
	before insert or update on public.class_group_members
	for each row execute function public.class_group_members_eleve_actif();

alter table public.class_group_members enable row level security;

create policy "Teachers and admins manage class group members"
	on public.class_group_members for all
	to authenticated
	using (public.is_teacher_or_admin())
	with check (public.is_teacher_or_admin());

revoke all on public.class_group_members from public, anon, authenticated;
grant select, insert, update, delete on public.class_group_members to authenticated;

-- ---------------------------------------------------------------------------
-- 3. Un élève qui quitte la classe sort de ses groupes
-- ---------------------------------------------------------------------------
-- Vise OLD, comme `cleanup_kanban_assignees_on_move` : une adhésion qui change de mains retire
-- l'ancien titulaire, jamais le nouveau.
--
-- SECURITY INVOKER : ceux qui archivent, déplacent ou retirent une adhésion (professeur, admin,
-- fonctions DEFINER de fin d'année, service_role) ont tous le droit d'effacer ces lignes.
create function public.class_member_quitte_ses_groupes()
returns trigger
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
begin
	delete from class_group_members
	where class_id = old.class_id
		and student_id = old.student_id;
	return null;
end;
$$;

revoke all on function public.class_member_quitte_ses_groupes() from public, anon, authenticated;

create trigger class_members_quitte_ses_groupes
	after update on public.class_members
	for each row
	when (
		(old.status = 'active' and new.status <> 'active')
		or old.class_id is distinct from new.class_id
		or old.student_id is distinct from new.student_id
	)
	execute function public.class_member_quitte_ses_groupes();

create trigger class_members_supprime_quitte_ses_groupes
	after delete on public.class_members
	for each row execute function public.class_member_quitte_ses_groupes();

-- ---------------------------------------------------------------------------
-- 4. Fixer les élèves d'un groupe, d'un seul geste
-- ---------------------------------------------------------------------------
-- La liste donnée devient celle du groupe : les élèves absents en sortent, les présents y entrent,
-- ceux d'un autre groupe de la classe CHANGENT de groupe. Rend les élèves déplacés et le nom de
-- leur ancien groupe (« Léa passe de Besoin d'aide à Autonomes »). Tout ou rien : un élève hors de
-- la classe (GR002) annule tout.
--
-- SECURITY INVOKER : la RLS s'applique à chaque lecture et écriture. Un élève ne voit aucun
-- groupe, donc reçoit GR003 (« groupe introuvable »), sans rien apprendre.
create function public.set_class_group_members(p_group_id uuid, p_student_ids uuid[])
returns table (moved_student_id uuid, previous_group_name text)
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
declare
	v_class_id uuid;
begin
	if coalesce(cardinality(p_student_ids), 0) > 200 then
		raise exception 'too many students' using errcode = 'GR004';
	end if;

	select g.class_id into v_class_id
	from class_groups g
	where g.id = p_group_id
	for update;

	if v_class_id is null then
		raise exception 'group not found' using errcode = 'GR003';
	end if;

	-- Les déplacés, lus AVANT l'écriture.
	return query
		select m.student_id, g.name
		from class_group_members m
		join class_groups g on g.id = m.group_id
		where m.class_id = v_class_id
			and m.group_id <> p_group_id
			and m.student_id = any (coalesce(p_student_ids, '{}'::uuid[]));

	delete from class_group_members m
	where m.group_id = p_group_id
		and not (m.student_id = any (coalesce(p_student_ids, '{}'::uuid[])));

	insert into class_group_members (group_id, class_id, student_id)
	select distinct p_group_id, v_class_id, s.id
	from unnest(coalesce(p_student_ids, '{}'::uuid[])) as s(id)
	on conflict on constraint class_group_members_pkey
		do update set group_id = excluded.group_id;
end;
$$;

revoke all on function public.set_class_group_members(uuid, uuid[]) from public, anon, authenticated;
grant execute on function public.set_class_group_members(uuid, uuid[]) to authenticated;

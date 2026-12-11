-- Groupes d'une distribution de fiche : réglage par groupe, lecture de l'élève par groupe
-- (ADR 0054, points 6 à 9 ; chantier groupes-eleves, PR 3).
--
-- Une distribution qui vise une classe peut recevoir des GROUPES, recopiés à la demande depuis
-- les groupes de la classe puis ajustés ici seulement (créés, renommés, supprimés, élèves
-- déplacés). Chaque groupe a sa déclinaison et son niveau de guidage ; un élève sans groupe
-- (« le reste de la classe ») lit ceux de la distribution.
--
-- Question d'accès (David, 2026-12-11) : personne ne lit rien de nouveau.
--   · Les groupes d'une distribution (noms, membres, réglages) sont lus et écrits par le
--     professeur et l'admin seulement, sur les distributions qu'ils voient ; un élève ne lit
--     AUCUNE ligne de groupe ; `anon` rien.
--   · L'élève lit la version, la déclinaison et le guidage de SON groupe par
--     `student_assignment_view(s)` (DEFINER), qui ne rend ni nom ni identifiant de groupe. Il lit
--     les exercices d'une déclinaison qu'il recevrait aussi par une distribution à part.
--   · Le réglage noté au départ (Q8) n'est lu par personne : la vue DEFINER seulement.
--
-- Ancien élève (Q8, validée le 2026-12-11) : il garde la fiche du jour de son départ, celle de son
-- groupe, même si le prof change ensuite le réglage du groupe ou le déplace. La version reste
-- celle de l'historique (ADR 0050, Q30) ; le réglage de son groupe au départ est noté par un
-- déclencheur sur `class_members`.
--
-- Messages sans accent : PostgREST rend un 500 sans code sur un message accentué.
--
-- ADDITIVE : trois tables neuves, cinq fonctions neuves, quatre déclencheurs (deux sur des tables
-- existantes, qui n'écrivent que les tables neuves) ; `student_assignment_view(s)` rendent une
-- colonne de plus (`guidance_level`). Aucune donnée existante touchée.
--
-- Tests : tests/integration/groupes-de-la-distribution.test.ts (preuve rouge sans la migration).
--
-- ROLLBACK:BEGIN
-- drop trigger if exists class_members_supprime_garde_son_groupe on public.class_members;
-- drop trigger if exists class_members_garde_son_groupe on public.class_members;
-- drop trigger if exists worksheet_assignment_classes_sans_groupes on public.worksheet_assignment_classes;
-- drop function if exists public.class_member_garde_son_groupe();
-- drop function if exists public.worksheet_assignment_class_retire_les_groupes();
-- drop function if exists public.set_worksheet_assignment_groups(uuid, jsonb);
-- drop function public.student_assignment_views(uuid[]);
-- drop function public.student_assignment_view(uuid);
-- -- Les deux fonctions d'avant, telles que dans 20261204230956_versions_fiche_ancien_membre.sql
-- -- (sans `guidance_level` ; les routes de l'élève relisent alors `worksheet_assignments`).
-- -- Le dernier « end » sans « ; » : l'extraction des tests refuse un « end; » seul sur sa ligne.
-- create function public.student_assignment_view(p_assignment_id uuid)
-- returns table (worksheet_version_id uuid, worksheet_track_id uuid)
-- language sql
-- stable
-- security definer
-- set search_path = public, pg_temp
-- as $$
-- 	select v.worksheet_version_id, v.worksheet_track_id
-- 	from worksheet_assignments wa
-- 	cross join lateral (
-- 		select wa.worksheet_version_id, wa.worksheet_track_id, 0 as rang
-- 		where exists (
-- 				select 1
-- 				from worksheet_assignment_classes wac
-- 				join class_members cm on cm.class_id = wac.class_id
-- 				join classes c on c.id = wac.class_id
-- 				where wac.assignment_id = wa.id
-- 					and cm.student_id = auth.uid()
-- 					and cm.status = 'active'
-- 					and c.is_active
-- 			)
-- 			or exists (
-- 				select 1
-- 				from worksheet_assignment_students was
-- 				where was.assignment_id = wa.id
-- 					and was.student_id = auth.uid()
-- 			)
-- 		union all
-- 		select wa.worksheet_version_id, wa.worksheet_track_id, 1 as rang
-- 		where exists (select 1 from public.student_former_departures(wa.id) d where not d.departed)
-- 		union all
-- 		select h.worksheet_version_id, h.worksheet_track_id, 2 as rang
-- 		from (
-- 			select d.left_at
-- 			from public.student_former_departures(wa.id) d
-- 			where d.departed
-- 			order by d.left_at desc nulls last
-- 			limit 1
-- 		) d
-- 		cross join lateral (
-- 			select h.worksheet_version_id, h.worksheet_track_id
-- 			from worksheet_assignment_history h
-- 			where h.assignment_id = wa.id
-- 				-- Départ daté : seulement une ligne d'avant le départ. Si elle a disparu (version ou
-- 				-- déclinaison supprimée), aucune vue : l'accès se ferme, il ne passe jamais à une
-- 				-- version ou une déclinaison d'après le départ
-- 				and (d.left_at is null or h.valid_from <= d.left_at)
-- 			-- La dernière d'avant le départ ; départ inconnu : la première
-- 			order by case when d.left_at is not null then h.valid_from end desc nulls last,
-- 				h.valid_from
-- 			limit 1
-- 		) h
-- 		order by rang
-- 		limit 1
-- 	) v
-- 	where wa.id = p_assignment_id
-- 		and wa.status = 'active'
-- 		and (wa.available_from is null or wa.available_from <= now());
-- $$;
--
-- revoke all on function public.student_assignment_view(uuid) from public, anon, authenticated;
-- grant execute on function public.student_assignment_view(uuid) to service_role;
--
-- -- Pour les routes de l'élève : la vue de chacune des affectations données (500 au plus) ; une
-- -- affectation qu'il n'atteint pas n'a pas de ligne
-- create function public.student_assignment_views(p_assignment_ids uuid[])
-- returns table (assignment_id uuid, worksheet_version_id uuid, worksheet_track_id uuid)
-- language plpgsql
-- stable
-- security definer
-- set search_path = public, pg_temp
-- as $$
-- begin
-- 	if coalesce(cardinality(p_assignment_ids), 0) > 500 then
-- 		raise exception 'trop d''affectations demandees' using errcode = '22023';
-- 	end if;
-- 	return query
-- 	select a.id, v.worksheet_version_id, v.worksheet_track_id
-- 	from unnest(p_assignment_ids) as a (id)
-- 	cross join lateral public.student_assignment_view(a.id) v;
-- end
-- $$;
--
-- revoke all on function public.student_assignment_views(uuid[]) from public, anon;
-- grant execute on function public.student_assignment_views(uuid[]) to authenticated, service_role;
--
-- drop table if exists public.worksheet_assignment_departure_groups;
-- drop table if exists public.worksheet_assignment_group_members;
-- drop table if exists public.worksheet_assignment_groups;
-- drop function if exists public.worksheet_assignment_group_members_eleve_de_la_classe();
-- drop function if exists public.worksheet_assignment_groups_regles();
-- -- ⚠️ Perd les groupes des distributions : leurs élèves reviennent au réglage de la distribution.
-- ROLLBACK:END

-- ---------------------------------------------------------------------------
-- 1. Les groupes d'une distribution
-- ---------------------------------------------------------------------------
create table public.worksheet_assignment_groups (
	id uuid primary key default gen_random_uuid(),
	assignment_id uuid not null references public.worksheet_assignments (id) on delete cascade,
	name text not null
		constraint worksheet_assignment_groups_name_length check (char_length(name) between 1 and 40)
		constraint worksheet_assignment_groups_name_trimmed check (name = btrim(name)),
	-- NO ACTION : une déclinaison utilisée par un groupe ne se supprime pas (B11)
	worksheet_track_id uuid not null references public.worksheet_tracks (id),
	guidance_level text not null
		constraint worksheet_assignment_groups_guidance_level_check
			check (guidance_level in ('guided', 'intermediate', 'autonomous')),
	position integer not null default 0,
	created_at timestamptz not null default now(),
	updated_at timestamptz not null default now(),
	-- Cible de la clé composite des membres : un membre et son groupe ont la même distribution
	constraint worksheet_assignment_groups_id_assignment unique (id, assignment_id)
);

comment on table public.worksheet_assignment_groups is
	'Groupes d''une distribution de fiche (ADR 0054) : recopiés des groupes de la classe à la demande, ajustés ici seulement ; déclinaison et guidage par groupe. Jamais lus par un élève.';

create index worksheet_assignment_groups_assignment
	on public.worksheet_assignment_groups (assignment_id);
create index worksheet_assignment_groups_track
	on public.worksheet_assignment_groups (worksheet_track_id);

-- Deux groupes du même nom dans une distribution : refusé (23505), casse ignorée
create unique index worksheet_assignment_groups_assignment_name
	on public.worksheet_assignment_groups (assignment_id, lower(name));

create trigger worksheet_assignment_groups_updated_at
	before update on public.worksheet_assignment_groups
	for each row execute function public.update_updated_at_column();

-- Règles d'un groupe :
--   · la distribution vise une classe (pas des élèves choisis, ADR 0054 point 9) : WG002 ;
--   · sa déclinaison est une déclinaison de la fiche distribuée : WG001 ;
--   · 12 groupes au plus par distribution : WG003.
--
-- SECURITY INVOKER : un déclencheur BEFORE tourne avant le WITH CHECK de la RLS ; en INVOKER, un
-- élève ne lit de la distribution et de la fiche que ce qu'il lit déjà, puis la RLS refuse. Le
-- professeur et l'admin lisent la distribution, ses classes et les déclinaisons de la fiche.
create function public.worksheet_assignment_groups_regles()
returns trigger
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
begin
	perform pg_advisory_xact_lock(hashtextextended('worksheet_assignment_groups:' || new.assignment_id::text, 0));

	if not exists (
		select 1 from worksheet_assignment_classes wac where wac.assignment_id = new.assignment_id
	) then
		raise exception 'groups need a distribution to a class' using errcode = 'WG002';
	end if;

	if not exists (
		select 1
		from worksheet_assignments wa
		join worksheet_tracks t on t.worksheet_id = wa.worksheet_id
		where wa.id = new.assignment_id
			and t.id = new.worksheet_track_id
	) then
		raise exception 'track of another worksheet' using errcode = 'WG001';
	end if;

	if (
		select count(*) from worksheet_assignment_groups
		where assignment_id = new.assignment_id and id <> new.id
	) >= 12 then
		raise exception 'a distribution has at most 12 groups' using errcode = 'WG003';
	end if;
	return new;
end;
$$;

revoke all on function public.worksheet_assignment_groups_regles() from public, anon, authenticated;

create trigger worksheet_assignment_groups_regles
	before insert or update of assignment_id, worksheet_track_id on public.worksheet_assignment_groups
	for each row execute function public.worksheet_assignment_groups_regles();

alter table public.worksheet_assignment_groups enable row level security;

-- Professeur ou admin, sur une distribution qu'il voit. `is_teacher_or_admin` d'abord : un élève
-- voit ses distributions, il ne doit voir aucun de leurs groupes.
create policy "Teachers and admins manage distribution groups"
	on public.worksheet_assignment_groups for all
	to authenticated
	using (
		public.is_teacher_or_admin()
		and exists (select 1 from public.worksheet_assignments wa where wa.id = assignment_id)
	)
	with check (
		public.is_teacher_or_admin()
		and exists (select 1 from public.worksheet_assignments wa where wa.id = assignment_id)
	);

-- Les DEUX révocations : le baseline pose des droits par défaut pour `anon` ET `authenticated` ;
-- `ALL` inclut TRUNCATE, qui ignore la RLS.
revoke all on public.worksheet_assignment_groups from public, anon, authenticated;
grant select, insert, update, delete on public.worksheet_assignment_groups to authenticated;

-- ---------------------------------------------------------------------------
-- 2. Les élèves d'un groupe de distribution
-- ---------------------------------------------------------------------------
create table public.worksheet_assignment_group_members (
	group_id uuid not null,
	assignment_id uuid not null,
	student_id uuid not null references public.profiles (id) on delete cascade,
	created_at timestamptz not null default now(),
	-- Un élève est dans UN groupe au plus de la distribution (ADR 0054 point 8)
	constraint worksheet_assignment_group_members_pkey primary key (assignment_id, student_id),
	constraint worksheet_assignment_group_members_group foreign key (group_id, assignment_id)
		references public.worksheet_assignment_groups (id, assignment_id) on delete cascade
);

comment on table public.worksheet_assignment_group_members is
	'Élèves d''un groupe de distribution (ADR 0054) : un groupe au plus par élève et par distribution. Jamais lus par un élève ; l''élève lit son réglage par student_assignment_view.';

create index worksheet_assignment_group_members_group
	on public.worksheet_assignment_group_members (group_id);
create index worksheet_assignment_group_members_student
	on public.worksheet_assignment_group_members (student_id);

-- Seul un élève ACTIF de la classe de la distribution entre dans un groupe : WG004.
-- SECURITY INVOKER, même raison que les règles du groupe.
create function public.worksheet_assignment_group_members_eleve_de_la_classe()
returns trigger
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
begin
	if not exists (
		select 1
		from worksheet_assignment_classes wac
		join class_members cm on cm.class_id = wac.class_id
		where wac.assignment_id = new.assignment_id
			and cm.student_id = new.student_id
			and cm.status = 'active'
	) then
		raise exception 'student is not an active member of the class' using errcode = 'WG004';
	end if;
	return new;
end;
$$;

revoke all on function public.worksheet_assignment_group_members_eleve_de_la_classe()
	from public, anon, authenticated;

create trigger worksheet_assignment_group_members_eleve_de_la_classe
	before insert or update on public.worksheet_assignment_group_members
	for each row execute function public.worksheet_assignment_group_members_eleve_de_la_classe();

alter table public.worksheet_assignment_group_members enable row level security;

create policy "Teachers and admins manage distribution group members"
	on public.worksheet_assignment_group_members for all
	to authenticated
	using (
		public.is_teacher_or_admin()
		and exists (select 1 from public.worksheet_assignments wa where wa.id = assignment_id)
	)
	with check (
		public.is_teacher_or_admin()
		and exists (select 1 from public.worksheet_assignments wa where wa.id = assignment_id)
	);

revoke all on public.worksheet_assignment_group_members from public, anon, authenticated;
grant select, insert, update, delete on public.worksheet_assignment_group_members to authenticated;

-- ---------------------------------------------------------------------------
-- 3. La classe retirée de la distribution emporte ses groupes
-- ---------------------------------------------------------------------------
-- Les groupes sont faits des élèves d'UNE classe : la distribution qui change de classe (ou passe
-- à des élèves choisis) les perd.
--
-- SECURITY DEFINER (propriétaire postgres, EXECUTE retiré), comme `class_member_quitte_ses_groupes`
-- depuis 20261211121641 : un effacement en cascade (compte supprimé → classes → jonction) tourne
-- sous `supabase_auth_admin`, sans droit sur les tables neuves. Pas de garde d'appelant : n'efface
-- que les groupes de la distribution dont l'appelant vient, sous SA RLS, de retirer la classe.
create function public.worksheet_assignment_class_retire_les_groupes()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
begin
	delete from worksheet_assignment_groups where assignment_id = old.assignment_id;
	return null;
end;
$$;

revoke all on function public.worksheet_assignment_class_retire_les_groupes()
	from public, anon, authenticated;

create trigger worksheet_assignment_classes_sans_groupes
	after delete or update of class_id, assignment_id on public.worksheet_assignment_classes
	for each row execute function public.worksheet_assignment_class_retire_les_groupes();

-- ---------------------------------------------------------------------------
-- 4. Fixer les groupes d'une distribution, d'un seul geste
-- ---------------------------------------------------------------------------
-- La liste donnée devient celle de la distribution : les groupes sont remplacés (noms, réglages,
-- élèves). `p_groups` : tableau de { name, worksheet_track_id, guidance_level, student_ids[] }.
-- Tout ou rien : un élève hors de la classe (WG004), une déclinaison d'une autre fiche (WG001),
-- un nom en double ou un élève dans deux groupes (23505) annulent tout. Liste vide : la
-- distribution ne différencie plus.
--
-- SECURITY INVOKER : la RLS s'applique à chaque lecture et écriture. Le verrou de la distribution
-- demande l'UPDATE (RLS du prof qui la modifie) : un élève reçoit WG005, sans rien apprendre.
create function public.set_worksheet_assignment_groups(p_assignment_id uuid, p_groups jsonb)
returns void
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
declare
	v_group jsonb;
	v_position bigint;
	v_group_id uuid;
begin
	if p_groups is null or jsonb_typeof(p_groups) <> 'array' then
		raise exception 'groups must be an array' using errcode = '22023';
	end if;
	if jsonb_array_length(p_groups) > 12 then
		raise exception 'a distribution has at most 12 groups' using errcode = 'WG003';
	end if;

	perform 1 from worksheet_assignments where id = p_assignment_id for update;
	if not found then
		raise exception 'distribution not found' using errcode = 'WG005';
	end if;

	delete from worksheet_assignment_groups where assignment_id = p_assignment_id;

	for v_group, v_position in
		select e.value, e.ordinality from jsonb_array_elements(p_groups) with ordinality as e
	loop
		if jsonb_typeof(coalesce(v_group -> 'student_ids', '[]'::jsonb)) <> 'array'
			or jsonb_array_length(coalesce(v_group -> 'student_ids', '[]'::jsonb)) > 200 then
			raise exception 'too many students' using errcode = 'WG006';
		end if;

		insert into worksheet_assignment_groups
			(assignment_id, name, worksheet_track_id, guidance_level, position)
		values (
			p_assignment_id,
			v_group ->> 'name',
			(v_group ->> 'worksheet_track_id')::uuid,
			v_group ->> 'guidance_level',
			v_position
		)
		returning id into v_group_id;

		insert into worksheet_assignment_group_members (group_id, assignment_id, student_id)
		select v_group_id, p_assignment_id, s.id::uuid
		from jsonb_array_elements_text(coalesce(v_group -> 'student_ids', '[]'::jsonb)) as s (id);
	end loop;
end;
$$;

revoke all on function public.set_worksheet_assignment_groups(uuid, jsonb) from public, anon, authenticated;
grant execute on function public.set_worksheet_assignment_groups(uuid, jsonb) to authenticated;

-- ---------------------------------------------------------------------------
-- 5. L'ancien élève garde le réglage de son groupe du jour de son départ (Q8)
-- ---------------------------------------------------------------------------
-- La version et la déclinaison de la distribution au départ sont déjà dans l'historique (Q30).
-- Ce qui manque : le réglage de son GROUPE à ce moment-là, que le prof peut changer ensuite, ou
-- dont il peut le sortir. Une ligne par distribution de la classe et par départ ; sans groupe,
-- déclinaison et guidage vides (le reste de la classe : la règle de l'historique s'applique).
create table public.worksheet_assignment_departure_groups (
	id uuid primary key default gen_random_uuid(),
	assignment_id uuid not null references public.worksheet_assignments (id) on delete cascade,
	student_id uuid not null references public.profiles (id) on delete cascade,
	class_id uuid not null references public.classes (id) on delete cascade,
	-- Déclinaison supprimée ensuite : vide, l'élève revient à celle de l'historique
	worksheet_track_id uuid references public.worksheet_tracks (id) on delete set null,
	guidance_level text
		constraint worksheet_assignment_departure_groups_guidance_level_check
			check (guidance_level in ('guided', 'intermediate', 'autonomous')),
	departed_at timestamptz not null default clock_timestamp()
);

comment on table public.worksheet_assignment_departure_groups is
	'Réglage du groupe d''un élève dans chaque distribution de sa classe au moment de la quitter (ADR 0054, Q8) ; vide sans groupe. Écrite par le déclencheur seul ; lue par student_assignment_view seulement.';

create index worksheet_assignment_departure_groups_lookup
	on public.worksheet_assignment_departure_groups (assignment_id, student_id, departed_at);
create index worksheet_assignment_departure_groups_student
	on public.worksheet_assignment_departure_groups (student_id);
create index worksheet_assignment_departure_groups_track
	on public.worksheet_assignment_departure_groups (worksheet_track_id);

alter table public.worksheet_assignment_departure_groups enable row level security;

-- Aucune policy : ni le prof ni l'élève ne la lisent ni ne l'écrivent
revoke all on public.worksheet_assignment_departure_groups from public, anon, authenticated;
grant all on public.worksheet_assignment_departure_groups to service_role;

-- Au départ (adhésion archivée, déplacée, changée de titulaire) : une ligne par distribution de la
-- classe, avec le réglage du groupe de l'élève s'il en a un ; puis il sort de ces groupes.
--
-- SECURITY DEFINER (propriétaire postgres, EXECUTE retiré) : écrit une table fermée à l'appelant,
-- et tourne sous tous ceux qui archivent une adhésion (professeur, admin, fonctions de fin
-- d'année, service_role). Pas de garde d'appelant : n'écrit que ce que lisait l'ancien titulaire
-- de l'adhésion que l'appelant vient, sous SA RLS, de modifier ; rien n'est rendu à l'appelant.
create function public.class_member_garde_son_groupe()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
begin
	-- Retiré de la classe (DELETE) : il ne relit plus rien, rien à noter. Et l'insertion échouerait
	-- quand la suppression vient de son compte (clé vers `profiles` en cours d'effacement).
	if tg_op = 'UPDATE' then
	insert into worksheet_assignment_departure_groups
		(assignment_id, student_id, class_id, worksheet_track_id, guidance_level)
	select wa.id, old.student_id, old.class_id, g.worksheet_track_id, g.guidance_level
	from worksheet_assignment_classes wac
	join worksheet_assignments wa on wa.id = wac.assignment_id
	left join worksheet_assignment_group_members m
		on m.assignment_id = wa.id and m.student_id = old.student_id
	left join worksheet_assignment_groups g on g.id = m.group_id
	where wac.class_id = old.class_id;
	end if;

	-- Puis il sort de ses groupes de distribution : son réglage est noté, et une ligne restée
	-- ferait refuser (WG004) le prochain enregistrement des groupes par le prof. Revenu dans la
	-- classe, il est dans le reste de la classe.
	delete from worksheet_assignment_group_members m
	using worksheet_assignment_classes wac
	where wac.assignment_id = m.assignment_id
		and wac.class_id = old.class_id
		and m.student_id = old.student_id;
	return null;
end;
$$;

revoke all on function public.class_member_garde_son_groupe() from public, anon, authenticated;

create trigger class_members_garde_son_groupe
	after update on public.class_members
	for each row
	when (
		(old.status = 'active' and new.status <> 'active')
		or old.class_id is distinct from new.class_id
		or old.student_id is distinct from new.student_id
	)
	execute function public.class_member_garde_son_groupe();

-- Retiré de la classe par suppression de l'adhésion : il sort aussi de ses groupes de distribution
-- (audit du 2026-12-11 : sinon le prochain enregistrement des groupes est refusé, WG004)
create trigger class_members_supprime_garde_son_groupe
	after delete on public.class_members
	for each row execute function public.class_member_garde_son_groupe();

-- ---------------------------------------------------------------------------
-- 6. Ce que l'élève lit d'une distribution : son groupe
-- ---------------------------------------------------------------------------
-- Une colonne de plus (`guidance_level`) : le type rendu change, il faut recréer. Les corps SQL
-- qui l'appellent (prédicats, numéros) ne sont pas liés à elle en base et lisent les colonnes par
-- leur nom.
drop function public.student_assignment_views(uuid[]);
drop function public.student_assignment_view(uuid);

-- La version, la déclinaison et le guidage qu'auth.uid() lit par la distribution : au plus une
-- ligne.
-- - Élève de la classe (membre actif d'une classe active) ou élève choisi : la version actuelle ;
--   la déclinaison et le guidage de SON groupe, sinon ceux de la distribution (le reste de la
--   classe).
-- - Inscrit dans une classe FERMÉE sans en être parti (Q34) : de même.
-- - Ancien membre : la version de son dernier départ (historique, Q30) ; la déclinaison et le
--   guidage de son groupe à ce départ (Q8), sinon la déclinaison de l'historique et le guidage de
--   la distribution.
create function public.student_assignment_view(p_assignment_id uuid)
returns table (worksheet_version_id uuid, worksheet_track_id uuid, guidance_level text)
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select v.worksheet_version_id, v.worksheet_track_id, v.guidance_level
	from worksheet_assignments wa
	-- Le réglage de son groupe dans la distribution, s'il en a un
	left join lateral (
		select g.worksheet_track_id, g.guidance_level
		from worksheet_assignment_group_members m
		join worksheet_assignment_groups g on g.id = m.group_id
		where m.assignment_id = wa.id
			and m.student_id = auth.uid()
	) mine on true
	cross join lateral (
		select
			wa.worksheet_version_id,
			coalesce(mine.worksheet_track_id, wa.worksheet_track_id) as worksheet_track_id,
			coalesce(mine.guidance_level, wa.guidance_level) as guidance_level,
			0 as rang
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
		select
			wa.worksheet_version_id,
			coalesce(mine.worksheet_track_id, wa.worksheet_track_id),
			coalesce(mine.guidance_level, wa.guidance_level),
			1 as rang
		where exists (select 1 from public.student_former_departures(wa.id) d where not d.departed)
		union all
		select
			h.worksheet_version_id,
			coalesce(snap.worksheet_track_id, h.worksheet_track_id),
			coalesce(snap.guidance_level, wa.guidance_level),
			2 as rang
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
		-- Le réglage de son groupe au dernier départ (Q8) ; sans groupe, ou départ d'avant cette
		-- migration : la déclinaison de l'historique et le guidage de la distribution
		left join lateral (
			select s.worksheet_track_id, s.guidance_level
			from worksheet_assignment_departure_groups s
			where s.assignment_id = wa.id
				and s.student_id = auth.uid()
			order by s.departed_at desc
			limit 1
		) snap on true
		order by rang
		limit 1
	) v
	where wa.id = p_assignment_id
		and wa.status = 'active'
		and (wa.available_from is null or wa.available_from <= now());
$$;

revoke all on function public.student_assignment_view(uuid) from public, anon, authenticated;
grant execute on function public.student_assignment_view(uuid) to service_role;

-- Pour les routes de l'élève : la vue de chacune des distributions données (500 au plus) ; une
-- distribution qu'il n'atteint pas n'a pas de ligne. Aucun nom ni identifiant de groupe.
create function public.student_assignment_views(p_assignment_ids uuid[])
returns table (
	assignment_id uuid,
	worksheet_version_id uuid,
	worksheet_track_id uuid,
	guidance_level text
)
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
	select a.id, v.worksheet_version_id, v.worksheet_track_id, v.guidance_level
	from unnest(p_assignment_ids) as a (id)
	cross join lateral public.student_assignment_view(a.id) v;
end;
$$;

revoke all on function public.student_assignment_views(uuid[]) from public, anon;
grant execute on function public.student_assignment_views(uuid[]) to authenticated, service_role;

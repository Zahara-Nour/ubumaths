-- ============================================================================
-- Donner une série à des élèves choisis
-- ============================================================================
-- Chantier donner-serie (docs/wip/donner-serie-progress.md), validé par David le 2026-12-25.
-- Le prof donne SA série à des élèves (jamais à une classe : ADR 0053, cahier de texte). Elle
-- arrive dans « Mon travail ». « Fait » = un passage terminé, même avec des erreurs.
--
-- ── QUESTION D'ACCÈS ────────────────────────────────────────────────────────
-- Qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
--   · Le PROF : à qui ses séries sont données, et le résultat de chaque passage terminé.
--   · L'ÉLÈVE : ce qui lui est donné (titre, consigne, échéance) et ses passages. Jamais ceux
--     d'un autre, ni qui d'autre a la série. La table `series` lui reste fermée : le titre
--     passe par `get_my_series_assignments`, qui ne regarde que `auth.uid()`.
--   · L'ADMIN, un autre élève, anon : rien.
-- ÉCRITURE : le prof donne et retire ; un passage est écrit par le serveur seul (client service).
--
-- ── SUPPRESSIONS ────────────────────────────────────────────────────────────
--   · une série donnée ne se supprime pas (FK NO ACTION, 23503) ;
--   · retirer une série efface ses passages (l'avancement repart de zéro si elle est redonnée) ;
--     les réponses de l'élève (`skill_attempts`) ne sont pas touchées ;
--   · supprimer un compte d'élève efface ce qui lui était donné et ses passages.
--
-- ── ADDITIVE ────────────────────────────────────────────────────────────────
-- Deux tables et une fonction neuves ; aucune donnée ni policy existante touchée.
--
-- ── ROLLBACK ────────────────────────────────────────────────────────────────
--   drop function if exists public.get_my_series_assignments();
--   drop table if exists public.series_assignment_runs;
--   drop table if exists public.series_assignments;

create table public.series_assignments (
	id uuid primary key default gen_random_uuid(),
	series_id uuid not null references public.series(id),
	student_id uuid not null references public.profiles(id) on delete cascade,
	assigned_by uuid not null references public.profiles(id) on delete cascade,
	due_date date,
	note text check (char_length(note) between 1 and 500),
	created_at timestamptz not null default now(),
	constraint series_assignments_serie_eleve_uniq unique (series_id, student_id)
);

comment on table public.series_assignments is
	'Série donnée à un élève (chantier donner-serie). Lue par le prof et par l''élève concerné.';

create index series_assignments_student_id_idx on public.series_assignments (student_id);
create index series_assignments_assigned_by_idx on public.series_assignments (assigned_by);

create table public.series_assignment_runs (
	id uuid primary key default gen_random_uuid(),
	assignment_id uuid not null references public.series_assignments(id) on delete cascade,
	student_id uuid not null references public.profiles(id) on delete cascade,
	-- Questions corrigées ; les cartes de cours, auto-évaluées, n'y comptent pas (0 possible).
	total_questions integer not null check (total_questions between 0 and 500),
	correct_answers integer not null,
	missed_template_ids uuid[] not null default '{}' check (cardinality(missed_template_ids) <= 500),
	created_at timestamptz not null default now(),
	constraint series_assignment_runs_justes check (correct_answers between 0 and total_questions)
);

comment on table public.series_assignment_runs is
	'Passage terminé d''une série donnée : résultat corrigé par le navigateur, pas une note. Écrit par le serveur seul.';

create index series_assignment_runs_assignment_idx
	on public.series_assignment_runs (assignment_id, created_at);
create index series_assignment_runs_student_id_idx on public.series_assignment_runs (student_id);

alter table public.series_assignments enable row level security;
alter table public.series_assignment_runs enable row level security;

revoke all on public.series_assignments, public.series_assignment_runs
	from public, anon, authenticated;
grant select, insert, delete on public.series_assignments to authenticated;
grant select on public.series_assignment_runs to authenticated;
grant all on public.series_assignments, public.series_assignment_runs to service_role;

create policy "series_assignments_select_teacher" on public.series_assignments
	for select to authenticated
	using ((select public.is_teacher()));

create policy "series_assignments_select_own" on public.series_assignments
	for select to authenticated
	using (student_id = (select auth.uid()));

-- Le prof donne, à son nom, une série à lui, à un élève inscrit dans une classe.
create policy "series_assignments_insert_teacher" on public.series_assignments
	for insert to authenticated
	with check (
		assigned_by = (select auth.uid())
		and (select public.is_teacher())
		and public.is_series_owner(series_id)
		and exists (
			select 1
			from public.class_members cm
			join public.profiles p on p.id = cm.student_id
			where cm.student_id = series_assignments.student_id
				and cm.status = 'active'
				and p.role = 'student'::public.user_role
		)
	);

create policy "series_assignments_delete_teacher" on public.series_assignments
	for delete to authenticated
	using (assigned_by = (select auth.uid()) and (select public.is_teacher()));

create policy "series_assignment_runs_select_teacher" on public.series_assignment_runs
	for select to authenticated
	using ((select public.is_teacher()));

create policy "series_assignment_runs_select_own" on public.series_assignment_runs
	for select to authenticated
	using (student_id = (select auth.uid()));

create function public.get_my_series_assignments()
	returns table (
		id uuid,
		series_id uuid,
		title text,
		note text,
		due_date date,
		created_at timestamptz
	)
	language sql
	stable
	security definer
	set search_path to 'public', 'pg_temp'
as $function$
	select a.id, a.series_id, s.title, a.note, a.due_date, a.created_at
	from public.series_assignments a
	join public.series s on s.id = a.series_id
	where a.student_id = auth.uid()
	order by a.created_at, a.id;
$function$;

comment on function public.get_my_series_assignments() is
	'Séries données à l''élève connecté (auth.uid(), aucun paramètre) : titre, consigne, échéance. La table series lui reste fermée.';

revoke all on function public.get_my_series_assignments() from public, anon;
grant execute on function public.get_my_series_assignments() to authenticated;

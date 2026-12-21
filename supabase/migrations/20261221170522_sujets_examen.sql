-- ============================================================================
-- Sujets d'examen (ADR 0058, chantier annales-bac, PR 3)
-- ============================================================================
--
-- Un sujet d'examen est une fiche structurée qui regroupe ses exercices
-- numérotés : examen (`source_types` : Bac, Concours, Épreuve anticipée…),
-- année, mois, centre, jour, précision. Ex. « Bac 2025 Métropole juin J1 ».
--
--   exam_papers                     la liste des sujets ;
--   exercises.exam_paper_id         le sujet d'un exercice ;
--   exercises.exam_exercise_number  son numéro dans le sujet (unique par sujet).
--
-- Relevé des 103 sujets d'annales 2021–2026 (journal, § « PR 3 ») :
--   - centre facultatif (sujets zéro, sujets de mars 2021) ;
--   - jour facultatif (sujets de 2021, une seule épreuve) ;
--   - précision facultative, liste fermée (David, 2026-12-21) : secours,
--     groupe 1, groupe 2, sujet dévoilé, sujet zéro ;
--   - le mois distingue la session de septembre de celle de juin : il paraît
--     toujours dans le texte.
-- Sujet en double = mêmes six champs, centre sans tenir compte de la casse,
-- champs absents comptés égaux.
--
-- TEXTE DE LA SOURCE ÉCRIT EN BASE (David, 2026-12-21) : un exercice qui a un
-- sujet reçoit dans `exercises.source` « Bac 2025 Métropole juin J1 · exercice 2 »
-- (trigger BEFORE), et l'admin qui corrige un sujet fait réécrire le texte de
-- ses exercices (trigger AFTER, SECURITY DEFINER : l'admin n'écrit pas les
-- exercices du prof). Toutes les lectures de `source` (page élève, PDF,
-- bibliothèque, recherche par mots via `search_text`, sauvegarde) restent
-- telles quelles. Sans sujet, `source` reste le texte libre.
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-21) — qui pourra lire quoi,
-- qu'il ne pouvait pas lire avant ?
--   - sujets d'examen : liste de référence sans donnée personnelle (pas même
--     son auteur), lisible par tous, même sans compte (comme `source_types`) ;
--     créés par le prof (depuis l'éditeur d'un exercice) ou l'admin ; modifiés
--     et supprimés par l'admin seul ; un sujet qui a des exercices ne se
--     supprime pas (clé étrangère RESTRICT) ;
--   - sujet et numéro d'un exercice : colonnes de `exercises`, lues et écrites
--     sous ses policies actuelles (inchangées) ;
--   - aucune donnée d'élève lue en plus.
--
-- Additive : une table neuve, deux colonnes facultatives sur `exercises`, aucune
-- ligne existante modifiée (aucun exercice n'a encore de sujet).
--
-- ROLLBACK :
--   drop trigger if exists exam_papers_rewrite_sources on public.exam_papers;
--   drop trigger if exists exercises_exam_source on public.exercises;
--   alter table public.exercises
--     drop column if exists exam_exercise_number,
--     drop column if exists exam_paper_id;
--   drop function if exists public.exam_papers_rewrite_sources();
--   drop function if exists public.exercises_exam_source();
--   drop function if exists public.exam_paper_label(public.exam_papers);
--   drop table if exists public.exam_papers;
-- ============================================================================

-- ============================================================================
-- 1. La liste des sujets
-- ============================================================================

create table public.exam_papers (
	id uuid primary key default gen_random_uuid(),
	source_type_id uuid not null references public.source_types (id) on delete restrict,
	year smallint not null,
	month smallint not null,
	centre text,
	day smallint,
	variant text,
	created_at timestamptz not null default now(),

	constraint exam_papers_year_range check (year between 2000 and 2100),
	constraint exam_papers_month_range check (month between 1 and 12),
	constraint exam_papers_day_range check (day between 1 and 3),
	constraint exam_papers_centre_format check (
		centre is null
		or (btrim(centre) <> '' and centre = btrim(centre) and char_length(centre) <= 60
			-- ni caractère de contrôle ni renversement de sens (texte lu sans compte)
			and centre !~ '[[:cntrl:]\u200e\u200f\u202a-\u202e\u2066-\u2069]')
	),
	constraint exam_papers_variant_valid check (
		variant in ('secours', 'groupe-1', 'groupe-2', 'devoile', 'sujet-zero')
	)
);

comment on table public.exam_papers is
	'Sujets d''examen (ADR 0058) : examen, année, mois, centre, jour, précision. Liste de référence lue par tous ; créée par le prof ou l''admin, modifiée et supprimée par l''admin.';
comment on column public.exam_papers.variant is
	'Précision facultative : secours, groupe-1, groupe-2, devoile (sujet dévoilé), sujet-zero.';

-- Sujet en double : mêmes six champs ; centre sans casse ; absents comptés égaux.
create unique index exam_papers_unique_paper on public.exam_papers (
	source_type_id,
	year,
	month,
	lower(coalesce(centre, '')),
	coalesce(day, 0),
	coalesce(variant, '')
);

-- ============================================================================
-- 2. Le nom d'un sujet (« Bac 2025 Métropole juin J1 (secours) »)
-- ============================================================================
-- Champ calculé (PostgREST) : `select('id, exam_paper_label')`. Seul endroit où
-- ce texte se fabrique ; les triggers ci-dessous l'emploient aussi.

create function public.exam_paper_label(paper public.exam_papers)
returns text
language sql
stable
set search_path = ''
as $$
	select concat_ws(
		' ',
		(select st.name from public.source_types st where st.id = paper.source_type_id),
		paper.year::text,
		paper.centre,
		(array[
			'janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août',
			'septembre', 'octobre', 'novembre', 'décembre'
		])[paper.month],
		'J' || paper.day::text,
		'(' || case paper.variant
			when 'secours' then 'secours'
			when 'groupe-1' then 'groupe 1'
			when 'groupe-2' then 'groupe 2'
			when 'devoile' then 'sujet dévoilé'
			when 'sujet-zero' then 'sujet zéro'
		end || ')'
	);
$$;

comment on function public.exam_paper_label(public.exam_papers) is
	'Nom d''un sujet d''examen : « Bac 2025 Métropole juin J1 (secours) ». Le texte de la source d''un exercice y ajoute « · exercice n ».';

grant execute on function public.exam_paper_label(public.exam_papers) to anon, authenticated, service_role;

-- ============================================================================
-- 3. Le sujet d'un exercice
-- ============================================================================

alter table public.exercises
	add column exam_paper_id uuid references public.exam_papers (id) on delete restrict,
	add column exam_exercise_number smallint,
	add constraint exercises_exam_paper_with_number check (
		(exam_paper_id is null) = (exam_exercise_number is null)
	),
	add constraint exercises_exam_exercise_number_range check (exam_exercise_number between 1 and 20),
	add constraint exercises_exam_exercise_unique unique (exam_paper_id, exam_exercise_number);

comment on column public.exercises.exam_paper_id is
	'Sujet d''examen de l''exercice (ADR 0058) ; avec lui, `source` est écrit par la base.';
comment on column public.exercises.exam_exercise_number is
	'Numéro de l''exercice dans son sujet d''examen, unique par sujet.';

-- Texte de la source : écrit par la base quand l'exercice a un sujet. INVOKER :
-- il ne lit que `exam_papers` et `source_types`, lisibles par tous.
create function public.exercises_exam_source()
returns trigger
language plpgsql
set search_path = ''
as $$
declare
	paper public.exam_papers;
begin
	if new.exam_paper_id is null then
		return new;
	end if;
	select * into paper from public.exam_papers where id = new.exam_paper_id;
	if found then
		new.source := public.exam_paper_label(paper) || ' · exercice ' || new.exam_exercise_number::text;
	end if;
	return new;
end;
$$;

revoke execute on function public.exercises_exam_source() from public, anon, authenticated;

create trigger exercises_exam_source
	before insert or update of exam_paper_id, exam_exercise_number, source on public.exercises
	for each row execute function public.exercises_exam_source();

-- Sujet corrigé par l'admin : le texte de ses exercices suit. DEFINER : l'admin
-- n'a pas le droit d'écrire les exercices du prof ; la fonction ne touche que
-- `source` des exercices de CE sujet, sans paramètre venu de l'appelant. Garde
-- d'appelant : un compte connecté qui n'est pas admin est refusé, même si une
-- policy UPDATE venait un jour à s'élargir (service et migrations passent).
create function public.exam_papers_rewrite_sources()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
begin
	if coalesce(auth.role(), '') in ('anon', 'authenticated') and not public.is_admin() then
		raise exception 'Correction du sujet refusée : droits insuffisants.'
			using errcode = 'insufficient_privilege';
	end if;
	update public.exercises e
	   set source = public.exam_paper_label(new) || ' · exercice ' || e.exam_exercise_number::text
	 where e.exam_paper_id = new.id;
	return null;
end;
$$;

alter function public.exam_papers_rewrite_sources() owner to postgres;
revoke execute on function public.exam_papers_rewrite_sources() from public, anon, authenticated;

create trigger exam_papers_rewrite_sources
	after update on public.exam_papers
	for each row execute function public.exam_papers_rewrite_sources();

create index idx_exercises_exam_paper on public.exercises (exam_paper_id)
	where exam_paper_id is not null;

-- ============================================================================
-- 4. Accès
-- ============================================================================

alter table public.exam_papers enable row level security;

revoke all on public.exam_papers from public, anon, authenticated;
grant select on public.exam_papers to anon, authenticated;
grant insert, update, delete on public.exam_papers to authenticated;
grant all on public.exam_papers to service_role;

create policy "Anyone can read exam papers"
	on public.exam_papers for select
	to anon, authenticated
	using (true);

create policy "Teachers and admins can create exam papers"
	on public.exam_papers for insert
	to authenticated
	with check (
		exists (
			select 1 from public.profiles p
			where p.id = auth.uid()
				and p.role in ('teacher'::public.user_role, 'admin'::public.user_role)
		)
	);

create policy "Admins can update exam papers"
	on public.exam_papers for update
	to authenticated
	using (public.is_admin())
	with check (public.is_admin());

create policy "Admins can delete exam papers"
	on public.exam_papers for delete
	to authenticated
	using (public.is_admin());

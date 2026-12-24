-- Retrait des anciens champs de classement d'un exercice (ADR 0058, chantier annales-bac, PR 9b ;
-- accord de David le 2026-12-24)
-- =============================================================================
-- DESTRUCTIVE. Partent : `exercises.topic` (thème libre), `exercises.grades` (niveaux cochés),
-- `exercise_classifications.is_primary` (notion principale), leurs index et contrainte, et les deux
-- fonctions gardées pour la version du site d'avant la 9a (`get_exercise_by_share_token`,
-- `search_exercises`). Plus rien ne les lit depuis la version 0.176.1, en ligne.
--
-- Remplaçants : thèmes choisis (`exercise_theme_links`), niveau calculé (`exercise_levels`), ordre des
-- notions (`position`). Avant le retrait, un exercice de l'ancien thème « Suites » sans aucun thème
-- choisi reçoit le thème « Suites » (17 en prod).
-- Copie des anciennes valeurs : `data/annales-bac/anciens-champs-exercices.json`.
--
-- QUESTION D'ACCÈS : personne ne lit rien de nouveau ; aucune policy ni aucun droit ne change.
--
-- Retour arrière : la forme seulement, les valeurs se reprennent dans la copie ci-dessus.
-- `search_exercises` : rejouer sa définition (20261221221812) ; `search_exercise_bank` la remplace.
-- ROLLBACK:BEGIN
-- alter table public.exercises add column if not exists topic text;
-- alter table public.exercises add column if not exists grades text[];
-- alter table public.exercises drop constraint if exists exercises_valid_grades;
-- alter table public.exercises add constraint exercises_valid_grades
-- 	check (public.is_valid_grade_array(grades));
-- create index if not exists idx_exercises_grades on public.exercises using gin (grades);
-- create index if not exists idx_exercises_topic on public.exercises (topic);
-- create index if not exists idx_exercises_topic_fulltext on public.exercises (topic)
-- 	where topic is not null;
-- alter table public.exercise_classifications
-- 	add column if not exists is_primary boolean not null default false;
-- -- L'étoile était toujours sur la première notion (relevé en prod : 946 sur 946)
-- update public.exercise_classifications c set is_primary = true
-- 	where (c.exercise_id, c.node_id) in (
-- 		select distinct on (exercise_id) exercise_id, node_id
-- 		from public.exercise_classifications order by exercise_id, position, created_at, node_id
-- 	) and not exists (
-- 		select 1 from public.exercise_classifications d
-- 		where d.exercise_id = c.exercise_id and d.is_primary
-- 	);
-- create unique index if not exists exercise_classifications_one_primary
-- 	on public.exercise_classifications (exercise_id) where is_primary;
-- create or replace function public.get_exercise_by_share_token(p_token text)
-- returns table (
-- 	id uuid,
-- 	title text,
-- 	source text,
-- 	grades text[],
-- 	topic text,
-- 	created_at timestamptz,
-- 	updated_at timestamptz,
-- 	created_by uuid,
-- 	is_public boolean,
-- 	variables jsonb,
-- 	distribution_mode text,
-- 	slug text,
-- 	resources jsonb,
-- 	category text,
-- 	source_type_id uuid,
-- 	search_indexed boolean,
-- 	translations jsonb,
-- 	variations jsonb,
-- 	shared jsonb,
-- 	generic_functions text[]
-- )
-- language plpgsql
-- security definer
-- set search_path = public, pg_temp
-- as $$
-- #variable_conflict use_column
-- declare
-- 	v_exercise_id uuid;
-- begin
-- 	-- Le jeton exact, actif et non expiré, sinon rien.
-- 	select t.exercise_id into v_exercise_id
-- 	from public.exercise_share_tokens t
-- 	where t.token = p_token
-- 		and t.is_active = true
-- 		and (t.expires_at is null or t.expires_at > now());
--
-- 	if v_exercise_id is null then
-- 		return; -- aucune ligne : jeton inconnu, révoqué ou expiré
-- 	end if;
--
-- 	-- Comptage des accès (incrément atomique dans l'UPDATE).
-- 	update public.exercise_share_tokens t
-- 	set last_accessed_at = now(),
-- 		access_count = coalesce(t.access_count, 0) + 1
-- 	where t.token = p_token;
--
-- 	-- Hors fiche : le contenu de la DERNIÈRE version (ADR 0044).
-- 	return query
-- 	select
-- 		e.id, e.title, e.source, e.grades, e.topic, e.created_at, e.updated_at, e.created_by,
-- 		e.is_public, e.variables, e.distribution_mode, e.slug, e.resources, e.category,
-- 		e.source_type_id, e.search_indexed, e.translations,
-- 		dv.variations, dv.shared, dv.generic_functions
-- 	from public.exercises e
-- 	left join lateral (
-- 		select v.variations, v.shared, v.generic_functions
-- 		from public.exercise_versions v
-- 		where v.exercise_id = e.id
-- 		order by v.number desc
-- 		limit 1
-- 	) dv on true
-- 	where e.id = v_exercise_id;
-- end $$;
-- revoke all on function public.get_exercise_by_share_token(text) from public;
-- grant execute on function public.get_exercise_by_share_token(text)
-- 	to anon, authenticated, service_role;
-- ROLLBACK:END

set local lock_timeout = '10s';

-- 1. Le thème « Suites » aux exercices que seul l'ancien thème libre classait
insert into public.exercise_theme_links (exercise_id, theme_id)
select e.id, t.id
from public.exercises e
join public.exercise_themes t on t.key = 'suites'
where e.topic = 'Suites'
	and not exists (select 1 from public.exercise_theme_links l where l.exercise_id = e.id);

-- 2. Fonctions de la version du site d'avant
drop function public.get_exercise_by_share_token(text);
-- `if exists` : le retour arrière ci-dessus ne la remet pas, la migration doit pouvoir être rejouée
drop function if exists public.search_exercises(
	boolean, text, text, text, text[], uuid[], uuid[], text, boolean, text, integer, text, text,
	boolean, text, boolean, integer, integer
);

-- 3. Colonnes ; leurs index et la contrainte `exercises_valid_grades` partent avec elles
alter table public.exercises
	drop column topic,
	drop column grades;
alter table public.exercise_classifications
	drop column is_primary;
comment on table public.exercise_classifications is
	'Rangement d''un exercice dans un ou plusieurs nœuds (notion ou sous-notion) de l''arbre, dans l''ordre de `position`.';

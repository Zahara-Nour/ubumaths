-- L222 : recherche de la banque d'exercices (titre ou source), sans majuscules ni accents.
--
-- Avant : `getExercises` / `getTeacherExercises` passaient `to_tsvector(…)` comme nom de colonne
-- à PostgREST → 500 (« column exercises.to_tsvector does not exist ») à chaque recherche.
-- Décision de David (2026-12-19) : « equation » trouve « Équation », un morceau de mot suffit.
--
-- Question d'accès : personne ne lit rien de nouveau. `search_text` est calculée à partir de
-- `title` et `source`, déjà lisibles par qui lit la ligne, sous les mêmes policies.
--
-- Additive (fonction + colonne générée). Rollback :
--   alter table public.exercises drop column if exists search_text;
--   drop function if exists public.search_fold(text);

-- `unaccent()` n'est pas IMMUTABLE : impossible dans une colonne générée. Même parti que
-- `tag_slug` (20260908130000) : translittération à la main des lettres du français.
-- ⚠️ Les deux chaînes de `translate` doivent avoir la même longueur (52).
-- Le pendant TypeScript est `foldForSearch` (src/lib/server/exercise-search.ts).
create or replace function public.search_fold(p_text text)
returns text
language sql
immutable
parallel safe
strict
set search_path = public
as $$
	select replace(replace(lower(translate(
		p_text,
		'àáâãäåÀÁÂÃÄÅèéêëÈÉÊËìíîïÌÍÎÏòóôõöÒÓÔÕÖùúûüÙÚÛÜçÇñÑÿŸ',
		'aaaaaaAAAAAAeeeeEEEEiiiiIIIIoooooOOOOOuuuuUUUUcCnNyY'
	)), 'œ', 'oe'), 'æ', 'ae');
$$;

comment on function public.search_fold(text) is
	'Texte replié pour la recherche : minuscules, sans accents (œ → oe, æ → ae). IMMUTABLE pour la colonne générée exercises.search_text. Pendant TypeScript : foldForSearch.';

alter table public.exercises
	add column if not exists search_text text
	generated always as (
		public.search_fold(coalesce(title, '') || ' ' || coalesce(source, ''))
	) stored;

comment on column public.exercises.search_text is
	'Titre et source repliés (search_fold), cherchés par ilike depuis la banque d''exercices (L222).';

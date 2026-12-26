-- Catégorie « technique » : renommage des lignes et contrainte réduite (ADR 0058, chantier
-- annales-bac, PR 1 bis)
-- ============================================================================
--
-- Suite de 20261221094543 : la prod écrit `technique` depuis v0.165.0. On renomme donc les
-- lignes encore en `automatisme` (même sens, nouveau nom), puis la contrainte n'accepte plus
-- que les quatre catégories. Avant cette migration, en prod : 304 `automatisme`,
-- 168 `application`, 10 `synthese`, 5 `recherche` ; aucune autre ancienne valeur.
--
-- Accès : personne ne gagne ni ne perd d'accès. Ni policy ni fonction modifiée ; seule la
-- valeur de `category` change, sans toucher `updated_at` ni l'auteur.
-- Aucune donnée perdue : `automatisme` et `technique` désignent la même catégorie.
--
-- Rollback (le code de v0.165.0 lit les deux valeurs) :
--   alter table public.exercises drop constraint exercises_category_check;
--   alter table public.exercises add constraint exercises_category_check check (category = any (
--     array['technique', 'application', 'synthese', 'recherche',
--           'automatisme', 'adaptation', 'tache_complexe', 'situation_probleme', 'challenge', 'mission']));
--   (les lignes restent en `technique`, ce qui est leur nom voulu ; inutile de les repasser)

-- `updated_at` est tenu par le trigger `exercises_updated_at` (seul trigger d'UPDATE) : on le coupe le temps du renommage, qui n'est pas
-- une modification de l'exercice par son auteur.
alter table public.exercises disable trigger exercises_updated_at;

update public.exercises set category = 'technique' where category = 'automatisme';

alter table public.exercises enable trigger exercises_updated_at;

alter table public.exercises drop constraint exercises_category_check;

alter table public.exercises add constraint exercises_category_check check (
	category = any (array['technique', 'application', 'synthese', 'recherche'])
);

comment on column public.exercises.category is
	'Genre de tâche (ADR 0058) : technique, application, synthese, recherche.';

-- Catégorie « technique » et format d'un exercice (ADR 0058, chantier annales-bac, PR 1)
-- ============================================================================
--
-- 1. Catégorie : « Technique » s'écrit désormais `technique` (l'ancien `automatisme`).
--    TRANSITION : la contrainte accepte `technique` EN PLUS des anciennes valeurs, car le code
--    de prod écrit encore `automatisme` jusqu'au `deploy:prod` de cette PR. Le renommage des
--    lignes (`automatisme` → `technique`) et la contrainte réduite aux quatre valeurs viennent
--    dans une migration suivante, après ce `deploy:prod`.
-- 2. Format : forme de l'énoncé, posée exprès (`classic` par défaut, `mcq`, `true_false`).
--
-- Accès : personne ne gagne ni ne perd d'accès. Une colonne et une contrainte sur `exercises` ;
-- les policies de la table ne changent pas (qui lit l'exercice lit son format, seul l'auteur
-- l'écrit). Additive : aucune donnée modifiée.
--
-- Rollback :
--   alter table public.exercises drop column format;
--   alter table public.exercises drop constraint exercises_category_check;
--   alter table public.exercises add constraint exercises_category_check check (category = any (
--     array['automatisme', 'application', 'adaptation', 'recherche', 'tache_complexe',
--           'situation_probleme', 'challenge', 'mission', 'synthese']));
--   (refusé si une ligne est déjà en `technique` : la repasser en `automatisme` d'abord)

alter table public.exercises drop constraint exercises_category_check;

alter table public.exercises add constraint exercises_category_check check (
	category = any (array[
		'technique', 'application', 'synthese', 'recherche',
		-- anciennes valeurs, retirées après le renommage des lignes
		'automatisme', 'adaptation', 'tache_complexe', 'situation_probleme', 'challenge', 'mission'
	])
);

comment on column public.exercises.category is
	'Genre de tâche (ADR 0058) : technique, application, synthese, recherche. automatisme = ancien nom de technique, le temps du renommage.';

alter table public.exercises
	add column format text not null default 'classic'
	constraint exercises_format_check check (format in ('classic', 'mcq', 'true_false'));

comment on column public.exercises.format is
	'Forme de l''énoncé (ADR 0058) : classic, mcq (QCM), true_false (Vrai ou faux). Posé exprès, jamais déduit.';

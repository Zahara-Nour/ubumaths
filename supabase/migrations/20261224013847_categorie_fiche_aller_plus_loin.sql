-- Catégorie de fiche « Pour aller plus loin » (ADR 0041, amendé le 2026-12-24)
-- =============================================================================
-- Une valeur de plus dans la liste fermée de `worksheets.category` : une fiche
-- d'exercices qui dépasse le programme de la classe (année suivante, au-delà du
-- programme), facultative.
--
-- QUESTION D'ACCÈS — qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
-- Personne : aucune policy, aucun droit, aucune fonction ne change. La fiche
-- s'ouvre à la classe par une distribution, comme toute autre fiche (décision
-- de David du 2026-12-24 : ouverte à toute la classe).
--
-- Migration ADDITIVE : la contrainte est remplacée par une plus large, aucune
-- ligne existante ne peut la violer.
--
-- ROLLBACK (après avoir changé la catégorie des fiches 'going_further') :
--   alter table public.worksheets drop constraint worksheets_category_check,
--     add constraint worksheets_category_check
--       check (category in ('technical_practice', 'applications', 'automatisms', 'review'));

alter table public.worksheets
	drop constraint worksheets_category_check,
	add constraint worksheets_category_check
		check (category in ('technical_practice', 'applications', 'automatisms', 'review', 'going_further'));

comment on column public.worksheets.category is
	'Catégorie de la fiche d''exercices (ADR 0041) : Entraînement technique, Applications, Automatismes, Révisions, Pour aller plus loin. NULL hors fiche d''exercices.';

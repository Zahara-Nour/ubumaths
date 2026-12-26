-- Catégorie de fiche « Grands classiques » (ADR 0041, amendé le 2026-12-24)
-- =============================================================================
-- Une valeur de plus dans la liste fermée de `worksheets.category` : une fiche
-- de problèmes célèbres, plus longs, faisables avec le programme de la classe.
--
-- QUESTION D'ACCÈS — qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
-- Personne : aucune policy, aucun droit, aucune fonction ne change (dit à David,
-- qui a validé la catégorie le 2026-12-24).
--
-- Migration ADDITIVE : la contrainte est remplacée par une plus large, aucune
-- ligne existante ne peut la violer.
--
-- ROLLBACK (après avoir changé la catégorie des fiches 'classics') :
--   alter table public.worksheets drop constraint worksheets_category_check,
--     add constraint worksheets_category_check
--       check (category in ('technical_practice', 'applications', 'automatisms', 'review', 'going_further'));

alter table public.worksheets
	drop constraint worksheets_category_check,
	add constraint worksheets_category_check
		check (category in ('technical_practice', 'applications', 'classics', 'automatisms', 'review', 'going_further'));

comment on column public.worksheets.category is
	'Catégorie de la fiche d''exercices (ADR 0041) : Entraînement technique, Applications, Grands classiques, Automatismes, Révisions, Pour aller plus loin. NULL hors fiche d''exercices.';

-- Nom de groupe et partie d'une série
-- ====================================
--
-- Chantier `bilan-chapitre`, PR 2 (docs/wip/bilan-chapitre-progress.md, phase 0 validée par
-- David le 2026-12-01). Le bloc « Je vérifie que j'ai compris » d'un chapitre range les séries
-- par partie, puis par groupe. Deux champs LIBRES et facultatifs, écrits par le professeur :
-- - `group_name` : vide, la série se range sous le nom de sa notion ;
-- - `part_name` : vide, la partie est la notion (niveau notion) de la série.
-- L'application retire les espaces en trop ; la base refuse un nom vide ou trop long.
--
-- Accès : aucun nouveau. Les deux colonnes se lisent avec la ligne `series`, par ceux qui la
-- lisent déjà (le propriétaire, l'admin, l'élève par `student_can_read_series`). Le verrou
-- `series_lock_guard` ne les compare pas : elles se changent sur une série verrouillée (elles
-- ne changent pas les questions).
--
-- Additive. Rollback :
--   alter table public.series drop column group_name, drop column part_name;

alter table public.series
	add column group_name text,
	add column part_name text,
	add constraint series_group_name_check check (
		group_name is null or (btrim(group_name) <> '' and char_length(group_name) <= 80)
	),
	add constraint series_part_name_check check (
		part_name is null or (btrim(part_name) <> '' and char_length(part_name) <= 80)
	);

comment on column public.series.group_name is
	'Nom de groupe dans le bloc « Je vérifie que j''ai compris » d''un chapitre (80 caractères au plus). NULL = sous le nom de la notion de la série.';

comment on column public.series.part_name is
	'Partie du bloc « Je vérifie que j''ai compris » d''un chapitre (80 caractères au plus). NULL = la notion (niveau notion) de la série.';

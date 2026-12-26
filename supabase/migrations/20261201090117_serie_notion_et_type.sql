-- Notion et type d'une série ; forme Saisie au rattachement à un chapitre
-- =====================================================================
--
-- Chantier `bilan-chapitre` (docs/wip/bilan-chapitre-progress.md, phase 0 validée par David le
-- 2026-12-01). Dans un chapitre, le bloc « Je vérifie que j'ai compris » range les séries par
-- notion et par type de série (Cours, Méthodes…). Ces deux informations vivent SUR LA SÉRIE,
-- facultatives toutes les deux : une série sans type reste hors du bloc, comme avant.
--
-- Accès : aucun nouveau. Les deux colonnes se lisent avec la ligne `series`, par ceux qui la
-- lisent déjà (le propriétaire, l'admin, l'élève par `student_can_read_series`) ; l'arbre des
-- notions est lisible par tous. Le verrou `series_lock_guard` ne les compare pas : on peut les
-- changer sur une série verrouillée (elles ne changent pas les questions).
--
-- Additive. Rollback :
--   alter table public.chapter_series drop constraint chapter_series_form_check;
--   alter table public.chapter_series add constraint chapter_series_form_check
--     check (form in ('flash', 'interactive'));  -- après avoir remis les lignes 'typing' en 'flash'
--   drop index if exists public.idx_series_notion_node;
--   alter table public.series drop column series_type, drop column notion_node_id;

-- 1. La notion (ou sous-notion) de l'arbre ; un nœud supprimé laisse la série sans notion.
alter table public.series
	add column notion_node_id uuid references public.classification_nodes (id) on delete set null;

create index idx_series_notion_node on public.series (notion_node_id);

comment on column public.series.notion_node_id is
	'Notion ou sous-notion de la série (bloc « Je vérifie que j''ai compris » d''un chapitre). Facultative : une série de plusieurs notions ou un bilan n''en a pas.';

-- 2. Le type de série, liste fermée (miroir : SERIES_TYPES, src/lib/validation/series-type.ts).
alter table public.series
	add column series_type text,
	add constraint series_series_type_check check (
		series_type in ('course', 'methods', 'proofs', 'algorithms', 'applications', 'problems', 'review')
	);

comment on column public.series.series_type is
	'Type de série : course (Cours), methods (Méthodes), proofs (Démonstrations), algorithms (Algorithmes), applications (Applications), problems (Problèmes), review (Bilan). NULL = hors du bloc du chapitre.';

-- 3. La forme Saisie (`typing`) au rattachement, en plus des flash-cards et du Contrôle blanc.
alter table public.chapter_series drop constraint chapter_series_form_check;
alter table public.chapter_series
	add constraint chapter_series_form_check check (form in ('flash', 'interactive', 'typing'));

comment on column public.chapter_series.form is
	'Forme de lancement choisie au rattachement (Q124 a) : flash (flash-cards, défaut), interactive (Contrôle blanc) ou typing (Saisie). Sans note.';

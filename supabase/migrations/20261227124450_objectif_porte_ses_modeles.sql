-- Un objectif de chapitre porte ses modèles de questions
-- ======================================================
--
-- Chantier `objectifs-chapitre`, étape 3 (docs/wip/objectifs-chapitre-progress.md).
-- Deux listes ordonnées de modèles sur l'objectif, « m'entraîner » et « me tester »,
-- et un groupe facultatif (le titre repliable sous lequel il se range).
--
-- Des listes d'identifiants, sans clé étrangère, comme la composition d'une série
-- (ADR 0035) : un modèle disparu ou en brouillon est écarté à la lecture. L'objectif
-- étant une ligne de contenu, les déclencheurs de l'ADR 0029 recopient ces colonnes
-- du modèle de chapitre vers ses chapitres reliés.
--
-- QUI POURRA LIRE QUOI, QU'IL NE POUVAIT PAS LIRE AVANT (tranché par David, 2026-12-27) :
--   · l'élève actif d'une classe lit les listes et le groupe des objectifs PUBLIÉS de ses
--     chapitres VISIBLES : aucune policy ne change, ce sont des colonnes d'une ligne qu'il
--     lit déjà. Le contenu d'un modèle reste gardé par `question_templates` (publié) ;
--   · le visiteur du lien de consultation : rien. La fonction du lien énumère ses champs
--     (texte, précision, rangement) et n'est pas touchée ;
--   · le professeur : aucune réponse d'élève de plus.
-- Qui perd quoi : personne.
--
-- Additive : trois colonnes facultatives ou à valeur par défaut ; trois déclencheurs
-- remplacés par les mêmes, avec ces colonnes en plus dans le contenu recopié et gardé.
--
-- ROLLBACK (perd les listes et les groupes saisis), APRÈS avoir retiré du site le code qui
-- écrit ces colonnes (`chapter-template-copy.ts`) :
--   begin;
--   create or replace trigger modele_lien_remplir before insert on public.chapter_checklist_items
--     for each row when (new.source_id is not null)
--     execute function public.modele_lien_remplir('content', 'description');
--   create or replace trigger modele_lien_garde before update on public.chapter_checklist_items
--     for each row when (old.source_id is not null or new.source_id is not null)
--     execute function public.modele_lien_garde('content', 'description');
--   create or replace trigger modele_recopier after update on public.chapter_checklist_items
--     for each row when (new.template_id is not null)
--     execute function public.modele_recopier('content', 'description');
--   alter table public.chapter_checklist_items
--     drop column group_name, drop column practice_template_ids, drop column test_template_ids;
--   commit;

alter table public.chapter_checklist_items
	add column group_name text,
	add column practice_template_ids uuid[] not null default '{}',
	add column test_template_ids uuid[] not null default '{}',
	add constraint chapter_checklist_items_groupe_check
		check (group_name is null or (group_name ~ '\S' and char_length(group_name) <= 100)),
	add constraint chapter_checklist_items_entrainer_check
		check (
			cardinality(practice_template_ids) <= 50
			and array_position(practice_template_ids, null) is null
		),
	add constraint chapter_checklist_items_tester_check
		check (
			cardinality(test_template_ids) <= 50
			and array_position(test_template_ids, null) is null
		);

comment on column public.chapter_checklist_items.group_name is
	'Titre sous lequel l''objectif se range dans le chapitre (« Formes », « Équations »…). NULL = sans groupe.';
comment on column public.chapter_checklist_items.practice_template_ids is
	'« M''entraîner » : modèles de questions, dans l''ordre. Sans clé étrangère (comme series.items) : un modèle absent ou en brouillon est écarté à la lecture.';
comment on column public.chapter_checklist_items.test_template_ids is
	'« Me tester » : modèles à réussir pour valider l''objectif. Vide = l''élève coche l''objectif lui-même.';

create or replace trigger modele_lien_remplir
	before insert on public.chapter_checklist_items
	for each row when (new.source_id is not null)
	execute function public.modele_lien_remplir(
		'content', 'description', 'group_name', 'practice_template_ids', 'test_template_ids');

create or replace trigger modele_lien_garde
	before update on public.chapter_checklist_items
	for each row when (old.source_id is not null or new.source_id is not null)
	execute function public.modele_lien_garde(
		'content', 'description', 'group_name', 'practice_template_ids', 'test_template_ids');

create or replace trigger modele_recopier
	after update on public.chapter_checklist_items
	for each row when (new.template_id is not null)
	execute function public.modele_recopier(
		'content', 'description', 'group_name', 'practice_template_ids', 'test_template_ids');

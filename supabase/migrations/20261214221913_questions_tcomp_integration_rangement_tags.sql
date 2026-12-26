-- ============================================================================
-- Lot tcomp_integration : nœud et tag de 11 modèle(s)
-- ============================================================================
--   54b8bd27 « Cours : l'intégrale, une aire (carte) » (W1-cours-carte-l-integrale-une-aire.json) → TCOMP-266, sur « Intégration > Intégrale et aire > aire algébrique »
--   74a9a876 « Cours : la valeur moyenne, formule et sens (carte) » (W10-cours-carte-valeur-moyenne.json) → TCOMP-268, sur « Intégration > Valeur moyenne »
--   ef513335 « Problème : interpréter une intégrale en contexte (coût, énergie, Gini) » (W11-probleme-interpreter-une-integrale-en-contexte.json) → TCOMP-280, sur « Intégration > Intégrale et aire »
--   2378be0c « Cours : intégrale et aire (choix) » (W2-cours-integrale-et-aire-choix.json) → TCOMP-271, sur « Intégration > Intégrale et aire > aire algébrique »
--   34e6278f « Cours : la relation de Chasles pour les intégrales (carte) » (W3-cours-carte-relation-de-chasles.json) → TCOMP-267, sur « Intégration > Calcul d'intégrales > relation de Chasles »
--   caa5cd6f « Méthode : une intégrale, valeur exacte ou estimation ? » (W4-methode-valeur-exacte-ou-estimation.json) → TCOMP-354, sur « Intégration > Calcul d'intégrales > positivité et inégalités »
--   272e09a9 « Cours : la méthode des rectangles (carte) » (W5-cours-carte-methode-des-rectangles.json) → TCOMP-270, sur « Intégration > Calcul d'intégrales > méthode des rectangles »
--   a5965651 « Cours : calculer une intégrale avec une primitive (carte) » (W6-cours-carte-integrale-par-une-primitive.json) → TCOMP-273, sur « Intégration > Calcul d'intégrales > par une primitive »
--   2bab4895 « Méthode : une aire, quelle intégrale écrire ? » (W7-methode-une-aire-quelle-integrale.json) → TCOMP-279, sur « Intégration > Intégrale et aire > aire entre deux courbes »
--   6153f201 « Cours : la fonction intégrale (carte) » (W8-cours-carte-fonction-integrale.json) → TCOMP-272, sur « Intégration > Fonction intégrale > dérivée d'une fonction intégrale »
--   a497be81 « Cours : la fonction intégrale (choix) » (W9-cours-fonction-integrale-choix.json) → TCOMP-272, sur « Intégration > Fonction intégrale > dérivée d'une fonction intégrale »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-series-integration. État relevé en prod le 2026-12-14.
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche aucun modèle
-- et ses vérifications le tolèrent ; elle exige TOUT ou RIEN. Prouvée par
-- tests/integration/migrations-rangement-tags.test.ts, qui rejoue CE fichier sur des copies
-- portant les vrais identifiants (fixture rangement-tags/).
--
-- Gardes : chaque modèle à ranger doit être encore SANS nœud et SANS aucun tag, chaque modèle qui
-- gagne un niveau doit avoir EXACTEMENT les niveaux du relevé, chaque modèle qui gagne un tag
-- EXACTEMENT les tags du relevé, sinon une retouche faite depuis à la
-- main serait écrasée. Nœud désigné par son chemin, résolu STRICTEMENT.
--
-- Accès : aucune règle (policy) ne change ; personne ne gagne ni ne perd d'accès. Un brouillon
-- rangé apparaît sous son nœud dans l'admin, les élèves ne voient rien avant sa publication ; un
-- modèle publié qui gagne un niveau est aussi proposé dans ce niveau, celui qui gagne un tag compte
-- aussi pour ce point du programme. Données d'élèves : aucune.
--
-- Rollback : retire les tags posés (ceux d'avant restent), rend les modèles sans nœud (gardé : seulement s'ils sont
-- encore sur le nœud posé ici), rend les niveaux d'avant (gardé : seulement si les niveaux sont
-- encore ceux posés ici). Bloc éprouvé par le test d'intégration, à
-- jouer dans UNE transaction (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi) :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || r.id::text, 0))
--   from (values ('2378be0c-a9ff-4f53-9c35-bf13a873d7e7'::uuid), ('272e09a9-37c5-4ea9-a926-9b38d704095b'::uuid), ('2bab4895-561d-4f01-b90f-ae211708a3d7'::uuid), ('34e6278f-4a07-4852-a639-18d6bc2fc89f'::uuid), ('54b8bd27-7c13-433a-91c1-eb565cb06957'::uuid), ('6153f201-5f09-41ac-b125-338793099582'::uuid), ('74a9a876-0edb-41ae-99a0-d4bec159245a'::uuid), ('a497be81-5073-45d7-8342-44405c64eb21'::uuid), ('a5965651-580e-4e6a-b028-0ba03889c314'::uuid), ('caa5cd6f-958e-45fc-a009-c8bd123f845e'::uuid), ('ef513335-c26e-4dd4-a92e-cd713d3cf003'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('54b8bd27-7c13-433a-91c1-eb565cb06957'::uuid, 'TCOMP-266'),
-- 	('74a9a876-0edb-41ae-99a0-d4bec159245a'::uuid, 'TCOMP-268'),
-- 	('ef513335-c26e-4dd4-a92e-cd713d3cf003'::uuid, 'TCOMP-280'),
-- 	('2378be0c-a9ff-4f53-9c35-bf13a873d7e7'::uuid, 'TCOMP-271'),
-- 	('34e6278f-4a07-4852-a639-18d6bc2fc89f'::uuid, 'TCOMP-267'),
-- 	('caa5cd6f-958e-45fc-a009-c8bd123f845e'::uuid, 'TCOMP-354'),
-- 	('272e09a9-37c5-4ea9-a926-9b38d704095b'::uuid, 'TCOMP-270'),
-- 	('a5965651-580e-4e6a-b028-0ba03889c314'::uuid, 'TCOMP-273'),
-- 	('2bab4895-561d-4f01-b90f-ae211708a3d7'::uuid, 'TCOMP-279'),
-- 	('6153f201-5f09-41ac-b125-338793099582'::uuid, 'TCOMP-272'),
-- 	('a497be81-5073-45d7-8342-44405c64eb21'::uuid, 'TCOMP-272')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('54b8bd27-7c13-433a-91c1-eb565cb06957'::uuid, 'Intégration', 'Intégrale et aire', 'aire algébrique'::text),
-- 	('74a9a876-0edb-41ae-99a0-d4bec159245a'::uuid, 'Intégration', 'Valeur moyenne', null::text),
-- 	('ef513335-c26e-4dd4-a92e-cd713d3cf003'::uuid, 'Intégration', 'Intégrale et aire', null::text),
-- 	('2378be0c-a9ff-4f53-9c35-bf13a873d7e7'::uuid, 'Intégration', 'Intégrale et aire', 'aire algébrique'::text),
-- 	('34e6278f-4a07-4852-a639-18d6bc2fc89f'::uuid, 'Intégration', 'Calcul d''intégrales', 'relation de Chasles'::text),
-- 	('caa5cd6f-958e-45fc-a009-c8bd123f845e'::uuid, 'Intégration', 'Calcul d''intégrales', 'positivité et inégalités'::text),
-- 	('272e09a9-37c5-4ea9-a926-9b38d704095b'::uuid, 'Intégration', 'Calcul d''intégrales', 'méthode des rectangles'::text),
-- 	('a5965651-580e-4e6a-b028-0ba03889c314'::uuid, 'Intégration', 'Calcul d''intégrales', 'par une primitive'::text),
-- 	('2bab4895-561d-4f01-b90f-ae211708a3d7'::uuid, 'Intégration', 'Intégrale et aire', 'aire entre deux courbes'::text),
-- 	('6153f201-5f09-41ac-b125-338793099582'::uuid, 'Intégration', 'Fonction intégrale', 'dérivée d''une fonction intégrale'::text),
-- 	('a497be81-5073-45d7-8342-44405c64eb21'::uuid, 'Intégration', 'Fonction intégrale', 'dérivée d''une fonction intégrale'::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01). Les verrous sont pris ligne par ligne.
set local lock_timeout = '5s';

-- ---- 1. Le lot, en table temporaire ------------------------------------------------
drop table if exists pg_temp._qr_modeles;
create temporary table _qr_modeles (
	id uuid primary key,
	branche text not null,
	notion text not null,
	sous_notion text
);
insert into _qr_modeles values
	('54b8bd27-7c13-433a-91c1-eb565cb06957', 'Intégration', 'Intégrale et aire', 'aire algébrique'),
	('74a9a876-0edb-41ae-99a0-d4bec159245a', 'Intégration', 'Valeur moyenne', null),
	('ef513335-c26e-4dd4-a92e-cd713d3cf003', 'Intégration', 'Intégrale et aire', null),
	('2378be0c-a9ff-4f53-9c35-bf13a873d7e7', 'Intégration', 'Intégrale et aire', 'aire algébrique'),
	('34e6278f-4a07-4852-a639-18d6bc2fc89f', 'Intégration', 'Calcul d''intégrales', 'relation de Chasles'),
	('caa5cd6f-958e-45fc-a009-c8bd123f845e', 'Intégration', 'Calcul d''intégrales', 'positivité et inégalités'),
	('272e09a9-37c5-4ea9-a926-9b38d704095b', 'Intégration', 'Calcul d''intégrales', 'méthode des rectangles'),
	('a5965651-580e-4e6a-b028-0ba03889c314', 'Intégration', 'Calcul d''intégrales', 'par une primitive'),
	('2bab4895-561d-4f01-b90f-ae211708a3d7', 'Intégration', 'Intégrale et aire', 'aire entre deux courbes'),
	('6153f201-5f09-41ac-b125-338793099582', 'Intégration', 'Fonction intégrale', 'dérivée d''une fonction intégrale'),
	('a497be81-5073-45d7-8342-44405c64eb21', 'Intégration', 'Fonction intégrale', 'dérivée d''une fonction intégrale');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('54b8bd27-7c13-433a-91c1-eb565cb06957', 'TCOMP-266'),
	('74a9a876-0edb-41ae-99a0-d4bec159245a', 'TCOMP-268'),
	('ef513335-c26e-4dd4-a92e-cd713d3cf003', 'TCOMP-280'),
	('2378be0c-a9ff-4f53-9c35-bf13a873d7e7', 'TCOMP-271'),
	('34e6278f-4a07-4852-a639-18d6bc2fc89f', 'TCOMP-267'),
	('caa5cd6f-958e-45fc-a009-c8bd123f845e', 'TCOMP-354'),
	('272e09a9-37c5-4ea9-a926-9b38d704095b', 'TCOMP-270'),
	('a5965651-580e-4e6a-b028-0ba03889c314', 'TCOMP-273'),
	('2bab4895-561d-4f01-b90f-ae211708a3d7', 'TCOMP-279'),
	('6153f201-5f09-41ac-b125-338793099582', 'TCOMP-272'),
	('a497be81-5073-45d7-8342-44405c64eb21', 'TCOMP-272');

-- Verrous avant les gardes : le verrou consultatif par modèle que prennent les triggers des tags
-- (un tag ou un déplacement saisi pendant la migration attend sa fin), et les lignes des modèles.
select pg_advisory_xact_lock(hashtextextended('question_template_points:' || id::text, 0))
  from _qr_modeles order by id;
select 1 from public.question_templates where id in (select id from _qr_modeles) order by id for update;

-- ---- 2. Résolution STRICTE des chemins et des points ------------------------------------
-- Le nœud est la notion (sous_notion nulle) ou la sous-notion désignée ; chaque point est sur ce
-- nœud ou sur sa notion. Un chemin ne peut désigner qu'un nœud : l'index
-- classification_nodes_sibling_name_key rend le nom unique parmi les frères.
alter table _qr_modeles add column noeud uuid;
update _qr_modeles r set noeud = n.id
  from public.classification_nodes b
  join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
 where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = r.branche
   and n.name = r.notion and r.sous_notion is null;
update _qr_modeles r set noeud = s.id
  from public.classification_nodes b
  join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
  join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.archived_at is null
 where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = r.branche
   and n.name = r.notion and s.name = r.sous_notion;
update _qr_tags t set point_id = p.id
  from _qr_modeles r, public.curriculum_points p, public.classification_nodes x
 where r.id = t.id and x.id = r.noeud
   and p.code = t.code and p.archived_at is null
   and p.node_id in (r.noeud, case when x.kind = 'subnotion' then x.parent_id else x.id end);
do $resolution$
begin
	if exists (select 1 from _qr_modeles where noeud is null)
	   or exists (select 1 from _qr_tags where point_id is null) then
		raise exception 'chemins ou points introuvables : % nœud(s), % point(s)',
			(select count(*) from _qr_modeles where noeud is null),
			(select count(*) from _qr_tags where point_id is null);
	end if;
end $resolution$;

-- ---- 3. Gardes : présence TOUT ou RIEN, sans nœud, sans aucun tag ----------------------
do $garde$
declare v_presents integer; v_ranges integer; v_tags integer;
begin
	select count(*) into v_presents from _qr_modeles r join public.question_templates q on q.id = r.id;
	if v_presents not in (0, 11) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 11', v_presents;
	end if;
	select count(*) into v_ranges from _qr_modeles r
	  join public.question_templates q on q.id = r.id
	 where q.classification_node_id is not null;
	if v_ranges <> 0 then
		raise exception 'modèles déjà rangés depuis le relevé : %', v_ranges;
	end if;
	select count(*) into v_tags from public.question_template_points q
	  join _qr_modeles r on r.id = q.template_id;
	if v_tags <> 0 then
		raise exception 'modèles déjà tagués depuis le relevé : % tag(s)', v_tags;
	end if;
end $garde$;

-- ---- 4. Rangement, puis tags ---------------------------------------------------------
alter table public.question_templates disable trigger update_question_templates_updated_at;
update public.question_templates q set classification_node_id = r.noeud
  from _qr_modeles r
 where q.id = r.id;
alter table public.question_templates enable trigger update_question_templates_updated_at;

insert into public.question_template_points (template_id, point_id)
select t.id, t.point_id
  from _qr_tags t
  join public.question_templates q on q.id = t.id;

-- ---- 5. Vérifications : TOUT ou RIEN ------------------------------------------------
do $check$
declare v_presents integer; v_attendus integer; v_noeuds integer; v_total integer; v_tags integer;
begin
	select count(*) into v_presents
	  from _qr_modeles r join public.question_templates q on q.id = r.id;
	select count(*) into v_attendus
	  from _qr_tags t join public.question_templates q on q.id = t.id;
	select count(*) into v_noeuds from _qr_modeles r
	  join public.question_templates q on q.id = r.id and q.classification_node_id = r.noeud;
	select count(*), count(*) filter (where exists (select 1 from _qr_tags t
	                                                where t.id = q.template_id and t.point_id = q.point_id))
	  into v_total, v_tags
	  from public.question_template_points q
	  join _qr_modeles m on m.id = q.template_id;
	if v_noeuds <> v_presents or v_tags <> v_attendus or v_total <> v_attendus then
		raise exception 'lot incohérent : nœuds %/%, tags du lot %/%, tags en base %',
			v_noeuds, v_presents, v_tags, v_attendus, v_total;
	end if;
end $check$;

drop table _qr_tags;
drop table _qr_modeles;

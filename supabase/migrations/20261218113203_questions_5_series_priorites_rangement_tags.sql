-- ============================================================================
-- Lot 5_series_priorites : nœud et tag de 17 modèle(s)
-- ============================================================================
--   6342c1a4 « Cours : les priorités opératoires » (01-C1-cours-carte-priorites.json) → 5-007, sur « Nombres et calculs > Entiers : priorités opératoires »
--   a2fa5453 « Cours : vrai ou faux sur les priorités opératoires » (02-C2-vrai-faux-priorites.json) → 5-007, sur « Nombres et calculs > Entiers : priorités opératoires »
--   318abccb « Méthode : quel calcul faire en premier » (03-M1-methode-quel-calcul-en-premier.json) → 5-007, sur « Nombres et calculs > Entiers : priorités opératoires »
--   09d0dc4b « Méthode : les étapes d'un calcul avec priorités » (04-M2-methode-etapes-priorites.json) → 5-004, sur « Nombres et calculs > Entiers : priorités opératoires »
--   20357a15 « Calculer avec des parenthèses et des priorités » (05-A1-calculer-parentheses-priorites.json) → 5-007, sur « Nombres et calculs > Entiers : priorités opératoires »
--   15290fa0 « Cours : nommer un calcul » (06-C3-cours-carte-nommer-un-calcul.json) → 5-006, sur « Nombres et calculs > Entiers : priorités opératoires > écriture d'une expression »
--   a12ec568 « Méthode : faut-il des parenthèses ? » (07-M3-methode-faut-il-des-parentheses.json) → 5-116, sur « Nombres et calculs > Entiers : priorités opératoires > écriture d'une expression »
--   ff6d7168 « Méthode : quelle opération regarder pour nommer un calcul » (08-M4-methode-quelle-operation-regarder.json) → 5-006, sur « Nombres et calculs > Entiers : priorités opératoires > écriture d'une expression »
--   16d853eb « Cours : la distributivité » (09-C4-cours-carte-distributivite.json) → 5-008, sur « Nombres et calculs > Entiers : multiplication > distributivité »
--   03a4793c « Cours : vrai ou faux sur la distributivité » (10-C5-vrai-faux-distributivite.json) → 5-008, sur « Nombres et calculs > Entiers : multiplication > distributivité »
--   ad68d760 « Méthode : factoriser pour calculer astucieusement » (11-M5-methode-factoriser-calcul-astucieux.json) → 5-008, sur « Nombres et calculs > Entiers : multiplication > distributivité »
--   d3564a29 « Méthode : développer pour calculer de tête » (12-M6-methode-developper-calcul-de-tete.json) → 5-008, sur « Nombres et calculs > Entiers : multiplication > distributivité »
--   768815e4 « Calculer astucieusement en développant » (13-A2-calculer-astucieusement-developpant.json) → 5-008, sur « Nombres et calculs > Entiers : multiplication > distributivité »
--   adfe55ba « Cours : diviser par un nombre décimal » (14-C6-cours-carte-diviser-par-un-decimal.json) → 5-003, sur « Nombres et calculs > Décimaux : calculs > division »
--   6582a056 « Cours : vrai ou faux sur la division par un décimal » (15-C7-vrai-faux-division-par-un-decimal.json) → 5-003, sur « Nombres et calculs > Décimaux : calculs > division »
--   fc2d9d65 « Méthode : rendre le diviseur entier » (16-M7-methode-rendre-le-diviseur-entier.json) → 5-003, sur « Nombres et calculs > Décimaux : calculs > division »
--   7e284438 « Diviser par un nombre décimal » (17-A3-diviser-par-un-nombre-decimal.json) → 5-003, sur « Nombres et calculs > Décimaux : calculs > division »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/5e-series-priorites. État relevé en prod le 2026-12-18.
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
--   from (values ('03a4793c-1a2c-4ee1-8876-cba3d01bde87'::uuid), ('09d0dc4b-e6d0-4f01-935f-f089549a9b2d'::uuid), ('15290fa0-2d19-4368-83f8-4948540ec9c4'::uuid), ('16d853eb-7a2e-49a0-b924-ad612535a93f'::uuid), ('20357a15-ffa7-4640-8962-4e65a0587380'::uuid), ('318abccb-8d63-4a1e-949e-be5f060ee093'::uuid), ('6342c1a4-5182-4fff-a002-8a199960a27c'::uuid), ('6582a056-9acb-4678-bb61-089a0135be51'::uuid), ('768815e4-2692-44f3-ae9f-0a5169bef849'::uuid), ('7e284438-8aad-4fd7-ac61-0388aa0ab62e'::uuid), ('a12ec568-4c5a-48f7-b302-ea0d0ac47a34'::uuid), ('a2fa5453-4248-40c5-a2cf-64c562157795'::uuid), ('ad68d760-2c5d-44c6-a534-f85245172351'::uuid), ('adfe55ba-8dfc-4a0d-9564-3962c94aa652'::uuid), ('d3564a29-d3d5-427f-a04e-bba7459c5282'::uuid), ('fc2d9d65-cf50-4359-8ae4-d4eeccc01c68'::uuid), ('ff6d7168-e147-41d0-95ce-48af7c4857ee'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('6342c1a4-5182-4fff-a002-8a199960a27c'::uuid, '5-007'),
-- 	('a2fa5453-4248-40c5-a2cf-64c562157795'::uuid, '5-007'),
-- 	('318abccb-8d63-4a1e-949e-be5f060ee093'::uuid, '5-007'),
-- 	('09d0dc4b-e6d0-4f01-935f-f089549a9b2d'::uuid, '5-004'),
-- 	('20357a15-ffa7-4640-8962-4e65a0587380'::uuid, '5-007'),
-- 	('15290fa0-2d19-4368-83f8-4948540ec9c4'::uuid, '5-006'),
-- 	('a12ec568-4c5a-48f7-b302-ea0d0ac47a34'::uuid, '5-116'),
-- 	('ff6d7168-e147-41d0-95ce-48af7c4857ee'::uuid, '5-006'),
-- 	('16d853eb-7a2e-49a0-b924-ad612535a93f'::uuid, '5-008'),
-- 	('03a4793c-1a2c-4ee1-8876-cba3d01bde87'::uuid, '5-008'),
-- 	('ad68d760-2c5d-44c6-a534-f85245172351'::uuid, '5-008'),
-- 	('d3564a29-d3d5-427f-a04e-bba7459c5282'::uuid, '5-008'),
-- 	('768815e4-2692-44f3-ae9f-0a5169bef849'::uuid, '5-008'),
-- 	('adfe55ba-8dfc-4a0d-9564-3962c94aa652'::uuid, '5-003'),
-- 	('6582a056-9acb-4678-bb61-089a0135be51'::uuid, '5-003'),
-- 	('fc2d9d65-cf50-4359-8ae4-d4eeccc01c68'::uuid, '5-003'),
-- 	('7e284438-8aad-4fd7-ac61-0388aa0ab62e'::uuid, '5-003')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('6342c1a4-5182-4fff-a002-8a199960a27c'::uuid, 'Nombres et calculs', 'Entiers : priorités opératoires', null::text),
-- 	('a2fa5453-4248-40c5-a2cf-64c562157795'::uuid, 'Nombres et calculs', 'Entiers : priorités opératoires', null::text),
-- 	('318abccb-8d63-4a1e-949e-be5f060ee093'::uuid, 'Nombres et calculs', 'Entiers : priorités opératoires', null::text),
-- 	('09d0dc4b-e6d0-4f01-935f-f089549a9b2d'::uuid, 'Nombres et calculs', 'Entiers : priorités opératoires', null::text),
-- 	('20357a15-ffa7-4640-8962-4e65a0587380'::uuid, 'Nombres et calculs', 'Entiers : priorités opératoires', null::text),
-- 	('15290fa0-2d19-4368-83f8-4948540ec9c4'::uuid, 'Nombres et calculs', 'Entiers : priorités opératoires', 'écriture d''une expression'::text),
-- 	('a12ec568-4c5a-48f7-b302-ea0d0ac47a34'::uuid, 'Nombres et calculs', 'Entiers : priorités opératoires', 'écriture d''une expression'::text),
-- 	('ff6d7168-e147-41d0-95ce-48af7c4857ee'::uuid, 'Nombres et calculs', 'Entiers : priorités opératoires', 'écriture d''une expression'::text),
-- 	('16d853eb-7a2e-49a0-b924-ad612535a93f'::uuid, 'Nombres et calculs', 'Entiers : multiplication', 'distributivité'::text),
-- 	('03a4793c-1a2c-4ee1-8876-cba3d01bde87'::uuid, 'Nombres et calculs', 'Entiers : multiplication', 'distributivité'::text),
-- 	('ad68d760-2c5d-44c6-a534-f85245172351'::uuid, 'Nombres et calculs', 'Entiers : multiplication', 'distributivité'::text),
-- 	('d3564a29-d3d5-427f-a04e-bba7459c5282'::uuid, 'Nombres et calculs', 'Entiers : multiplication', 'distributivité'::text),
-- 	('768815e4-2692-44f3-ae9f-0a5169bef849'::uuid, 'Nombres et calculs', 'Entiers : multiplication', 'distributivité'::text),
-- 	('adfe55ba-8dfc-4a0d-9564-3962c94aa652'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'division'::text),
-- 	('6582a056-9acb-4678-bb61-089a0135be51'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'division'::text),
-- 	('fc2d9d65-cf50-4359-8ae4-d4eeccc01c68'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'division'::text),
-- 	('7e284438-8aad-4fd7-ac61-0388aa0ab62e'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'division'::text)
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
	('6342c1a4-5182-4fff-a002-8a199960a27c', 'Nombres et calculs', 'Entiers : priorités opératoires', null),
	('a2fa5453-4248-40c5-a2cf-64c562157795', 'Nombres et calculs', 'Entiers : priorités opératoires', null),
	('318abccb-8d63-4a1e-949e-be5f060ee093', 'Nombres et calculs', 'Entiers : priorités opératoires', null),
	('09d0dc4b-e6d0-4f01-935f-f089549a9b2d', 'Nombres et calculs', 'Entiers : priorités opératoires', null),
	('20357a15-ffa7-4640-8962-4e65a0587380', 'Nombres et calculs', 'Entiers : priorités opératoires', null),
	('15290fa0-2d19-4368-83f8-4948540ec9c4', 'Nombres et calculs', 'Entiers : priorités opératoires', 'écriture d''une expression'),
	('a12ec568-4c5a-48f7-b302-ea0d0ac47a34', 'Nombres et calculs', 'Entiers : priorités opératoires', 'écriture d''une expression'),
	('ff6d7168-e147-41d0-95ce-48af7c4857ee', 'Nombres et calculs', 'Entiers : priorités opératoires', 'écriture d''une expression'),
	('16d853eb-7a2e-49a0-b924-ad612535a93f', 'Nombres et calculs', 'Entiers : multiplication', 'distributivité'),
	('03a4793c-1a2c-4ee1-8876-cba3d01bde87', 'Nombres et calculs', 'Entiers : multiplication', 'distributivité'),
	('ad68d760-2c5d-44c6-a534-f85245172351', 'Nombres et calculs', 'Entiers : multiplication', 'distributivité'),
	('d3564a29-d3d5-427f-a04e-bba7459c5282', 'Nombres et calculs', 'Entiers : multiplication', 'distributivité'),
	('768815e4-2692-44f3-ae9f-0a5169bef849', 'Nombres et calculs', 'Entiers : multiplication', 'distributivité'),
	('adfe55ba-8dfc-4a0d-9564-3962c94aa652', 'Nombres et calculs', 'Décimaux : calculs', 'division'),
	('6582a056-9acb-4678-bb61-089a0135be51', 'Nombres et calculs', 'Décimaux : calculs', 'division'),
	('fc2d9d65-cf50-4359-8ae4-d4eeccc01c68', 'Nombres et calculs', 'Décimaux : calculs', 'division'),
	('7e284438-8aad-4fd7-ac61-0388aa0ab62e', 'Nombres et calculs', 'Décimaux : calculs', 'division');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('6342c1a4-5182-4fff-a002-8a199960a27c', '5-007'),
	('a2fa5453-4248-40c5-a2cf-64c562157795', '5-007'),
	('318abccb-8d63-4a1e-949e-be5f060ee093', '5-007'),
	('09d0dc4b-e6d0-4f01-935f-f089549a9b2d', '5-004'),
	('20357a15-ffa7-4640-8962-4e65a0587380', '5-007'),
	('15290fa0-2d19-4368-83f8-4948540ec9c4', '5-006'),
	('a12ec568-4c5a-48f7-b302-ea0d0ac47a34', '5-116'),
	('ff6d7168-e147-41d0-95ce-48af7c4857ee', '5-006'),
	('16d853eb-7a2e-49a0-b924-ad612535a93f', '5-008'),
	('03a4793c-1a2c-4ee1-8876-cba3d01bde87', '5-008'),
	('ad68d760-2c5d-44c6-a534-f85245172351', '5-008'),
	('d3564a29-d3d5-427f-a04e-bba7459c5282', '5-008'),
	('768815e4-2692-44f3-ae9f-0a5169bef849', '5-008'),
	('adfe55ba-8dfc-4a0d-9564-3962c94aa652', '5-003'),
	('6582a056-9acb-4678-bb61-089a0135be51', '5-003'),
	('fc2d9d65-cf50-4359-8ae4-d4eeccc01c68', '5-003'),
	('7e284438-8aad-4fd7-ac61-0388aa0ab62e', '5-003');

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
	if v_presents not in (0, 17) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 17', v_presents;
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

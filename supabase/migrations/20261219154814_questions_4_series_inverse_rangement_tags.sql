-- ============================================================================
-- Lot 4_series_inverse : nœud et tag de 12 modèle(s)
-- ============================================================================
--   cc4196f2 « Carte : l'inverse d'un nombre » (01-C1-carte-inverse.json) → 4-010, sur « Nombres et calculs > Fractions : calculs > inverse »
--   f9c0b7ed « Cours : l'inverse d'un nombre, vrai ou faux » (02-C2-vrai-faux-inverse.json) → 4-010, sur « Nombres et calculs > Fractions : calculs > inverse »
--   3750edf5 « Méthode : trouver l'inverse d'un nombre, que faire ? » (03-M1-methode-inverse.json) → 4-011, sur « Nombres et calculs > Fractions : calculs > inverse »
--   f01928a5 « Inverse d'un nombre négatif » (04-A1-inverse-negatif.json) → 4-011, sur « Nombres et calculs > Fractions : calculs > inverse »
--   7b55b571 « Carte : diviser par une fraction » (05-C3-carte-diviser.json) → 4-012, sur « Nombres et calculs > Fractions : calculs > division »
--   57d07fd9 « Cours : diviser des fractions, vrai ou faux » (06-C4-vrai-faux-diviser.json) → 4-012, sur « Nombres et calculs > Fractions : calculs > division »
--   88a3bb60 « Méthode : diviser par une fraction, que faire ? » (07-M2-methode-diviser.json) → 4-012, sur « Nombres et calculs > Fractions : calculs > division »
--   fe74cce1 « Diviser des fractions avec des signes » (08-A2-diviser-signes.json) → 4-012, sur « Nombres et calculs > Fractions : calculs > division »
--   71e65466 « Carte : calculer une expression avec des fractions » (09-C5-carte-expression.json) → 4-013, sur « Nombres et calculs > Fractions : calculs »
--   74104be2 « Cours : priorités avec des fractions, vrai ou faux » (10-C6-vrai-faux-priorites.json) → 4-013, sur « Nombres et calculs > Fractions : calculs »
--   b26f2413 « Méthode : expression avec des fractions, par où commencer ? » (11-M3-methode-expression.json) → 4-013, sur « Nombres et calculs > Fractions : calculs »
--   fe9bd8f6 « Expression avec une division de fractions » (12-A3-expression-division.json) → 4-013, sur « Nombres et calculs > Fractions : calculs »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/4e-series-inverse. État relevé en prod le 2026-12-19.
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
--   from (values ('3750edf5-5ad2-458c-b448-f7004151dc5f'::uuid), ('57d07fd9-3379-4111-bd86-fa052dabd536'::uuid), ('71e65466-8eac-49a7-bdd6-9ecfeb54ac33'::uuid), ('74104be2-bae6-4b39-b199-b4f2d54016bb'::uuid), ('7b55b571-9b4c-49a7-85db-a7fcd43f4da3'::uuid), ('88a3bb60-eff4-413c-a766-7e724e084f91'::uuid), ('b26f2413-d682-44ec-a175-f3cc874a44ab'::uuid), ('cc4196f2-9b1d-4f3d-83cb-7b08ab79ccb9'::uuid), ('f01928a5-f336-40e0-ae92-73ad763befd8'::uuid), ('f9c0b7ed-18ab-4185-a366-0d91491fd7a3'::uuid), ('fe74cce1-3e5a-45a9-85b2-19abcf35e196'::uuid), ('fe9bd8f6-abfb-4af4-ac9f-689aee861dfb'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('cc4196f2-9b1d-4f3d-83cb-7b08ab79ccb9'::uuid, '4-010'),
-- 	('f9c0b7ed-18ab-4185-a366-0d91491fd7a3'::uuid, '4-010'),
-- 	('3750edf5-5ad2-458c-b448-f7004151dc5f'::uuid, '4-011'),
-- 	('f01928a5-f336-40e0-ae92-73ad763befd8'::uuid, '4-011'),
-- 	('7b55b571-9b4c-49a7-85db-a7fcd43f4da3'::uuid, '4-012'),
-- 	('57d07fd9-3379-4111-bd86-fa052dabd536'::uuid, '4-012'),
-- 	('88a3bb60-eff4-413c-a766-7e724e084f91'::uuid, '4-012'),
-- 	('fe74cce1-3e5a-45a9-85b2-19abcf35e196'::uuid, '4-012'),
-- 	('71e65466-8eac-49a7-bdd6-9ecfeb54ac33'::uuid, '4-013'),
-- 	('74104be2-bae6-4b39-b199-b4f2d54016bb'::uuid, '4-013'),
-- 	('b26f2413-d682-44ec-a175-f3cc874a44ab'::uuid, '4-013'),
-- 	('fe9bd8f6-abfb-4af4-ac9f-689aee861dfb'::uuid, '4-013')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('cc4196f2-9b1d-4f3d-83cb-7b08ab79ccb9'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'inverse'::text),
-- 	('f9c0b7ed-18ab-4185-a366-0d91491fd7a3'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'inverse'::text),
-- 	('3750edf5-5ad2-458c-b448-f7004151dc5f'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'inverse'::text),
-- 	('f01928a5-f336-40e0-ae92-73ad763befd8'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'inverse'::text),
-- 	('7b55b571-9b4c-49a7-85db-a7fcd43f4da3'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'division'::text),
-- 	('57d07fd9-3379-4111-bd86-fa052dabd536'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'division'::text),
-- 	('88a3bb60-eff4-413c-a766-7e724e084f91'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'division'::text),
-- 	('fe74cce1-3e5a-45a9-85b2-19abcf35e196'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'division'::text),
-- 	('71e65466-8eac-49a7-bdd6-9ecfeb54ac33'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text),
-- 	('74104be2-bae6-4b39-b199-b4f2d54016bb'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text),
-- 	('b26f2413-d682-44ec-a175-f3cc874a44ab'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text),
-- 	('fe9bd8f6-abfb-4af4-ac9f-689aee861dfb'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text)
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
	('cc4196f2-9b1d-4f3d-83cb-7b08ab79ccb9', 'Nombres et calculs', 'Fractions : calculs', 'inverse'),
	('f9c0b7ed-18ab-4185-a366-0d91491fd7a3', 'Nombres et calculs', 'Fractions : calculs', 'inverse'),
	('3750edf5-5ad2-458c-b448-f7004151dc5f', 'Nombres et calculs', 'Fractions : calculs', 'inverse'),
	('f01928a5-f336-40e0-ae92-73ad763befd8', 'Nombres et calculs', 'Fractions : calculs', 'inverse'),
	('7b55b571-9b4c-49a7-85db-a7fcd43f4da3', 'Nombres et calculs', 'Fractions : calculs', 'division'),
	('57d07fd9-3379-4111-bd86-fa052dabd536', 'Nombres et calculs', 'Fractions : calculs', 'division'),
	('88a3bb60-eff4-413c-a766-7e724e084f91', 'Nombres et calculs', 'Fractions : calculs', 'division'),
	('fe74cce1-3e5a-45a9-85b2-19abcf35e196', 'Nombres et calculs', 'Fractions : calculs', 'division'),
	('71e65466-8eac-49a7-bdd6-9ecfeb54ac33', 'Nombres et calculs', 'Fractions : calculs', null),
	('74104be2-bae6-4b39-b199-b4f2d54016bb', 'Nombres et calculs', 'Fractions : calculs', null),
	('b26f2413-d682-44ec-a175-f3cc874a44ab', 'Nombres et calculs', 'Fractions : calculs', null),
	('fe9bd8f6-abfb-4af4-ac9f-689aee861dfb', 'Nombres et calculs', 'Fractions : calculs', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('cc4196f2-9b1d-4f3d-83cb-7b08ab79ccb9', '4-010'),
	('f9c0b7ed-18ab-4185-a366-0d91491fd7a3', '4-010'),
	('3750edf5-5ad2-458c-b448-f7004151dc5f', '4-011'),
	('f01928a5-f336-40e0-ae92-73ad763befd8', '4-011'),
	('7b55b571-9b4c-49a7-85db-a7fcd43f4da3', '4-012'),
	('57d07fd9-3379-4111-bd86-fa052dabd536', '4-012'),
	('88a3bb60-eff4-413c-a766-7e724e084f91', '4-012'),
	('fe74cce1-3e5a-45a9-85b2-19abcf35e196', '4-012'),
	('71e65466-8eac-49a7-bdd6-9ecfeb54ac33', '4-013'),
	('74104be2-bae6-4b39-b199-b4f2d54016bb', '4-013'),
	('b26f2413-d682-44ec-a175-f3cc874a44ab', '4-013'),
	('fe9bd8f6-abfb-4af4-ac9f-689aee861dfb', '4-013');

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
	if v_presents not in (0, 12) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 12', v_presents;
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

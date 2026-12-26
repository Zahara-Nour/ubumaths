-- ============================================================================
-- Lot 4_series_relatifs : nœud et tag de 14 modèle(s)
-- ============================================================================
--   d03efe8b « Carte : multiplier et diviser des relatifs » (01-C1-carte-multiplier-diviser.json) → 4-001, sur « Nombres et calculs > Relatifs : calculs > produit »
--   ad9b0dc4 « Cours : signe d'un produit de relatifs, vrai ou faux » (02-C2-vrai-faux-signe-produit.json) → 4-001, sur « Nombres et calculs > Relatifs : calculs > produit »
--   6c7b43dd « Méthode : signe d'un produit de relatifs, par quoi commencer ? » (03-M1-methode-signe-produit.json) → 4-001, sur « Nombres et calculs > Relatifs : calculs > produit »
--   fd9247dc « Démonstration : le produit de deux négatifs est positif » (04-D1-demonstration-produit-negatifs.json) → 4-001, sur « Nombres et calculs > Relatifs : calculs > produit »
--   b77d597c « Cours : signe d'un quotient de relatifs, vrai ou faux » (05-C3-vrai-faux-signe-quotient.json) → 4-002, sur « Nombres et calculs > Relatifs : calculs > quotient »
--   0726bbf4 « Cours : nombres opposés, vrai ou faux » (06-C4-vrai-faux-opposes.json) → 4-082, sur « Nombres et calculs > Relatifs : calculs > sommes »
--   78c8b506 « Condition qui teste le signe d'un produit » (07-AL1-condition-signe-produit.json) → 4-065, sur « Algorithmique > Variables et instructions > instructions conditionnelles »
--   a4b9d310 « Carte : enchaîner des opérations avec des relatifs » (08-C5-carte-enchainer-relatifs.json) → 4-003, sur « Nombres et calculs > Relatifs : calculs »
--   003813b8 « Cours : priorités avec des relatifs, vrai ou faux » (09-C6-vrai-faux-priorites-relatifs.json) → 4-003, sur « Nombres et calculs > Relatifs : calculs »
--   50d4e1d8 « Méthode : enchaînement de relatifs, par quoi commencer ? » (10-M2-methode-enchainement-relatifs.json) → 4-003, sur « Nombres et calculs > Relatifs : calculs »
--   9f2b3bdf « Calculer un enchaînement d'opérations avec des relatifs » (11-A1-calculer-enchainement-relatifs.json) → 4-003, sur « Nombres et calculs > Relatifs : calculs »
--   bd299659 « Problèmes : températures et scores avec des relatifs » (12-P1-problemes-relatifs.json) → 4-003, sur « Nombres et calculs > Relatifs : calculs »
--   f860ce85 « Cours : nommer un calcul, vrai ou faux » (13-C7-vrai-faux-nommer-calcul.json) → 4-004, sur « Nombres et calculs > Entiers : priorités opératoires > écriture d'une expression »
--   036ab866 « Méthode : lire ou écrire un calcul, que chercher d'abord ? » (14-M3-methode-lire-ecrire-calcul.json) → 4-073, sur « Nombres et calculs > Entiers : priorités opératoires > écriture d'une expression »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/4e-series-relatifs. État relevé en prod le 2026-12-18.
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
--   from (values ('003813b8-8c74-4b7b-9c19-d2673fed34ad'::uuid), ('036ab866-b063-4e35-9b8a-797199c097de'::uuid), ('0726bbf4-915d-4741-93e2-aa4d67fbf422'::uuid), ('50d4e1d8-7955-44c0-a671-116073f2d246'::uuid), ('6c7b43dd-098b-4617-b9f1-293fae9fc055'::uuid), ('78c8b506-91a4-486a-acc3-808eca1e1fe5'::uuid), ('9f2b3bdf-54ee-4e57-816e-5fde8837b728'::uuid), ('a4b9d310-c260-4224-bc1c-4bb3e7e22612'::uuid), ('ad9b0dc4-2ed5-40fc-b648-2afc3502ec49'::uuid), ('b77d597c-42a1-43a8-a564-6ee770105225'::uuid), ('bd299659-015d-407b-b812-3873140cde5a'::uuid), ('d03efe8b-0fa6-440e-99d6-90a129dcb874'::uuid), ('f860ce85-d169-46cb-97c8-703059e80e25'::uuid), ('fd9247dc-cfe5-4ba1-83cd-73195c5155f2'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('d03efe8b-0fa6-440e-99d6-90a129dcb874'::uuid, '4-001'),
-- 	('ad9b0dc4-2ed5-40fc-b648-2afc3502ec49'::uuid, '4-001'),
-- 	('6c7b43dd-098b-4617-b9f1-293fae9fc055'::uuid, '4-001'),
-- 	('fd9247dc-cfe5-4ba1-83cd-73195c5155f2'::uuid, '4-001'),
-- 	('b77d597c-42a1-43a8-a564-6ee770105225'::uuid, '4-002'),
-- 	('0726bbf4-915d-4741-93e2-aa4d67fbf422'::uuid, '4-082'),
-- 	('78c8b506-91a4-486a-acc3-808eca1e1fe5'::uuid, '4-065'),
-- 	('a4b9d310-c260-4224-bc1c-4bb3e7e22612'::uuid, '4-003'),
-- 	('003813b8-8c74-4b7b-9c19-d2673fed34ad'::uuid, '4-003'),
-- 	('50d4e1d8-7955-44c0-a671-116073f2d246'::uuid, '4-003'),
-- 	('9f2b3bdf-54ee-4e57-816e-5fde8837b728'::uuid, '4-003'),
-- 	('bd299659-015d-407b-b812-3873140cde5a'::uuid, '4-003'),
-- 	('f860ce85-d169-46cb-97c8-703059e80e25'::uuid, '4-004'),
-- 	('036ab866-b063-4e35-9b8a-797199c097de'::uuid, '4-073')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('d03efe8b-0fa6-440e-99d6-90a129dcb874'::uuid, 'Nombres et calculs', 'Relatifs : calculs', 'produit'::text),
-- 	('ad9b0dc4-2ed5-40fc-b648-2afc3502ec49'::uuid, 'Nombres et calculs', 'Relatifs : calculs', 'produit'::text),
-- 	('6c7b43dd-098b-4617-b9f1-293fae9fc055'::uuid, 'Nombres et calculs', 'Relatifs : calculs', 'produit'::text),
-- 	('fd9247dc-cfe5-4ba1-83cd-73195c5155f2'::uuid, 'Nombres et calculs', 'Relatifs : calculs', 'produit'::text),
-- 	('b77d597c-42a1-43a8-a564-6ee770105225'::uuid, 'Nombres et calculs', 'Relatifs : calculs', 'quotient'::text),
-- 	('0726bbf4-915d-4741-93e2-aa4d67fbf422'::uuid, 'Nombres et calculs', 'Relatifs : calculs', 'sommes'::text),
-- 	('78c8b506-91a4-486a-acc3-808eca1e1fe5'::uuid, 'Algorithmique', 'Variables et instructions', 'instructions conditionnelles'::text),
-- 	('a4b9d310-c260-4224-bc1c-4bb3e7e22612'::uuid, 'Nombres et calculs', 'Relatifs : calculs', null::text),
-- 	('003813b8-8c74-4b7b-9c19-d2673fed34ad'::uuid, 'Nombres et calculs', 'Relatifs : calculs', null::text),
-- 	('50d4e1d8-7955-44c0-a671-116073f2d246'::uuid, 'Nombres et calculs', 'Relatifs : calculs', null::text),
-- 	('9f2b3bdf-54ee-4e57-816e-5fde8837b728'::uuid, 'Nombres et calculs', 'Relatifs : calculs', null::text),
-- 	('bd299659-015d-407b-b812-3873140cde5a'::uuid, 'Nombres et calculs', 'Relatifs : calculs', null::text),
-- 	('f860ce85-d169-46cb-97c8-703059e80e25'::uuid, 'Nombres et calculs', 'Entiers : priorités opératoires', 'écriture d''une expression'::text),
-- 	('036ab866-b063-4e35-9b8a-797199c097de'::uuid, 'Nombres et calculs', 'Entiers : priorités opératoires', 'écriture d''une expression'::text)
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
	('d03efe8b-0fa6-440e-99d6-90a129dcb874', 'Nombres et calculs', 'Relatifs : calculs', 'produit'),
	('ad9b0dc4-2ed5-40fc-b648-2afc3502ec49', 'Nombres et calculs', 'Relatifs : calculs', 'produit'),
	('6c7b43dd-098b-4617-b9f1-293fae9fc055', 'Nombres et calculs', 'Relatifs : calculs', 'produit'),
	('fd9247dc-cfe5-4ba1-83cd-73195c5155f2', 'Nombres et calculs', 'Relatifs : calculs', 'produit'),
	('b77d597c-42a1-43a8-a564-6ee770105225', 'Nombres et calculs', 'Relatifs : calculs', 'quotient'),
	('0726bbf4-915d-4741-93e2-aa4d67fbf422', 'Nombres et calculs', 'Relatifs : calculs', 'sommes'),
	('78c8b506-91a4-486a-acc3-808eca1e1fe5', 'Algorithmique', 'Variables et instructions', 'instructions conditionnelles'),
	('a4b9d310-c260-4224-bc1c-4bb3e7e22612', 'Nombres et calculs', 'Relatifs : calculs', null),
	('003813b8-8c74-4b7b-9c19-d2673fed34ad', 'Nombres et calculs', 'Relatifs : calculs', null),
	('50d4e1d8-7955-44c0-a671-116073f2d246', 'Nombres et calculs', 'Relatifs : calculs', null),
	('9f2b3bdf-54ee-4e57-816e-5fde8837b728', 'Nombres et calculs', 'Relatifs : calculs', null),
	('bd299659-015d-407b-b812-3873140cde5a', 'Nombres et calculs', 'Relatifs : calculs', null),
	('f860ce85-d169-46cb-97c8-703059e80e25', 'Nombres et calculs', 'Entiers : priorités opératoires', 'écriture d''une expression'),
	('036ab866-b063-4e35-9b8a-797199c097de', 'Nombres et calculs', 'Entiers : priorités opératoires', 'écriture d''une expression');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('d03efe8b-0fa6-440e-99d6-90a129dcb874', '4-001'),
	('ad9b0dc4-2ed5-40fc-b648-2afc3502ec49', '4-001'),
	('6c7b43dd-098b-4617-b9f1-293fae9fc055', '4-001'),
	('fd9247dc-cfe5-4ba1-83cd-73195c5155f2', '4-001'),
	('b77d597c-42a1-43a8-a564-6ee770105225', '4-002'),
	('0726bbf4-915d-4741-93e2-aa4d67fbf422', '4-082'),
	('78c8b506-91a4-486a-acc3-808eca1e1fe5', '4-065'),
	('a4b9d310-c260-4224-bc1c-4bb3e7e22612', '4-003'),
	('003813b8-8c74-4b7b-9c19-d2673fed34ad', '4-003'),
	('50d4e1d8-7955-44c0-a671-116073f2d246', '4-003'),
	('9f2b3bdf-54ee-4e57-816e-5fde8837b728', '4-003'),
	('bd299659-015d-407b-b812-3873140cde5a', '4-003'),
	('f860ce85-d169-46cb-97c8-703059e80e25', '4-004'),
	('036ab866-b063-4e35-9b8a-797199c097de', '4-073');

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
	if v_presents not in (0, 14) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 14', v_presents;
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

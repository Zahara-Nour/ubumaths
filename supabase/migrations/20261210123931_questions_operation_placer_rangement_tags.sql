-- ============================================================================
-- Lot operation-placer : nœud et tag de 8 modèle(s)
-- ============================================================================
--   8b254533 « Place les nombres et calcule une addition » (01-ce1-addition-placer.json) → CE1-022, sur « Nombres et calculs > Entiers : addition et soustraction > calcul posé »
--   75c5a842 « Place les nombres et calcule une soustraction » (02-ce1-soustraction-placer.json) → CE1-100, sur « Nombres et calculs > Entiers : addition et soustraction > calcul posé »
--   d6647376 « Place les nombres et calcule une addition (jusqu’à 10 000) » (03-ce2-addition-placer.json) → CE2-016, sur « Nombres et calculs > Entiers : addition et soustraction > calcul posé »
--   2c21a38b « Place les nombres et calcule une soustraction (jusqu’à 10 000) » (04-ce2-soustraction-placer.json) → CE2-090, sur « Nombres et calculs > Entiers : addition et soustraction > calcul posé »
--   e1917d4d « Place les nombres et calcule une addition de décimaux » (05-cm1-addition-decimaux-placer.json) → CM1-050, sur « Nombres et calculs > Décimaux : calculs > addition »
--   44191904 « Place les nombres et calcule une soustraction de décimaux » (06-cm1-soustraction-decimaux-placer.json) → CM1-165, sur « Nombres et calculs > Décimaux : calculs > soustraction »
--   e69cfdc9 « Place les nombres et calcule une addition de décimaux (jusqu’aux millièmes) » (07-6-addition-decimaux-placer.json) → 6-114, sur « Nombres et calculs > Décimaux : calculs > addition »
--   01bdf786 « Place les nombres et calcule une soustraction de décimaux (jusqu’aux millièmes) » (08-6-soustraction-decimaux-placer.json) → 6-198, sur « Nombres et calculs > Décimaux : calculs > soustraction »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/operation-placer. État relevé en prod le 2026-12-10.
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
--   from (values ('01bdf786-3813-4281-a45e-15fd6d11c87b'::uuid), ('2c21a38b-11df-450e-b384-607bf68c7992'::uuid), ('44191904-2054-4fda-b2bd-0166dbe156b7'::uuid), ('75c5a842-2fc7-41f0-9a06-6cdba6bd53a1'::uuid), ('8b254533-63da-46d7-82d3-c7edd48b0461'::uuid), ('d6647376-66c7-4b27-88e3-0c67dee152db'::uuid), ('e1917d4d-1a77-4b21-9ab5-1fda2f0a19ec'::uuid), ('e69cfdc9-5f74-4a8d-a7b4-1c96e6edd9a8'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('8b254533-63da-46d7-82d3-c7edd48b0461'::uuid, 'CE1-022'),
-- 	('75c5a842-2fc7-41f0-9a06-6cdba6bd53a1'::uuid, 'CE1-100'),
-- 	('d6647376-66c7-4b27-88e3-0c67dee152db'::uuid, 'CE2-016'),
-- 	('2c21a38b-11df-450e-b384-607bf68c7992'::uuid, 'CE2-090'),
-- 	('e1917d4d-1a77-4b21-9ab5-1fda2f0a19ec'::uuid, 'CM1-050'),
-- 	('44191904-2054-4fda-b2bd-0166dbe156b7'::uuid, 'CM1-165'),
-- 	('e69cfdc9-5f74-4a8d-a7b4-1c96e6edd9a8'::uuid, '6-114'),
-- 	('01bdf786-3813-4281-a45e-15fd6d11c87b'::uuid, '6-198')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('8b254533-63da-46d7-82d3-c7edd48b0461'::uuid, 'Nombres et calculs', 'Entiers : addition et soustraction', 'calcul posé'::text),
-- 	('75c5a842-2fc7-41f0-9a06-6cdba6bd53a1'::uuid, 'Nombres et calculs', 'Entiers : addition et soustraction', 'calcul posé'::text),
-- 	('d6647376-66c7-4b27-88e3-0c67dee152db'::uuid, 'Nombres et calculs', 'Entiers : addition et soustraction', 'calcul posé'::text),
-- 	('2c21a38b-11df-450e-b384-607bf68c7992'::uuid, 'Nombres et calculs', 'Entiers : addition et soustraction', 'calcul posé'::text),
-- 	('e1917d4d-1a77-4b21-9ab5-1fda2f0a19ec'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'addition'::text),
-- 	('44191904-2054-4fda-b2bd-0166dbe156b7'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'soustraction'::text),
-- 	('e69cfdc9-5f74-4a8d-a7b4-1c96e6edd9a8'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'addition'::text),
-- 	('01bdf786-3813-4281-a45e-15fd6d11c87b'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'soustraction'::text)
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
	('8b254533-63da-46d7-82d3-c7edd48b0461', 'Nombres et calculs', 'Entiers : addition et soustraction', 'calcul posé'),
	('75c5a842-2fc7-41f0-9a06-6cdba6bd53a1', 'Nombres et calculs', 'Entiers : addition et soustraction', 'calcul posé'),
	('d6647376-66c7-4b27-88e3-0c67dee152db', 'Nombres et calculs', 'Entiers : addition et soustraction', 'calcul posé'),
	('2c21a38b-11df-450e-b384-607bf68c7992', 'Nombres et calculs', 'Entiers : addition et soustraction', 'calcul posé'),
	('e1917d4d-1a77-4b21-9ab5-1fda2f0a19ec', 'Nombres et calculs', 'Décimaux : calculs', 'addition'),
	('44191904-2054-4fda-b2bd-0166dbe156b7', 'Nombres et calculs', 'Décimaux : calculs', 'soustraction'),
	('e69cfdc9-5f74-4a8d-a7b4-1c96e6edd9a8', 'Nombres et calculs', 'Décimaux : calculs', 'addition'),
	('01bdf786-3813-4281-a45e-15fd6d11c87b', 'Nombres et calculs', 'Décimaux : calculs', 'soustraction');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('8b254533-63da-46d7-82d3-c7edd48b0461', 'CE1-022'),
	('75c5a842-2fc7-41f0-9a06-6cdba6bd53a1', 'CE1-100'),
	('d6647376-66c7-4b27-88e3-0c67dee152db', 'CE2-016'),
	('2c21a38b-11df-450e-b384-607bf68c7992', 'CE2-090'),
	('e1917d4d-1a77-4b21-9ab5-1fda2f0a19ec', 'CM1-050'),
	('44191904-2054-4fda-b2bd-0166dbe156b7', 'CM1-165'),
	('e69cfdc9-5f74-4a8d-a7b4-1c96e6edd9a8', '6-114'),
	('01bdf786-3813-4281-a45e-15fd6d11c87b', '6-198');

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
	if v_presents not in (0, 8) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 8', v_presents;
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

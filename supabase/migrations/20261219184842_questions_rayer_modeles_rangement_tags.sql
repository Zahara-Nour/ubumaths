-- ============================================================================
-- Lot rayer-modeles : nœud et tag de 6 modèle(s)
-- ============================================================================
--   f3f832f3 « Grille à rayer : des entiers (petite grille) » (01-rayer-entiers-petite.json) → sans tag, sur « Nombres et calculs > Entiers : addition et soustraction »
--   fadac55b « Grille à rayer : des entiers (grande grille) » (02-rayer-entiers-grande.json) → sans tag, sur « Nombres et calculs > Entiers : addition et soustraction »
--   92c614f3 « Grille à rayer : des décimaux (petite grille) » (03-rayer-decimaux-petite.json) → 6-114, sur « Nombres et calculs > Décimaux : calculs > addition »
--   967b47ac « Grille à rayer : des décimaux (grande grille) » (04-rayer-decimaux-grande.json) → 6-114, sur « Nombres et calculs > Décimaux : calculs > addition »
--   d891f0d5 « Grille à rayer : des relatifs (petite grille) » (05-rayer-relatifs-petite.json) → 5-019, sur « Nombres et calculs > Relatifs : calculs > sommes »
--   2ac906cb « Grille à rayer : des relatifs (grande grille) » (06-rayer-relatifs-grande.json) → 5-019, sur « Nombres et calculs > Relatifs : calculs > sommes »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/rayer-modeles. État relevé en prod le 2026-12-19.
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
--   from (values ('2ac906cb-2d06-4651-844e-01eed5eebd4a'::uuid), ('92c614f3-388f-404d-b979-d646654953e7'::uuid), ('967b47ac-be33-4b92-954a-6c4a00b7bd91'::uuid), ('d891f0d5-41c3-4508-9878-1d5d7f5aed78'::uuid), ('f3f832f3-8e73-4430-9777-2caa0e92b932'::uuid), ('fadac55b-e47e-43e3-a03a-579cc4b3d169'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('92c614f3-388f-404d-b979-d646654953e7'::uuid, '6-114'),
-- 	('967b47ac-be33-4b92-954a-6c4a00b7bd91'::uuid, '6-114'),
-- 	('d891f0d5-41c3-4508-9878-1d5d7f5aed78'::uuid, '5-019'),
-- 	('2ac906cb-2d06-4651-844e-01eed5eebd4a'::uuid, '5-019')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('f3f832f3-8e73-4430-9777-2caa0e92b932'::uuid, 'Nombres et calculs', 'Entiers : addition et soustraction', null::text),
-- 	('fadac55b-e47e-43e3-a03a-579cc4b3d169'::uuid, 'Nombres et calculs', 'Entiers : addition et soustraction', null::text),
-- 	('92c614f3-388f-404d-b979-d646654953e7'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'addition'::text),
-- 	('967b47ac-be33-4b92-954a-6c4a00b7bd91'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'addition'::text),
-- 	('d891f0d5-41c3-4508-9878-1d5d7f5aed78'::uuid, 'Nombres et calculs', 'Relatifs : calculs', 'sommes'::text),
-- 	('2ac906cb-2d06-4651-844e-01eed5eebd4a'::uuid, 'Nombres et calculs', 'Relatifs : calculs', 'sommes'::text)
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
	('f3f832f3-8e73-4430-9777-2caa0e92b932', 'Nombres et calculs', 'Entiers : addition et soustraction', null),
	('fadac55b-e47e-43e3-a03a-579cc4b3d169', 'Nombres et calculs', 'Entiers : addition et soustraction', null),
	('92c614f3-388f-404d-b979-d646654953e7', 'Nombres et calculs', 'Décimaux : calculs', 'addition'),
	('967b47ac-be33-4b92-954a-6c4a00b7bd91', 'Nombres et calculs', 'Décimaux : calculs', 'addition'),
	('d891f0d5-41c3-4508-9878-1d5d7f5aed78', 'Nombres et calculs', 'Relatifs : calculs', 'sommes'),
	('2ac906cb-2d06-4651-844e-01eed5eebd4a', 'Nombres et calculs', 'Relatifs : calculs', 'sommes');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('92c614f3-388f-404d-b979-d646654953e7', '6-114'),
	('967b47ac-be33-4b92-954a-6c4a00b7bd91', '6-114'),
	('d891f0d5-41c3-4508-9878-1d5d7f5aed78', '5-019'),
	('2ac906cb-2d06-4651-844e-01eed5eebd4a', '5-019');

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
	if v_presents not in (0, 6) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 6', v_presents;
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

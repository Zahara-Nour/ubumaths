-- ============================================================================
-- Lot tcomp-4-fonctions : nœud et tag de 5 modèle(s)
-- ============================================================================
--   b52763c5 « Cours : la fonction réciproque » (01-fonction-reciproque.json) → TCOMP-223, sur « Fonctions > Continuité > fonction réciproque »
--   0e517a6b « Courbe de la réciproque : symétrie par rapport à y = x » (02-courbe-de-la-reciproque.json) → TCOMP-340, sur « Fonctions > Continuité > fonction réciproque »
--   04f3fc54 « Problème : utiliser l'allure des courbes de référence » (03-allure-des-courbes-de-reference.json) → TCOMP-232, sur « Fonctions > Généralités sur les fonctions »
--   7defafb9 « Résoudre f(x) ⩽ k avec le tableau de variation » (04-inequation-avec-le-tableau-de-variation.json) → TCOMP-234, sur « Fonctions > Généralités sur les fonctions > variations »
--   575ce0cf « Programmer la méthode de balayage en Python » (05-programmer-le-balayage.json) → TCOMP-243, sur « Fonctions > Continuité > encadrement d'une solution »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-4-fonctions. État relevé en prod le 2026-12-11.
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
--   from (values ('04f3fc54-133f-436f-8bab-359545065a88'::uuid), ('0e517a6b-ccb4-4bc0-8008-3b6e8d2a3404'::uuid), ('575ce0cf-b537-4352-9178-84344ab8b191'::uuid), ('7defafb9-21d3-40c3-855d-b8d3c0410c28'::uuid), ('b52763c5-432d-4d8c-a680-5848e744103e'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('b52763c5-432d-4d8c-a680-5848e744103e'::uuid, 'TCOMP-223'),
-- 	('0e517a6b-ccb4-4bc0-8008-3b6e8d2a3404'::uuid, 'TCOMP-340'),
-- 	('04f3fc54-133f-436f-8bab-359545065a88'::uuid, 'TCOMP-232'),
-- 	('7defafb9-21d3-40c3-855d-b8d3c0410c28'::uuid, 'TCOMP-234'),
-- 	('575ce0cf-b537-4352-9178-84344ab8b191'::uuid, 'TCOMP-243')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('b52763c5-432d-4d8c-a680-5848e744103e'::uuid, 'Fonctions', 'Continuité', 'fonction réciproque'::text),
-- 	('0e517a6b-ccb4-4bc0-8008-3b6e8d2a3404'::uuid, 'Fonctions', 'Continuité', 'fonction réciproque'::text),
-- 	('04f3fc54-133f-436f-8bab-359545065a88'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('7defafb9-21d3-40c3-855d-b8d3c0410c28'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'variations'::text),
-- 	('575ce0cf-b537-4352-9178-84344ab8b191'::uuid, 'Fonctions', 'Continuité', 'encadrement d''une solution'::text)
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
	('b52763c5-432d-4d8c-a680-5848e744103e', 'Fonctions', 'Continuité', 'fonction réciproque'),
	('0e517a6b-ccb4-4bc0-8008-3b6e8d2a3404', 'Fonctions', 'Continuité', 'fonction réciproque'),
	('04f3fc54-133f-436f-8bab-359545065a88', 'Fonctions', 'Généralités sur les fonctions', null),
	('7defafb9-21d3-40c3-855d-b8d3c0410c28', 'Fonctions', 'Généralités sur les fonctions', 'variations'),
	('575ce0cf-b537-4352-9178-84344ab8b191', 'Fonctions', 'Continuité', 'encadrement d''une solution');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('b52763c5-432d-4d8c-a680-5848e744103e', 'TCOMP-223'),
	('0e517a6b-ccb4-4bc0-8008-3b6e8d2a3404', 'TCOMP-340'),
	('04f3fc54-133f-436f-8bab-359545065a88', 'TCOMP-232'),
	('7defafb9-21d3-40c3-855d-b8d3c0410c28', 'TCOMP-234'),
	('575ce0cf-b537-4352-9178-84344ab8b191', 'TCOMP-243');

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
	if v_presents not in (0, 5) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 5', v_presents;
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

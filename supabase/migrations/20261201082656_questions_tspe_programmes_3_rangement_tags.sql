-- ============================================================================
-- Lot tspe-programmes-3 : nœud et tag de 7 modèle(s)
-- ============================================================================
--   a1d2cb60 « Programmer l'algorithme de Briggs pour le logarithme en Python » (01-briggs.json) → TSPE-450, sur « Fonctions > Logarithmes > propriétés algébriques »
--   5dfda1d8 « Programmer la méthode d'Euler en Python » (02-euler.json) → TSPE-474, sur « Équations différentielles > Généralités > méthode d'Euler »
--   894e6a02 « Programmer la méthode des rectangles en Python » (03-rectangles.json) → TSPE-498, sur « Intégration > Calcul d'intégrales > méthode des rectangles »
--   49aaf323 « Programmer la méthode des milieux en Python » (04-milieux.json) → TSPE-610, sur « Intégration > Calcul d'intégrales > méthode des rectangles »
--   6d82f15f « Programmer la méthode des trapèzes en Python » (05-trapezes.json) → TSPE-611, sur « Intégration > Calcul d'intégrales > méthode des rectangles »
--   dc5ae580 « Programmer la méthode de Monte-Carlo pour une intégrale en Python » (06-monte-carlo.json) → TSPE-499, sur « Intégration > Intégrale et aire > aire algébrique »
--   4f95bcc7 « Programmer l'algorithme de Brouncker pour ln 2 en Python » (07-brouncker.json) → TSPE-500, sur « Intégration > Calcul d'intégrales > méthode des rectangles »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tspe-programmes-3. État relevé en prod le 2026-12-01.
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
--   from (values ('49aaf323-eee2-4387-855f-87578150ca29'::uuid), ('4f95bcc7-0fad-43af-9808-815a4b33b7f7'::uuid), ('5dfda1d8-34e6-40d1-8e3c-4d62049d9814'::uuid), ('6d82f15f-ba0a-4dae-a00b-e7a453dd4e13'::uuid), ('894e6a02-62a0-46b1-b93e-0dfa4684b902'::uuid), ('a1d2cb60-8303-45b8-acee-8d5710413c50'::uuid), ('dc5ae580-3cc3-4565-a52d-110e429c73ca'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('a1d2cb60-8303-45b8-acee-8d5710413c50'::uuid, 'TSPE-450'),
-- 	('5dfda1d8-34e6-40d1-8e3c-4d62049d9814'::uuid, 'TSPE-474'),
-- 	('894e6a02-62a0-46b1-b93e-0dfa4684b902'::uuid, 'TSPE-498'),
-- 	('49aaf323-eee2-4387-855f-87578150ca29'::uuid, 'TSPE-610'),
-- 	('6d82f15f-ba0a-4dae-a00b-e7a453dd4e13'::uuid, 'TSPE-611'),
-- 	('dc5ae580-3cc3-4565-a52d-110e429c73ca'::uuid, 'TSPE-499'),
-- 	('4f95bcc7-0fad-43af-9808-815a4b33b7f7'::uuid, 'TSPE-500')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('a1d2cb60-8303-45b8-acee-8d5710413c50'::uuid, 'Fonctions', 'Logarithmes', 'propriétés algébriques'::text),
-- 	('5dfda1d8-34e6-40d1-8e3c-4d62049d9814'::uuid, 'Équations différentielles', 'Généralités', 'méthode d''Euler'::text),
-- 	('894e6a02-62a0-46b1-b93e-0dfa4684b902'::uuid, 'Intégration', 'Calcul d''intégrales', 'méthode des rectangles'::text),
-- 	('49aaf323-eee2-4387-855f-87578150ca29'::uuid, 'Intégration', 'Calcul d''intégrales', 'méthode des rectangles'::text),
-- 	('6d82f15f-ba0a-4dae-a00b-e7a453dd4e13'::uuid, 'Intégration', 'Calcul d''intégrales', 'méthode des rectangles'::text),
-- 	('dc5ae580-3cc3-4565-a52d-110e429c73ca'::uuid, 'Intégration', 'Intégrale et aire', 'aire algébrique'::text),
-- 	('4f95bcc7-0fad-43af-9808-815a4b33b7f7'::uuid, 'Intégration', 'Calcul d''intégrales', 'méthode des rectangles'::text)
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
	('a1d2cb60-8303-45b8-acee-8d5710413c50', 'Fonctions', 'Logarithmes', 'propriétés algébriques'),
	('5dfda1d8-34e6-40d1-8e3c-4d62049d9814', 'Équations différentielles', 'Généralités', 'méthode d''Euler'),
	('894e6a02-62a0-46b1-b93e-0dfa4684b902', 'Intégration', 'Calcul d''intégrales', 'méthode des rectangles'),
	('49aaf323-eee2-4387-855f-87578150ca29', 'Intégration', 'Calcul d''intégrales', 'méthode des rectangles'),
	('6d82f15f-ba0a-4dae-a00b-e7a453dd4e13', 'Intégration', 'Calcul d''intégrales', 'méthode des rectangles'),
	('dc5ae580-3cc3-4565-a52d-110e429c73ca', 'Intégration', 'Intégrale et aire', 'aire algébrique'),
	('4f95bcc7-0fad-43af-9808-815a4b33b7f7', 'Intégration', 'Calcul d''intégrales', 'méthode des rectangles');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('a1d2cb60-8303-45b8-acee-8d5710413c50', 'TSPE-450'),
	('5dfda1d8-34e6-40d1-8e3c-4d62049d9814', 'TSPE-474'),
	('894e6a02-62a0-46b1-b93e-0dfa4684b902', 'TSPE-498'),
	('49aaf323-eee2-4387-855f-87578150ca29', 'TSPE-610'),
	('6d82f15f-ba0a-4dae-a00b-e7a453dd4e13', 'TSPE-611'),
	('dc5ae580-3cc3-4565-a52d-110e429c73ca', 'TSPE-499'),
	('4f95bcc7-0fad-43af-9808-815a4b33b7f7', 'TSPE-500');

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
	if v_presents not in (0, 7) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 7', v_presents;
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

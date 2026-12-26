-- ============================================================================
-- Lot idees-6e-donnees : nœud et tag de 1 modèle(s), niveau(x) ajouté(s) à 4 modèle(s)
-- ============================================================================
--   04cccd58 « Lire un emploi du temps » (idees-6e-donnees-neufs/lire-un-emploi-du-temps.json) → CM2-107, sur « Statistiques > Représenter des données > tableaux »
--   4e196673 « Lis la courbe (heure par heure, kg, km) » (idees-6e-donnees-publies/4e196673.json) : niveaux {CM2} → {CM2, 6}
--   9d601156 « Lis le diagramme en barres (axe de 100, 200 ou 500) » (idees-6e-donnees-publies/9d601156.json) : niveaux {CM2} → {CM2, 6}
--   c382e240 « Lis un tableau (grands nombres, décimaux, double entrée) » (idees-6e-donnees-publies/c382e240.json) : niveaux {CM2} → {CM2, 6}
--   d8a1484c « Lis le diagramme circulaire » (idees-6e-donnees-publies/d8a1484c.json) : niveaux {CM2} → {CM2, 6}
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/idees-6e-donnees-neufs, scripts/questions/idees-6e-donnees-publies. État relevé en prod le 2026-11-29.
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
--   from (values ('04cccd58-2b24-4525-acf7-fdd48af4b9a7'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('04cccd58-2b24-4525-acf7-fdd48af4b9a7'::uuid, 'CM2-107')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('04cccd58-2b24-4525-acf7-fdd48af4b9a7'::uuid, 'Statistiques', 'Représenter des données', 'tableaux'::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- update public.question_templates set grades = array['CM2']::text[]
--  where id = '4e196673-02f1-43e1-b895-394185bad8d2' and grades = array['CM2', '6']::text[];
-- update public.question_templates set grades = array['CM2']::text[]
--  where id = '9d601156-86e1-4b56-ac11-f6cbf96182b4' and grades = array['CM2', '6']::text[];
-- update public.question_templates set grades = array['CM2']::text[]
--  where id = 'c382e240-277c-44eb-a79d-e6a763daa8bf' and grades = array['CM2', '6']::text[];
-- update public.question_templates set grades = array['CM2']::text[]
--  where id = 'd8a1484c-3a3c-46ca-8396-5aaacd8c261f' and grades = array['CM2', '6']::text[];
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
	('04cccd58-2b24-4525-acf7-fdd48af4b9a7', 'Statistiques', 'Représenter des données', 'tableaux');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('04cccd58-2b24-4525-acf7-fdd48af4b9a7', 'CM2-107');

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
	if v_presents not in (0, 1) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 1', v_presents;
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

-- ---- Niveaux ajoutés à des modèles déjà rangés ---------------------------------------
-- Garde : niveaux EXACTEMENT ceux du relevé, sinon une retouche faite depuis serait écrasée.
-- Modèle absent (base locale) : rien. Le modèle garde son nœud, son point et son statut.
select 1 from public.question_templates where id in ('4e196673-02f1-43e1-b895-394185bad8d2', '9d601156-86e1-4b56-ac11-f6cbf96182b4', 'c382e240-277c-44eb-a79d-e6a763daa8bf', 'd8a1484c-3a3c-46ca-8396-5aaacd8c261f') order by id for update;
do $niveaux$
declare v_grades text[];
begin
	select grades into v_grades from public.question_templates where id = '4e196673-02f1-43e1-b895-394185bad8d2';
	if found and v_grades is distinct from array['CM2']::text[] then
		raise exception 'niveaux de 4e196673 changés depuis le relevé : %', v_grades;
	end if;
	select grades into v_grades from public.question_templates where id = '9d601156-86e1-4b56-ac11-f6cbf96182b4';
	if found and v_grades is distinct from array['CM2']::text[] then
		raise exception 'niveaux de 9d601156 changés depuis le relevé : %', v_grades;
	end if;
	select grades into v_grades from public.question_templates where id = 'c382e240-277c-44eb-a79d-e6a763daa8bf';
	if found and v_grades is distinct from array['CM2']::text[] then
		raise exception 'niveaux de c382e240 changés depuis le relevé : %', v_grades;
	end if;
	select grades into v_grades from public.question_templates where id = 'd8a1484c-3a3c-46ca-8396-5aaacd8c261f';
	if found and v_grades is distinct from array['CM2']::text[] then
		raise exception 'niveaux de d8a1484c changés depuis le relevé : %', v_grades;
	end if;
end $niveaux$;
alter table public.question_templates disable trigger update_question_templates_updated_at;
update public.question_templates set grades = array['CM2', '6']::text[]
 where id = '4e196673-02f1-43e1-b895-394185bad8d2' and grades = array['CM2']::text[];
update public.question_templates set grades = array['CM2', '6']::text[]
 where id = '9d601156-86e1-4b56-ac11-f6cbf96182b4' and grades = array['CM2']::text[];
update public.question_templates set grades = array['CM2', '6']::text[]
 where id = 'c382e240-277c-44eb-a79d-e6a763daa8bf' and grades = array['CM2']::text[];
update public.question_templates set grades = array['CM2', '6']::text[]
 where id = 'd8a1484c-3a3c-46ca-8396-5aaacd8c261f' and grades = array['CM2']::text[];
alter table public.question_templates enable trigger update_question_templates_updated_at;

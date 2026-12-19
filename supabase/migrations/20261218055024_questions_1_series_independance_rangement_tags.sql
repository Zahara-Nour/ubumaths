-- ============================================================================
-- Lot 1_series_independance : nœud et tag de 7 modèle(s)
-- ============================================================================
--   137dedc0 « Cours : l'indépendance de deux évènements (carte) » (C1-cours-carte-independance-de-deux-evenements.json) → 1GEN-009, sur « Probabilités > Probabilités conditionnelles > indépendance »
--   04527f11 « Cours : répéter une épreuve à deux issues (carte) » (C2-cours-carte-repeter-une-epreuve-a-deux-issues.json) → 1GEN-010, sur « Probabilités > Probabilités conditionnelles > épreuves indépendantes successives »
--   465e69b8 « Cours : vrai ou faux sur l'arbre d'une répétition » (C3-cours-vrai-ou-faux-arbre-d-une-repetition.json) → 1GEN-011, sur « Probabilités > Probabilités conditionnelles > épreuves indépendantes successives »
--   3b882e87 « Méthode : justifier que deux évènements sont indépendants » (M1-methode-justifier-l-independance.json) → 1GEN-047, sur « Probabilités > Probabilités conditionnelles > indépendance »
--   f213edb3 « Méthode : utiliser l'indépendance de deux évènements » (M2-methode-utiliser-l-independance.json) → 1GEN-012, sur « Probabilités > Probabilités conditionnelles > indépendance »
--   55f98836 « Méthode : répétition d'une épreuve, quel calcul ? » (M3-methode-repetition-quel-calcul.json) → 1GEN-046, sur « Probabilités > Probabilités conditionnelles > épreuves indépendantes successives »
--   a8ada6c5 « Problème : jeux de hasard et répétitions » (P1-probleme-jeux-de-hasard-et-repetitions.json) → 1GEN-046, sur « Probabilités > Probabilités conditionnelles > épreuves indépendantes successives »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/1gen-series-independance. État relevé en prod le 2026-12-18.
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
--   from (values ('04527f11-398f-4484-926b-295f19b39a7c'::uuid), ('137dedc0-d9ee-482c-a00e-9f5050902242'::uuid), ('3b882e87-7572-403c-921b-367afc93a852'::uuid), ('465e69b8-04e3-4f1b-98bd-8e1cdd10d647'::uuid), ('55f98836-2a12-47d2-be71-7d9d1e1f03f2'::uuid), ('a8ada6c5-093c-4fd3-bc4d-3df4e63e6bcb'::uuid), ('f213edb3-7b35-4a9e-b1e9-ee6bbf3f26e9'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('137dedc0-d9ee-482c-a00e-9f5050902242'::uuid, '1GEN-009'),
-- 	('04527f11-398f-4484-926b-295f19b39a7c'::uuid, '1GEN-010'),
-- 	('465e69b8-04e3-4f1b-98bd-8e1cdd10d647'::uuid, '1GEN-011'),
-- 	('3b882e87-7572-403c-921b-367afc93a852'::uuid, '1GEN-047'),
-- 	('f213edb3-7b35-4a9e-b1e9-ee6bbf3f26e9'::uuid, '1GEN-012'),
-- 	('55f98836-2a12-47d2-be71-7d9d1e1f03f2'::uuid, '1GEN-046'),
-- 	('a8ada6c5-093c-4fd3-bc4d-3df4e63e6bcb'::uuid, '1GEN-046')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('137dedc0-d9ee-482c-a00e-9f5050902242'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'indépendance'::text),
-- 	('04527f11-398f-4484-926b-295f19b39a7c'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'::text),
-- 	('465e69b8-04e3-4f1b-98bd-8e1cdd10d647'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'::text),
-- 	('3b882e87-7572-403c-921b-367afc93a852'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'indépendance'::text),
-- 	('f213edb3-7b35-4a9e-b1e9-ee6bbf3f26e9'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'indépendance'::text),
-- 	('55f98836-2a12-47d2-be71-7d9d1e1f03f2'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'::text),
-- 	('a8ada6c5-093c-4fd3-bc4d-3df4e63e6bcb'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'::text)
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
	('137dedc0-d9ee-482c-a00e-9f5050902242', 'Probabilités', 'Probabilités conditionnelles', 'indépendance'),
	('04527f11-398f-4484-926b-295f19b39a7c', 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'),
	('465e69b8-04e3-4f1b-98bd-8e1cdd10d647', 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'),
	('3b882e87-7572-403c-921b-367afc93a852', 'Probabilités', 'Probabilités conditionnelles', 'indépendance'),
	('f213edb3-7b35-4a9e-b1e9-ee6bbf3f26e9', 'Probabilités', 'Probabilités conditionnelles', 'indépendance'),
	('55f98836-2a12-47d2-be71-7d9d1e1f03f2', 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'),
	('a8ada6c5-093c-4fd3-bc4d-3df4e63e6bcb', 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('137dedc0-d9ee-482c-a00e-9f5050902242', '1GEN-009'),
	('04527f11-398f-4484-926b-295f19b39a7c', '1GEN-010'),
	('465e69b8-04e3-4f1b-98bd-8e1cdd10d647', '1GEN-011'),
	('3b882e87-7572-403c-921b-367afc93a852', '1GEN-047'),
	('f213edb3-7b35-4a9e-b1e9-ee6bbf3f26e9', '1GEN-012'),
	('55f98836-2a12-47d2-be71-7d9d1e1f03f2', '1GEN-046'),
	('a8ada6c5-093c-4fd3-bc4d-3df4e63e6bcb', '1GEN-046');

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

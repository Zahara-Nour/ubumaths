-- ============================================================================
-- Lot idees-2de-geometrie : nœud et tag de 7 modèle(s), niveau(x) ajouté(s) à 1 modèle(s)
-- ============================================================================
--   9bc52d3e « Quatrième sommet d'un parallélogramme » (idees-2de-geometrie-neufs/n1-quatrieme-sommet-parallelogramme.json) → 2-494, sur « Géométrie > Vecteurs > égalité de vecteurs »
--   67c491ca « Parallélogramme, trapèze ou ni l'un ni l'autre ? » (idees-2de-geometrie-neufs/n2-quadrilatere-nature-repere.json) → 2-494, sur « Géométrie > Vecteurs > colinéarité »
--   f60d5079 « Nature d'un triangle ou d'un parallélogramme » (idees-2de-geometrie-neufs/n3-nature-triangle-parallelogramme.json) → 2-494, sur « Géométrie > Vecteurs > norme »
--   b04072b2 « Point d'intersection de deux droites lu sur un graphique » (idees-2de-geometrie-neufs/n4-intersection-droites-graphique.json) → 2-319, sur « Géométrie > Géométrie repérée > intersection de deux droites »
--   1354f768 « Tracer une droite par un point et sa pente » (idees-2de-geometrie-neufs/n5-tracer-droite-point-pente.json) → 2-313, sur « Fonctions > Fonctions affines > coefficient directeur et ordonnée à l'origine »
--   db4220a5 « Problème à deux inconnues » (idees-2de-geometrie-neufs/q2-probleme-deux-inconnues.json) → sans tag, sur « Matrices > Systèmes linéaires > résolution »
--   17ebe187 « Résoudre un système de deux équations » (idees-2de-geometrie-neufs/q2-resoudre-systeme.json) → sans tag, sur « Matrices > Systèmes linéaires > résolution »
--   f5585668 « Lire l'équation réduite d'une droite sur un graphique » (idees-2de-geometrie-publies/f5585668.json) : niveaux {1_SPE, 1_TECHNO} → {1_SPE, 1_TECHNO, 2}
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/idees-2de-geometrie-neufs, scripts/questions/idees-2de-geometrie-publies. État relevé en prod le 2026-11-29.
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
--   from (values ('1354f768-80d4-4436-a418-83bf1f65a345'::uuid), ('17ebe187-f91c-4335-855b-dc0ebcb7cc9a'::uuid), ('67c491ca-1a70-4737-bf41-6edf4dc7c5d0'::uuid), ('9bc52d3e-417f-42c4-b747-3e0db2997acf'::uuid), ('b04072b2-1462-4e5e-a686-636edddfd144'::uuid), ('db4220a5-deea-4030-871b-a93a080e6858'::uuid), ('f60d5079-b957-4876-a490-5a76545b6f2e'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('9bc52d3e-417f-42c4-b747-3e0db2997acf'::uuid, '2-494'),
-- 	('67c491ca-1a70-4737-bf41-6edf4dc7c5d0'::uuid, '2-494'),
-- 	('f60d5079-b957-4876-a490-5a76545b6f2e'::uuid, '2-494'),
-- 	('b04072b2-1462-4e5e-a686-636edddfd144'::uuid, '2-319'),
-- 	('1354f768-80d4-4436-a418-83bf1f65a345'::uuid, '2-313')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('9bc52d3e-417f-42c4-b747-3e0db2997acf'::uuid, 'Géométrie', 'Vecteurs', 'égalité de vecteurs'::text),
-- 	('67c491ca-1a70-4737-bf41-6edf4dc7c5d0'::uuid, 'Géométrie', 'Vecteurs', 'colinéarité'::text),
-- 	('f60d5079-b957-4876-a490-5a76545b6f2e'::uuid, 'Géométrie', 'Vecteurs', 'norme'::text),
-- 	('b04072b2-1462-4e5e-a686-636edddfd144'::uuid, 'Géométrie', 'Géométrie repérée', 'intersection de deux droites'::text),
-- 	('1354f768-80d4-4436-a418-83bf1f65a345'::uuid, 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'::text),
-- 	('db4220a5-deea-4030-871b-a93a080e6858'::uuid, 'Matrices', 'Systèmes linéaires', 'résolution'::text),
-- 	('17ebe187-f91c-4335-855b-dc0ebcb7cc9a'::uuid, 'Matrices', 'Systèmes linéaires', 'résolution'::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- update public.question_templates set grades = array['1_SPE', '1_TECHNO']::text[]
--  where id = 'f5585668-2ec1-45d1-a279-d82f45903926' and grades = array['1_SPE', '1_TECHNO', '2']::text[];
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
	('9bc52d3e-417f-42c4-b747-3e0db2997acf', 'Géométrie', 'Vecteurs', 'égalité de vecteurs'),
	('67c491ca-1a70-4737-bf41-6edf4dc7c5d0', 'Géométrie', 'Vecteurs', 'colinéarité'),
	('f60d5079-b957-4876-a490-5a76545b6f2e', 'Géométrie', 'Vecteurs', 'norme'),
	('b04072b2-1462-4e5e-a686-636edddfd144', 'Géométrie', 'Géométrie repérée', 'intersection de deux droites'),
	('1354f768-80d4-4436-a418-83bf1f65a345', 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'),
	('db4220a5-deea-4030-871b-a93a080e6858', 'Matrices', 'Systèmes linéaires', 'résolution'),
	('17ebe187-f91c-4335-855b-dc0ebcb7cc9a', 'Matrices', 'Systèmes linéaires', 'résolution');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('9bc52d3e-417f-42c4-b747-3e0db2997acf', '2-494'),
	('67c491ca-1a70-4737-bf41-6edf4dc7c5d0', '2-494'),
	('f60d5079-b957-4876-a490-5a76545b6f2e', '2-494'),
	('b04072b2-1462-4e5e-a686-636edddfd144', '2-319'),
	('1354f768-80d4-4436-a418-83bf1f65a345', '2-313');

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

-- ---- Niveaux ajoutés à des modèles déjà rangés ---------------------------------------
-- Garde : niveaux EXACTEMENT ceux du relevé, sinon une retouche faite depuis serait écrasée.
-- Modèle absent (base locale) : rien. Le modèle garde son nœud, son point et son statut.
select 1 from public.question_templates where id in ('f5585668-2ec1-45d1-a279-d82f45903926') order by id for update;
do $niveaux$
declare v_grades text[];
begin
	select grades into v_grades from public.question_templates where id = 'f5585668-2ec1-45d1-a279-d82f45903926';
	if found and v_grades is distinct from array['1_SPE', '1_TECHNO']::text[] then
		raise exception 'niveaux de f5585668 changés depuis le relevé : %', v_grades;
	end if;
end $niveaux$;
alter table public.question_templates disable trigger update_question_templates_updated_at;
update public.question_templates set grades = array['1_SPE', '1_TECHNO', '2']::text[]
 where id = 'f5585668-2ec1-45d1-a279-d82f45903926' and grades = array['1_SPE', '1_TECHNO']::text[];
alter table public.question_templates enable trigger update_question_templates_updated_at;

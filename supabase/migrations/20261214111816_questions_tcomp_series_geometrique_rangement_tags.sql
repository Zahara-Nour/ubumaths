-- ============================================================================
-- Lot tcomp-series-geometrique : nœud et tag de 10 modèle(s)
-- ============================================================================
--   624101fc « Carte de cours : loi géométrique, P(X = k), P(X > k) et espérance » (W1-cours-carte-loi-geometrique.json) → TCOMP-364, sur « Probabilités > Autres lois > loi géométrique »
--   be7d3a16 « Algorithme : simuler le rang du premier succès en Python » (W10-algorithme-simuler-loi-geometrique.json) → TCOMP-293, sur « Probabilités > Autres lois > loi géométrique »
--   7aa97dd6 « Carte de cours : absence de mémoire de la loi géométrique » (W2-cours-carte-absence-de-memoire.json) → TCOMP-294, sur « Probabilités > Autres lois > absence de mémoire »
--   4fbb104d « Méthode : loi géométrique, quelle expression pour cette probabilité ? » (W3-methode-quel-calcul-loi-geometrique.json) → TCOMP-298, sur « Probabilités > Autres lois > loi géométrique »
--   b19062d4 « Méthode : justifier qu'une variable suit une loi géométrique (étapes) » (W4-methode-justifier-loi-geometrique.json) → TCOMP-368, sur « Probabilités > Autres lois > loi géométrique »
--   9d72f1fa « Loi binomiale, loi géométrique ou aucune des deux ? » (W5-application-binomiale-ou-geometrique.json) → TCOMP-368, sur « Probabilités > Autres lois > loi géométrique »
--   9418b1ee « Loi géométrique : trouver un seuil avec le logarithme » (W6-application-seuil-par-logarithme.json) → TCOMP-298, sur « Probabilités > Autres lois > loi géométrique »
--   f9c2527c « Loi géométrique : nombre moyen d'essais et paramètre p » (W7-application-esperance-loi-geometrique.json) → TCOMP-365, sur « Probabilités > Autres lois > loi géométrique »
--   ccf9d5b4 « Loi géométrique sans mémoire : déjà m échecs, et ensuite ? » (W8-application-absence-de-memoire-en-situation.json) → TCOMP-301, sur « Probabilités > Autres lois > absence de mémoire »
--   3f48b2c0 « Problème : temps d'attente du premier évènement (loi géométrique) » (W9-probleme-temps-d-attente.json) → TCOMP-368, sur « Probabilités > Autres lois > loi géométrique »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-series-geometrique. État relevé en prod le 2026-12-14.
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
--   from (values ('3f48b2c0-6c86-4905-9a34-20c7df03970c'::uuid), ('4fbb104d-f433-453c-a7c4-478c57a86184'::uuid), ('624101fc-751d-4397-bac5-7966d2cd9089'::uuid), ('7aa97dd6-f5eb-4a57-b9a7-5bf9ec3b1958'::uuid), ('9418b1ee-f4b4-4992-b00d-cba87ff6b46e'::uuid), ('9d72f1fa-7ee7-4117-a32f-0d6c4a7c99d5'::uuid), ('b19062d4-ccd5-4a35-ad23-1a1dafc66798'::uuid), ('be7d3a16-8cae-4115-9b2c-6fdddf460446'::uuid), ('ccf9d5b4-88e2-4ea9-9b7c-e86fc8695f8c'::uuid), ('f9c2527c-6bbb-4772-96e2-2dbc6bd83d2a'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('624101fc-751d-4397-bac5-7966d2cd9089'::uuid, 'TCOMP-364'),
-- 	('be7d3a16-8cae-4115-9b2c-6fdddf460446'::uuid, 'TCOMP-293'),
-- 	('7aa97dd6-f5eb-4a57-b9a7-5bf9ec3b1958'::uuid, 'TCOMP-294'),
-- 	('4fbb104d-f433-453c-a7c4-478c57a86184'::uuid, 'TCOMP-298'),
-- 	('b19062d4-ccd5-4a35-ad23-1a1dafc66798'::uuid, 'TCOMP-368'),
-- 	('9d72f1fa-7ee7-4117-a32f-0d6c4a7c99d5'::uuid, 'TCOMP-368'),
-- 	('9418b1ee-f4b4-4992-b00d-cba87ff6b46e'::uuid, 'TCOMP-298'),
-- 	('f9c2527c-6bbb-4772-96e2-2dbc6bd83d2a'::uuid, 'TCOMP-365'),
-- 	('ccf9d5b4-88e2-4ea9-9b7c-e86fc8695f8c'::uuid, 'TCOMP-301'),
-- 	('3f48b2c0-6c86-4905-9a34-20c7df03970c'::uuid, 'TCOMP-368')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('624101fc-751d-4397-bac5-7966d2cd9089'::uuid, 'Probabilités', 'Autres lois', 'loi géométrique'::text),
-- 	('be7d3a16-8cae-4115-9b2c-6fdddf460446'::uuid, 'Probabilités', 'Autres lois', 'loi géométrique'::text),
-- 	('7aa97dd6-f5eb-4a57-b9a7-5bf9ec3b1958'::uuid, 'Probabilités', 'Autres lois', 'absence de mémoire'::text),
-- 	('4fbb104d-f433-453c-a7c4-478c57a86184'::uuid, 'Probabilités', 'Autres lois', 'loi géométrique'::text),
-- 	('b19062d4-ccd5-4a35-ad23-1a1dafc66798'::uuid, 'Probabilités', 'Autres lois', 'loi géométrique'::text),
-- 	('9d72f1fa-7ee7-4117-a32f-0d6c4a7c99d5'::uuid, 'Probabilités', 'Autres lois', 'loi géométrique'::text),
-- 	('9418b1ee-f4b4-4992-b00d-cba87ff6b46e'::uuid, 'Probabilités', 'Autres lois', 'loi géométrique'::text),
-- 	('f9c2527c-6bbb-4772-96e2-2dbc6bd83d2a'::uuid, 'Probabilités', 'Autres lois', 'loi géométrique'::text),
-- 	('ccf9d5b4-88e2-4ea9-9b7c-e86fc8695f8c'::uuid, 'Probabilités', 'Autres lois', 'absence de mémoire'::text),
-- 	('3f48b2c0-6c86-4905-9a34-20c7df03970c'::uuid, 'Probabilités', 'Autres lois', 'loi géométrique'::text)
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
	('624101fc-751d-4397-bac5-7966d2cd9089', 'Probabilités', 'Autres lois', 'loi géométrique'),
	('be7d3a16-8cae-4115-9b2c-6fdddf460446', 'Probabilités', 'Autres lois', 'loi géométrique'),
	('7aa97dd6-f5eb-4a57-b9a7-5bf9ec3b1958', 'Probabilités', 'Autres lois', 'absence de mémoire'),
	('4fbb104d-f433-453c-a7c4-478c57a86184', 'Probabilités', 'Autres lois', 'loi géométrique'),
	('b19062d4-ccd5-4a35-ad23-1a1dafc66798', 'Probabilités', 'Autres lois', 'loi géométrique'),
	('9d72f1fa-7ee7-4117-a32f-0d6c4a7c99d5', 'Probabilités', 'Autres lois', 'loi géométrique'),
	('9418b1ee-f4b4-4992-b00d-cba87ff6b46e', 'Probabilités', 'Autres lois', 'loi géométrique'),
	('f9c2527c-6bbb-4772-96e2-2dbc6bd83d2a', 'Probabilités', 'Autres lois', 'loi géométrique'),
	('ccf9d5b4-88e2-4ea9-9b7c-e86fc8695f8c', 'Probabilités', 'Autres lois', 'absence de mémoire'),
	('3f48b2c0-6c86-4905-9a34-20c7df03970c', 'Probabilités', 'Autres lois', 'loi géométrique');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('624101fc-751d-4397-bac5-7966d2cd9089', 'TCOMP-364'),
	('be7d3a16-8cae-4115-9b2c-6fdddf460446', 'TCOMP-293'),
	('7aa97dd6-f5eb-4a57-b9a7-5bf9ec3b1958', 'TCOMP-294'),
	('4fbb104d-f433-453c-a7c4-478c57a86184', 'TCOMP-298'),
	('b19062d4-ccd5-4a35-ad23-1a1dafc66798', 'TCOMP-368'),
	('9d72f1fa-7ee7-4117-a32f-0d6c4a7c99d5', 'TCOMP-368'),
	('9418b1ee-f4b4-4992-b00d-cba87ff6b46e', 'TCOMP-298'),
	('f9c2527c-6bbb-4772-96e2-2dbc6bd83d2a', 'TCOMP-365'),
	('ccf9d5b4-88e2-4ea9-9b7c-e86fc8695f8c', 'TCOMP-301'),
	('3f48b2c0-6c86-4905-9a34-20c7df03970c', 'TCOMP-368');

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
	if v_presents not in (0, 10) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 10', v_presents;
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

-- ============================================================================
-- Lot 6e_series_angles : nœud et tag de 14 modèle(s)
-- ============================================================================
--   34b33d6e « Cours : un angle, sa notation et sa nature » (C1-cours-carte-angle-et-nature.json) → 6-168, sur « Grandeurs et mesures > Angles »
--   9afeabba « Cours : angles adjacents, opposés par le sommet, supplémentaires » (C2-cours-carte-adjacents-opposes-supplementaires.json) → 6-168, sur « Grandeurs et mesures > Angles »
--   372572f4 « Cours : vrai ou faux sur le vocabulaire des angles » (C3-cours-vrai-faux-angles.json) → 6-168, sur « Grandeurs et mesures > Angles »
--   ec819477 « Cours : mesurer un angle au rapporteur » (C4-cours-carte-mesurer-rapporteur.json) → 6-169, sur « Grandeurs et mesures > Angles > mesure en degrés »
--   bc583117 « Cours : vrai ou faux sur la mesure d'un angle » (C5-cours-vrai-faux-mesure.json) → 6-169, sur « Grandeurs et mesures > Angles > mesure en degrés »
--   b25e6c84 « Cours : la bissectrice d'un angle » (C6-cours-carte-bissectrice.json) → 6-171, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   25c3514a « Cours : vrai ou faux sur la bissectrice d'un angle » (C7-cours-vrai-faux-bissectrice.json) → 6-171, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   816e2b9a « Méthode : quel calcul pour l'angle qui reste dans un angle droit ou plat » (M1-methode-complement-angle-droit-ou-plat.json) → 6-168, sur « Grandeurs et mesures > Angles »
--   fae1647c « Méthode : calculer un angle plutôt que le mesurer sur une figure à main levée » (M2-methode-calculer-pas-mesurer.json) → 6-168, sur « Grandeurs et mesures > Angles »
--   e071c93f « Méthode : les étapes pour mesurer un angle au rapporteur » (M3-methode-etapes-mesurer-angle.json) → 6-169, sur « Grandeurs et mesures > Angles > mesure en degrés »
--   6e26f757 « Méthode : quelle graduation du rapporteur lire » (M4-methode-quelle-graduation-lire.json) → 6-169, sur « Grandeurs et mesures > Angles > mesure en degrés »
--   1adf60c0 « Méthode : les étapes pour construire un angle de mesure donnée » (M5-methode-etapes-construire-angle.json) → 6-170, sur « Grandeurs et mesures > Angles > construction »
--   41a6f2c2 « Méthode : les étapes pour construire la bissectrice au compas » (M6-methode-etapes-bissectrice-compas.json) → 6-172, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   f602a2fb « Méthode : construire la bissectrice d'un angle au rapporteur » (M7-methode-bissectrice-rapporteur.json) → 6-172, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/6e-series-angles. État relevé en prod le 2026-12-14.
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
--   from (values ('1adf60c0-cb95-4bb1-a84f-a75f15bed927'::uuid), ('25c3514a-0b7f-4621-b97a-61cbe15add54'::uuid), ('34b33d6e-f121-4101-9c03-c6fcc68992ce'::uuid), ('372572f4-b553-4f1d-9dab-b9131f80e98a'::uuid), ('41a6f2c2-5d75-4d37-a16f-234549d1802e'::uuid), ('6e26f757-e44a-468b-945f-b0a31c4a8d6f'::uuid), ('816e2b9a-44fb-4016-8704-a90e5d143ad9'::uuid), ('9afeabba-805f-42f3-9c91-13ddab87d4b1'::uuid), ('b25e6c84-3a29-4ea0-8b44-d09e5b0ebc27'::uuid), ('bc583117-e020-4c1f-a4b3-faaff95f547a'::uuid), ('e071c93f-e229-4f1b-a2be-3a74075f8050'::uuid), ('ec819477-f013-4f93-852b-d3df840812d9'::uuid), ('f602a2fb-7016-488f-8d6f-66b9a7c06b49'::uuid), ('fae1647c-f752-4369-9eeb-bd126a529747'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('34b33d6e-f121-4101-9c03-c6fcc68992ce'::uuid, '6-168'),
-- 	('9afeabba-805f-42f3-9c91-13ddab87d4b1'::uuid, '6-168'),
-- 	('372572f4-b553-4f1d-9dab-b9131f80e98a'::uuid, '6-168'),
-- 	('ec819477-f013-4f93-852b-d3df840812d9'::uuid, '6-169'),
-- 	('bc583117-e020-4c1f-a4b3-faaff95f547a'::uuid, '6-169'),
-- 	('b25e6c84-3a29-4ea0-8b44-d09e5b0ebc27'::uuid, '6-171'),
-- 	('25c3514a-0b7f-4621-b97a-61cbe15add54'::uuid, '6-171'),
-- 	('816e2b9a-44fb-4016-8704-a90e5d143ad9'::uuid, '6-168'),
-- 	('fae1647c-f752-4369-9eeb-bd126a529747'::uuid, '6-168'),
-- 	('e071c93f-e229-4f1b-a2be-3a74075f8050'::uuid, '6-169'),
-- 	('6e26f757-e44a-468b-945f-b0a31c4a8d6f'::uuid, '6-169'),
-- 	('1adf60c0-cb95-4bb1-a84f-a75f15bed927'::uuid, '6-170'),
-- 	('41a6f2c2-5d75-4d37-a16f-234549d1802e'::uuid, '6-172'),
-- 	('f602a2fb-7016-488f-8d6f-66b9a7c06b49'::uuid, '6-172')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('34b33d6e-f121-4101-9c03-c6fcc68992ce'::uuid, 'Grandeurs et mesures', 'Angles', null::text),
-- 	('9afeabba-805f-42f3-9c91-13ddab87d4b1'::uuid, 'Grandeurs et mesures', 'Angles', null::text),
-- 	('372572f4-b553-4f1d-9dab-b9131f80e98a'::uuid, 'Grandeurs et mesures', 'Angles', null::text),
-- 	('ec819477-f013-4f93-852b-d3df840812d9'::uuid, 'Grandeurs et mesures', 'Angles', 'mesure en degrés'::text),
-- 	('bc583117-e020-4c1f-a4b3-faaff95f547a'::uuid, 'Grandeurs et mesures', 'Angles', 'mesure en degrés'::text),
-- 	('b25e6c84-3a29-4ea0-8b44-d09e5b0ebc27'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('25c3514a-0b7f-4621-b97a-61cbe15add54'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('816e2b9a-44fb-4016-8704-a90e5d143ad9'::uuid, 'Grandeurs et mesures', 'Angles', null::text),
-- 	('fae1647c-f752-4369-9eeb-bd126a529747'::uuid, 'Grandeurs et mesures', 'Angles', null::text),
-- 	('e071c93f-e229-4f1b-a2be-3a74075f8050'::uuid, 'Grandeurs et mesures', 'Angles', 'mesure en degrés'::text),
-- 	('6e26f757-e44a-468b-945f-b0a31c4a8d6f'::uuid, 'Grandeurs et mesures', 'Angles', 'mesure en degrés'::text),
-- 	('1adf60c0-cb95-4bb1-a84f-a75f15bed927'::uuid, 'Grandeurs et mesures', 'Angles', 'construction'::text),
-- 	('41a6f2c2-5d75-4d37-a16f-234549d1802e'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('f602a2fb-7016-488f-8d6f-66b9a7c06b49'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text)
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
	('34b33d6e-f121-4101-9c03-c6fcc68992ce', 'Grandeurs et mesures', 'Angles', null),
	('9afeabba-805f-42f3-9c91-13ddab87d4b1', 'Grandeurs et mesures', 'Angles', null),
	('372572f4-b553-4f1d-9dab-b9131f80e98a', 'Grandeurs et mesures', 'Angles', null),
	('ec819477-f013-4f93-852b-d3df840812d9', 'Grandeurs et mesures', 'Angles', 'mesure en degrés'),
	('bc583117-e020-4c1f-a4b3-faaff95f547a', 'Grandeurs et mesures', 'Angles', 'mesure en degrés'),
	('b25e6c84-3a29-4ea0-8b44-d09e5b0ebc27', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('25c3514a-0b7f-4621-b97a-61cbe15add54', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('816e2b9a-44fb-4016-8704-a90e5d143ad9', 'Grandeurs et mesures', 'Angles', null),
	('fae1647c-f752-4369-9eeb-bd126a529747', 'Grandeurs et mesures', 'Angles', null),
	('e071c93f-e229-4f1b-a2be-3a74075f8050', 'Grandeurs et mesures', 'Angles', 'mesure en degrés'),
	('6e26f757-e44a-468b-945f-b0a31c4a8d6f', 'Grandeurs et mesures', 'Angles', 'mesure en degrés'),
	('1adf60c0-cb95-4bb1-a84f-a75f15bed927', 'Grandeurs et mesures', 'Angles', 'construction'),
	('41a6f2c2-5d75-4d37-a16f-234549d1802e', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('f602a2fb-7016-488f-8d6f-66b9a7c06b49', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('34b33d6e-f121-4101-9c03-c6fcc68992ce', '6-168'),
	('9afeabba-805f-42f3-9c91-13ddab87d4b1', '6-168'),
	('372572f4-b553-4f1d-9dab-b9131f80e98a', '6-168'),
	('ec819477-f013-4f93-852b-d3df840812d9', '6-169'),
	('bc583117-e020-4c1f-a4b3-faaff95f547a', '6-169'),
	('b25e6c84-3a29-4ea0-8b44-d09e5b0ebc27', '6-171'),
	('25c3514a-0b7f-4621-b97a-61cbe15add54', '6-171'),
	('816e2b9a-44fb-4016-8704-a90e5d143ad9', '6-168'),
	('fae1647c-f752-4369-9eeb-bd126a529747', '6-168'),
	('e071c93f-e229-4f1b-a2be-3a74075f8050', '6-169'),
	('6e26f757-e44a-468b-945f-b0a31c4a8d6f', '6-169'),
	('1adf60c0-cb95-4bb1-a84f-a75f15bed927', '6-170'),
	('41a6f2c2-5d75-4d37-a16f-234549d1802e', '6-172'),
	('f602a2fb-7016-488f-8d6f-66b9a7c06b49', '6-172');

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

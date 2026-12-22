-- ============================================================================
-- Lot 4_series_ratios : nœud et tag de 19 modèle(s)
-- ============================================================================
--   a50d2396 « Cours : les grandeurs quotients » (01-C1-carte-grandeurs-quotients.json) → 4-052, sur « Proportionnalité > Vitesse »
--   7f5677fb « Cours : vrai ou faux sur les grandeurs quotients » (02-C2-vrai-faux-grandeurs-quotients.json) → 4-052, sur « Proportionnalité > Vitesse »
--   08ac941d « Méthode : vitesse, distance ou durée, quel calcul ? » (03-M1-methode-vitesse-distance-duree.json) → 4-052, sur « Proportionnalité > Vitesse »
--   1875f834 « Méthode : les étapes pour convertir des km/h en m/s » (04-M2-methode-convertir-km-h.json) → 4-052, sur « Proportionnalité > Vitesse »
--   2029a4be « Distance ou durée avec des heures et des minutes » (05-A1-distance-duree-heures-minutes.json) → 4-052, sur « Proportionnalité > Vitesse »
--   2ee4e3c9 « Convertir des km/h en m/s et des m/s en km/h » (06-A2-km-h-et-m-s.json) → 4-052, sur « Proportionnalité > Vitesse »
--   1e39a8c5 « Problème : des grandeurs quotients de la vie courante » (07-P1-probleme-grandeurs-quotients.json) → 4-052, sur « Proportionnalité > Vitesse »
--   25a41e1b « Cours : rapport et ratio » (08-C3-carte-rapport-ratio.json) → 4-053, sur « Proportionnalité > Situations de proportionnalité > ratio »
--   b37659eb « Cours : vrai ou faux sur les ratios » (09-C4-vrai-faux-ratios.json) → 4-053, sur « Proportionnalité > Situations de proportionnalité > ratio »
--   778b50a5 « Méthode : comparer, simplifier ou lire un ratio » (10-M3-methode-ratio.json) → 4-053, sur « Proportionnalité > Situations de proportionnalité > ratio »
--   67a5fe5a « Écrire et simplifier un ratio » (11-A3-ecrire-simplifier-ratio.json) → 4-053, sur « Proportionnalité > Situations de proportionnalité > ratio »
--   9092c9f8 « Problème : un ratio dans une recette ou une maquette » (12-P3-probleme-ratio.json) → 4-053, sur « Proportionnalité > Situations de proportionnalité > ratio »
--   d69a5d2a « Cours : égalités de rapports et produit en croix » (13-C5-carte-egalites-rapports.json) → 4-054, sur « Proportionnalité > Situations de proportionnalité > ratio »
--   f0171440 « Cours : vrai ou faux sur les égalités de rapports » (14-C6-vrai-faux-egalites-rapports.json) → 4-054, sur « Proportionnalité > Situations de proportionnalité > ratio »
--   dd9dcccb « Méthode : calculer une quatrième proportionnelle par le produit en croix » (15-M4-methode-produit-en-croix.json) → 4-055, sur « Proportionnalité > Situations de proportionnalité > quatrième proportionnelle »
--   4e87d171 « Problème : une quatrième proportionnelle en situation » (16-P4-probleme-quatrieme-proportionnelle.json) → 4-055, sur « Proportionnalité > Situations de proportionnalité > quatrième proportionnelle »
--   94c1dc44 « Méthode : les étapes d'un partage proportionnel » (17-M5-methode-partage.json) → 4-059, sur « Proportionnalité > Situations de proportionnalité > ratio »
--   75637d68 « Partage proportionnel à l'envers » (18-A5-partage-a-l-envers.json) → 4-059, sur « Proportionnalité > Situations de proportionnalité > ratio »
--   dbc728a4 « Problème : partager selon un ratio » (19-P5-probleme-partage.json) → 4-059, sur « Proportionnalité > Situations de proportionnalité > ratio »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/4e-series-ratios. État relevé en prod le 2026-12-21.
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche aucun modèle
-- et ses vérifications le tolèrent ; elle exige TOUT ou RIEN. Prouvée par
-- tests/integration/migrations-rangement-tags.test.ts, qui rejoue CE fichier sur des copies
-- portant les vrais identifiants (fixture rangement-tags/).
--
-- Gardes : chaque modèle à ranger doit être encore en BROUILLON, SANS nœud et SANS aucun tag,
-- chaque modèle qui gagne un niveau doit avoir EXACTEMENT les niveaux du relevé, chaque modèle qui gagne un tag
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
-- encore ceux posés ici). Bloc éprouvé par le test d'intégration.
-- ⚠️ Coller TOUT le bloc, d'un seul envoi, entre `begin;` et `commit;` (ou `psql -1 -v
-- ON_ERROR_STOP=1 -f`). Le bloc éteint puis rallume le trigger `updated_at` : joué en partie, il
-- le laisserait éteint. Il ne porte pas lui-même `begin`/`commit` : les tests le jouent dans leur
-- propre transaction (tests/helpers/database/migration-rollback.ts).
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || r.id::text, 0))
--   from (values ('08ac941d-91d9-4f87-8a31-a4a51bb39b07'::uuid), ('1875f834-c092-4cc4-b2b3-3ad09475612d'::uuid), ('1e39a8c5-ddb8-4406-b09f-86ec37cd8eec'::uuid), ('2029a4be-24ef-4a99-9f36-ef8f9f420496'::uuid), ('25a41e1b-e993-4951-9599-b2001db0d506'::uuid), ('2ee4e3c9-312b-4d3e-b4c3-ae55024ed4b8'::uuid), ('4e87d171-9481-4042-ae0f-4eab3bf4f251'::uuid), ('67a5fe5a-db10-47fa-a2aa-f19f22eec8c8'::uuid), ('75637d68-c444-4dfd-8c56-079e6b998cdc'::uuid), ('778b50a5-2151-4e76-a0c4-6552bf0a8e9d'::uuid), ('7f5677fb-9ac5-4059-9822-b8ea11585dbb'::uuid), ('9092c9f8-f4c2-44f4-9697-ec3793ed3037'::uuid), ('94c1dc44-d305-45e7-a21f-4f9e9e7cd818'::uuid), ('a50d2396-3899-4d4d-bd00-71a5febcbab1'::uuid), ('b37659eb-c536-4a2e-9583-fb78fbbebfad'::uuid), ('d69a5d2a-775c-48bc-b8a4-714156cc8ecd'::uuid), ('dbc728a4-5c55-4466-af03-c44a60334886'::uuid), ('dd9dcccb-438d-42a8-9783-bc5ebde74d41'::uuid), ('f0171440-9072-4711-be57-aa5387fe55c9'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('a50d2396-3899-4d4d-bd00-71a5febcbab1'::uuid, '4-052'),
-- 	('7f5677fb-9ac5-4059-9822-b8ea11585dbb'::uuid, '4-052'),
-- 	('08ac941d-91d9-4f87-8a31-a4a51bb39b07'::uuid, '4-052'),
-- 	('1875f834-c092-4cc4-b2b3-3ad09475612d'::uuid, '4-052'),
-- 	('2029a4be-24ef-4a99-9f36-ef8f9f420496'::uuid, '4-052'),
-- 	('2ee4e3c9-312b-4d3e-b4c3-ae55024ed4b8'::uuid, '4-052'),
-- 	('1e39a8c5-ddb8-4406-b09f-86ec37cd8eec'::uuid, '4-052'),
-- 	('25a41e1b-e993-4951-9599-b2001db0d506'::uuid, '4-053'),
-- 	('b37659eb-c536-4a2e-9583-fb78fbbebfad'::uuid, '4-053'),
-- 	('778b50a5-2151-4e76-a0c4-6552bf0a8e9d'::uuid, '4-053'),
-- 	('67a5fe5a-db10-47fa-a2aa-f19f22eec8c8'::uuid, '4-053'),
-- 	('9092c9f8-f4c2-44f4-9697-ec3793ed3037'::uuid, '4-053'),
-- 	('d69a5d2a-775c-48bc-b8a4-714156cc8ecd'::uuid, '4-054'),
-- 	('f0171440-9072-4711-be57-aa5387fe55c9'::uuid, '4-054'),
-- 	('dd9dcccb-438d-42a8-9783-bc5ebde74d41'::uuid, '4-055'),
-- 	('4e87d171-9481-4042-ae0f-4eab3bf4f251'::uuid, '4-055'),
-- 	('94c1dc44-d305-45e7-a21f-4f9e9e7cd818'::uuid, '4-059'),
-- 	('75637d68-c444-4dfd-8c56-079e6b998cdc'::uuid, '4-059'),
-- 	('dbc728a4-5c55-4466-af03-c44a60334886'::uuid, '4-059')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('a50d2396-3899-4d4d-bd00-71a5febcbab1'::uuid, 'Proportionnalité', 'Vitesse', null::text),
-- 	('7f5677fb-9ac5-4059-9822-b8ea11585dbb'::uuid, 'Proportionnalité', 'Vitesse', null::text),
-- 	('08ac941d-91d9-4f87-8a31-a4a51bb39b07'::uuid, 'Proportionnalité', 'Vitesse', null::text),
-- 	('1875f834-c092-4cc4-b2b3-3ad09475612d'::uuid, 'Proportionnalité', 'Vitesse', null::text),
-- 	('2029a4be-24ef-4a99-9f36-ef8f9f420496'::uuid, 'Proportionnalité', 'Vitesse', null::text),
-- 	('2ee4e3c9-312b-4d3e-b4c3-ae55024ed4b8'::uuid, 'Proportionnalité', 'Vitesse', null::text),
-- 	('1e39a8c5-ddb8-4406-b09f-86ec37cd8eec'::uuid, 'Proportionnalité', 'Vitesse', null::text),
-- 	('25a41e1b-e993-4951-9599-b2001db0d506'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'ratio'::text),
-- 	('b37659eb-c536-4a2e-9583-fb78fbbebfad'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'ratio'::text),
-- 	('778b50a5-2151-4e76-a0c4-6552bf0a8e9d'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'ratio'::text),
-- 	('67a5fe5a-db10-47fa-a2aa-f19f22eec8c8'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'ratio'::text),
-- 	('9092c9f8-f4c2-44f4-9697-ec3793ed3037'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'ratio'::text),
-- 	('d69a5d2a-775c-48bc-b8a4-714156cc8ecd'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'ratio'::text),
-- 	('f0171440-9072-4711-be57-aa5387fe55c9'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'ratio'::text),
-- 	('dd9dcccb-438d-42a8-9783-bc5ebde74d41'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'quatrième proportionnelle'::text),
-- 	('4e87d171-9481-4042-ae0f-4eab3bf4f251'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'quatrième proportionnelle'::text),
-- 	('94c1dc44-d305-45e7-a21f-4f9e9e7cd818'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'ratio'::text),
-- 	('75637d68-c444-4dfd-8c56-079e6b998cdc'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'ratio'::text),
-- 	('dbc728a4-5c55-4466-af03-c44a60334886'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'ratio'::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` joue le fichier dans une transaction IMPLICITE, sans
-- bloc explicite : LOCK TABLE y est refusé (25P01). C'est cette transaction qui rend le fichier
-- atomique (TOUT ou RIEN) et qui borne `set local` et les verrous. Les verrous sont pris ligne
-- par ligne.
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
	('a50d2396-3899-4d4d-bd00-71a5febcbab1', 'Proportionnalité', 'Vitesse', null),
	('7f5677fb-9ac5-4059-9822-b8ea11585dbb', 'Proportionnalité', 'Vitesse', null),
	('08ac941d-91d9-4f87-8a31-a4a51bb39b07', 'Proportionnalité', 'Vitesse', null),
	('1875f834-c092-4cc4-b2b3-3ad09475612d', 'Proportionnalité', 'Vitesse', null),
	('2029a4be-24ef-4a99-9f36-ef8f9f420496', 'Proportionnalité', 'Vitesse', null),
	('2ee4e3c9-312b-4d3e-b4c3-ae55024ed4b8', 'Proportionnalité', 'Vitesse', null),
	('1e39a8c5-ddb8-4406-b09f-86ec37cd8eec', 'Proportionnalité', 'Vitesse', null),
	('25a41e1b-e993-4951-9599-b2001db0d506', 'Proportionnalité', 'Situations de proportionnalité', 'ratio'),
	('b37659eb-c536-4a2e-9583-fb78fbbebfad', 'Proportionnalité', 'Situations de proportionnalité', 'ratio'),
	('778b50a5-2151-4e76-a0c4-6552bf0a8e9d', 'Proportionnalité', 'Situations de proportionnalité', 'ratio'),
	('67a5fe5a-db10-47fa-a2aa-f19f22eec8c8', 'Proportionnalité', 'Situations de proportionnalité', 'ratio'),
	('9092c9f8-f4c2-44f4-9697-ec3793ed3037', 'Proportionnalité', 'Situations de proportionnalité', 'ratio'),
	('d69a5d2a-775c-48bc-b8a4-714156cc8ecd', 'Proportionnalité', 'Situations de proportionnalité', 'ratio'),
	('f0171440-9072-4711-be57-aa5387fe55c9', 'Proportionnalité', 'Situations de proportionnalité', 'ratio'),
	('dd9dcccb-438d-42a8-9783-bc5ebde74d41', 'Proportionnalité', 'Situations de proportionnalité', 'quatrième proportionnelle'),
	('4e87d171-9481-4042-ae0f-4eab3bf4f251', 'Proportionnalité', 'Situations de proportionnalité', 'quatrième proportionnelle'),
	('94c1dc44-d305-45e7-a21f-4f9e9e7cd818', 'Proportionnalité', 'Situations de proportionnalité', 'ratio'),
	('75637d68-c444-4dfd-8c56-079e6b998cdc', 'Proportionnalité', 'Situations de proportionnalité', 'ratio'),
	('dbc728a4-5c55-4466-af03-c44a60334886', 'Proportionnalité', 'Situations de proportionnalité', 'ratio');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('a50d2396-3899-4d4d-bd00-71a5febcbab1', '4-052'),
	('7f5677fb-9ac5-4059-9822-b8ea11585dbb', '4-052'),
	('08ac941d-91d9-4f87-8a31-a4a51bb39b07', '4-052'),
	('1875f834-c092-4cc4-b2b3-3ad09475612d', '4-052'),
	('2029a4be-24ef-4a99-9f36-ef8f9f420496', '4-052'),
	('2ee4e3c9-312b-4d3e-b4c3-ae55024ed4b8', '4-052'),
	('1e39a8c5-ddb8-4406-b09f-86ec37cd8eec', '4-052'),
	('25a41e1b-e993-4951-9599-b2001db0d506', '4-053'),
	('b37659eb-c536-4a2e-9583-fb78fbbebfad', '4-053'),
	('778b50a5-2151-4e76-a0c4-6552bf0a8e9d', '4-053'),
	('67a5fe5a-db10-47fa-a2aa-f19f22eec8c8', '4-053'),
	('9092c9f8-f4c2-44f4-9697-ec3793ed3037', '4-053'),
	('d69a5d2a-775c-48bc-b8a4-714156cc8ecd', '4-054'),
	('f0171440-9072-4711-be57-aa5387fe55c9', '4-054'),
	('dd9dcccb-438d-42a8-9783-bc5ebde74d41', '4-055'),
	('4e87d171-9481-4042-ae0f-4eab3bf4f251', '4-055'),
	('94c1dc44-d305-45e7-a21f-4f9e9e7cd818', '4-059'),
	('75637d68-c444-4dfd-8c56-079e6b998cdc', '4-059'),
	('dbc728a4-5c55-4466-af03-c44a60334886', '4-059');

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

-- ---- 3. Gardes : présence TOUT ou RIEN, brouillon, sans nœud, sans aucun tag --------------
do $garde$
declare v_presents integer; v_publies integer; v_ranges integer; v_tags integer;
begin
	select count(*) into v_presents from _qr_modeles r join public.question_templates q on q.id = r.id;
	if v_presents not in (0, 19) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 19', v_presents;
	end if;
	-- Publié entre le relevé et db:migrate : les élèves le verraient déjà, le ranger change ce
	-- qu'ils voient. Il se range alors à la main.
	select count(*) into v_publies from _qr_modeles r
	  join public.question_templates q on q.id = r.id
	 where q.status <> 'draft';
	if v_publies <> 0 then
		raise exception 'modèles plus en brouillon depuis le relevé : %', v_publies;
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

-- ============================================================================
-- Lot 6_series_triangles : nœud et tag de 23 modèle(s)
-- ============================================================================
--   b9060b9c « Cours : construire un triangle » (A-C1-cours-carte-construire-un-triangle.json) → 6-173, sur « Géométrie > Figures planes > triangles »
--   6e7cab1e « Vrai ou faux : construire un triangle » (A-C2-vrai-faux-construire-un-triangle.json) → 6-173, sur « Géométrie > Figures planes > triangles »
--   74faa0b3 « Méthode : quels instruments pour construire un triangle ? » (B-M1-methode-instruments-construire-un-triangle.json) → 6-173, sur « Géométrie > Figures planes > triangles »
--   1b3c7836 « Méthode : construire un triangle de trois côtés donnés » (B-M2-methode-etapes-trois-cotes.json) → 6-173, sur « Géométrie > Figures planes > triangles »
--   dea3d422 « Méthode : construire un triangle d'un côté et deux angles » (B-M3-methode-etapes-un-cote-deux-angles.json) → 6-173, sur « Géométrie > Figures planes > triangles »
--   6b9fb919 « Vrai ou faux : trois longueurs, un triangle ? » (C-C3-vrai-faux-trois-longueurs.json) → 6-173, sur « Géométrie > Figures planes > triangles »
--   ec60179c « Méthode : trois longueurs donnent-elles un triangle ? » (C-M4-methode-trois-longueurs-un-triangle.json) → 6-173, sur « Géométrie > Figures planes > triangles »
--   5e39bc16 « Cours : la somme des angles d'un triangle » (D-C4-cours-carte-somme-des-angles.json) → 6-175, sur « Géométrie > Figures planes > triangles »
--   ab48749e « Vrai ou faux : la somme des angles d'un triangle » (D-C5-vrai-faux-somme-des-angles.json) → 6-175, sur « Géométrie > Figures planes > triangles »
--   62736560 « Méthode : trouver le troisième angle d'un triangle » (D-M5-methode-troisieme-angle.json) → 6-176, sur « Géométrie > Figures planes > triangles »
--   e7181cea « Méthode : trois mesures, un triangle ? » (D-M6-methode-trois-mesures-un-triangle.json) → 6-175, sur « Géométrie > Figures planes > triangles »
--   d8e6cefc « Cours : les angles des triangles particuliers » (E-C6-cours-carte-triangles-particuliers.json) → 6-174, sur « Géométrie > Figures planes > triangles »
--   2e553b44 « Vrai ou faux : les angles des triangles particuliers » (E-C7-vrai-faux-triangles-particuliers.json) → 6-174, sur « Géométrie > Figures planes > triangles »
--   3bdd5e93 « Méthode : les angles d'un triangle isocèle » (E-M7-methode-angles-triangle-isocele.json) → 6-174, sur « Géométrie > Figures planes > triangles »
--   eb816ebf « Méthode : les angles aigus d'un triangle rectangle » (E-M8-methode-angles-aigus-triangle-rectangle.json) → 6-174, sur « Géométrie > Figures planes > triangles »
--   f4f9235d « Méthode : calculer un angle avant de construire » (F-M9-methode-calculer-avant-de-construire.json) → 6-176, sur « Géométrie > Figures planes > triangles »
--   cc98c17b « Problème : le toit de la cabane » (F-P1-probleme-toit-de-la-cabane.json) → 6-176, sur « Géométrie > Figures planes > triangles »
--   9c4db29c « Problème : deux triangles côte à côte » (F-P2-probleme-deux-triangles-cote-a-cote.json) → 6-176, sur « Géométrie > Figures planes > triangles »
--   c3511b2e « Problème : la maison, un carré et un triangle » (F-P3-probleme-la-maison.json) → 6-176, sur « Géométrie > Figures planes > triangles »
--   5969f1a7 « Cours : le cercle circonscrit à un triangle » (G-C8-cours-carte-cercle-circonscrit.json) → 6-178, sur « Géométrie > Figures planes > triangles »
--   7213e00f « Méthode : construire le cercle circonscrit » (G-M10-methode-etapes-cercle-circonscrit.json) → 6-207, sur « Géométrie > Figures planes > triangles »
--   31e6979f « Méthode : combien de médiatrices tracer ? » (G-M11-methode-combien-de-mediatrices.json) → 6-177, sur « Géométrie > Figures planes > triangles »
--   a81e7d0e « Problème : à égale distance de trois maisons » (G-P4-probleme-egale-distance-de-trois-maisons.json) → 6-178, sur « Géométrie > Figures planes > triangles »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/6e-series-triangles. État relevé en prod le 2026-12-15.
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
--   from (values ('1b3c7836-ebe0-455c-b0a0-674efafb2e87'::uuid), ('2e553b44-1887-4bd7-a725-7f17458a3a23'::uuid), ('31e6979f-08a0-4e53-ae1a-10ab263d68b2'::uuid), ('3bdd5e93-5ae6-4ece-af6a-0138527fcf56'::uuid), ('5969f1a7-1f27-43d8-b7e5-f5376f5f6f8c'::uuid), ('5e39bc16-4e80-41bd-ad60-9e2edee8b284'::uuid), ('62736560-5e11-4a96-a88a-0f5aa4a240ef'::uuid), ('6b9fb919-e8e0-4e5c-8581-e42fb4e5b6b7'::uuid), ('6e7cab1e-90bf-4af5-a4ad-488ede78c168'::uuid), ('7213e00f-0148-4751-b0b7-80ecad06a9b2'::uuid), ('74faa0b3-b2c0-4705-815c-370b86faa17f'::uuid), ('9c4db29c-15da-4695-ad94-9c528281abb1'::uuid), ('a81e7d0e-c454-4728-86a2-27a2ce557200'::uuid), ('ab48749e-434f-4bc6-8b9f-84947931ffaa'::uuid), ('b9060b9c-cb7a-4256-9f6d-ef3f04d1080a'::uuid), ('c3511b2e-12c2-4be5-a822-3fde4d761a9d'::uuid), ('cc98c17b-96ee-4fce-bce8-27e3da982628'::uuid), ('d8e6cefc-2747-4efb-b721-c0bbc69937c6'::uuid), ('dea3d422-1396-49ff-a7a6-f772188dc19f'::uuid), ('e7181cea-50dd-490d-a268-7d03fda5b4f9'::uuid), ('eb816ebf-b7fb-4d11-b19b-5029a7b1a242'::uuid), ('ec60179c-9ad7-4876-901a-8f52ee888d31'::uuid), ('f4f9235d-30d3-4beb-8caa-0117834d2a9d'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('b9060b9c-cb7a-4256-9f6d-ef3f04d1080a'::uuid, '6-173'),
-- 	('6e7cab1e-90bf-4af5-a4ad-488ede78c168'::uuid, '6-173'),
-- 	('74faa0b3-b2c0-4705-815c-370b86faa17f'::uuid, '6-173'),
-- 	('1b3c7836-ebe0-455c-b0a0-674efafb2e87'::uuid, '6-173'),
-- 	('dea3d422-1396-49ff-a7a6-f772188dc19f'::uuid, '6-173'),
-- 	('6b9fb919-e8e0-4e5c-8581-e42fb4e5b6b7'::uuid, '6-173'),
-- 	('ec60179c-9ad7-4876-901a-8f52ee888d31'::uuid, '6-173'),
-- 	('5e39bc16-4e80-41bd-ad60-9e2edee8b284'::uuid, '6-175'),
-- 	('ab48749e-434f-4bc6-8b9f-84947931ffaa'::uuid, '6-175'),
-- 	('62736560-5e11-4a96-a88a-0f5aa4a240ef'::uuid, '6-176'),
-- 	('e7181cea-50dd-490d-a268-7d03fda5b4f9'::uuid, '6-175'),
-- 	('d8e6cefc-2747-4efb-b721-c0bbc69937c6'::uuid, '6-174'),
-- 	('2e553b44-1887-4bd7-a725-7f17458a3a23'::uuid, '6-174'),
-- 	('3bdd5e93-5ae6-4ece-af6a-0138527fcf56'::uuid, '6-174'),
-- 	('eb816ebf-b7fb-4d11-b19b-5029a7b1a242'::uuid, '6-174'),
-- 	('f4f9235d-30d3-4beb-8caa-0117834d2a9d'::uuid, '6-176'),
-- 	('cc98c17b-96ee-4fce-bce8-27e3da982628'::uuid, '6-176'),
-- 	('9c4db29c-15da-4695-ad94-9c528281abb1'::uuid, '6-176'),
-- 	('c3511b2e-12c2-4be5-a822-3fde4d761a9d'::uuid, '6-176'),
-- 	('5969f1a7-1f27-43d8-b7e5-f5376f5f6f8c'::uuid, '6-178'),
-- 	('7213e00f-0148-4751-b0b7-80ecad06a9b2'::uuid, '6-207'),
-- 	('31e6979f-08a0-4e53-ae1a-10ab263d68b2'::uuid, '6-177'),
-- 	('a81e7d0e-c454-4728-86a2-27a2ce557200'::uuid, '6-178')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('b9060b9c-cb7a-4256-9f6d-ef3f04d1080a'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('6e7cab1e-90bf-4af5-a4ad-488ede78c168'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('74faa0b3-b2c0-4705-815c-370b86faa17f'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('1b3c7836-ebe0-455c-b0a0-674efafb2e87'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('dea3d422-1396-49ff-a7a6-f772188dc19f'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('6b9fb919-e8e0-4e5c-8581-e42fb4e5b6b7'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('ec60179c-9ad7-4876-901a-8f52ee888d31'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('5e39bc16-4e80-41bd-ad60-9e2edee8b284'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('ab48749e-434f-4bc6-8b9f-84947931ffaa'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('62736560-5e11-4a96-a88a-0f5aa4a240ef'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('e7181cea-50dd-490d-a268-7d03fda5b4f9'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('d8e6cefc-2747-4efb-b721-c0bbc69937c6'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('2e553b44-1887-4bd7-a725-7f17458a3a23'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('3bdd5e93-5ae6-4ece-af6a-0138527fcf56'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('eb816ebf-b7fb-4d11-b19b-5029a7b1a242'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('f4f9235d-30d3-4beb-8caa-0117834d2a9d'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('cc98c17b-96ee-4fce-bce8-27e3da982628'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('9c4db29c-15da-4695-ad94-9c528281abb1'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('c3511b2e-12c2-4be5-a822-3fde4d761a9d'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('5969f1a7-1f27-43d8-b7e5-f5376f5f6f8c'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('7213e00f-0148-4751-b0b7-80ecad06a9b2'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('31e6979f-08a0-4e53-ae1a-10ab263d68b2'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('a81e7d0e-c454-4728-86a2-27a2ce557200'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text)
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
	('b9060b9c-cb7a-4256-9f6d-ef3f04d1080a', 'Géométrie', 'Figures planes', 'triangles'),
	('6e7cab1e-90bf-4af5-a4ad-488ede78c168', 'Géométrie', 'Figures planes', 'triangles'),
	('74faa0b3-b2c0-4705-815c-370b86faa17f', 'Géométrie', 'Figures planes', 'triangles'),
	('1b3c7836-ebe0-455c-b0a0-674efafb2e87', 'Géométrie', 'Figures planes', 'triangles'),
	('dea3d422-1396-49ff-a7a6-f772188dc19f', 'Géométrie', 'Figures planes', 'triangles'),
	('6b9fb919-e8e0-4e5c-8581-e42fb4e5b6b7', 'Géométrie', 'Figures planes', 'triangles'),
	('ec60179c-9ad7-4876-901a-8f52ee888d31', 'Géométrie', 'Figures planes', 'triangles'),
	('5e39bc16-4e80-41bd-ad60-9e2edee8b284', 'Géométrie', 'Figures planes', 'triangles'),
	('ab48749e-434f-4bc6-8b9f-84947931ffaa', 'Géométrie', 'Figures planes', 'triangles'),
	('62736560-5e11-4a96-a88a-0f5aa4a240ef', 'Géométrie', 'Figures planes', 'triangles'),
	('e7181cea-50dd-490d-a268-7d03fda5b4f9', 'Géométrie', 'Figures planes', 'triangles'),
	('d8e6cefc-2747-4efb-b721-c0bbc69937c6', 'Géométrie', 'Figures planes', 'triangles'),
	('2e553b44-1887-4bd7-a725-7f17458a3a23', 'Géométrie', 'Figures planes', 'triangles'),
	('3bdd5e93-5ae6-4ece-af6a-0138527fcf56', 'Géométrie', 'Figures planes', 'triangles'),
	('eb816ebf-b7fb-4d11-b19b-5029a7b1a242', 'Géométrie', 'Figures planes', 'triangles'),
	('f4f9235d-30d3-4beb-8caa-0117834d2a9d', 'Géométrie', 'Figures planes', 'triangles'),
	('cc98c17b-96ee-4fce-bce8-27e3da982628', 'Géométrie', 'Figures planes', 'triangles'),
	('9c4db29c-15da-4695-ad94-9c528281abb1', 'Géométrie', 'Figures planes', 'triangles'),
	('c3511b2e-12c2-4be5-a822-3fde4d761a9d', 'Géométrie', 'Figures planes', 'triangles'),
	('5969f1a7-1f27-43d8-b7e5-f5376f5f6f8c', 'Géométrie', 'Figures planes', 'triangles'),
	('7213e00f-0148-4751-b0b7-80ecad06a9b2', 'Géométrie', 'Figures planes', 'triangles'),
	('31e6979f-08a0-4e53-ae1a-10ab263d68b2', 'Géométrie', 'Figures planes', 'triangles'),
	('a81e7d0e-c454-4728-86a2-27a2ce557200', 'Géométrie', 'Figures planes', 'triangles');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('b9060b9c-cb7a-4256-9f6d-ef3f04d1080a', '6-173'),
	('6e7cab1e-90bf-4af5-a4ad-488ede78c168', '6-173'),
	('74faa0b3-b2c0-4705-815c-370b86faa17f', '6-173'),
	('1b3c7836-ebe0-455c-b0a0-674efafb2e87', '6-173'),
	('dea3d422-1396-49ff-a7a6-f772188dc19f', '6-173'),
	('6b9fb919-e8e0-4e5c-8581-e42fb4e5b6b7', '6-173'),
	('ec60179c-9ad7-4876-901a-8f52ee888d31', '6-173'),
	('5e39bc16-4e80-41bd-ad60-9e2edee8b284', '6-175'),
	('ab48749e-434f-4bc6-8b9f-84947931ffaa', '6-175'),
	('62736560-5e11-4a96-a88a-0f5aa4a240ef', '6-176'),
	('e7181cea-50dd-490d-a268-7d03fda5b4f9', '6-175'),
	('d8e6cefc-2747-4efb-b721-c0bbc69937c6', '6-174'),
	('2e553b44-1887-4bd7-a725-7f17458a3a23', '6-174'),
	('3bdd5e93-5ae6-4ece-af6a-0138527fcf56', '6-174'),
	('eb816ebf-b7fb-4d11-b19b-5029a7b1a242', '6-174'),
	('f4f9235d-30d3-4beb-8caa-0117834d2a9d', '6-176'),
	('cc98c17b-96ee-4fce-bce8-27e3da982628', '6-176'),
	('9c4db29c-15da-4695-ad94-9c528281abb1', '6-176'),
	('c3511b2e-12c2-4be5-a822-3fde4d761a9d', '6-176'),
	('5969f1a7-1f27-43d8-b7e5-f5376f5f6f8c', '6-178'),
	('7213e00f-0148-4751-b0b7-80ecad06a9b2', '6-207'),
	('31e6979f-08a0-4e53-ae1a-10ab263d68b2', '6-177'),
	('a81e7d0e-c454-4728-86a2-27a2ce557200', '6-178');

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
	if v_presents not in (0, 23) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 23', v_presents;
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

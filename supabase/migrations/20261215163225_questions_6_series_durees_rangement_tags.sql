-- ============================================================================
-- Lot 6_series_durees : nœud et tag de 21 modèle(s)
-- ============================================================================
--   cd620343 « Cours : les unités de durée » (A-C1-cours-carte-unites-de-duree.json) → 6-159, sur « Grandeurs et mesures > Durées > conversions »
--   76ef2399 « Vrai ou faux : les unités de durée » (A-C2-vrai-faux-unites-de-duree.json) → 6-156, sur « Grandeurs et mesures > Durées > conversions »
--   7d89a700 « Méthode : changer d'unité de durée » (B-M1-methode-changer-d-unite-de-duree.json) → 6-159, sur « Grandeurs et mesures > Durées > conversions »
--   156e00d4 « Méthode : convertir des minutes en heures et minutes » (B-M2-methode-minutes-en-heures-et-minutes.json) → 6-159, sur « Grandeurs et mesures > Durées > conversions »
--   8438fff1 « Cours : durées et nombres décimaux » (C-C3-cours-carte-durees-et-nombres-decimaux.json) → 6-159, sur « Grandeurs et mesures > Durées > conversions »
--   b326de1f « Vrai ou faux : durées et nombres décimaux » (C-C4-vrai-faux-durees-et-nombres-decimaux.json) → 6-159, sur « Grandeurs et mesures > Durées > conversions »
--   43104e72 « Méthode : convertir des heures décimales en heures et minutes » (C-M3-methode-heures-decimales-en-heures-et-minutes.json) → 6-159, sur « Grandeurs et mesures > Durées > conversions »
--   7c812cf4 « Méthode : écrire une durée en heures décimales » (C-M4-methode-ecrire-en-heures-decimales.json) → 6-159, sur « Grandeurs et mesures > Durées > conversions »
--   43215609 « Soustraire deux durées » (D-A1-soustraire-deux-durees.json) → 6-206, sur « Grandeurs et mesures > Durées > calcul de durées »
--   bf1fdf99 « Cours : ajouter et soustraire des durées » (D-C5-cours-carte-ajouter-soustraire-durees.json) → 6-206, sur « Grandeurs et mesures > Durées > calcul de durées »
--   42295733 « Vrai ou faux : calculer avec des durées » (D-C6-vrai-faux-calculer-avec-des-durees.json) → 6-206, sur « Grandeurs et mesures > Durées > calcul de durées »
--   e2c484d0 « Méthode : plus de 60 minutes dans un résultat » (D-M5-methode-plus-de-60-minutes.json) → 6-206, sur « Grandeurs et mesures > Durées > calcul de durées »
--   44cb1d5b « Méthode : soustraire quand les minutes ne suffisent pas » (D-M6-methode-soustraire-echanger-une-heure.json) → 6-206, sur « Grandeurs et mesures > Durées > calcul de durées »
--   161459c7 « Cours : horaire et durée » (E-C7-cours-carte-horaire-et-duree.json) → 6-157, sur « Grandeurs et mesures > Durées > calcul de durées »
--   b81aab0e « Vrai ou faux : horaires et durées » (E-C8-vrai-faux-horaires-et-durees.json) → 6-157, sur « Grandeurs et mesures > Durées > calcul de durées »
--   7f09991f « Méthode : horaire ou durée, que calculer ? » (E-M7-methode-horaire-ou-duree-que-calculer.json) → 6-157, sur « Grandeurs et mesures > Durées > calcul de durées »
--   549c2fd2 « Méthode : calculer une durée par bonds » (E-M8-methode-duree-par-bonds.json) → 6-157, sur « Grandeurs et mesures > Durées > calcul de durées »
--   c1c9fa73 « Problème : le train et sa correspondance » (F-P1-probleme-train-et-correspondance.json) → 6-158, sur « Grandeurs et mesures > Durées > calcul de durées »
--   1b702628 « Problème : la nuit de sommeil » (F-P2-probleme-nuit-de-sommeil.json) → 6-158, sur « Grandeurs et mesures > Durées > calcul de durées »
--   9de63787 « Problème : la matinée de cours » (F-P3-probleme-matinee-de-cours.json) → 6-158, sur « Grandeurs et mesures > Durées > calcul de durées »
--   f1a25046 « Problème : le gâteau pour le goûter » (F-P4-probleme-gateau-pour-le-gouter.json) → 6-158, sur « Grandeurs et mesures > Durées > calcul de durées »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/6e-series-durees. État relevé en prod le 2026-12-15.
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
--   from (values ('156e00d4-f673-4b7d-b300-dfe7adeec7eb'::uuid), ('161459c7-2ddd-4f5d-8534-0e9b245f6285'::uuid), ('1b702628-5094-46d9-acb2-152ca78ebd54'::uuid), ('42295733-7222-46fa-995a-52eee5e80f6f'::uuid), ('43104e72-32db-4838-9b7d-ab2501a89895'::uuid), ('43215609-b469-4556-99d7-c76ea705a1ad'::uuid), ('44cb1d5b-42dc-4d7b-8c73-3ca0c0b25d1e'::uuid), ('549c2fd2-3a33-4cdd-ace3-fabc87a79074'::uuid), ('76ef2399-3cbb-4f90-b4a3-f6a0826e7d58'::uuid), ('7c812cf4-8fb5-43bf-8676-d228944350ec'::uuid), ('7d89a700-a847-4c52-b45e-8956af08453a'::uuid), ('7f09991f-5544-41c5-bfc3-54e3061ceab8'::uuid), ('8438fff1-c811-459b-8b48-93adf507e672'::uuid), ('9de63787-5de8-45c3-b981-3d72aaa0952e'::uuid), ('b326de1f-ad55-4ca0-a346-75f07a931307'::uuid), ('b81aab0e-20dc-4c86-b949-b531c2e329cb'::uuid), ('bf1fdf99-6982-434b-917f-8b6fece31f3e'::uuid), ('c1c9fa73-8450-441a-af81-827cc2406f32'::uuid), ('cd620343-4bc1-4acd-b008-3ddb1ba178fd'::uuid), ('e2c484d0-2b44-44dd-bfae-d2e9529971b2'::uuid), ('f1a25046-dc82-460a-966d-d84924748f58'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('cd620343-4bc1-4acd-b008-3ddb1ba178fd'::uuid, '6-159'),
-- 	('76ef2399-3cbb-4f90-b4a3-f6a0826e7d58'::uuid, '6-156'),
-- 	('7d89a700-a847-4c52-b45e-8956af08453a'::uuid, '6-159'),
-- 	('156e00d4-f673-4b7d-b300-dfe7adeec7eb'::uuid, '6-159'),
-- 	('8438fff1-c811-459b-8b48-93adf507e672'::uuid, '6-159'),
-- 	('b326de1f-ad55-4ca0-a346-75f07a931307'::uuid, '6-159'),
-- 	('43104e72-32db-4838-9b7d-ab2501a89895'::uuid, '6-159'),
-- 	('7c812cf4-8fb5-43bf-8676-d228944350ec'::uuid, '6-159'),
-- 	('43215609-b469-4556-99d7-c76ea705a1ad'::uuid, '6-206'),
-- 	('bf1fdf99-6982-434b-917f-8b6fece31f3e'::uuid, '6-206'),
-- 	('42295733-7222-46fa-995a-52eee5e80f6f'::uuid, '6-206'),
-- 	('e2c484d0-2b44-44dd-bfae-d2e9529971b2'::uuid, '6-206'),
-- 	('44cb1d5b-42dc-4d7b-8c73-3ca0c0b25d1e'::uuid, '6-206'),
-- 	('161459c7-2ddd-4f5d-8534-0e9b245f6285'::uuid, '6-157'),
-- 	('b81aab0e-20dc-4c86-b949-b531c2e329cb'::uuid, '6-157'),
-- 	('7f09991f-5544-41c5-bfc3-54e3061ceab8'::uuid, '6-157'),
-- 	('549c2fd2-3a33-4cdd-ace3-fabc87a79074'::uuid, '6-157'),
-- 	('c1c9fa73-8450-441a-af81-827cc2406f32'::uuid, '6-158'),
-- 	('1b702628-5094-46d9-acb2-152ca78ebd54'::uuid, '6-158'),
-- 	('9de63787-5de8-45c3-b981-3d72aaa0952e'::uuid, '6-158'),
-- 	('f1a25046-dc82-460a-966d-d84924748f58'::uuid, '6-158')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('cd620343-4bc1-4acd-b008-3ddb1ba178fd'::uuid, 'Grandeurs et mesures', 'Durées', 'conversions'::text),
-- 	('76ef2399-3cbb-4f90-b4a3-f6a0826e7d58'::uuid, 'Grandeurs et mesures', 'Durées', 'conversions'::text),
-- 	('7d89a700-a847-4c52-b45e-8956af08453a'::uuid, 'Grandeurs et mesures', 'Durées', 'conversions'::text),
-- 	('156e00d4-f673-4b7d-b300-dfe7adeec7eb'::uuid, 'Grandeurs et mesures', 'Durées', 'conversions'::text),
-- 	('8438fff1-c811-459b-8b48-93adf507e672'::uuid, 'Grandeurs et mesures', 'Durées', 'conversions'::text),
-- 	('b326de1f-ad55-4ca0-a346-75f07a931307'::uuid, 'Grandeurs et mesures', 'Durées', 'conversions'::text),
-- 	('43104e72-32db-4838-9b7d-ab2501a89895'::uuid, 'Grandeurs et mesures', 'Durées', 'conversions'::text),
-- 	('7c812cf4-8fb5-43bf-8676-d228944350ec'::uuid, 'Grandeurs et mesures', 'Durées', 'conversions'::text),
-- 	('43215609-b469-4556-99d7-c76ea705a1ad'::uuid, 'Grandeurs et mesures', 'Durées', 'calcul de durées'::text),
-- 	('bf1fdf99-6982-434b-917f-8b6fece31f3e'::uuid, 'Grandeurs et mesures', 'Durées', 'calcul de durées'::text),
-- 	('42295733-7222-46fa-995a-52eee5e80f6f'::uuid, 'Grandeurs et mesures', 'Durées', 'calcul de durées'::text),
-- 	('e2c484d0-2b44-44dd-bfae-d2e9529971b2'::uuid, 'Grandeurs et mesures', 'Durées', 'calcul de durées'::text),
-- 	('44cb1d5b-42dc-4d7b-8c73-3ca0c0b25d1e'::uuid, 'Grandeurs et mesures', 'Durées', 'calcul de durées'::text),
-- 	('161459c7-2ddd-4f5d-8534-0e9b245f6285'::uuid, 'Grandeurs et mesures', 'Durées', 'calcul de durées'::text),
-- 	('b81aab0e-20dc-4c86-b949-b531c2e329cb'::uuid, 'Grandeurs et mesures', 'Durées', 'calcul de durées'::text),
-- 	('7f09991f-5544-41c5-bfc3-54e3061ceab8'::uuid, 'Grandeurs et mesures', 'Durées', 'calcul de durées'::text),
-- 	('549c2fd2-3a33-4cdd-ace3-fabc87a79074'::uuid, 'Grandeurs et mesures', 'Durées', 'calcul de durées'::text),
-- 	('c1c9fa73-8450-441a-af81-827cc2406f32'::uuid, 'Grandeurs et mesures', 'Durées', 'calcul de durées'::text),
-- 	('1b702628-5094-46d9-acb2-152ca78ebd54'::uuid, 'Grandeurs et mesures', 'Durées', 'calcul de durées'::text),
-- 	('9de63787-5de8-45c3-b981-3d72aaa0952e'::uuid, 'Grandeurs et mesures', 'Durées', 'calcul de durées'::text),
-- 	('f1a25046-dc82-460a-966d-d84924748f58'::uuid, 'Grandeurs et mesures', 'Durées', 'calcul de durées'::text)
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
	('cd620343-4bc1-4acd-b008-3ddb1ba178fd', 'Grandeurs et mesures', 'Durées', 'conversions'),
	('76ef2399-3cbb-4f90-b4a3-f6a0826e7d58', 'Grandeurs et mesures', 'Durées', 'conversions'),
	('7d89a700-a847-4c52-b45e-8956af08453a', 'Grandeurs et mesures', 'Durées', 'conversions'),
	('156e00d4-f673-4b7d-b300-dfe7adeec7eb', 'Grandeurs et mesures', 'Durées', 'conversions'),
	('8438fff1-c811-459b-8b48-93adf507e672', 'Grandeurs et mesures', 'Durées', 'conversions'),
	('b326de1f-ad55-4ca0-a346-75f07a931307', 'Grandeurs et mesures', 'Durées', 'conversions'),
	('43104e72-32db-4838-9b7d-ab2501a89895', 'Grandeurs et mesures', 'Durées', 'conversions'),
	('7c812cf4-8fb5-43bf-8676-d228944350ec', 'Grandeurs et mesures', 'Durées', 'conversions'),
	('43215609-b469-4556-99d7-c76ea705a1ad', 'Grandeurs et mesures', 'Durées', 'calcul de durées'),
	('bf1fdf99-6982-434b-917f-8b6fece31f3e', 'Grandeurs et mesures', 'Durées', 'calcul de durées'),
	('42295733-7222-46fa-995a-52eee5e80f6f', 'Grandeurs et mesures', 'Durées', 'calcul de durées'),
	('e2c484d0-2b44-44dd-bfae-d2e9529971b2', 'Grandeurs et mesures', 'Durées', 'calcul de durées'),
	('44cb1d5b-42dc-4d7b-8c73-3ca0c0b25d1e', 'Grandeurs et mesures', 'Durées', 'calcul de durées'),
	('161459c7-2ddd-4f5d-8534-0e9b245f6285', 'Grandeurs et mesures', 'Durées', 'calcul de durées'),
	('b81aab0e-20dc-4c86-b949-b531c2e329cb', 'Grandeurs et mesures', 'Durées', 'calcul de durées'),
	('7f09991f-5544-41c5-bfc3-54e3061ceab8', 'Grandeurs et mesures', 'Durées', 'calcul de durées'),
	('549c2fd2-3a33-4cdd-ace3-fabc87a79074', 'Grandeurs et mesures', 'Durées', 'calcul de durées'),
	('c1c9fa73-8450-441a-af81-827cc2406f32', 'Grandeurs et mesures', 'Durées', 'calcul de durées'),
	('1b702628-5094-46d9-acb2-152ca78ebd54', 'Grandeurs et mesures', 'Durées', 'calcul de durées'),
	('9de63787-5de8-45c3-b981-3d72aaa0952e', 'Grandeurs et mesures', 'Durées', 'calcul de durées'),
	('f1a25046-dc82-460a-966d-d84924748f58', 'Grandeurs et mesures', 'Durées', 'calcul de durées');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('cd620343-4bc1-4acd-b008-3ddb1ba178fd', '6-159'),
	('76ef2399-3cbb-4f90-b4a3-f6a0826e7d58', '6-156'),
	('7d89a700-a847-4c52-b45e-8956af08453a', '6-159'),
	('156e00d4-f673-4b7d-b300-dfe7adeec7eb', '6-159'),
	('8438fff1-c811-459b-8b48-93adf507e672', '6-159'),
	('b326de1f-ad55-4ca0-a346-75f07a931307', '6-159'),
	('43104e72-32db-4838-9b7d-ab2501a89895', '6-159'),
	('7c812cf4-8fb5-43bf-8676-d228944350ec', '6-159'),
	('43215609-b469-4556-99d7-c76ea705a1ad', '6-206'),
	('bf1fdf99-6982-434b-917f-8b6fece31f3e', '6-206'),
	('42295733-7222-46fa-995a-52eee5e80f6f', '6-206'),
	('e2c484d0-2b44-44dd-bfae-d2e9529971b2', '6-206'),
	('44cb1d5b-42dc-4d7b-8c73-3ca0c0b25d1e', '6-206'),
	('161459c7-2ddd-4f5d-8534-0e9b245f6285', '6-157'),
	('b81aab0e-20dc-4c86-b949-b531c2e329cb', '6-157'),
	('7f09991f-5544-41c5-bfc3-54e3061ceab8', '6-157'),
	('549c2fd2-3a33-4cdd-ace3-fabc87a79074', '6-157'),
	('c1c9fa73-8450-441a-af81-827cc2406f32', '6-158'),
	('1b702628-5094-46d9-acb2-152ca78ebd54', '6-158'),
	('9de63787-5de8-45c3-b981-3d72aaa0952e', '6-158'),
	('f1a25046-dc82-460a-966d-d84924748f58', '6-158');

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
	if v_presents not in (0, 21) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 21', v_presents;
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

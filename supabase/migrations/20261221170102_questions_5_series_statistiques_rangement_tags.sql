-- ============================================================================
-- Lot 5_series_statistiques : nœud et tag de 24 modèle(s)
-- ============================================================================
--   4a53c856 « Carte : effectif et fréquence » (01-C1-carte-effectif-et-frequence.json) → 5-134, sur « Statistiques > Représenter des données > effectifs et fréquences »
--   e837c613 « Cours : vrai ou faux sur les fréquences » (02-C2-vrai-faux-frequences.json) → 5-134, sur « Statistiques > Représenter des données > effectifs et fréquences »
--   9a657d5d « Méthode : calculer une fréquence » (03-M1-methode-calculer-une-frequence.json) → 5-134, sur « Statistiques > Représenter des données > effectifs et fréquences »
--   45eea655 « Problème : comparer deux groupes avec les fréquences » (04-P1-probleme-comparer-deux-groupes.json) → 5-134, sur « Statistiques > Représenter des données > effectifs et fréquences »
--   ba3b82f4 « Problème : dépouiller une enquête » (05-P2-probleme-depouiller-une-enquete.json) → 5-075, sur « Statistiques > Représenter des données »
--   2c4bb8ea « Carte : la moyenne d'une série » (06-C3-carte-la-moyenne.json) → 5-080, sur « Statistiques > Indicateurs > moyenne »
--   820ae201 « Cours : vrai ou faux sur la moyenne » (07-C4-vrai-faux-moyenne.json) → 5-139, sur « Statistiques > Indicateurs > moyenne »
--   7a7382cc « Méthode : calculer une moyenne » (08-M2-methode-calculer-une-moyenne.json) → 5-080, sur « Statistiques > Indicateurs > moyenne »
--   6f4881b0 « Problème : raisonner avec une moyenne » (09-P3-probleme-raisonner-avec-une-moyenne.json) → 5-080, sur « Statistiques > Indicateurs > moyenne »
--   8b93f131 « Carte : interpréter des données » (10-C5-carte-interpreter-des-donnees.json) → 5-137, sur « Statistiques > Représenter des données > diagrammes en barres »
--   ec56497d « Cours : vrai ou faux sur l’interprétation des données » (11-C6-vrai-faux-interpreter-des-donnees.json) → 5-136, sur « Statistiques > Représenter des données > tableaux »
--   d0a0b660 « Méthode : interpréter un graphique ou un diagramme » (12-M3-methode-interpreter-un-graphique.json) → 5-135, sur « Statistiques > Représenter des données > courbes et repères »
--   3f034bc8 « Carte : représenter des données » (13-C7-carte-representer-des-donnees.json) → 5-112, sur « Statistiques > Représenter des données > diagrammes en barres »
--   4b82d91a « Cours : vrai ou faux sur les diagrammes » (14-C8-vrai-faux-diagrammes.json) → 5-113, sur « Statistiques > Représenter des données > diagrammes circulaires »
--   4c062037 « Méthode : construire un diagramme » (15-M4-methode-construire-un-diagramme.json) → 5-113, sur « Statistiques > Représenter des données > diagrammes circulaires »
--   4331c481 « Calculer l’angle d’un secteur » (16-A1-calculer-l-angle-d-un-secteur.json) → 5-113, sur « Statistiques > Représenter des données > diagrammes circulaires »
--   ed97cbac « Carte : choisir une représentation » (17-C9-carte-choisir-une-representation.json) → 5-079, sur « Statistiques > Représenter des données > choisir une représentation »
--   c62697f1 « Carte : le vocabulaire du hasard » (18-C10-carte-vocabulaire-du-hasard.json) → 5-082, sur « Probabilités > Expériences aléatoires > événements »
--   77991712 « Cours : vrai ou faux sur expérience, issue et évènement » (19-C11-vrai-faux-experience-issue-evenement.json) → 5-082, sur « Probabilités > Expériences aléatoires > événements »
--   18f354de « Carte : calculer une probabilité » (20-C12-carte-calculer-une-probabilite.json) → 5-083, sur « Probabilités > Expériences aléatoires > équiprobabilité »
--   739dc56a « Cours : vrai ou faux sur les probabilités » (21-C13-vrai-faux-probabilites.json) → 5-083, sur « Probabilités > Expériences aléatoires > équiprobabilité »
--   d28bea74 « Problème : comparer deux probabilités » (22-P4-probleme-comparer-deux-probabilites.json) → 5-083, sur « Probabilités > Expériences aléatoires > équiprobabilité »
--   a3d686e2 « Carte : répéter une expérience » (23-C14-carte-repeter-une-experience.json) → 5-084, sur « Probabilités > Expériences aléatoires > fréquences »
--   573e296b « Remplir un tableau d’effectifs et de fréquences » (24-A2-tableau-effectifs-et-frequences.json) → 5-084, sur « Probabilités > Expériences aléatoires > fréquences »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/5e-series-statistiques. État relevé en prod le 2026-12-21.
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
--   from (values ('18f354de-ba1e-40c8-b859-e17bd915e060'::uuid), ('2c4bb8ea-1af3-4155-b542-35dfa457614b'::uuid), ('3f034bc8-80b0-4b76-b8a5-83f42aa5fba5'::uuid), ('4331c481-4e33-47a5-b6ea-303258db4362'::uuid), ('45eea655-ca17-414d-9bcb-f795ea055820'::uuid), ('4a53c856-ba33-4cce-bafd-16f1456385d0'::uuid), ('4b82d91a-7d73-4c97-b3be-44bd74cbfbad'::uuid), ('4c062037-304e-4eba-8e7d-de804f0f3651'::uuid), ('573e296b-a1f1-46f9-ba73-6f2c63b212b7'::uuid), ('6f4881b0-67ae-4a2a-bd9c-5f1e1936198f'::uuid), ('739dc56a-d7c3-456d-8727-4ba0d9ffa92e'::uuid), ('77991712-64b4-4238-a36b-e66c7c0a13f3'::uuid), ('7a7382cc-2a4b-4ca0-bc6a-454785fac79f'::uuid), ('820ae201-3db9-4f07-82f3-5dede0a744f6'::uuid), ('8b93f131-7136-4881-9dc9-e043991c0010'::uuid), ('9a657d5d-6411-41ed-8920-badccce611e8'::uuid), ('a3d686e2-28e5-4ae2-b7ea-551ca50e10fa'::uuid), ('ba3b82f4-56ee-48dc-8e95-9f150d7e1859'::uuid), ('c62697f1-d528-49ca-9f73-e2ed3e5c67da'::uuid), ('d0a0b660-742b-47ac-b196-445a3aecd2be'::uuid), ('d28bea74-3a4e-44f0-a0c9-836d224b5d97'::uuid), ('e837c613-6a74-4fe4-80c9-2e6800e3753b'::uuid), ('ec56497d-bc68-44ef-8348-33c1a4f33389'::uuid), ('ed97cbac-a602-44e7-8bfe-391dd6eb8212'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('4a53c856-ba33-4cce-bafd-16f1456385d0'::uuid, '5-134'),
-- 	('e837c613-6a74-4fe4-80c9-2e6800e3753b'::uuid, '5-134'),
-- 	('9a657d5d-6411-41ed-8920-badccce611e8'::uuid, '5-134'),
-- 	('45eea655-ca17-414d-9bcb-f795ea055820'::uuid, '5-134'),
-- 	('ba3b82f4-56ee-48dc-8e95-9f150d7e1859'::uuid, '5-075'),
-- 	('2c4bb8ea-1af3-4155-b542-35dfa457614b'::uuid, '5-080'),
-- 	('820ae201-3db9-4f07-82f3-5dede0a744f6'::uuid, '5-139'),
-- 	('7a7382cc-2a4b-4ca0-bc6a-454785fac79f'::uuid, '5-080'),
-- 	('6f4881b0-67ae-4a2a-bd9c-5f1e1936198f'::uuid, '5-080'),
-- 	('8b93f131-7136-4881-9dc9-e043991c0010'::uuid, '5-137'),
-- 	('ec56497d-bc68-44ef-8348-33c1a4f33389'::uuid, '5-136'),
-- 	('d0a0b660-742b-47ac-b196-445a3aecd2be'::uuid, '5-135'),
-- 	('3f034bc8-80b0-4b76-b8a5-83f42aa5fba5'::uuid, '5-112'),
-- 	('4b82d91a-7d73-4c97-b3be-44bd74cbfbad'::uuid, '5-113'),
-- 	('4c062037-304e-4eba-8e7d-de804f0f3651'::uuid, '5-113'),
-- 	('4331c481-4e33-47a5-b6ea-303258db4362'::uuid, '5-113'),
-- 	('ed97cbac-a602-44e7-8bfe-391dd6eb8212'::uuid, '5-079'),
-- 	('c62697f1-d528-49ca-9f73-e2ed3e5c67da'::uuid, '5-082'),
-- 	('77991712-64b4-4238-a36b-e66c7c0a13f3'::uuid, '5-082'),
-- 	('18f354de-ba1e-40c8-b859-e17bd915e060'::uuid, '5-083'),
-- 	('739dc56a-d7c3-456d-8727-4ba0d9ffa92e'::uuid, '5-083'),
-- 	('d28bea74-3a4e-44f0-a0c9-836d224b5d97'::uuid, '5-083'),
-- 	('a3d686e2-28e5-4ae2-b7ea-551ca50e10fa'::uuid, '5-084'),
-- 	('573e296b-a1f1-46f9-ba73-6f2c63b212b7'::uuid, '5-084')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('4a53c856-ba33-4cce-bafd-16f1456385d0'::uuid, 'Statistiques', 'Représenter des données', 'effectifs et fréquences'::text),
-- 	('e837c613-6a74-4fe4-80c9-2e6800e3753b'::uuid, 'Statistiques', 'Représenter des données', 'effectifs et fréquences'::text),
-- 	('9a657d5d-6411-41ed-8920-badccce611e8'::uuid, 'Statistiques', 'Représenter des données', 'effectifs et fréquences'::text),
-- 	('45eea655-ca17-414d-9bcb-f795ea055820'::uuid, 'Statistiques', 'Représenter des données', 'effectifs et fréquences'::text),
-- 	('ba3b82f4-56ee-48dc-8e95-9f150d7e1859'::uuid, 'Statistiques', 'Représenter des données', null::text),
-- 	('2c4bb8ea-1af3-4155-b542-35dfa457614b'::uuid, 'Statistiques', 'Indicateurs', 'moyenne'::text),
-- 	('820ae201-3db9-4f07-82f3-5dede0a744f6'::uuid, 'Statistiques', 'Indicateurs', 'moyenne'::text),
-- 	('7a7382cc-2a4b-4ca0-bc6a-454785fac79f'::uuid, 'Statistiques', 'Indicateurs', 'moyenne'::text),
-- 	('6f4881b0-67ae-4a2a-bd9c-5f1e1936198f'::uuid, 'Statistiques', 'Indicateurs', 'moyenne'::text),
-- 	('8b93f131-7136-4881-9dc9-e043991c0010'::uuid, 'Statistiques', 'Représenter des données', 'diagrammes en barres'::text),
-- 	('ec56497d-bc68-44ef-8348-33c1a4f33389'::uuid, 'Statistiques', 'Représenter des données', 'tableaux'::text),
-- 	('d0a0b660-742b-47ac-b196-445a3aecd2be'::uuid, 'Statistiques', 'Représenter des données', 'courbes et repères'::text),
-- 	('3f034bc8-80b0-4b76-b8a5-83f42aa5fba5'::uuid, 'Statistiques', 'Représenter des données', 'diagrammes en barres'::text),
-- 	('4b82d91a-7d73-4c97-b3be-44bd74cbfbad'::uuid, 'Statistiques', 'Représenter des données', 'diagrammes circulaires'::text),
-- 	('4c062037-304e-4eba-8e7d-de804f0f3651'::uuid, 'Statistiques', 'Représenter des données', 'diagrammes circulaires'::text),
-- 	('4331c481-4e33-47a5-b6ea-303258db4362'::uuid, 'Statistiques', 'Représenter des données', 'diagrammes circulaires'::text),
-- 	('ed97cbac-a602-44e7-8bfe-391dd6eb8212'::uuid, 'Statistiques', 'Représenter des données', 'choisir une représentation'::text),
-- 	('c62697f1-d528-49ca-9f73-e2ed3e5c67da'::uuid, 'Probabilités', 'Expériences aléatoires', 'événements'::text),
-- 	('77991712-64b4-4238-a36b-e66c7c0a13f3'::uuid, 'Probabilités', 'Expériences aléatoires', 'événements'::text),
-- 	('18f354de-ba1e-40c8-b859-e17bd915e060'::uuid, 'Probabilités', 'Expériences aléatoires', 'équiprobabilité'::text),
-- 	('739dc56a-d7c3-456d-8727-4ba0d9ffa92e'::uuid, 'Probabilités', 'Expériences aléatoires', 'équiprobabilité'::text),
-- 	('d28bea74-3a4e-44f0-a0c9-836d224b5d97'::uuid, 'Probabilités', 'Expériences aléatoires', 'équiprobabilité'::text),
-- 	('a3d686e2-28e5-4ae2-b7ea-551ca50e10fa'::uuid, 'Probabilités', 'Expériences aléatoires', 'fréquences'::text),
-- 	('573e296b-a1f1-46f9-ba73-6f2c63b212b7'::uuid, 'Probabilités', 'Expériences aléatoires', 'fréquences'::text)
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
	('4a53c856-ba33-4cce-bafd-16f1456385d0', 'Statistiques', 'Représenter des données', 'effectifs et fréquences'),
	('e837c613-6a74-4fe4-80c9-2e6800e3753b', 'Statistiques', 'Représenter des données', 'effectifs et fréquences'),
	('9a657d5d-6411-41ed-8920-badccce611e8', 'Statistiques', 'Représenter des données', 'effectifs et fréquences'),
	('45eea655-ca17-414d-9bcb-f795ea055820', 'Statistiques', 'Représenter des données', 'effectifs et fréquences'),
	('ba3b82f4-56ee-48dc-8e95-9f150d7e1859', 'Statistiques', 'Représenter des données', null),
	('2c4bb8ea-1af3-4155-b542-35dfa457614b', 'Statistiques', 'Indicateurs', 'moyenne'),
	('820ae201-3db9-4f07-82f3-5dede0a744f6', 'Statistiques', 'Indicateurs', 'moyenne'),
	('7a7382cc-2a4b-4ca0-bc6a-454785fac79f', 'Statistiques', 'Indicateurs', 'moyenne'),
	('6f4881b0-67ae-4a2a-bd9c-5f1e1936198f', 'Statistiques', 'Indicateurs', 'moyenne'),
	('8b93f131-7136-4881-9dc9-e043991c0010', 'Statistiques', 'Représenter des données', 'diagrammes en barres'),
	('ec56497d-bc68-44ef-8348-33c1a4f33389', 'Statistiques', 'Représenter des données', 'tableaux'),
	('d0a0b660-742b-47ac-b196-445a3aecd2be', 'Statistiques', 'Représenter des données', 'courbes et repères'),
	('3f034bc8-80b0-4b76-b8a5-83f42aa5fba5', 'Statistiques', 'Représenter des données', 'diagrammes en barres'),
	('4b82d91a-7d73-4c97-b3be-44bd74cbfbad', 'Statistiques', 'Représenter des données', 'diagrammes circulaires'),
	('4c062037-304e-4eba-8e7d-de804f0f3651', 'Statistiques', 'Représenter des données', 'diagrammes circulaires'),
	('4331c481-4e33-47a5-b6ea-303258db4362', 'Statistiques', 'Représenter des données', 'diagrammes circulaires'),
	('ed97cbac-a602-44e7-8bfe-391dd6eb8212', 'Statistiques', 'Représenter des données', 'choisir une représentation'),
	('c62697f1-d528-49ca-9f73-e2ed3e5c67da', 'Probabilités', 'Expériences aléatoires', 'événements'),
	('77991712-64b4-4238-a36b-e66c7c0a13f3', 'Probabilités', 'Expériences aléatoires', 'événements'),
	('18f354de-ba1e-40c8-b859-e17bd915e060', 'Probabilités', 'Expériences aléatoires', 'équiprobabilité'),
	('739dc56a-d7c3-456d-8727-4ba0d9ffa92e', 'Probabilités', 'Expériences aléatoires', 'équiprobabilité'),
	('d28bea74-3a4e-44f0-a0c9-836d224b5d97', 'Probabilités', 'Expériences aléatoires', 'équiprobabilité'),
	('a3d686e2-28e5-4ae2-b7ea-551ca50e10fa', 'Probabilités', 'Expériences aléatoires', 'fréquences'),
	('573e296b-a1f1-46f9-ba73-6f2c63b212b7', 'Probabilités', 'Expériences aléatoires', 'fréquences');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('4a53c856-ba33-4cce-bafd-16f1456385d0', '5-134'),
	('e837c613-6a74-4fe4-80c9-2e6800e3753b', '5-134'),
	('9a657d5d-6411-41ed-8920-badccce611e8', '5-134'),
	('45eea655-ca17-414d-9bcb-f795ea055820', '5-134'),
	('ba3b82f4-56ee-48dc-8e95-9f150d7e1859', '5-075'),
	('2c4bb8ea-1af3-4155-b542-35dfa457614b', '5-080'),
	('820ae201-3db9-4f07-82f3-5dede0a744f6', '5-139'),
	('7a7382cc-2a4b-4ca0-bc6a-454785fac79f', '5-080'),
	('6f4881b0-67ae-4a2a-bd9c-5f1e1936198f', '5-080'),
	('8b93f131-7136-4881-9dc9-e043991c0010', '5-137'),
	('ec56497d-bc68-44ef-8348-33c1a4f33389', '5-136'),
	('d0a0b660-742b-47ac-b196-445a3aecd2be', '5-135'),
	('3f034bc8-80b0-4b76-b8a5-83f42aa5fba5', '5-112'),
	('4b82d91a-7d73-4c97-b3be-44bd74cbfbad', '5-113'),
	('4c062037-304e-4eba-8e7d-de804f0f3651', '5-113'),
	('4331c481-4e33-47a5-b6ea-303258db4362', '5-113'),
	('ed97cbac-a602-44e7-8bfe-391dd6eb8212', '5-079'),
	('c62697f1-d528-49ca-9f73-e2ed3e5c67da', '5-082'),
	('77991712-64b4-4238-a36b-e66c7c0a13f3', '5-082'),
	('18f354de-ba1e-40c8-b859-e17bd915e060', '5-083'),
	('739dc56a-d7c3-456d-8727-4ba0d9ffa92e', '5-083'),
	('d28bea74-3a4e-44f0-a0c9-836d224b5d97', '5-083'),
	('a3d686e2-28e5-4ae2-b7ea-551ca50e10fa', '5-084'),
	('573e296b-a1f1-46f9-ba73-6f2c63b212b7', '5-084');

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
	if v_presents not in (0, 24) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 24', v_presents;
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

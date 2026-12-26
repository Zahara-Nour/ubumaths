-- ============================================================================
-- Lot 6e-series-pourcentages : nœud et tag de 24 modèle(s)
-- ============================================================================
--   9c28439b « Cours : prendre une fraction d'un nombre » (C1-cours-carte-fraction-d-un-nombre.json) → 6-131, sur « Nombres et calculs > Fractions : calculs > fraction d'une quantité »
--   3dc30826 « Vrai ou faux : écritures d'un nombre » (C10-cours-vrai-faux-ecritures.json) → 6-106, sur « Nombres et calculs > Décimaux : numération > forme fractionnaire »
--   f68cfe27 « Cours : appliquer un pourcentage » (C11-cours-carte-appliquer-un-pourcentage.json) → 6-141, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   e862989b « Vrai ou faux : appliquer un pourcentage » (C12-cours-vrai-faux-appliquer-un-pourcentage.json) → 6-141, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   278487f5 « Cours : exprimer une proportion en pourcentage » (C13-cours-carte-proportion-en-pourcentage.json) → 6-140, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   f6b91980 « Vrai ou faux : proportion et pourcentage » (C14-cours-vrai-faux-proportion.json) → 6-140, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   b7b0cfb6 « Vrai ou faux : la fraction d'un nombre » (C2-cours-vrai-faux-fraction-d-un-nombre.json) → 6-131, sur « Nombres et calculs > Fractions : calculs > fraction d'une quantité »
--   54d8f5a0 « Cours : multiplier une fraction par un entier » (C3-cours-carte-fraction-fois-entier.json) → 6-136, sur « Nombres et calculs > Fractions : calculs > multiplication »
--   0473bd3d « Vrai ou faux : multiplier une fraction par un entier » (C4-cours-vrai-faux-fraction-fois-entier.json) → 6-136, sur « Nombres et calculs > Fractions : calculs > multiplication »
--   eff1e5f7 « Cours : additionner et soustraire des fractions » (C5-cours-carte-additionner-fractions.json) → 6-135, sur « Nombres et calculs > Fractions : calculs > addition et soustraction »
--   ec3a7e7d « Vrai ou faux : additionner et soustraire des fractions » (C6-cours-vrai-faux-additionner-fractions.json) → 6-135, sur « Nombres et calculs > Fractions : calculs > addition et soustraction »
--   52b7b516 « Cours : un pourcentage » (C7-cours-carte-pourcentage.json) → 6-105, sur « Proportionnalité > Pourcentages > définition »
--   a7e84152 « Vrai ou faux : le sens d'un pourcentage » (C8-cours-vrai-faux-pourcentage.json) → 6-105, sur « Proportionnalité > Pourcentages > définition »
--   2dabb7ca « Cours : écriture à virgule, fraction, pourcentage » (C9-cours-carte-ecritures-d-un-nombre.json) → 6-106, sur « Nombres et calculs > Décimaux : numération > forme fractionnaire »
--   d8ee2108 « Méthode : calculer une fraction d'un nombre de tête » (M1-methode-fraction-d-un-nombre-de-tete.json) → 6-131, sur « Nombres et calculs > Fractions : calculs > fraction d'une quantité »
--   cd20df0e « Méthode : exprimer une proportion en pourcentage » (M10-methode-proportion-en-pourcentage.json) → 6-140, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   2c122b51 « Méthode : une fraction d'un nombre qui n'est pas un multiple du dénominateur » (M2-methode-fraction-d-un-nombre-non-entier.json) → 6-131, sur « Nombres et calculs > Fractions : calculs > fraction d'une quantité »
--   ed1681f3 « Méthode : additionner ou soustraire des fractions de dénominateurs différents » (M3-methode-meme-denominateur.json) → 6-135, sur « Nombres et calculs > Fractions : calculs > addition et soustraction »
--   fabab9f8 « Méthode : soustraire une fraction d'un entier » (M4-methode-entier-moins-fraction.json) → 6-205, sur « Nombres et calculs > Fractions : calculs > addition et soustraction »
--   c848b5a4 « Méthode : quel calcul pour un problème de fractions » (M5-methode-quel-calcul-probleme.json) → 6-137, sur « Nombres et calculs > Fractions : calculs »
--   8a1aa881 « Méthode : quel énoncé pour un calcul de fractions » (M6-methode-quel-enonce-pour-un-calcul.json) → 6-138, sur « Nombres et calculs > Fractions : calculs »
--   32913db8 « Méthode : écrire une fraction en pourcentage » (M7-methode-fraction-en-pourcentage.json) → 6-106, sur « Nombres et calculs > Décimaux : numération > forme fractionnaire »
--   0a69cccf « Méthode : écrire un nombre décimal en pourcentage » (M8-methode-decimal-en-pourcentage.json) → 6-106, sur « Nombres et calculs > Décimaux : numération > forme fractionnaire »
--   da43d9e0 « Méthode : calculer un pourcentage usuel de tête » (M9-methode-pourcentage-de-tete.json) → 6-141, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/6e-series-pourcentages. État relevé en prod le 2026-12-14.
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
--   from (values ('0473bd3d-21e2-4ec2-96b5-1a129a816ecf'::uuid), ('0a69cccf-67b1-4038-ad66-543595320645'::uuid), ('278487f5-2652-4876-befd-d6441c8eb6cf'::uuid), ('2c122b51-7806-476c-be83-95b064bfd918'::uuid), ('2dabb7ca-58a9-47b7-9db2-66829c5854da'::uuid), ('32913db8-4d0f-4368-8c59-f300339c1967'::uuid), ('3dc30826-39dd-441b-a9c3-f10896fea638'::uuid), ('52b7b516-54cc-423f-b73b-620a6f25787e'::uuid), ('54d8f5a0-d535-4860-8896-587c358fb019'::uuid), ('8a1aa881-6500-4a57-b3e7-5e1c053356f2'::uuid), ('9c28439b-9a44-4c0f-862a-d5b3509b235a'::uuid), ('a7e84152-c85f-4a71-be8b-132035dc5ba5'::uuid), ('b7b0cfb6-4916-48cb-a94f-bdb431d71cd6'::uuid), ('c848b5a4-e80a-4dea-a1d6-aafe90784872'::uuid), ('cd20df0e-b6f1-4eef-8bd8-6cc0a2368d70'::uuid), ('d8ee2108-7e0b-432a-a090-947a1df71398'::uuid), ('da43d9e0-9e55-4661-a65d-9b30ecbf66e2'::uuid), ('e862989b-eb2b-4976-bf19-e9d17d2c8ac7'::uuid), ('ec3a7e7d-2461-41df-9472-72b0b2b1b4ef'::uuid), ('ed1681f3-0b77-45a5-b3c0-a6c0700411d0'::uuid), ('eff1e5f7-a9cd-4366-8fac-30d796247756'::uuid), ('f68cfe27-6a0d-4c01-bd5a-28deeecc3cea'::uuid), ('f6b91980-c64d-4d04-99f5-bdd89d68e5a6'::uuid), ('fabab9f8-943e-4be3-bdcc-bd5f5176fa12'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('9c28439b-9a44-4c0f-862a-d5b3509b235a'::uuid, '6-131'),
-- 	('3dc30826-39dd-441b-a9c3-f10896fea638'::uuid, '6-106'),
-- 	('f68cfe27-6a0d-4c01-bd5a-28deeecc3cea'::uuid, '6-141'),
-- 	('e862989b-eb2b-4976-bf19-e9d17d2c8ac7'::uuid, '6-141'),
-- 	('278487f5-2652-4876-befd-d6441c8eb6cf'::uuid, '6-140'),
-- 	('f6b91980-c64d-4d04-99f5-bdd89d68e5a6'::uuid, '6-140'),
-- 	('b7b0cfb6-4916-48cb-a94f-bdb431d71cd6'::uuid, '6-131'),
-- 	('54d8f5a0-d535-4860-8896-587c358fb019'::uuid, '6-136'),
-- 	('0473bd3d-21e2-4ec2-96b5-1a129a816ecf'::uuid, '6-136'),
-- 	('eff1e5f7-a9cd-4366-8fac-30d796247756'::uuid, '6-135'),
-- 	('ec3a7e7d-2461-41df-9472-72b0b2b1b4ef'::uuid, '6-135'),
-- 	('52b7b516-54cc-423f-b73b-620a6f25787e'::uuid, '6-105'),
-- 	('a7e84152-c85f-4a71-be8b-132035dc5ba5'::uuid, '6-105'),
-- 	('2dabb7ca-58a9-47b7-9db2-66829c5854da'::uuid, '6-106'),
-- 	('d8ee2108-7e0b-432a-a090-947a1df71398'::uuid, '6-131'),
-- 	('cd20df0e-b6f1-4eef-8bd8-6cc0a2368d70'::uuid, '6-140'),
-- 	('2c122b51-7806-476c-be83-95b064bfd918'::uuid, '6-131'),
-- 	('ed1681f3-0b77-45a5-b3c0-a6c0700411d0'::uuid, '6-135'),
-- 	('fabab9f8-943e-4be3-bdcc-bd5f5176fa12'::uuid, '6-205'),
-- 	('c848b5a4-e80a-4dea-a1d6-aafe90784872'::uuid, '6-137'),
-- 	('8a1aa881-6500-4a57-b3e7-5e1c053356f2'::uuid, '6-138'),
-- 	('32913db8-4d0f-4368-8c59-f300339c1967'::uuid, '6-106'),
-- 	('0a69cccf-67b1-4038-ad66-543595320645'::uuid, '6-106'),
-- 	('da43d9e0-9e55-4661-a65d-9b30ecbf66e2'::uuid, '6-141')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('9c28439b-9a44-4c0f-862a-d5b3509b235a'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'::text),
-- 	('3dc30826-39dd-441b-a9c3-f10896fea638'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'forme fractionnaire'::text),
-- 	('f68cfe27-6a0d-4c01-bd5a-28deeecc3cea'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('e862989b-eb2b-4976-bf19-e9d17d2c8ac7'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('278487f5-2652-4876-befd-d6441c8eb6cf'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('f6b91980-c64d-4d04-99f5-bdd89d68e5a6'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('b7b0cfb6-4916-48cb-a94f-bdb431d71cd6'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'::text),
-- 	('54d8f5a0-d535-4860-8896-587c358fb019'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'multiplication'::text),
-- 	('0473bd3d-21e2-4ec2-96b5-1a129a816ecf'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'multiplication'::text),
-- 	('eff1e5f7-a9cd-4366-8fac-30d796247756'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'::text),
-- 	('ec3a7e7d-2461-41df-9472-72b0b2b1b4ef'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'::text),
-- 	('52b7b516-54cc-423f-b73b-620a6f25787e'::uuid, 'Proportionnalité', 'Pourcentages', 'définition'::text),
-- 	('a7e84152-c85f-4a71-be8b-132035dc5ba5'::uuid, 'Proportionnalité', 'Pourcentages', 'définition'::text),
-- 	('2dabb7ca-58a9-47b7-9db2-66829c5854da'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'forme fractionnaire'::text),
-- 	('d8ee2108-7e0b-432a-a090-947a1df71398'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'::text),
-- 	('cd20df0e-b6f1-4eef-8bd8-6cc0a2368d70'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('2c122b51-7806-476c-be83-95b064bfd918'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'::text),
-- 	('ed1681f3-0b77-45a5-b3c0-a6c0700411d0'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'::text),
-- 	('fabab9f8-943e-4be3-bdcc-bd5f5176fa12'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'::text),
-- 	('c848b5a4-e80a-4dea-a1d6-aafe90784872'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text),
-- 	('8a1aa881-6500-4a57-b3e7-5e1c053356f2'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text),
-- 	('32913db8-4d0f-4368-8c59-f300339c1967'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'forme fractionnaire'::text),
-- 	('0a69cccf-67b1-4038-ad66-543595320645'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'forme fractionnaire'::text),
-- 	('da43d9e0-9e55-4661-a65d-9b30ecbf66e2'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text)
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
	('9c28439b-9a44-4c0f-862a-d5b3509b235a', 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'),
	('3dc30826-39dd-441b-a9c3-f10896fea638', 'Nombres et calculs', 'Décimaux : numération', 'forme fractionnaire'),
	('f68cfe27-6a0d-4c01-bd5a-28deeecc3cea', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('e862989b-eb2b-4976-bf19-e9d17d2c8ac7', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('278487f5-2652-4876-befd-d6441c8eb6cf', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('f6b91980-c64d-4d04-99f5-bdd89d68e5a6', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('b7b0cfb6-4916-48cb-a94f-bdb431d71cd6', 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'),
	('54d8f5a0-d535-4860-8896-587c358fb019', 'Nombres et calculs', 'Fractions : calculs', 'multiplication'),
	('0473bd3d-21e2-4ec2-96b5-1a129a816ecf', 'Nombres et calculs', 'Fractions : calculs', 'multiplication'),
	('eff1e5f7-a9cd-4366-8fac-30d796247756', 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'),
	('ec3a7e7d-2461-41df-9472-72b0b2b1b4ef', 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'),
	('52b7b516-54cc-423f-b73b-620a6f25787e', 'Proportionnalité', 'Pourcentages', 'définition'),
	('a7e84152-c85f-4a71-be8b-132035dc5ba5', 'Proportionnalité', 'Pourcentages', 'définition'),
	('2dabb7ca-58a9-47b7-9db2-66829c5854da', 'Nombres et calculs', 'Décimaux : numération', 'forme fractionnaire'),
	('d8ee2108-7e0b-432a-a090-947a1df71398', 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'),
	('cd20df0e-b6f1-4eef-8bd8-6cc0a2368d70', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('2c122b51-7806-476c-be83-95b064bfd918', 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'),
	('ed1681f3-0b77-45a5-b3c0-a6c0700411d0', 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'),
	('fabab9f8-943e-4be3-bdcc-bd5f5176fa12', 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'),
	('c848b5a4-e80a-4dea-a1d6-aafe90784872', 'Nombres et calculs', 'Fractions : calculs', null),
	('8a1aa881-6500-4a57-b3e7-5e1c053356f2', 'Nombres et calculs', 'Fractions : calculs', null),
	('32913db8-4d0f-4368-8c59-f300339c1967', 'Nombres et calculs', 'Décimaux : numération', 'forme fractionnaire'),
	('0a69cccf-67b1-4038-ad66-543595320645', 'Nombres et calculs', 'Décimaux : numération', 'forme fractionnaire'),
	('da43d9e0-9e55-4661-a65d-9b30ecbf66e2', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('9c28439b-9a44-4c0f-862a-d5b3509b235a', '6-131'),
	('3dc30826-39dd-441b-a9c3-f10896fea638', '6-106'),
	('f68cfe27-6a0d-4c01-bd5a-28deeecc3cea', '6-141'),
	('e862989b-eb2b-4976-bf19-e9d17d2c8ac7', '6-141'),
	('278487f5-2652-4876-befd-d6441c8eb6cf', '6-140'),
	('f6b91980-c64d-4d04-99f5-bdd89d68e5a6', '6-140'),
	('b7b0cfb6-4916-48cb-a94f-bdb431d71cd6', '6-131'),
	('54d8f5a0-d535-4860-8896-587c358fb019', '6-136'),
	('0473bd3d-21e2-4ec2-96b5-1a129a816ecf', '6-136'),
	('eff1e5f7-a9cd-4366-8fac-30d796247756', '6-135'),
	('ec3a7e7d-2461-41df-9472-72b0b2b1b4ef', '6-135'),
	('52b7b516-54cc-423f-b73b-620a6f25787e', '6-105'),
	('a7e84152-c85f-4a71-be8b-132035dc5ba5', '6-105'),
	('2dabb7ca-58a9-47b7-9db2-66829c5854da', '6-106'),
	('d8ee2108-7e0b-432a-a090-947a1df71398', '6-131'),
	('cd20df0e-b6f1-4eef-8bd8-6cc0a2368d70', '6-140'),
	('2c122b51-7806-476c-be83-95b064bfd918', '6-131'),
	('ed1681f3-0b77-45a5-b3c0-a6c0700411d0', '6-135'),
	('fabab9f8-943e-4be3-bdcc-bd5f5176fa12', '6-205'),
	('c848b5a4-e80a-4dea-a1d6-aafe90784872', '6-137'),
	('8a1aa881-6500-4a57-b3e7-5e1c053356f2', '6-138'),
	('32913db8-4d0f-4368-8c59-f300339c1967', '6-106'),
	('0a69cccf-67b1-4038-ad66-543595320645', '6-106'),
	('da43d9e0-9e55-4661-a65d-9b30ecbf66e2', '6-141');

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
	if v_presents not in (0, 24) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 24', v_presents;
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

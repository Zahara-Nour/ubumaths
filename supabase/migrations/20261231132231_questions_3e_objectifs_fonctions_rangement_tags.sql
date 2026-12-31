-- ============================================================================
-- Lot 3e-objectifs-fonctions : nœud et tag de 19 modèle(s)
-- ============================================================================
--   f8da5e5a « Compléter une phrase avec image et antécédent » (3e-objectifs-fonctions-images/O1a-image-antecedent-phrase.json) → 3-040, sur « Fonctions > Généralités sur les fonctions > images et antécédents »
--   3a5e4e20 « Calculer une image : formule du premier degré » (3e-objectifs-fonctions-images/O2a-image-premier-degre.json) → 3-040, sur « Fonctions > Généralités sur les fonctions > images et antécédents »
--   d675cb66 « Calculer une image : formule avec deux parenthèses » (3e-objectifs-fonctions-images/O2b-image-parentheses.json) → 3-040, sur « Fonctions > Généralités sur les fonctions > images et antécédents »
--   a480c9f6 « Image ou antécédent dans une situation : cas 1 » (3e-objectifs-fonctions-images/O4a-situation-image.json) → 3-040, sur « Fonctions > Généralités sur les fonctions > images et antécédents »
--   f7ad41a4 « Image ou antécédent dans une situation : cas 2 » (3e-objectifs-fonctions-images/O4b-situation-antecedent.json) → 3-040, sur « Fonctions > Généralités sur les fonctions > images et antécédents »
--   7b33526d « Lire une image dans un tableau de valeurs » (3e-objectifs-fonctions-tableaux/O5a-image-tableau.json) → 3-039, sur « Fonctions > Généralités sur les fonctions > images et antécédents »
--   e349bbd4 « Trouver des antécédents dans un tableau de valeurs : cas 1 » (3e-objectifs-fonctions-tableaux/O6a-antecedents-tableau.json) → 3-039, sur « Fonctions > Généralités sur les fonctions > images et antécédents »
--   8b6f984a « Trouver des antécédents dans un tableau de valeurs : cas 2 » (3e-objectifs-fonctions-tableaux/O6b-antecedents-tableau.json) → 3-039, sur « Fonctions > Généralités sur les fonctions > images et antécédents »
--   a9193f89 « Compléter un tableau de valeurs avec une formule : cas 1 » (3e-objectifs-fonctions-tableaux/O7a-completer-premier-degre.json) → 3-039, sur « Fonctions > Généralités sur les fonctions > images et antécédents »
--   6ea06a7f « Compléter un tableau de valeurs avec une formule : cas 2 » (3e-objectifs-fonctions-tableaux/O7b-completer-carre.json) → 3-039, sur « Fonctions > Généralités sur les fonctions > images et antécédents »
--   3dc34ac7 « Trouver la formule d'un tableau de valeurs : cas 1 » (3e-objectifs-fonctions-tableaux/O8a-formule-premier-degre.json) → 3-039, sur « Fonctions > Généralités sur les fonctions > images et antécédents »
--   4a40502c « Trouver la formule d'un tableau de valeurs : cas 2 » (3e-objectifs-fonctions-tableaux/O8b-formule-carre.json) → 3-039, sur « Fonctions > Généralités sur les fonctions > images et antécédents »
--   b66aef33 « Placer les points d'un tableau de valeurs » (3e-objectifs-fonctions-courbes/O11a-placer-tableau.json) → 3-039, sur « Fonctions > Généralités sur les fonctions »
--   7c66b3fa « Un point est-il sur la courbe ? Formule du premier degré » (3e-objectifs-fonctions-courbes/O12a-point-premier-degre.json) → 3-039, sur « Fonctions > Généralités sur les fonctions > appartenance à une courbe »
--   4c95b27a « Problème : aire d'un rectangle lue sur sa courbe » (3e-objectifs-fonctions-grandeurs/O16a-aire-courbe.json) → 3-039, sur « Fonctions > Généralités sur les fonctions »
--   6f45ef5a « Prévoir ce que fait un bloc personnalisé : cas 1 » (3e-objectifs-fonctions-blocs/O17a-bloc-calcule.json) → 3-050, sur « Algorithmique > Variables et instructions > blocs personnalisés »
--   fa562b9b « Prévoir ce que fait un bloc personnalisé : cas 2 » (3e-objectifs-fonctions-blocs/O17b-bloc-dessine.json) → 3-050, sur « Algorithmique > Variables et instructions > blocs personnalisés »
--   6cbfe26c « Compléter un bloc personnalisé : cas 1 » (3e-objectifs-fonctions-blocs/O18a-completer-bloc-calcul.json) → 3-050, sur « Algorithmique > Variables et instructions > blocs personnalisés »
--   df6e6cba « Compléter un bloc personnalisé : cas 2 » (3e-objectifs-fonctions-blocs/O18b-completer-bloc-polygone.json) → 3-050, sur « Algorithmique > Variables et instructions > blocs personnalisés »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3e-objectifs-fonctions-images, scripts/questions/3e-objectifs-fonctions-tableaux, scripts/questions/3e-objectifs-fonctions-courbes, scripts/questions/3e-objectifs-fonctions-grandeurs, scripts/questions/3e-objectifs-fonctions-blocs. État relevé en prod le 2026-12-31.
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche aucun modèle
-- et ses vérifications le tolèrent ; elle exige TOUT ou RIEN. Prouvée par
-- tests/integration/migrations-rangement-tags.test.ts, qui rejoue CE fichier sur des copies
-- portant les vrais identifiants (fixture rangement-tags/).
--
-- Gardes : chaque modèle à ranger doit être encore en BROUILLON, SANS nœud et SANS aucun tag,
-- chaque modèle qui gagne un niveau doit avoir EXACTEMENT les niveaux du relevé, chaque modèle qui gagne un tag
-- EXACTEMENT les tags du relevé (et, dans les deux cas, le statut du relevé), sinon une retouche
-- faite depuis à la main serait écrasée. Nœud désigné par son chemin, résolu STRICTEMENT.
--
-- Accès : aucune règle (policy) ne change ; personne ne gagne ni ne perd d'accès. Un brouillon
-- rangé apparaît sous son nœud dans l'admin, les élèves ne voient rien avant sa publication ; un
-- modèle publié qui gagne un niveau est aussi proposé dans ce niveau, celui qui gagne un tag compte
-- aussi pour ce point du programme. Données d'élèves : aucune.
--
-- Rollback : retire les tags posés (ceux d'avant restent) et rend les modèles sans nœud (gardé :
-- un modèle rangé ici puis déplacé à la main, ou qui a reçu un autre tag à la main, garde son
-- nœud ET tous ses tags), rend les niveaux
-- d'avant (gardé : seulement si les niveaux sont encore ceux posés ici). Un modèle dont le statut
-- a changé depuis (publié : les élèves le voient) n'est PAS touché : le défaire à la main. Bloc éprouvé par le test d'intégration.
-- ⚠️ Coller TOUT le bloc, d'un seul envoi, entre `begin;` et `commit;` (ou `psql -1 -v
-- ON_ERROR_STOP=1 -f`). Le bloc éteint puis rallume le trigger `updated_at` : joué en partie, il
-- le laisserait éteint. Il ne porte pas lui-même `begin`/`commit` : les tests le jouent dans leur
-- propre transaction (tests/helpers/database/migration-rollback.ts).
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || r.id::text, 0))
--   from (values ('3a5e4e20-e12b-45e7-921f-20459e2f8ca4'::uuid), ('3dc34ac7-f605-4ab2-9283-25ac80043336'::uuid), ('4a40502c-bc15-46bf-9477-a9235fa91aea'::uuid), ('4c95b27a-a163-4462-92a4-3d76fa9496a5'::uuid), ('6cbfe26c-be7c-435e-b378-1cdaf7d188af'::uuid), ('6ea06a7f-7196-4a59-bbd8-308672e67c2d'::uuid), ('6f45ef5a-86c5-4ee6-9078-f2e472461b86'::uuid), ('7b33526d-d766-46a0-a637-a01121182394'::uuid), ('7c66b3fa-ae52-401d-a69d-3c694ec820ba'::uuid), ('8b6f984a-1717-4684-a43d-73e4a5fe44bf'::uuid), ('a480c9f6-91f7-4c88-bfb7-e73c71a0fb62'::uuid), ('a9193f89-36f2-43fa-9c01-aa3adcdced58'::uuid), ('b66aef33-ebe4-4722-9b4f-149c6db18ebb'::uuid), ('d675cb66-e1be-44bb-aee4-00c6468b86d6'::uuid), ('df6e6cba-8a22-4813-8de3-5ce0f7beca14'::uuid), ('e349bbd4-0413-4bd0-908e-31f26c3d30f9'::uuid), ('f7ad41a4-7e8b-494b-8218-89627ac4cab4'::uuid), ('f8da5e5a-9f98-40a4-b92e-9175708072ab'::uuid), ('fa562b9b-0b2f-4a74-b83f-a1c044e3389d'::uuid)) as r(id)
--  order by r.id;
-- select 1 from public.question_templates
--  where id in ('3a5e4e20-e12b-45e7-921f-20459e2f8ca4', '3dc34ac7-f605-4ab2-9283-25ac80043336', '4a40502c-bc15-46bf-9477-a9235fa91aea', '4c95b27a-a163-4462-92a4-3d76fa9496a5', '6cbfe26c-be7c-435e-b378-1cdaf7d188af', '6ea06a7f-7196-4a59-bbd8-308672e67c2d', '6f45ef5a-86c5-4ee6-9078-f2e472461b86', '7b33526d-d766-46a0-a637-a01121182394', '7c66b3fa-ae52-401d-a69d-3c694ec820ba', '8b6f984a-1717-4684-a43d-73e4a5fe44bf', 'a480c9f6-91f7-4c88-bfb7-e73c71a0fb62', 'a9193f89-36f2-43fa-9c01-aa3adcdced58', 'b66aef33-ebe4-4722-9b4f-149c6db18ebb', 'd675cb66-e1be-44bb-aee4-00c6468b86d6', 'df6e6cba-8a22-4813-8de3-5ce0f7beca14', 'e349bbd4-0413-4bd0-908e-31f26c3d30f9', 'f7ad41a4-7e8b-494b-8218-89627ac4cab4', 'f8da5e5a-9f98-40a4-b92e-9175708072ab', 'fa562b9b-0b2f-4a74-b83f-a1c044e3389d') order by id for update;
-- delete from public.question_template_points q
--  using public.curriculum_points p, public.question_templates t, (values
-- 	('f8da5e5a-9f98-40a4-b92e-9175708072ab'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text, '3-040', array['3-040']::text[]),
-- 	('3a5e4e20-e12b-45e7-921f-20459e2f8ca4'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text, '3-040', array['3-040']::text[]),
-- 	('d675cb66-e1be-44bb-aee4-00c6468b86d6'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text, '3-040', array['3-040']::text[]),
-- 	('a480c9f6-91f7-4c88-bfb7-e73c71a0fb62'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text, '3-040', array['3-040']::text[]),
-- 	('f7ad41a4-7e8b-494b-8218-89627ac4cab4'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text, '3-040', array['3-040']::text[]),
-- 	('7b33526d-d766-46a0-a637-a01121182394'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text, '3-039', array['3-039']::text[]),
-- 	('e349bbd4-0413-4bd0-908e-31f26c3d30f9'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text, '3-039', array['3-039']::text[]),
-- 	('8b6f984a-1717-4684-a43d-73e4a5fe44bf'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text, '3-039', array['3-039']::text[]),
-- 	('a9193f89-36f2-43fa-9c01-aa3adcdced58'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text, '3-039', array['3-039']::text[]),
-- 	('6ea06a7f-7196-4a59-bbd8-308672e67c2d'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text, '3-039', array['3-039']::text[]),
-- 	('3dc34ac7-f605-4ab2-9283-25ac80043336'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text, '3-039', array['3-039']::text[]),
-- 	('4a40502c-bc15-46bf-9477-a9235fa91aea'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text, '3-039', array['3-039']::text[]),
-- 	('b66aef33-ebe4-4722-9b4f-149c6db18ebb'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text, '3-039', array['3-039']::text[]),
-- 	('7c66b3fa-ae52-401d-a69d-3c694ec820ba'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'appartenance à une courbe'::text, '3-039', array['3-039']::text[]),
-- 	('4c95b27a-a163-4462-92a4-3d76fa9496a5'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text, '3-039', array['3-039']::text[]),
-- 	('6f45ef5a-86c5-4ee6-9078-f2e472461b86'::uuid, 'Algorithmique', 'Variables et instructions', 'blocs personnalisés'::text, '3-050', array['3-050']::text[]),
-- 	('fa562b9b-0b2f-4a74-b83f-a1c044e3389d'::uuid, 'Algorithmique', 'Variables et instructions', 'blocs personnalisés'::text, '3-050', array['3-050']::text[]),
-- 	('6cbfe26c-be7c-435e-b378-1cdaf7d188af'::uuid, 'Algorithmique', 'Variables et instructions', 'blocs personnalisés'::text, '3-050', array['3-050']::text[]),
-- 	('df6e6cba-8a22-4813-8de3-5ce0f7beca14'::uuid, 'Algorithmique', 'Variables et instructions', 'blocs personnalisés'::text, '3-050', array['3-050']::text[])
--  ) as r(id, branche, notion, sous_notion, code, poses)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code
--    and t.id = r.id and t.status = 'draft'
--    and not exists (select 1 from public.question_template_points a
--                      join public.curriculum_points c on c.id = a.point_id
--                     where a.template_id = r.id and (c.code = any (r.poses)) is not true)
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('f8da5e5a-9f98-40a4-b92e-9175708072ab'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text),
-- 	('3a5e4e20-e12b-45e7-921f-20459e2f8ca4'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text),
-- 	('d675cb66-e1be-44bb-aee4-00c6468b86d6'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text),
-- 	('a480c9f6-91f7-4c88-bfb7-e73c71a0fb62'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text),
-- 	('f7ad41a4-7e8b-494b-8218-89627ac4cab4'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text),
-- 	('7b33526d-d766-46a0-a637-a01121182394'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text),
-- 	('e349bbd4-0413-4bd0-908e-31f26c3d30f9'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text),
-- 	('8b6f984a-1717-4684-a43d-73e4a5fe44bf'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text),
-- 	('a9193f89-36f2-43fa-9c01-aa3adcdced58'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text),
-- 	('6ea06a7f-7196-4a59-bbd8-308672e67c2d'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text),
-- 	('3dc34ac7-f605-4ab2-9283-25ac80043336'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text),
-- 	('4a40502c-bc15-46bf-9477-a9235fa91aea'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text),
-- 	('b66aef33-ebe4-4722-9b4f-149c6db18ebb'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('7c66b3fa-ae52-401d-a69d-3c694ec820ba'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'appartenance à une courbe'::text),
-- 	('4c95b27a-a163-4462-92a4-3d76fa9496a5'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('6f45ef5a-86c5-4ee6-9078-f2e472461b86'::uuid, 'Algorithmique', 'Variables et instructions', 'blocs personnalisés'::text),
-- 	('fa562b9b-0b2f-4a74-b83f-a1c044e3389d'::uuid, 'Algorithmique', 'Variables et instructions', 'blocs personnalisés'::text),
-- 	('6cbfe26c-be7c-435e-b378-1cdaf7d188af'::uuid, 'Algorithmique', 'Variables et instructions', 'blocs personnalisés'::text),
-- 	('df6e6cba-8a22-4813-8de3-5ce0f7beca14'::uuid, 'Algorithmique', 'Variables et instructions', 'blocs personnalisés'::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
--    and t.status = 'draft'
--    and not exists (select 1 from public.question_template_points a where a.template_id = t.id)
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
	('f8da5e5a-9f98-40a4-b92e-9175708072ab', 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'),
	('3a5e4e20-e12b-45e7-921f-20459e2f8ca4', 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'),
	('d675cb66-e1be-44bb-aee4-00c6468b86d6', 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'),
	('a480c9f6-91f7-4c88-bfb7-e73c71a0fb62', 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'),
	('f7ad41a4-7e8b-494b-8218-89627ac4cab4', 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'),
	('7b33526d-d766-46a0-a637-a01121182394', 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'),
	('e349bbd4-0413-4bd0-908e-31f26c3d30f9', 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'),
	('8b6f984a-1717-4684-a43d-73e4a5fe44bf', 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'),
	('a9193f89-36f2-43fa-9c01-aa3adcdced58', 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'),
	('6ea06a7f-7196-4a59-bbd8-308672e67c2d', 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'),
	('3dc34ac7-f605-4ab2-9283-25ac80043336', 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'),
	('4a40502c-bc15-46bf-9477-a9235fa91aea', 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'),
	('b66aef33-ebe4-4722-9b4f-149c6db18ebb', 'Fonctions', 'Généralités sur les fonctions', null),
	('7c66b3fa-ae52-401d-a69d-3c694ec820ba', 'Fonctions', 'Généralités sur les fonctions', 'appartenance à une courbe'),
	('4c95b27a-a163-4462-92a4-3d76fa9496a5', 'Fonctions', 'Généralités sur les fonctions', null),
	('6f45ef5a-86c5-4ee6-9078-f2e472461b86', 'Algorithmique', 'Variables et instructions', 'blocs personnalisés'),
	('fa562b9b-0b2f-4a74-b83f-a1c044e3389d', 'Algorithmique', 'Variables et instructions', 'blocs personnalisés'),
	('6cbfe26c-be7c-435e-b378-1cdaf7d188af', 'Algorithmique', 'Variables et instructions', 'blocs personnalisés'),
	('df6e6cba-8a22-4813-8de3-5ce0f7beca14', 'Algorithmique', 'Variables et instructions', 'blocs personnalisés');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('f8da5e5a-9f98-40a4-b92e-9175708072ab', '3-040'),
	('3a5e4e20-e12b-45e7-921f-20459e2f8ca4', '3-040'),
	('d675cb66-e1be-44bb-aee4-00c6468b86d6', '3-040'),
	('a480c9f6-91f7-4c88-bfb7-e73c71a0fb62', '3-040'),
	('f7ad41a4-7e8b-494b-8218-89627ac4cab4', '3-040'),
	('7b33526d-d766-46a0-a637-a01121182394', '3-039'),
	('e349bbd4-0413-4bd0-908e-31f26c3d30f9', '3-039'),
	('8b6f984a-1717-4684-a43d-73e4a5fe44bf', '3-039'),
	('a9193f89-36f2-43fa-9c01-aa3adcdced58', '3-039'),
	('6ea06a7f-7196-4a59-bbd8-308672e67c2d', '3-039'),
	('3dc34ac7-f605-4ab2-9283-25ac80043336', '3-039'),
	('4a40502c-bc15-46bf-9477-a9235fa91aea', '3-039'),
	('b66aef33-ebe4-4722-9b4f-149c6db18ebb', '3-039'),
	('7c66b3fa-ae52-401d-a69d-3c694ec820ba', '3-039'),
	('4c95b27a-a163-4462-92a4-3d76fa9496a5', '3-039'),
	('6f45ef5a-86c5-4ee6-9078-f2e472461b86', '3-050'),
	('fa562b9b-0b2f-4a74-b83f-a1c044e3389d', '3-050'),
	('6cbfe26c-be7c-435e-b378-1cdaf7d188af', '3-050'),
	('df6e6cba-8a22-4813-8de3-5ce0f7beca14', '3-050');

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

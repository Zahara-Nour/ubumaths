-- ============================================================================
-- Lot tcomp-objectifs-binomiale : nœud et tag de 16 modèle(s)
-- ============================================================================
--   c3480cf4 « Compter des couples ou des triplets » (tcomp-objectifs-binomiale-uniforme/O01-compter-couples-triplets.json) → TCOMP-330, sur « Ensembles > Cardinal et produit cartésien > produit cartésien »
--   3257c6d8 « Loi uniforme ou non : cas 1 » (tcomp-objectifs-binomiale-uniforme/O03a-uniforme-ou-non-1.json) → TCOMP-285, sur « Probabilités > Autres lois > loi uniforme discrète »
--   1d1825c0 « Loi uniforme ou non : cas 2 » (tcomp-objectifs-binomiale-uniforme/O03b-uniforme-ou-non-2.json) → TCOMP-285, sur « Probabilités > Autres lois > loi uniforme discrète »
--   c410cab9 « Loi uniforme ou non : cas 3 » (tcomp-objectifs-binomiale-uniforme/O03c-uniforme-ou-non-3.json) → TCOMP-285, sur « Probabilités > Autres lois > loi uniforme discrète »
--   2c70a3c2 « Calculer une probabilité avec une loi uniforme : cas 1 » (tcomp-objectifs-binomiale-uniforme/O04a-probabilite-uniforme-1.json) → TCOMP-285, sur « Probabilités > Autres lois > loi uniforme discrète »
--   c30a93cc « Calculer une probabilité avec une loi uniforme : cas 2 » (tcomp-objectifs-binomiale-uniforme/O04b-probabilite-uniforme-2.json) → TCOMP-285, sur « Probabilités > Autres lois > loi uniforme discrète »
--   ac0cb801 « Calculer l'espérance d'une loi uniforme » (tcomp-objectifs-binomiale-uniforme/O05-esperance-uniforme.json) → TCOMP-357, sur « Probabilités > Autres lois > loi uniforme discrète »
--   00e9342b « Reconnaître une variable de Bernoulli » (tcomp-objectifs-binomiale-loi/O06-variables-de-bernoulli.json) → TCOMP-286, sur « Probabilités > Loi binomiale > schéma de Bernoulli »
--   d74a5b1f « Trouver un coefficient avec le triangle de Pascal » (tcomp-objectifs-binomiale-loi/O13-triangle-sans-ligne-donnee.json) → TCOMP-361, sur « Dénombrement > Combinaisons > triangle de Pascal »
--   221ca9ca « Lire le diagramme en bâtons d'une loi binomiale : cas 1 » (tcomp-objectifs-binomiale-loi/O22a-ajouter-des-batons.json) → TCOMP-292, sur « Probabilités > Loi binomiale »
--   462af5ee « Lire le diagramme en bâtons d'une loi binomiale : cas 2 » (tcomp-objectifs-binomiale-loi/O22b-retrouver-p.json) → TCOMP-292, sur « Probabilités > Loi binomiale »
--   5160ef8c « Utiliser une espérance : entrainement » (tcomp-objectifs-binomiale-decisions/O24a-entrainement.json) → TCOMP-300, sur « Probabilités > Variables aléatoires > espérance »
--   8a8b335f « Utiliser une espérance : cas 1 » (tcomp-objectifs-binomiale-decisions/O24b-gain-moyen.json) → TCOMP-300, sur « Probabilités > Variables aléatoires > espérance »
--   be991f1e « Utiliser une espérance : cas 2 » (tcomp-objectifs-binomiale-decisions/O24c-prix-equitable.json) → TCOMP-300, sur « Probabilités > Variables aléatoires > espérance »
--   29033c21 « Utiliser une espérance : cas 3 » (tcomp-objectifs-binomiale-decisions/O24d-choisir-une-offre.json) → TCOMP-300, sur « Probabilités > Variables aléatoires > espérance »
--   12371270 « Comparer un même test dans deux populations » (tcomp-objectifs-binomiale-decisions/O31-meme-test-deux-populations.json) → TCOMP-302, sur « Probabilités > Probabilités conditionnelles »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-objectifs-binomiale-uniforme, scripts/questions/tcomp-objectifs-binomiale-loi, scripts/questions/tcomp-objectifs-binomiale-decisions. État relevé en prod le 2026-12-30.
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
--   from (values ('00e9342b-6043-40d1-b491-1645555ed7f1'::uuid), ('12371270-1ccc-4984-b33a-9787b28df197'::uuid), ('1d1825c0-8fbd-4533-af5c-738f259f3dc7'::uuid), ('221ca9ca-54e2-4d28-9e64-f9e4b5aab2f2'::uuid), ('29033c21-045e-4efe-81ba-28e19dd3c217'::uuid), ('2c70a3c2-e207-48f7-9cbd-f269ddf3bb88'::uuid), ('3257c6d8-0f8c-4357-9eaf-e6b6d3014a1d'::uuid), ('462af5ee-8a4c-4d13-baf3-d342926da081'::uuid), ('5160ef8c-fd37-4ac9-acea-aadd023fd5cf'::uuid), ('8a8b335f-3184-4df0-b1ef-ad7beeff4aad'::uuid), ('ac0cb801-b348-45a7-bea0-f839ea29a00f'::uuid), ('be991f1e-6865-407b-8c58-26f14c114df2'::uuid), ('c30a93cc-22f3-4423-b3db-71bd21747e02'::uuid), ('c3480cf4-d595-461a-839c-e9953bd601df'::uuid), ('c410cab9-aead-4f3f-875b-b25a61b3093b'::uuid), ('d74a5b1f-c73f-4b3d-9ceb-67d17ad1d379'::uuid)) as r(id)
--  order by r.id;
-- select 1 from public.question_templates
--  where id in ('00e9342b-6043-40d1-b491-1645555ed7f1', '12371270-1ccc-4984-b33a-9787b28df197', '1d1825c0-8fbd-4533-af5c-738f259f3dc7', '221ca9ca-54e2-4d28-9e64-f9e4b5aab2f2', '29033c21-045e-4efe-81ba-28e19dd3c217', '2c70a3c2-e207-48f7-9cbd-f269ddf3bb88', '3257c6d8-0f8c-4357-9eaf-e6b6d3014a1d', '462af5ee-8a4c-4d13-baf3-d342926da081', '5160ef8c-fd37-4ac9-acea-aadd023fd5cf', '8a8b335f-3184-4df0-b1ef-ad7beeff4aad', 'ac0cb801-b348-45a7-bea0-f839ea29a00f', 'be991f1e-6865-407b-8c58-26f14c114df2', 'c30a93cc-22f3-4423-b3db-71bd21747e02', 'c3480cf4-d595-461a-839c-e9953bd601df', 'c410cab9-aead-4f3f-875b-b25a61b3093b', 'd74a5b1f-c73f-4b3d-9ceb-67d17ad1d379') order by id for update;
-- delete from public.question_template_points q
--  using public.curriculum_points p, public.question_templates t, (values
-- 	('c3480cf4-d595-461a-839c-e9953bd601df'::uuid, 'Ensembles', 'Cardinal et produit cartésien', 'produit cartésien'::text, 'TCOMP-330', array['TCOMP-330']::text[]),
-- 	('3257c6d8-0f8c-4357-9eaf-e6b6d3014a1d'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme discrète'::text, 'TCOMP-285', array['TCOMP-285']::text[]),
-- 	('1d1825c0-8fbd-4533-af5c-738f259f3dc7'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme discrète'::text, 'TCOMP-285', array['TCOMP-285']::text[]),
-- 	('c410cab9-aead-4f3f-875b-b25a61b3093b'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme discrète'::text, 'TCOMP-285', array['TCOMP-285']::text[]),
-- 	('2c70a3c2-e207-48f7-9cbd-f269ddf3bb88'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme discrète'::text, 'TCOMP-285', array['TCOMP-285']::text[]),
-- 	('c30a93cc-22f3-4423-b3db-71bd21747e02'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme discrète'::text, 'TCOMP-285', array['TCOMP-285']::text[]),
-- 	('ac0cb801-b348-45a7-bea0-f839ea29a00f'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme discrète'::text, 'TCOMP-357', array['TCOMP-357']::text[]),
-- 	('00e9342b-6043-40d1-b491-1645555ed7f1'::uuid, 'Probabilités', 'Loi binomiale', 'schéma de Bernoulli'::text, 'TCOMP-286', array['TCOMP-286']::text[]),
-- 	('d74a5b1f-c73f-4b3d-9ceb-67d17ad1d379'::uuid, 'Dénombrement', 'Combinaisons', 'triangle de Pascal'::text, 'TCOMP-361', array['TCOMP-361']::text[]),
-- 	('221ca9ca-54e2-4d28-9e64-f9e4b5aab2f2'::uuid, 'Probabilités', 'Loi binomiale', null::text, 'TCOMP-292', array['TCOMP-292']::text[]),
-- 	('462af5ee-8a4c-4d13-baf3-d342926da081'::uuid, 'Probabilités', 'Loi binomiale', null::text, 'TCOMP-292', array['TCOMP-292']::text[]),
-- 	('5160ef8c-fd37-4ac9-acea-aadd023fd5cf'::uuid, 'Probabilités', 'Variables aléatoires', 'espérance'::text, 'TCOMP-300', array['TCOMP-300']::text[]),
-- 	('8a8b335f-3184-4df0-b1ef-ad7beeff4aad'::uuid, 'Probabilités', 'Variables aléatoires', 'espérance'::text, 'TCOMP-300', array['TCOMP-300']::text[]),
-- 	('be991f1e-6865-407b-8c58-26f14c114df2'::uuid, 'Probabilités', 'Variables aléatoires', 'espérance'::text, 'TCOMP-300', array['TCOMP-300']::text[]),
-- 	('29033c21-045e-4efe-81ba-28e19dd3c217'::uuid, 'Probabilités', 'Variables aléatoires', 'espérance'::text, 'TCOMP-300', array['TCOMP-300']::text[]),
-- 	('12371270-1ccc-4984-b33a-9787b28df197'::uuid, 'Probabilités', 'Probabilités conditionnelles', null::text, 'TCOMP-302', array['TCOMP-302']::text[])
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
-- 	('c3480cf4-d595-461a-839c-e9953bd601df'::uuid, 'Ensembles', 'Cardinal et produit cartésien', 'produit cartésien'::text),
-- 	('3257c6d8-0f8c-4357-9eaf-e6b6d3014a1d'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme discrète'::text),
-- 	('1d1825c0-8fbd-4533-af5c-738f259f3dc7'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme discrète'::text),
-- 	('c410cab9-aead-4f3f-875b-b25a61b3093b'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme discrète'::text),
-- 	('2c70a3c2-e207-48f7-9cbd-f269ddf3bb88'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme discrète'::text),
-- 	('c30a93cc-22f3-4423-b3db-71bd21747e02'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme discrète'::text),
-- 	('ac0cb801-b348-45a7-bea0-f839ea29a00f'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme discrète'::text),
-- 	('00e9342b-6043-40d1-b491-1645555ed7f1'::uuid, 'Probabilités', 'Loi binomiale', 'schéma de Bernoulli'::text),
-- 	('d74a5b1f-c73f-4b3d-9ceb-67d17ad1d379'::uuid, 'Dénombrement', 'Combinaisons', 'triangle de Pascal'::text),
-- 	('221ca9ca-54e2-4d28-9e64-f9e4b5aab2f2'::uuid, 'Probabilités', 'Loi binomiale', null::text),
-- 	('462af5ee-8a4c-4d13-baf3-d342926da081'::uuid, 'Probabilités', 'Loi binomiale', null::text),
-- 	('5160ef8c-fd37-4ac9-acea-aadd023fd5cf'::uuid, 'Probabilités', 'Variables aléatoires', 'espérance'::text),
-- 	('8a8b335f-3184-4df0-b1ef-ad7beeff4aad'::uuid, 'Probabilités', 'Variables aléatoires', 'espérance'::text),
-- 	('be991f1e-6865-407b-8c58-26f14c114df2'::uuid, 'Probabilités', 'Variables aléatoires', 'espérance'::text),
-- 	('29033c21-045e-4efe-81ba-28e19dd3c217'::uuid, 'Probabilités', 'Variables aléatoires', 'espérance'::text),
-- 	('12371270-1ccc-4984-b33a-9787b28df197'::uuid, 'Probabilités', 'Probabilités conditionnelles', null::text)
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
	('c3480cf4-d595-461a-839c-e9953bd601df', 'Ensembles', 'Cardinal et produit cartésien', 'produit cartésien'),
	('3257c6d8-0f8c-4357-9eaf-e6b6d3014a1d', 'Probabilités', 'Autres lois', 'loi uniforme discrète'),
	('1d1825c0-8fbd-4533-af5c-738f259f3dc7', 'Probabilités', 'Autres lois', 'loi uniforme discrète'),
	('c410cab9-aead-4f3f-875b-b25a61b3093b', 'Probabilités', 'Autres lois', 'loi uniforme discrète'),
	('2c70a3c2-e207-48f7-9cbd-f269ddf3bb88', 'Probabilités', 'Autres lois', 'loi uniforme discrète'),
	('c30a93cc-22f3-4423-b3db-71bd21747e02', 'Probabilités', 'Autres lois', 'loi uniforme discrète'),
	('ac0cb801-b348-45a7-bea0-f839ea29a00f', 'Probabilités', 'Autres lois', 'loi uniforme discrète'),
	('00e9342b-6043-40d1-b491-1645555ed7f1', 'Probabilités', 'Loi binomiale', 'schéma de Bernoulli'),
	('d74a5b1f-c73f-4b3d-9ceb-67d17ad1d379', 'Dénombrement', 'Combinaisons', 'triangle de Pascal'),
	('221ca9ca-54e2-4d28-9e64-f9e4b5aab2f2', 'Probabilités', 'Loi binomiale', null),
	('462af5ee-8a4c-4d13-baf3-d342926da081', 'Probabilités', 'Loi binomiale', null),
	('5160ef8c-fd37-4ac9-acea-aadd023fd5cf', 'Probabilités', 'Variables aléatoires', 'espérance'),
	('8a8b335f-3184-4df0-b1ef-ad7beeff4aad', 'Probabilités', 'Variables aléatoires', 'espérance'),
	('be991f1e-6865-407b-8c58-26f14c114df2', 'Probabilités', 'Variables aléatoires', 'espérance'),
	('29033c21-045e-4efe-81ba-28e19dd3c217', 'Probabilités', 'Variables aléatoires', 'espérance'),
	('12371270-1ccc-4984-b33a-9787b28df197', 'Probabilités', 'Probabilités conditionnelles', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('c3480cf4-d595-461a-839c-e9953bd601df', 'TCOMP-330'),
	('3257c6d8-0f8c-4357-9eaf-e6b6d3014a1d', 'TCOMP-285'),
	('1d1825c0-8fbd-4533-af5c-738f259f3dc7', 'TCOMP-285'),
	('c410cab9-aead-4f3f-875b-b25a61b3093b', 'TCOMP-285'),
	('2c70a3c2-e207-48f7-9cbd-f269ddf3bb88', 'TCOMP-285'),
	('c30a93cc-22f3-4423-b3db-71bd21747e02', 'TCOMP-285'),
	('ac0cb801-b348-45a7-bea0-f839ea29a00f', 'TCOMP-357'),
	('00e9342b-6043-40d1-b491-1645555ed7f1', 'TCOMP-286'),
	('d74a5b1f-c73f-4b3d-9ceb-67d17ad1d379', 'TCOMP-361'),
	('221ca9ca-54e2-4d28-9e64-f9e4b5aab2f2', 'TCOMP-292'),
	('462af5ee-8a4c-4d13-baf3-d342926da081', 'TCOMP-292'),
	('5160ef8c-fd37-4ac9-acea-aadd023fd5cf', 'TCOMP-300'),
	('8a8b335f-3184-4df0-b1ef-ad7beeff4aad', 'TCOMP-300'),
	('be991f1e-6865-407b-8c58-26f14c114df2', 'TCOMP-300'),
	('29033c21-045e-4efe-81ba-28e19dd3c217', 'TCOMP-300'),
	('12371270-1ccc-4984-b33a-9787b28df197', 'TCOMP-302');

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
	if v_presents not in (0, 16) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 16', v_presents;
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

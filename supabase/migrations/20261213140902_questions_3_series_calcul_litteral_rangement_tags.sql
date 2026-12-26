-- ============================================================================
-- Lot 3-series-calcul-litteral : nœud et tag de 21 modèle(s)
-- ============================================================================
--   9282919f « Simplifier un quotient d'expressions littérales » (A1-simplifier-un-quotient.json) → 3-012, sur « Algèbre > Calcul littéral > écriture simplifiée »
--   df63e462 « Cours : vrai ou faux sur l'écriture simplifiée d'un produit ou d'une somme » (C1-cours-vrai-faux-ecriture-simplifiee.json) → 3-012, sur « Algèbre > Calcul littéral > écriture simplifiée »
--   cd6f36e3 « Cours : vrai ou faux sur l'opposé d'une expression » (C2-cours-vrai-faux-oppose-d-une-expression.json) → 3-011, sur « Algèbre > Calcul littéral > opposé d'une expression »
--   2c1401ae « Cours : développer une expression » (C3-cours-carte-developper.json) → 3-013, sur « Algèbre > Calcul littéral > développement »
--   7017fb8b « Cours : vrai ou faux sur la double distributivité » (C4-cours-vrai-faux-double-distributivite.json) → 3-013, sur « Algèbre > Calcul littéral > développement »
--   0bac8c02 « Cours : factoriser une expression » (C5-cours-carte-factoriser.json) → 3-054, sur « Algèbre > Calcul littéral > factorisation »
--   1708007c « Cours : vrai ou faux sur la factorisation » (C6-cours-vrai-faux-factoriser.json) → 3-054, sur « Algèbre > Calcul littéral > factorisation »
--   e5c75a82 « Cours : les trois identités remarquables » (C7-cours-carte-identites-remarquables.json) → 3-016, sur « Algèbre > Calcul littéral > identités remarquables »
--   9480a395 « Cours : vrai ou faux sur les identités remarquables » (C8-cours-vrai-faux-identites-remarquables.json) → 3-016, sur « Algèbre > Calcul littéral > identités remarquables »
--   793d322e « Programme Scratch : la valeur d'une variable comme expression de x » (G1-programme-scratch-et-expression.json) → 3-047, sur « Algorithmique > Variables et instructions > variables et affectation »
--   839cc34b « Méthode : les produits à calculer pour développer (a + b)(c + d) » (M1-methode-quels-produits-calculer.json) → 3-013, sur « Algèbre > Calcul littéral > développement »
--   152d379c « Méthode : un signe moins devant un produit, par quoi commencer » (M2-methode-signe-moins-devant-un-produit.json) → 3-013, sur « Algèbre > Calcul littéral > développement »
--   47c6c1b7 « Méthode : développer et réduire, étape par étape » (M3-methode-ranger-developper-et-reduire.json) → 3-013, sur « Algèbre > Calcul littéral > développement »
--   c86f2b5e « Méthode : repérer le facteur commun » (M4-methode-quel-facteur-commun.json) → 3-054, sur « Algèbre > Calcul littéral > factorisation »
--   50b73c29 « Méthode : factoriser par un facteur commun, étape par étape » (M5-methode-ranger-factoriser.json) → 3-054, sur « Algèbre > Calcul littéral > factorisation »
--   66de03a6 « Méthode : quelle identité remarquable pour développer » (M6-methode-quelle-identite-pour-developper.json) → 3-016, sur « Algèbre > Calcul littéral > identités remarquables »
--   70b88da1 « Méthode : quelle identité remarquable pour factoriser » (M7-methode-quelle-identite-pour-factoriser.json) → 3-058, sur « Algèbre > Calcul littéral > identités remarquables »
--   60720d45 « Méthode : vérifier le double produit avant de factoriser » (M8-methode-verifier-le-double-produit.json) → 3-058, sur « Algèbre > Calcul littéral > identités remarquables »
--   8def23f0 « Problème : de combien l'aire d'un carré change-t-elle ? » (P1-probleme-aire-d-un-carre-agrandi.json) → 3-016, sur « Algèbre > Calcul littéral > identités remarquables »
--   b3df9a4b « Problème : l'aire d'une allée autour d'une pelouse » (P2-probleme-allee-autour-d-une-pelouse.json) → 3-058, sur « Algèbre > Calcul littéral > identités remarquables »
--   59ab65d6 « Problème : factoriser avec l'identité de Sophie Germain » (S1-probleme-identite-de-sophie-germain.json) → 3-058, sur « Algèbre > Calcul littéral > identités remarquables »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3-series-calcul-litteral. État relevé en prod le 2026-12-13.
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
--   from (values ('0bac8c02-eb7f-446a-a6a0-004512eccb26'::uuid), ('152d379c-a007-455b-99f7-5f76b1059724'::uuid), ('1708007c-30d5-469b-8084-9c5afbd71e02'::uuid), ('2c1401ae-7418-4a63-9264-bba3e775083d'::uuid), ('47c6c1b7-b418-46af-b428-a7fc53b388c1'::uuid), ('50b73c29-9542-459c-a655-d039837e6f73'::uuid), ('59ab65d6-94d9-4cb7-be78-48c5184262f5'::uuid), ('60720d45-ea02-4399-aaa3-743fa051c542'::uuid), ('66de03a6-eb4f-4fb4-9de1-e287eb18f17e'::uuid), ('7017fb8b-19b9-4c5a-a449-3dc059d1d5f6'::uuid), ('70b88da1-d65a-4d84-bb99-8c86a62b2a54'::uuid), ('793d322e-3feb-40a3-b409-1a5facfd875f'::uuid), ('839cc34b-57cc-4bba-9794-79b6025dacd0'::uuid), ('8def23f0-2a6a-4d23-b444-f5f44f3be26f'::uuid), ('9282919f-5f38-4978-b3a5-cd60025fbf50'::uuid), ('9480a395-03c4-4ef4-afe4-93306be51564'::uuid), ('b3df9a4b-9cd5-4744-b830-a3553e97ad79'::uuid), ('c86f2b5e-30aa-46e3-88fa-ce11e2b68e74'::uuid), ('cd6f36e3-3145-4aae-95cf-a0551d51c111'::uuid), ('df63e462-502a-4d91-b9a1-2a39e9579e55'::uuid), ('e5c75a82-6e6d-46f7-9589-905a84a4f8af'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('9282919f-5f38-4978-b3a5-cd60025fbf50'::uuid, '3-012'),
-- 	('df63e462-502a-4d91-b9a1-2a39e9579e55'::uuid, '3-012'),
-- 	('cd6f36e3-3145-4aae-95cf-a0551d51c111'::uuid, '3-011'),
-- 	('2c1401ae-7418-4a63-9264-bba3e775083d'::uuid, '3-013'),
-- 	('7017fb8b-19b9-4c5a-a449-3dc059d1d5f6'::uuid, '3-013'),
-- 	('0bac8c02-eb7f-446a-a6a0-004512eccb26'::uuid, '3-054'),
-- 	('1708007c-30d5-469b-8084-9c5afbd71e02'::uuid, '3-054'),
-- 	('e5c75a82-6e6d-46f7-9589-905a84a4f8af'::uuid, '3-016'),
-- 	('9480a395-03c4-4ef4-afe4-93306be51564'::uuid, '3-016'),
-- 	('793d322e-3feb-40a3-b409-1a5facfd875f'::uuid, '3-047'),
-- 	('839cc34b-57cc-4bba-9794-79b6025dacd0'::uuid, '3-013'),
-- 	('152d379c-a007-455b-99f7-5f76b1059724'::uuid, '3-013'),
-- 	('47c6c1b7-b418-46af-b428-a7fc53b388c1'::uuid, '3-013'),
-- 	('c86f2b5e-30aa-46e3-88fa-ce11e2b68e74'::uuid, '3-054'),
-- 	('50b73c29-9542-459c-a655-d039837e6f73'::uuid, '3-054'),
-- 	('66de03a6-eb4f-4fb4-9de1-e287eb18f17e'::uuid, '3-016'),
-- 	('70b88da1-d65a-4d84-bb99-8c86a62b2a54'::uuid, '3-058'),
-- 	('60720d45-ea02-4399-aaa3-743fa051c542'::uuid, '3-058'),
-- 	('8def23f0-2a6a-4d23-b444-f5f44f3be26f'::uuid, '3-016'),
-- 	('b3df9a4b-9cd5-4744-b830-a3553e97ad79'::uuid, '3-058'),
-- 	('59ab65d6-94d9-4cb7-be78-48c5184262f5'::uuid, '3-058')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('9282919f-5f38-4978-b3a5-cd60025fbf50'::uuid, 'Algèbre', 'Calcul littéral', 'écriture simplifiée'::text),
-- 	('df63e462-502a-4d91-b9a1-2a39e9579e55'::uuid, 'Algèbre', 'Calcul littéral', 'écriture simplifiée'::text),
-- 	('cd6f36e3-3145-4aae-95cf-a0551d51c111'::uuid, 'Algèbre', 'Calcul littéral', 'opposé d''une expression'::text),
-- 	('2c1401ae-7418-4a63-9264-bba3e775083d'::uuid, 'Algèbre', 'Calcul littéral', 'développement'::text),
-- 	('7017fb8b-19b9-4c5a-a449-3dc059d1d5f6'::uuid, 'Algèbre', 'Calcul littéral', 'développement'::text),
-- 	('0bac8c02-eb7f-446a-a6a0-004512eccb26'::uuid, 'Algèbre', 'Calcul littéral', 'factorisation'::text),
-- 	('1708007c-30d5-469b-8084-9c5afbd71e02'::uuid, 'Algèbre', 'Calcul littéral', 'factorisation'::text),
-- 	('e5c75a82-6e6d-46f7-9589-905a84a4f8af'::uuid, 'Algèbre', 'Calcul littéral', 'identités remarquables'::text),
-- 	('9480a395-03c4-4ef4-afe4-93306be51564'::uuid, 'Algèbre', 'Calcul littéral', 'identités remarquables'::text),
-- 	('793d322e-3feb-40a3-b409-1a5facfd875f'::uuid, 'Algorithmique', 'Variables et instructions', 'variables et affectation'::text),
-- 	('839cc34b-57cc-4bba-9794-79b6025dacd0'::uuid, 'Algèbre', 'Calcul littéral', 'développement'::text),
-- 	('152d379c-a007-455b-99f7-5f76b1059724'::uuid, 'Algèbre', 'Calcul littéral', 'développement'::text),
-- 	('47c6c1b7-b418-46af-b428-a7fc53b388c1'::uuid, 'Algèbre', 'Calcul littéral', 'développement'::text),
-- 	('c86f2b5e-30aa-46e3-88fa-ce11e2b68e74'::uuid, 'Algèbre', 'Calcul littéral', 'factorisation'::text),
-- 	('50b73c29-9542-459c-a655-d039837e6f73'::uuid, 'Algèbre', 'Calcul littéral', 'factorisation'::text),
-- 	('66de03a6-eb4f-4fb4-9de1-e287eb18f17e'::uuid, 'Algèbre', 'Calcul littéral', 'identités remarquables'::text),
-- 	('70b88da1-d65a-4d84-bb99-8c86a62b2a54'::uuid, 'Algèbre', 'Calcul littéral', 'identités remarquables'::text),
-- 	('60720d45-ea02-4399-aaa3-743fa051c542'::uuid, 'Algèbre', 'Calcul littéral', 'identités remarquables'::text),
-- 	('8def23f0-2a6a-4d23-b444-f5f44f3be26f'::uuid, 'Algèbre', 'Calcul littéral', 'identités remarquables'::text),
-- 	('b3df9a4b-9cd5-4744-b830-a3553e97ad79'::uuid, 'Algèbre', 'Calcul littéral', 'identités remarquables'::text),
-- 	('59ab65d6-94d9-4cb7-be78-48c5184262f5'::uuid, 'Algèbre', 'Calcul littéral', 'identités remarquables'::text)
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
	('9282919f-5f38-4978-b3a5-cd60025fbf50', 'Algèbre', 'Calcul littéral', 'écriture simplifiée'),
	('df63e462-502a-4d91-b9a1-2a39e9579e55', 'Algèbre', 'Calcul littéral', 'écriture simplifiée'),
	('cd6f36e3-3145-4aae-95cf-a0551d51c111', 'Algèbre', 'Calcul littéral', 'opposé d''une expression'),
	('2c1401ae-7418-4a63-9264-bba3e775083d', 'Algèbre', 'Calcul littéral', 'développement'),
	('7017fb8b-19b9-4c5a-a449-3dc059d1d5f6', 'Algèbre', 'Calcul littéral', 'développement'),
	('0bac8c02-eb7f-446a-a6a0-004512eccb26', 'Algèbre', 'Calcul littéral', 'factorisation'),
	('1708007c-30d5-469b-8084-9c5afbd71e02', 'Algèbre', 'Calcul littéral', 'factorisation'),
	('e5c75a82-6e6d-46f7-9589-905a84a4f8af', 'Algèbre', 'Calcul littéral', 'identités remarquables'),
	('9480a395-03c4-4ef4-afe4-93306be51564', 'Algèbre', 'Calcul littéral', 'identités remarquables'),
	('793d322e-3feb-40a3-b409-1a5facfd875f', 'Algorithmique', 'Variables et instructions', 'variables et affectation'),
	('839cc34b-57cc-4bba-9794-79b6025dacd0', 'Algèbre', 'Calcul littéral', 'développement'),
	('152d379c-a007-455b-99f7-5f76b1059724', 'Algèbre', 'Calcul littéral', 'développement'),
	('47c6c1b7-b418-46af-b428-a7fc53b388c1', 'Algèbre', 'Calcul littéral', 'développement'),
	('c86f2b5e-30aa-46e3-88fa-ce11e2b68e74', 'Algèbre', 'Calcul littéral', 'factorisation'),
	('50b73c29-9542-459c-a655-d039837e6f73', 'Algèbre', 'Calcul littéral', 'factorisation'),
	('66de03a6-eb4f-4fb4-9de1-e287eb18f17e', 'Algèbre', 'Calcul littéral', 'identités remarquables'),
	('70b88da1-d65a-4d84-bb99-8c86a62b2a54', 'Algèbre', 'Calcul littéral', 'identités remarquables'),
	('60720d45-ea02-4399-aaa3-743fa051c542', 'Algèbre', 'Calcul littéral', 'identités remarquables'),
	('8def23f0-2a6a-4d23-b444-f5f44f3be26f', 'Algèbre', 'Calcul littéral', 'identités remarquables'),
	('b3df9a4b-9cd5-4744-b830-a3553e97ad79', 'Algèbre', 'Calcul littéral', 'identités remarquables'),
	('59ab65d6-94d9-4cb7-be78-48c5184262f5', 'Algèbre', 'Calcul littéral', 'identités remarquables');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('9282919f-5f38-4978-b3a5-cd60025fbf50', '3-012'),
	('df63e462-502a-4d91-b9a1-2a39e9579e55', '3-012'),
	('cd6f36e3-3145-4aae-95cf-a0551d51c111', '3-011'),
	('2c1401ae-7418-4a63-9264-bba3e775083d', '3-013'),
	('7017fb8b-19b9-4c5a-a449-3dc059d1d5f6', '3-013'),
	('0bac8c02-eb7f-446a-a6a0-004512eccb26', '3-054'),
	('1708007c-30d5-469b-8084-9c5afbd71e02', '3-054'),
	('e5c75a82-6e6d-46f7-9589-905a84a4f8af', '3-016'),
	('9480a395-03c4-4ef4-afe4-93306be51564', '3-016'),
	('793d322e-3feb-40a3-b409-1a5facfd875f', '3-047'),
	('839cc34b-57cc-4bba-9794-79b6025dacd0', '3-013'),
	('152d379c-a007-455b-99f7-5f76b1059724', '3-013'),
	('47c6c1b7-b418-46af-b428-a7fc53b388c1', '3-013'),
	('c86f2b5e-30aa-46e3-88fa-ce11e2b68e74', '3-054'),
	('50b73c29-9542-459c-a655-d039837e6f73', '3-054'),
	('66de03a6-eb4f-4fb4-9de1-e287eb18f17e', '3-016'),
	('70b88da1-d65a-4d84-bb99-8c86a62b2a54', '3-058'),
	('60720d45-ea02-4399-aaa3-743fa051c542', '3-058'),
	('8def23f0-2a6a-4d23-b444-f5f44f3be26f', '3-016'),
	('b3df9a4b-9cd5-4744-b830-a3553e97ad79', '3-058'),
	('59ab65d6-94d9-4cb7-be78-48c5184262f5', '3-058');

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

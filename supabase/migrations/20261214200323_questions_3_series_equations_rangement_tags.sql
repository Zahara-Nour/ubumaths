-- ============================================================================
-- Lot 3_series_equations : nœud et tag de 14 modèle(s)
-- ============================================================================
--   fd20acd6 « Tester si un nombre est solution d'une équation » (A1-tester-si-un-nombre-est-solution.json) → 3-017, sur « Algèbre > Équations : premier degré »
--   54d3f47b « Cours : l'équation produit nul » (C1-cours-carte-equation-produit-nul.json) → 3-015, sur « Algèbre > Équations : produit et quotient > produit nul »
--   e01ccec1 « Cours : équation produit nul, vrai ou faux » (C2-cours-vrai-faux-produit-nul.json) → 3-015, sur « Algèbre > Équations : produit et quotient > produit nul »
--   2ceb0932 « Cours : raisonner par analyse-synthèse » (C3-cours-carte-analyse-synthese.json) → 3-017, sur « Algèbre > Équations : premier degré »
--   b102a557 « Cours : analyse-synthèse, vrai ou faux » (C4-cours-vrai-faux-analyse-synthese.json) → 3-017, sur « Algèbre > Équations : premier degré »
--   b9f25c01 « Cours : l'inéquation ax ⩾ b » (C5-cours-carte-inequation.json) → 3-014, sur « Algèbre > Inéquations : premier degré > ax + b < c »
--   d3f013a5 « Cours : inéquation ax ⩾ b, vrai ou faux » (C6-cours-vrai-faux-inequation.json) → 3-014, sur « Algèbre > Inéquations : premier degré > ax + b < c »
--   f5ba9615 « Méthode : équation produit nul, quelle première étape ? » (M1-methode-produit-nul-premiere-etape.json) → 3-015, sur « Algèbre > Équations : produit et quotient > produit nul »
--   8c9af3f0 « Méthode : résoudre un problème par analyse-synthèse » (M2-methode-probleme-analyse-synthese.json) → 3-017, sur « Algèbre > Équations : premier degré »
--   bf0a07dc « Méthode : inéquation ax ⩾ b, quel calcul et quel sens ? » (M3-methode-inequation-calcul-et-sens.json) → 3-014, sur « Algèbre > Inéquations : premier degré > ax + b < c »
--   13b63bec « Méthode : résoudre ax ⩾ b graphiquement » (M4-methode-inequation-graphiquement.json) → 3-057, sur « Algèbre > Inéquations : premier degré > ax + b < c »
--   380089fb « Problème : trouver des nombres par un produit nul » (P1-probleme-nombres-produit-nul.json) → 3-015, sur « Algèbre > Équations : produit et quotient > produit nul »
--   f702d75c « Carré et rectangle de même aire : une solution à écarter » (P2-probleme-carre-rectangle-solution-a-ecarter.json) → 3-017, sur « Algèbre > Équations : premier degré »
--   509369d6 « Problème : mettre en inéquation » (P3-probleme-mettre-en-inequation.json) → 3-014, sur « Algèbre > Inéquations : premier degré > ax + b < c »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3-series-equations. État relevé en prod le 2026-12-14.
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
--   from (values ('13b63bec-bf20-491e-b1c5-fb9b5a3bb410'::uuid), ('2ceb0932-8669-48c2-baf5-846139f74f4c'::uuid), ('380089fb-5e22-4a6b-a0a2-d158d8011982'::uuid), ('509369d6-4c4b-4d0c-b7f0-85cc88549503'::uuid), ('54d3f47b-3599-42a8-a6c9-a19dc7d965a0'::uuid), ('8c9af3f0-2ad7-4aac-8b3e-83518e77c59b'::uuid), ('b102a557-4331-436e-a054-38a21e763d9f'::uuid), ('b9f25c01-ca26-462b-8496-be94d97aab78'::uuid), ('bf0a07dc-6d75-415d-b88d-72fb6ee0213f'::uuid), ('d3f013a5-cec6-4e90-9e7a-0e8f3822e079'::uuid), ('e01ccec1-51d5-4c1b-aa61-27e17a11899d'::uuid), ('f5ba9615-1d0a-4742-a186-f791d36babfa'::uuid), ('f702d75c-2590-4ea6-8251-663c1116aeef'::uuid), ('fd20acd6-6d27-40e7-bd57-566e6a41200e'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('fd20acd6-6d27-40e7-bd57-566e6a41200e'::uuid, '3-017'),
-- 	('54d3f47b-3599-42a8-a6c9-a19dc7d965a0'::uuid, '3-015'),
-- 	('e01ccec1-51d5-4c1b-aa61-27e17a11899d'::uuid, '3-015'),
-- 	('2ceb0932-8669-48c2-baf5-846139f74f4c'::uuid, '3-017'),
-- 	('b102a557-4331-436e-a054-38a21e763d9f'::uuid, '3-017'),
-- 	('b9f25c01-ca26-462b-8496-be94d97aab78'::uuid, '3-014'),
-- 	('d3f013a5-cec6-4e90-9e7a-0e8f3822e079'::uuid, '3-014'),
-- 	('f5ba9615-1d0a-4742-a186-f791d36babfa'::uuid, '3-015'),
-- 	('8c9af3f0-2ad7-4aac-8b3e-83518e77c59b'::uuid, '3-017'),
-- 	('bf0a07dc-6d75-415d-b88d-72fb6ee0213f'::uuid, '3-014'),
-- 	('13b63bec-bf20-491e-b1c5-fb9b5a3bb410'::uuid, '3-057'),
-- 	('380089fb-5e22-4a6b-a0a2-d158d8011982'::uuid, '3-015'),
-- 	('f702d75c-2590-4ea6-8251-663c1116aeef'::uuid, '3-017'),
-- 	('509369d6-4c4b-4d0c-b7f0-85cc88549503'::uuid, '3-014')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('fd20acd6-6d27-40e7-bd57-566e6a41200e'::uuid, 'Algèbre', 'Équations : premier degré', null::text),
-- 	('54d3f47b-3599-42a8-a6c9-a19dc7d965a0'::uuid, 'Algèbre', 'Équations : produit et quotient', 'produit nul'::text),
-- 	('e01ccec1-51d5-4c1b-aa61-27e17a11899d'::uuid, 'Algèbre', 'Équations : produit et quotient', 'produit nul'::text),
-- 	('2ceb0932-8669-48c2-baf5-846139f74f4c'::uuid, 'Algèbre', 'Équations : premier degré', null::text),
-- 	('b102a557-4331-436e-a054-38a21e763d9f'::uuid, 'Algèbre', 'Équations : premier degré', null::text),
-- 	('b9f25c01-ca26-462b-8496-be94d97aab78'::uuid, 'Algèbre', 'Inéquations : premier degré', 'ax + b < c'::text),
-- 	('d3f013a5-cec6-4e90-9e7a-0e8f3822e079'::uuid, 'Algèbre', 'Inéquations : premier degré', 'ax + b < c'::text),
-- 	('f5ba9615-1d0a-4742-a186-f791d36babfa'::uuid, 'Algèbre', 'Équations : produit et quotient', 'produit nul'::text),
-- 	('8c9af3f0-2ad7-4aac-8b3e-83518e77c59b'::uuid, 'Algèbre', 'Équations : premier degré', null::text),
-- 	('bf0a07dc-6d75-415d-b88d-72fb6ee0213f'::uuid, 'Algèbre', 'Inéquations : premier degré', 'ax + b < c'::text),
-- 	('13b63bec-bf20-491e-b1c5-fb9b5a3bb410'::uuid, 'Algèbre', 'Inéquations : premier degré', 'ax + b < c'::text),
-- 	('380089fb-5e22-4a6b-a0a2-d158d8011982'::uuid, 'Algèbre', 'Équations : produit et quotient', 'produit nul'::text),
-- 	('f702d75c-2590-4ea6-8251-663c1116aeef'::uuid, 'Algèbre', 'Équations : premier degré', null::text),
-- 	('509369d6-4c4b-4d0c-b7f0-85cc88549503'::uuid, 'Algèbre', 'Inéquations : premier degré', 'ax + b < c'::text)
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
	('fd20acd6-6d27-40e7-bd57-566e6a41200e', 'Algèbre', 'Équations : premier degré', null),
	('54d3f47b-3599-42a8-a6c9-a19dc7d965a0', 'Algèbre', 'Équations : produit et quotient', 'produit nul'),
	('e01ccec1-51d5-4c1b-aa61-27e17a11899d', 'Algèbre', 'Équations : produit et quotient', 'produit nul'),
	('2ceb0932-8669-48c2-baf5-846139f74f4c', 'Algèbre', 'Équations : premier degré', null),
	('b102a557-4331-436e-a054-38a21e763d9f', 'Algèbre', 'Équations : premier degré', null),
	('b9f25c01-ca26-462b-8496-be94d97aab78', 'Algèbre', 'Inéquations : premier degré', 'ax + b < c'),
	('d3f013a5-cec6-4e90-9e7a-0e8f3822e079', 'Algèbre', 'Inéquations : premier degré', 'ax + b < c'),
	('f5ba9615-1d0a-4742-a186-f791d36babfa', 'Algèbre', 'Équations : produit et quotient', 'produit nul'),
	('8c9af3f0-2ad7-4aac-8b3e-83518e77c59b', 'Algèbre', 'Équations : premier degré', null),
	('bf0a07dc-6d75-415d-b88d-72fb6ee0213f', 'Algèbre', 'Inéquations : premier degré', 'ax + b < c'),
	('13b63bec-bf20-491e-b1c5-fb9b5a3bb410', 'Algèbre', 'Inéquations : premier degré', 'ax + b < c'),
	('380089fb-5e22-4a6b-a0a2-d158d8011982', 'Algèbre', 'Équations : produit et quotient', 'produit nul'),
	('f702d75c-2590-4ea6-8251-663c1116aeef', 'Algèbre', 'Équations : premier degré', null),
	('509369d6-4c4b-4d0c-b7f0-85cc88549503', 'Algèbre', 'Inéquations : premier degré', 'ax + b < c');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('fd20acd6-6d27-40e7-bd57-566e6a41200e', '3-017'),
	('54d3f47b-3599-42a8-a6c9-a19dc7d965a0', '3-015'),
	('e01ccec1-51d5-4c1b-aa61-27e17a11899d', '3-015'),
	('2ceb0932-8669-48c2-baf5-846139f74f4c', '3-017'),
	('b102a557-4331-436e-a054-38a21e763d9f', '3-017'),
	('b9f25c01-ca26-462b-8496-be94d97aab78', '3-014'),
	('d3f013a5-cec6-4e90-9e7a-0e8f3822e079', '3-014'),
	('f5ba9615-1d0a-4742-a186-f791d36babfa', '3-015'),
	('8c9af3f0-2ad7-4aac-8b3e-83518e77c59b', '3-017'),
	('bf0a07dc-6d75-415d-b88d-72fb6ee0213f', '3-014'),
	('13b63bec-bf20-491e-b1c5-fb9b5a3bb410', '3-057'),
	('380089fb-5e22-4a6b-a0a2-d158d8011982', '3-015'),
	('f702d75c-2590-4ea6-8251-663c1116aeef', '3-017'),
	('509369d6-4c4b-4d0c-b7f0-85cc88549503', '3-014');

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

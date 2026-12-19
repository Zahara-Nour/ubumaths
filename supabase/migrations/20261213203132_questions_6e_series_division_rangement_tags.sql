-- ============================================================================
-- Lot 6e_series_division : nœud et tag de 13 modèle(s)
-- ============================================================================
--   0842eebd « Cours : la division euclidienne et ses quatre nombres » (C1-cours-carte-division-euclidienne.json) → 6-123, sur « Nombres et calculs > Entiers : division > division euclidienne »
--   7048083d « Cours : vrai ou faux sur la division euclidienne » (C2-cours-vrai-faux-division-euclidienne.json) → 6-123, sur « Nombres et calculs > Entiers : division > division euclidienne »
--   9d8abf2a « Cours : diviser un nombre décimal par un nombre entier » (C3-cours-carte-diviser-decimal-par-entier.json) → 6-121, sur « Nombres et calculs > Décimaux : calculs > division »
--   f94749ab « Cours : vrai ou faux sur la division décimale » (C4-cours-vrai-faux-division-decimale.json) → 6-121, sur « Nombres et calculs > Décimaux : calculs > division »
--   a077fd29 « Méthode : prévoir le nombre de chiffres du quotient avant de poser » (M1-methode-chiffres-du-quotient.json) → 6-123, sur « Nombres et calculs > Entiers : division > division euclidienne »
--   595b954a « Méthode : vérifier le résultat d'une division euclidienne » (M2-methode-verifier-division-euclidienne.json) → 6-123, sur « Nombres et calculs > Entiers : division > division euclidienne »
--   1f76360a « Méthode : répondre par le quotient, le quotient plus 1 ou le reste » (M3-methode-quotient-ou-reste.json) → 6-124, sur « Nombres et calculs > Entiers : division > division euclidienne »
--   c98c7039 « Méthode : reconnaître une division euclidienne dans un problème » (M4-methode-quelle-division.json) → 6-124, sur « Nombres et calculs > Entiers : division > division euclidienne »
--   37e0a7f4 « Méthode : continuer une division après la virgule » (M5-methode-continuer-apres-la-virgule.json) → 6-121, sur « Nombres et calculs > Décimaux : calculs > division »
--   33ea5b73 « Méthode : les étapes de la division d'un décimal par un entier » (M6-methode-etapes-division-decimale.json) → 6-121, sur « Nombres et calculs > Décimaux : calculs > division »
--   65422e1d « Méthode : vérifier un quotient par une multiplication » (M7-methode-verifier-un-quotient.json) → 6-121, sur « Nombres et calculs > Décimaux : calculs > division »
--   62178135 « Méthode : choisir entre division euclidienne et division décimale » (M8-methode-euclidienne-ou-decimale.json) → 6-122, sur « Nombres et calculs > Décimaux : calculs > division »
--   521c3ec8 « Méthode : diviser ou multiplier dans un problème de prix » (M9-methode-diviser-ou-multiplier.json) → 6-122, sur « Nombres et calculs > Décimaux : calculs > division »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/6e-series-division. État relevé en prod le 2026-12-13.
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
--   from (values ('0842eebd-ab82-4104-a3e4-2e4c28c9b8ea'::uuid), ('1f76360a-d863-4f76-9e94-0dd6ecea7e66'::uuid), ('33ea5b73-012f-44b8-92e9-62941e9cf552'::uuid), ('37e0a7f4-d4d1-400d-89cc-9a73e1077455'::uuid), ('521c3ec8-d21c-4dde-b156-8436ab7d4038'::uuid), ('595b954a-8134-44b2-922c-9d2077acb694'::uuid), ('62178135-7893-49e3-82e3-08eff3ca312a'::uuid), ('65422e1d-d7e2-46fa-86b0-b82df875717a'::uuid), ('7048083d-c33b-4275-a1f8-1ec91e961f2d'::uuid), ('9d8abf2a-b78d-4050-bb25-d098fd372e97'::uuid), ('a077fd29-19aa-4d11-8d65-a39d08cb065f'::uuid), ('c98c7039-53fb-42bf-bfe8-f0a46461dbba'::uuid), ('f94749ab-1eb4-4eca-9ffc-d8fa7c5cf707'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('0842eebd-ab82-4104-a3e4-2e4c28c9b8ea'::uuid, '6-123'),
-- 	('7048083d-c33b-4275-a1f8-1ec91e961f2d'::uuid, '6-123'),
-- 	('9d8abf2a-b78d-4050-bb25-d098fd372e97'::uuid, '6-121'),
-- 	('f94749ab-1eb4-4eca-9ffc-d8fa7c5cf707'::uuid, '6-121'),
-- 	('a077fd29-19aa-4d11-8d65-a39d08cb065f'::uuid, '6-123'),
-- 	('595b954a-8134-44b2-922c-9d2077acb694'::uuid, '6-123'),
-- 	('1f76360a-d863-4f76-9e94-0dd6ecea7e66'::uuid, '6-124'),
-- 	('c98c7039-53fb-42bf-bfe8-f0a46461dbba'::uuid, '6-124'),
-- 	('37e0a7f4-d4d1-400d-89cc-9a73e1077455'::uuid, '6-121'),
-- 	('33ea5b73-012f-44b8-92e9-62941e9cf552'::uuid, '6-121'),
-- 	('65422e1d-d7e2-46fa-86b0-b82df875717a'::uuid, '6-121'),
-- 	('62178135-7893-49e3-82e3-08eff3ca312a'::uuid, '6-122'),
-- 	('521c3ec8-d21c-4dde-b156-8436ab7d4038'::uuid, '6-122')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('0842eebd-ab82-4104-a3e4-2e4c28c9b8ea'::uuid, 'Nombres et calculs', 'Entiers : division', 'division euclidienne'::text),
-- 	('7048083d-c33b-4275-a1f8-1ec91e961f2d'::uuid, 'Nombres et calculs', 'Entiers : division', 'division euclidienne'::text),
-- 	('9d8abf2a-b78d-4050-bb25-d098fd372e97'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'division'::text),
-- 	('f94749ab-1eb4-4eca-9ffc-d8fa7c5cf707'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'division'::text),
-- 	('a077fd29-19aa-4d11-8d65-a39d08cb065f'::uuid, 'Nombres et calculs', 'Entiers : division', 'division euclidienne'::text),
-- 	('595b954a-8134-44b2-922c-9d2077acb694'::uuid, 'Nombres et calculs', 'Entiers : division', 'division euclidienne'::text),
-- 	('1f76360a-d863-4f76-9e94-0dd6ecea7e66'::uuid, 'Nombres et calculs', 'Entiers : division', 'division euclidienne'::text),
-- 	('c98c7039-53fb-42bf-bfe8-f0a46461dbba'::uuid, 'Nombres et calculs', 'Entiers : division', 'division euclidienne'::text),
-- 	('37e0a7f4-d4d1-400d-89cc-9a73e1077455'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'division'::text),
-- 	('33ea5b73-012f-44b8-92e9-62941e9cf552'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'division'::text),
-- 	('65422e1d-d7e2-46fa-86b0-b82df875717a'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'division'::text),
-- 	('62178135-7893-49e3-82e3-08eff3ca312a'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'division'::text),
-- 	('521c3ec8-d21c-4dde-b156-8436ab7d4038'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'division'::text)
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
	('0842eebd-ab82-4104-a3e4-2e4c28c9b8ea', 'Nombres et calculs', 'Entiers : division', 'division euclidienne'),
	('7048083d-c33b-4275-a1f8-1ec91e961f2d', 'Nombres et calculs', 'Entiers : division', 'division euclidienne'),
	('9d8abf2a-b78d-4050-bb25-d098fd372e97', 'Nombres et calculs', 'Décimaux : calculs', 'division'),
	('f94749ab-1eb4-4eca-9ffc-d8fa7c5cf707', 'Nombres et calculs', 'Décimaux : calculs', 'division'),
	('a077fd29-19aa-4d11-8d65-a39d08cb065f', 'Nombres et calculs', 'Entiers : division', 'division euclidienne'),
	('595b954a-8134-44b2-922c-9d2077acb694', 'Nombres et calculs', 'Entiers : division', 'division euclidienne'),
	('1f76360a-d863-4f76-9e94-0dd6ecea7e66', 'Nombres et calculs', 'Entiers : division', 'division euclidienne'),
	('c98c7039-53fb-42bf-bfe8-f0a46461dbba', 'Nombres et calculs', 'Entiers : division', 'division euclidienne'),
	('37e0a7f4-d4d1-400d-89cc-9a73e1077455', 'Nombres et calculs', 'Décimaux : calculs', 'division'),
	('33ea5b73-012f-44b8-92e9-62941e9cf552', 'Nombres et calculs', 'Décimaux : calculs', 'division'),
	('65422e1d-d7e2-46fa-86b0-b82df875717a', 'Nombres et calculs', 'Décimaux : calculs', 'division'),
	('62178135-7893-49e3-82e3-08eff3ca312a', 'Nombres et calculs', 'Décimaux : calculs', 'division'),
	('521c3ec8-d21c-4dde-b156-8436ab7d4038', 'Nombres et calculs', 'Décimaux : calculs', 'division');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('0842eebd-ab82-4104-a3e4-2e4c28c9b8ea', '6-123'),
	('7048083d-c33b-4275-a1f8-1ec91e961f2d', '6-123'),
	('9d8abf2a-b78d-4050-bb25-d098fd372e97', '6-121'),
	('f94749ab-1eb4-4eca-9ffc-d8fa7c5cf707', '6-121'),
	('a077fd29-19aa-4d11-8d65-a39d08cb065f', '6-123'),
	('595b954a-8134-44b2-922c-9d2077acb694', '6-123'),
	('1f76360a-d863-4f76-9e94-0dd6ecea7e66', '6-124'),
	('c98c7039-53fb-42bf-bfe8-f0a46461dbba', '6-124'),
	('37e0a7f4-d4d1-400d-89cc-9a73e1077455', '6-121'),
	('33ea5b73-012f-44b8-92e9-62941e9cf552', '6-121'),
	('65422e1d-d7e2-46fa-86b0-b82df875717a', '6-121'),
	('62178135-7893-49e3-82e3-08eff3ca312a', '6-122'),
	('521c3ec8-d21c-4dde-b156-8436ab7d4038', '6-122');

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
	if v_presents not in (0, 13) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 13', v_presents;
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

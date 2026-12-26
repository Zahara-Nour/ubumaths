-- ============================================================================
-- Lot 2_series_calcul : nœud et tag de 11 modèle(s)
-- ============================================================================
--   9408c663 « Cours : racines carrées, les règles de calcul » (C1-cours-carte-racines-carrees.json) → 2-261, sur « Nombres et calculs > Racines carrées : calculs > propriétés »
--   5aeb9eb4 « Cours : les identités remarquables, (a + b + c)² et (a + b)³ » (C2-cours-carte-identites-remarquables.json) → 2-284, sur « Algèbre > Calcul littéral > identités remarquables »
--   2aa118c4 « Cours : vrai ou faux sur les identités et les puissances d'une expression » (C3-cours-vrai-faux-developper.json) → 2-262, sur « Algèbre > Calcul littéral »
--   3614ae45 « Cours : calculer avec des quotients » (C4-cours-carte-calculer-avec-des-quotients.json) → 2-272, sur « Algèbre > Calcul littéral > expressions fractionnaires »
--   29b31405 « Cours : vrai ou faux sur les calculs avec des quotients » (C5-cours-vrai-faux-quotients.json) → 2-272, sur « Algèbre > Calcul littéral > expressions fractionnaires »
--   206df04e « Méthode : changer de base, factoriser une puissance » (M1-methode-puissances-changer-de-base.json) → 2-270, sur « Nombres et calculs > Puissances : calculs »
--   674a756e « Méthode : réduire une racine, l'ôter du dénominateur » (M2-methode-racines-carrees.json) → 2-271, sur « Nombres et calculs > Racines carrées : calculs > techniques de calcul »
--   1ea30a49 « Méthode : facteur commun ou identité remarquable pour factoriser » (M3-methode-choisir-comment-factoriser.json) → 2-262, sur « Algèbre > Calcul littéral »
--   d7064d62 « Méthode : écrire une expression en un seul quotient, par quoi commencer » (M4-methode-ecrire-en-un-seul-quotient.json) → 2-272, sur « Algèbre > Calcul littéral > expressions fractionnaires »
--   0b4fdef6 « Méthode : isoler une grandeur dans une formule, quelles opérations » (M5-methode-isoler-une-grandeur.json) → 2-273, sur « Algèbre > Calcul littéral > isoler une variable »
--   6f01d6c8 « Méthode : forme développée ou factorisée, laquelle choisir » (M6-methode-choisir-la-forme.json) → 2-275, sur « Algèbre > Calcul littéral »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/2-series-calcul. État relevé en prod le 2026-12-13.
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
--   from (values ('0b4fdef6-e457-43b5-98f7-41fe84d2820c'::uuid), ('1ea30a49-f068-42fd-b34b-ed556cc691ea'::uuid), ('206df04e-0c24-4938-be2a-079889e04cf5'::uuid), ('29b31405-0ec6-4ca4-b6a6-31415d032ce9'::uuid), ('2aa118c4-51f6-4ec6-a74b-1886bbb1feef'::uuid), ('3614ae45-eb16-4c52-8188-cb21a4e58b94'::uuid), ('5aeb9eb4-8e64-4488-b45e-de69dfc1bdcd'::uuid), ('674a756e-8bdf-426f-b354-758f3a28b1ba'::uuid), ('6f01d6c8-15f7-4dd0-b023-387a6d998643'::uuid), ('9408c663-7a6a-4b82-9b81-2a15c4334d6e'::uuid), ('d7064d62-6e2e-4012-8e9b-c53f71d4c4ca'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('9408c663-7a6a-4b82-9b81-2a15c4334d6e'::uuid, '2-261'),
-- 	('5aeb9eb4-8e64-4488-b45e-de69dfc1bdcd'::uuid, '2-284'),
-- 	('2aa118c4-51f6-4ec6-a74b-1886bbb1feef'::uuid, '2-262'),
-- 	('3614ae45-eb16-4c52-8188-cb21a4e58b94'::uuid, '2-272'),
-- 	('29b31405-0ec6-4ca4-b6a6-31415d032ce9'::uuid, '2-272'),
-- 	('206df04e-0c24-4938-be2a-079889e04cf5'::uuid, '2-270'),
-- 	('674a756e-8bdf-426f-b354-758f3a28b1ba'::uuid, '2-271'),
-- 	('1ea30a49-f068-42fd-b34b-ed556cc691ea'::uuid, '2-262'),
-- 	('d7064d62-6e2e-4012-8e9b-c53f71d4c4ca'::uuid, '2-272'),
-- 	('0b4fdef6-e457-43b5-98f7-41fe84d2820c'::uuid, '2-273'),
-- 	('6f01d6c8-15f7-4dd0-b023-387a6d998643'::uuid, '2-275')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('9408c663-7a6a-4b82-9b81-2a15c4334d6e'::uuid, 'Nombres et calculs', 'Racines carrées : calculs', 'propriétés'::text),
-- 	('5aeb9eb4-8e64-4488-b45e-de69dfc1bdcd'::uuid, 'Algèbre', 'Calcul littéral', 'identités remarquables'::text),
-- 	('2aa118c4-51f6-4ec6-a74b-1886bbb1feef'::uuid, 'Algèbre', 'Calcul littéral', null::text),
-- 	('3614ae45-eb16-4c52-8188-cb21a4e58b94'::uuid, 'Algèbre', 'Calcul littéral', 'expressions fractionnaires'::text),
-- 	('29b31405-0ec6-4ca4-b6a6-31415d032ce9'::uuid, 'Algèbre', 'Calcul littéral', 'expressions fractionnaires'::text),
-- 	('206df04e-0c24-4938-be2a-079889e04cf5'::uuid, 'Nombres et calculs', 'Puissances : calculs', null::text),
-- 	('674a756e-8bdf-426f-b354-758f3a28b1ba'::uuid, 'Nombres et calculs', 'Racines carrées : calculs', 'techniques de calcul'::text),
-- 	('1ea30a49-f068-42fd-b34b-ed556cc691ea'::uuid, 'Algèbre', 'Calcul littéral', null::text),
-- 	('d7064d62-6e2e-4012-8e9b-c53f71d4c4ca'::uuid, 'Algèbre', 'Calcul littéral', 'expressions fractionnaires'::text),
-- 	('0b4fdef6-e457-43b5-98f7-41fe84d2820c'::uuid, 'Algèbre', 'Calcul littéral', 'isoler une variable'::text),
-- 	('6f01d6c8-15f7-4dd0-b023-387a6d998643'::uuid, 'Algèbre', 'Calcul littéral', null::text)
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
	('9408c663-7a6a-4b82-9b81-2a15c4334d6e', 'Nombres et calculs', 'Racines carrées : calculs', 'propriétés'),
	('5aeb9eb4-8e64-4488-b45e-de69dfc1bdcd', 'Algèbre', 'Calcul littéral', 'identités remarquables'),
	('2aa118c4-51f6-4ec6-a74b-1886bbb1feef', 'Algèbre', 'Calcul littéral', null),
	('3614ae45-eb16-4c52-8188-cb21a4e58b94', 'Algèbre', 'Calcul littéral', 'expressions fractionnaires'),
	('29b31405-0ec6-4ca4-b6a6-31415d032ce9', 'Algèbre', 'Calcul littéral', 'expressions fractionnaires'),
	('206df04e-0c24-4938-be2a-079889e04cf5', 'Nombres et calculs', 'Puissances : calculs', null),
	('674a756e-8bdf-426f-b354-758f3a28b1ba', 'Nombres et calculs', 'Racines carrées : calculs', 'techniques de calcul'),
	('1ea30a49-f068-42fd-b34b-ed556cc691ea', 'Algèbre', 'Calcul littéral', null),
	('d7064d62-6e2e-4012-8e9b-c53f71d4c4ca', 'Algèbre', 'Calcul littéral', 'expressions fractionnaires'),
	('0b4fdef6-e457-43b5-98f7-41fe84d2820c', 'Algèbre', 'Calcul littéral', 'isoler une variable'),
	('6f01d6c8-15f7-4dd0-b023-387a6d998643', 'Algèbre', 'Calcul littéral', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('9408c663-7a6a-4b82-9b81-2a15c4334d6e', '2-261'),
	('5aeb9eb4-8e64-4488-b45e-de69dfc1bdcd', '2-284'),
	('2aa118c4-51f6-4ec6-a74b-1886bbb1feef', '2-262'),
	('3614ae45-eb16-4c52-8188-cb21a4e58b94', '2-272'),
	('29b31405-0ec6-4ca4-b6a6-31415d032ce9', '2-272'),
	('206df04e-0c24-4938-be2a-079889e04cf5', '2-270'),
	('674a756e-8bdf-426f-b354-758f3a28b1ba', '2-271'),
	('1ea30a49-f068-42fd-b34b-ed556cc691ea', '2-262'),
	('d7064d62-6e2e-4012-8e9b-c53f71d4c4ca', '2-272'),
	('0b4fdef6-e457-43b5-98f7-41fe84d2820c', '2-273'),
	('6f01d6c8-15f7-4dd0-b023-387a6d998643', '2-275');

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
	if v_presents not in (0, 11) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 11', v_presents;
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

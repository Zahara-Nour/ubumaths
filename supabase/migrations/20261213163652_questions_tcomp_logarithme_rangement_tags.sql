-- ============================================================================
-- Lot tcomp_logarithme : nœud et tag de 15 modèle(s)
-- ============================================================================
--   76ff70eb « Cours : le logarithme népérien, réciproque de l'exponentielle » (N1-cours-carte-definition-de-ln.json) → TCOMP-224, sur « Fonctions > Logarithmes > réciproque de l'exponentielle »
--   a9e704c1 « Méthode : plus petit n tel que qⁿ passe un seuil (étapes) » (N10-methode-seuil-avec-ln.json) → TCOMP-239, sur « Suites > Modèles d'évolution > seuil »
--   4f1e938f « Problème : seuil d'une évolution à taux fixe (ln) » (N11-probleme-seuil-evolution-a-taux-fixe.json) → TCOMP-239, sur « Suites > Modèles d'évolution > seuil »
--   029e053c « Cours : dérivée de ln et de ln u (carte) » (N12-cours-carte-derivee-de-ln.json) → TCOMP-227, sur « Fonctions > Logarithmes > dérivée »
--   00290647 « Méthode : quelle formule pour dériver cette fonction avec ln ? » (N13-methode-quelle-formule-de-derivation-ln.json) → TCOMP-342, sur « Fonctions > Dérivation > fonctions composées »
--   447167a7 « Méthode : étudier les variations d'une fonction avec ln (étapes) » (N14-methode-variations-avec-ln.json) → TCOMP-227, sur « Fonctions > Logarithmes > dérivée »
--   58845f60 « Problème : optimiser une fonction avec ln » (N15-probleme-optimiser-avec-ln.json) → TCOMP-227, sur « Fonctions > Logarithmes > dérivée »
--   ff945873 « Cours : définition du logarithme népérien (choix) » (N2-cours-definition-de-ln.json) → TCOMP-224, sur « Fonctions > Logarithmes > réciproque de l'exponentielle »
--   b9d07c7b « Cours : la courbe de la fonction ln » (N3-cours-carte-courbe-de-ln.json) → TCOMP-225, sur « Fonctions > Logarithmes > courbe »
--   0631932e « Cours : les limites de la fonction ln » (N4-cours-carte-limites-de-ln.json) → TCOMP-338, sur « Fonctions > Limites de fonctions > limites usuelles »
--   353b4748 « Cours : propriétés algébriques du logarithme (carte) » (N5-cours-carte-proprietes-de-ln.json) → TCOMP-226, sur « Fonctions > Logarithmes > propriétés algébriques »
--   d895cd63 « Méthode : quelle propriété du logarithme utiliser ? » (N6-methode-quelle-propriete-de-ln.json) → TCOMP-236, sur « Fonctions > Logarithmes > propriétés algébriques »
--   6db86c85 « Méthode : résoudre une équation avec ln ou exp (étapes) » (N7-methode-resoudre-une-equation-avec-ln.json) → TCOMP-238, sur « Fonctions > Logarithmes > équations et inéquations »
--   80c48f6c « Méthode : inéquation avec ln ou exp, le sens change-t-il ? » (N8-methode-inequation-ln-ou-exp.json) → TCOMP-345, sur « Fonctions > Logarithmes > équations et inéquations »
--   28359b03 « Problème : durée avant de passer un seuil (exp et ln) » (N9-probleme-duree-avant-un-seuil.json) → TCOMP-345, sur « Fonctions > Logarithmes > équations et inéquations »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-series-logarithme. État relevé en prod le 2026-12-13.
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
--   from (values ('00290647-b4f3-4b3a-a3d4-bb99744e8e4f'::uuid), ('029e053c-5304-4831-821f-c596729654cc'::uuid), ('0631932e-1b09-4116-a150-d1d3cf2e6f0c'::uuid), ('28359b03-ea54-4936-bc9f-333fa53bee45'::uuid), ('353b4748-c1a3-43a7-8578-c63a831a3f33'::uuid), ('447167a7-cb4e-4e5c-96de-cd9dde2c9c32'::uuid), ('4f1e938f-b98a-47c3-a5d8-3e7cc7484198'::uuid), ('58845f60-5fcc-453e-bdb1-d52b5dc0f7a4'::uuid), ('6db86c85-bf17-4993-a0eb-8f13a428ce2d'::uuid), ('76ff70eb-efda-4ba7-8233-16c9b3d125f7'::uuid), ('80c48f6c-2d5b-4382-991d-90ecfb213baa'::uuid), ('a9e704c1-9d00-4e2e-8b36-7407f9cf692b'::uuid), ('b9d07c7b-1e16-4e77-8772-f6e544b7dffe'::uuid), ('d895cd63-f60e-4507-93a7-4098d1c2670b'::uuid), ('ff945873-5bd3-4966-bedf-b950781ac653'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('76ff70eb-efda-4ba7-8233-16c9b3d125f7'::uuid, 'TCOMP-224'),
-- 	('a9e704c1-9d00-4e2e-8b36-7407f9cf692b'::uuid, 'TCOMP-239'),
-- 	('4f1e938f-b98a-47c3-a5d8-3e7cc7484198'::uuid, 'TCOMP-239'),
-- 	('029e053c-5304-4831-821f-c596729654cc'::uuid, 'TCOMP-227'),
-- 	('00290647-b4f3-4b3a-a3d4-bb99744e8e4f'::uuid, 'TCOMP-342'),
-- 	('447167a7-cb4e-4e5c-96de-cd9dde2c9c32'::uuid, 'TCOMP-227'),
-- 	('58845f60-5fcc-453e-bdb1-d52b5dc0f7a4'::uuid, 'TCOMP-227'),
-- 	('ff945873-5bd3-4966-bedf-b950781ac653'::uuid, 'TCOMP-224'),
-- 	('b9d07c7b-1e16-4e77-8772-f6e544b7dffe'::uuid, 'TCOMP-225'),
-- 	('0631932e-1b09-4116-a150-d1d3cf2e6f0c'::uuid, 'TCOMP-338'),
-- 	('353b4748-c1a3-43a7-8578-c63a831a3f33'::uuid, 'TCOMP-226'),
-- 	('d895cd63-f60e-4507-93a7-4098d1c2670b'::uuid, 'TCOMP-236'),
-- 	('6db86c85-bf17-4993-a0eb-8f13a428ce2d'::uuid, 'TCOMP-238'),
-- 	('80c48f6c-2d5b-4382-991d-90ecfb213baa'::uuid, 'TCOMP-345'),
-- 	('28359b03-ea54-4936-bc9f-333fa53bee45'::uuid, 'TCOMP-345')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('76ff70eb-efda-4ba7-8233-16c9b3d125f7'::uuid, 'Fonctions', 'Logarithmes', 'réciproque de l''exponentielle'::text),
-- 	('a9e704c1-9d00-4e2e-8b36-7407f9cf692b'::uuid, 'Suites', 'Modèles d''évolution', 'seuil'::text),
-- 	('4f1e938f-b98a-47c3-a5d8-3e7cc7484198'::uuid, 'Suites', 'Modèles d''évolution', 'seuil'::text),
-- 	('029e053c-5304-4831-821f-c596729654cc'::uuid, 'Fonctions', 'Logarithmes', 'dérivée'::text),
-- 	('00290647-b4f3-4b3a-a3d4-bb99744e8e4f'::uuid, 'Fonctions', 'Dérivation', 'fonctions composées'::text),
-- 	('447167a7-cb4e-4e5c-96de-cd9dde2c9c32'::uuid, 'Fonctions', 'Logarithmes', 'dérivée'::text),
-- 	('58845f60-5fcc-453e-bdb1-d52b5dc0f7a4'::uuid, 'Fonctions', 'Logarithmes', 'dérivée'::text),
-- 	('ff945873-5bd3-4966-bedf-b950781ac653'::uuid, 'Fonctions', 'Logarithmes', 'réciproque de l''exponentielle'::text),
-- 	('b9d07c7b-1e16-4e77-8772-f6e544b7dffe'::uuid, 'Fonctions', 'Logarithmes', 'courbe'::text),
-- 	('0631932e-1b09-4116-a150-d1d3cf2e6f0c'::uuid, 'Fonctions', 'Limites de fonctions', 'limites usuelles'::text),
-- 	('353b4748-c1a3-43a7-8578-c63a831a3f33'::uuid, 'Fonctions', 'Logarithmes', 'propriétés algébriques'::text),
-- 	('d895cd63-f60e-4507-93a7-4098d1c2670b'::uuid, 'Fonctions', 'Logarithmes', 'propriétés algébriques'::text),
-- 	('6db86c85-bf17-4993-a0eb-8f13a428ce2d'::uuid, 'Fonctions', 'Logarithmes', 'équations et inéquations'::text),
-- 	('80c48f6c-2d5b-4382-991d-90ecfb213baa'::uuid, 'Fonctions', 'Logarithmes', 'équations et inéquations'::text),
-- 	('28359b03-ea54-4936-bc9f-333fa53bee45'::uuid, 'Fonctions', 'Logarithmes', 'équations et inéquations'::text)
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
	('76ff70eb-efda-4ba7-8233-16c9b3d125f7', 'Fonctions', 'Logarithmes', 'réciproque de l''exponentielle'),
	('a9e704c1-9d00-4e2e-8b36-7407f9cf692b', 'Suites', 'Modèles d''évolution', 'seuil'),
	('4f1e938f-b98a-47c3-a5d8-3e7cc7484198', 'Suites', 'Modèles d''évolution', 'seuil'),
	('029e053c-5304-4831-821f-c596729654cc', 'Fonctions', 'Logarithmes', 'dérivée'),
	('00290647-b4f3-4b3a-a3d4-bb99744e8e4f', 'Fonctions', 'Dérivation', 'fonctions composées'),
	('447167a7-cb4e-4e5c-96de-cd9dde2c9c32', 'Fonctions', 'Logarithmes', 'dérivée'),
	('58845f60-5fcc-453e-bdb1-d52b5dc0f7a4', 'Fonctions', 'Logarithmes', 'dérivée'),
	('ff945873-5bd3-4966-bedf-b950781ac653', 'Fonctions', 'Logarithmes', 'réciproque de l''exponentielle'),
	('b9d07c7b-1e16-4e77-8772-f6e544b7dffe', 'Fonctions', 'Logarithmes', 'courbe'),
	('0631932e-1b09-4116-a150-d1d3cf2e6f0c', 'Fonctions', 'Limites de fonctions', 'limites usuelles'),
	('353b4748-c1a3-43a7-8578-c63a831a3f33', 'Fonctions', 'Logarithmes', 'propriétés algébriques'),
	('d895cd63-f60e-4507-93a7-4098d1c2670b', 'Fonctions', 'Logarithmes', 'propriétés algébriques'),
	('6db86c85-bf17-4993-a0eb-8f13a428ce2d', 'Fonctions', 'Logarithmes', 'équations et inéquations'),
	('80c48f6c-2d5b-4382-991d-90ecfb213baa', 'Fonctions', 'Logarithmes', 'équations et inéquations'),
	('28359b03-ea54-4936-bc9f-333fa53bee45', 'Fonctions', 'Logarithmes', 'équations et inéquations');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('76ff70eb-efda-4ba7-8233-16c9b3d125f7', 'TCOMP-224'),
	('a9e704c1-9d00-4e2e-8b36-7407f9cf692b', 'TCOMP-239'),
	('4f1e938f-b98a-47c3-a5d8-3e7cc7484198', 'TCOMP-239'),
	('029e053c-5304-4831-821f-c596729654cc', 'TCOMP-227'),
	('00290647-b4f3-4b3a-a3d4-bb99744e8e4f', 'TCOMP-342'),
	('447167a7-cb4e-4e5c-96de-cd9dde2c9c32', 'TCOMP-227'),
	('58845f60-5fcc-453e-bdb1-d52b5dc0f7a4', 'TCOMP-227'),
	('ff945873-5bd3-4966-bedf-b950781ac653', 'TCOMP-224'),
	('b9d07c7b-1e16-4e77-8772-f6e544b7dffe', 'TCOMP-225'),
	('0631932e-1b09-4116-a150-d1d3cf2e6f0c', 'TCOMP-338'),
	('353b4748-c1a3-43a7-8578-c63a831a3f33', 'TCOMP-226'),
	('d895cd63-f60e-4507-93a7-4098d1c2670b', 'TCOMP-236'),
	('6db86c85-bf17-4993-a0eb-8f13a428ce2d', 'TCOMP-238'),
	('80c48f6c-2d5b-4382-991d-90ecfb213baa', 'TCOMP-345'),
	('28359b03-ea54-4936-bc9f-333fa53bee45', 'TCOMP-345');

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
	if v_presents not in (0, 15) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 15', v_presents;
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

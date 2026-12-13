-- ============================================================================
-- Lot 3-series-thales : nœud et tag de 15 modèle(s)
-- ============================================================================
--   de54d03a « Réciproque de Thalès : des rapports égaux, mais l'ordre des points » (A1-reciproque-ordre-des-points.json) → 3-055, sur « Géométrie > Théorème de Thalès > réciproque »
--   7fc56218 « Cours : énoncer le théorème de Thalès » (C1-cours-carte-theoreme-de-thales.json) → 3-022, sur « Géométrie > Théorème de Thalès > calcul de longueurs »
--   c646fc38 « Cours : vrai ou faux sur l'égalité de Thalès » (C2-cours-vrai-faux-egalite-de-thales.json) → 3-059, sur « Géométrie > Théorème de Thalès > calcul de longueurs »
--   f1c78465 « Cours : réciproque et contraposée du théorème de Thalès » (C3-cours-carte-reciproque-et-contraposee.json) → 3-055, sur « Géométrie > Théorème de Thalès > réciproque »
--   884c6865 « Cours : vrai ou faux sur la réciproque et la contraposée de Thalès » (C4-cours-vrai-faux-reciproque.json) → 3-055, sur « Géométrie > Théorème de Thalès > réciproque »
--   d5f60197 « Méthode : choisir l'égalité de Thalès qui donne la longueur cherchée » (M1-methode-quelle-egalite-ecrire.json) → 3-060, sur « Géométrie > Théorème de Thalès > calcul de longueurs »
--   335456c8 « Méthode : la longueur AB n'est pas donnée, par quoi commencer » (M2-methode-calculer-ab-d-abord.json) → 3-060, sur « Géométrie > Théorème de Thalès > calcul de longueurs »
--   064cabef « Méthode : calculer une longueur avec Thalès, étape par étape » (M3-methode-ranger-calcul-de-mn.json) → 3-060, sur « Géométrie > Théorème de Thalès > calcul de longueurs »
--   f338e6ed « Méthode : ce qu'il faut savoir avant d'écrire l'égalité de Thalès » (M4-methode-hypotheses-de-thales.json) → 3-022, sur « Géométrie > Théorème de Thalès > calcul de longueurs »
--   7a05fbcd « Méthode : théorème, réciproque ou contraposée de Thalès » (M5-methode-quelle-propriete-de-thales.json) → 3-055, sur « Géométrie > Théorème de Thalès > réciproque »
--   4bcfff83 « Méthode : prouver que deux droites sont parallèles avec Thalès, étape par étape » (M6-methode-ranger-prouver-parallelisme.json) → 3-055, sur « Géométrie > Théorème de Thalès > réciproque »
--   9b3a18a0 « Méthode : comparer deux rapports de longueurs » (M7-methode-comparer-deux-rapports.json) → 3-055, sur « Géométrie > Théorème de Thalès > réciproque »
--   871db90b « Problème : mesurer une hauteur grâce à son ombre » (P1-probleme-hauteur-par-l-ombre.json) → 3-060, sur « Géométrie > Théorème de Thalès > calcul de longueurs »
--   11cadd9d « Problème : mesurer la largeur d'une rivière avec Thalès » (P2-probleme-largeur-d-une-riviere.json) → 3-060, sur « Géométrie > Théorème de Thalès > calcul de longueurs »
--   3482fda5 « Problème : une barre parallèle, charpente et toboggan » (P3-probleme-charpente-et-toboggan.json) → 3-060, sur « Géométrie > Théorème de Thalès > calcul de longueurs »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3-series-thales. État relevé en prod le 2026-12-13.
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
--   from (values ('064cabef-b554-4992-8135-626c3e28c7d5'::uuid), ('11cadd9d-1b9c-4c0e-8cdd-e68c2be8d391'::uuid), ('335456c8-d26a-4a8f-95d2-4a5ffd02948e'::uuid), ('3482fda5-630f-4619-80fd-4afe49ee1e6f'::uuid), ('4bcfff83-b697-4415-a6a3-e661a1284ea4'::uuid), ('7a05fbcd-939e-45c0-9d0f-0511111c1b2d'::uuid), ('7fc56218-eb1a-4382-9053-370a7b51d682'::uuid), ('871db90b-e977-4182-b5e7-f6bba700eecb'::uuid), ('884c6865-89d7-47e7-9fe5-cd137aab37d3'::uuid), ('9b3a18a0-9679-48a2-8c96-6e013d57d283'::uuid), ('c646fc38-e800-43ae-8608-55a10e0edd05'::uuid), ('d5f60197-89cd-4f6e-be12-3a2888f477eb'::uuid), ('de54d03a-64d3-49a7-b311-f484976bb408'::uuid), ('f1c78465-bece-44c1-8957-25e665328d25'::uuid), ('f338e6ed-c7e4-4e66-a252-fb8e5aa11f80'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('de54d03a-64d3-49a7-b311-f484976bb408'::uuid, '3-055'),
-- 	('7fc56218-eb1a-4382-9053-370a7b51d682'::uuid, '3-022'),
-- 	('c646fc38-e800-43ae-8608-55a10e0edd05'::uuid, '3-059'),
-- 	('f1c78465-bece-44c1-8957-25e665328d25'::uuid, '3-055'),
-- 	('884c6865-89d7-47e7-9fe5-cd137aab37d3'::uuid, '3-055'),
-- 	('d5f60197-89cd-4f6e-be12-3a2888f477eb'::uuid, '3-060'),
-- 	('335456c8-d26a-4a8f-95d2-4a5ffd02948e'::uuid, '3-060'),
-- 	('064cabef-b554-4992-8135-626c3e28c7d5'::uuid, '3-060'),
-- 	('f338e6ed-c7e4-4e66-a252-fb8e5aa11f80'::uuid, '3-022'),
-- 	('7a05fbcd-939e-45c0-9d0f-0511111c1b2d'::uuid, '3-055'),
-- 	('4bcfff83-b697-4415-a6a3-e661a1284ea4'::uuid, '3-055'),
-- 	('9b3a18a0-9679-48a2-8c96-6e013d57d283'::uuid, '3-055'),
-- 	('871db90b-e977-4182-b5e7-f6bba700eecb'::uuid, '3-060'),
-- 	('11cadd9d-1b9c-4c0e-8cdd-e68c2be8d391'::uuid, '3-060'),
-- 	('3482fda5-630f-4619-80fd-4afe49ee1e6f'::uuid, '3-060')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('de54d03a-64d3-49a7-b311-f484976bb408'::uuid, 'Géométrie', 'Théorème de Thalès', 'réciproque'::text),
-- 	('7fc56218-eb1a-4382-9053-370a7b51d682'::uuid, 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'::text),
-- 	('c646fc38-e800-43ae-8608-55a10e0edd05'::uuid, 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'::text),
-- 	('f1c78465-bece-44c1-8957-25e665328d25'::uuid, 'Géométrie', 'Théorème de Thalès', 'réciproque'::text),
-- 	('884c6865-89d7-47e7-9fe5-cd137aab37d3'::uuid, 'Géométrie', 'Théorème de Thalès', 'réciproque'::text),
-- 	('d5f60197-89cd-4f6e-be12-3a2888f477eb'::uuid, 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'::text),
-- 	('335456c8-d26a-4a8f-95d2-4a5ffd02948e'::uuid, 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'::text),
-- 	('064cabef-b554-4992-8135-626c3e28c7d5'::uuid, 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'::text),
-- 	('f338e6ed-c7e4-4e66-a252-fb8e5aa11f80'::uuid, 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'::text),
-- 	('7a05fbcd-939e-45c0-9d0f-0511111c1b2d'::uuid, 'Géométrie', 'Théorème de Thalès', 'réciproque'::text),
-- 	('4bcfff83-b697-4415-a6a3-e661a1284ea4'::uuid, 'Géométrie', 'Théorème de Thalès', 'réciproque'::text),
-- 	('9b3a18a0-9679-48a2-8c96-6e013d57d283'::uuid, 'Géométrie', 'Théorème de Thalès', 'réciproque'::text),
-- 	('871db90b-e977-4182-b5e7-f6bba700eecb'::uuid, 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'::text),
-- 	('11cadd9d-1b9c-4c0e-8cdd-e68c2be8d391'::uuid, 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'::text),
-- 	('3482fda5-630f-4619-80fd-4afe49ee1e6f'::uuid, 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'::text)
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
	('de54d03a-64d3-49a7-b311-f484976bb408', 'Géométrie', 'Théorème de Thalès', 'réciproque'),
	('7fc56218-eb1a-4382-9053-370a7b51d682', 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'),
	('c646fc38-e800-43ae-8608-55a10e0edd05', 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'),
	('f1c78465-bece-44c1-8957-25e665328d25', 'Géométrie', 'Théorème de Thalès', 'réciproque'),
	('884c6865-89d7-47e7-9fe5-cd137aab37d3', 'Géométrie', 'Théorème de Thalès', 'réciproque'),
	('d5f60197-89cd-4f6e-be12-3a2888f477eb', 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'),
	('335456c8-d26a-4a8f-95d2-4a5ffd02948e', 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'),
	('064cabef-b554-4992-8135-626c3e28c7d5', 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'),
	('f338e6ed-c7e4-4e66-a252-fb8e5aa11f80', 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'),
	('7a05fbcd-939e-45c0-9d0f-0511111c1b2d', 'Géométrie', 'Théorème de Thalès', 'réciproque'),
	('4bcfff83-b697-4415-a6a3-e661a1284ea4', 'Géométrie', 'Théorème de Thalès', 'réciproque'),
	('9b3a18a0-9679-48a2-8c96-6e013d57d283', 'Géométrie', 'Théorème de Thalès', 'réciproque'),
	('871db90b-e977-4182-b5e7-f6bba700eecb', 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'),
	('11cadd9d-1b9c-4c0e-8cdd-e68c2be8d391', 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs'),
	('3482fda5-630f-4619-80fd-4afe49ee1e6f', 'Géométrie', 'Théorème de Thalès', 'calcul de longueurs');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('de54d03a-64d3-49a7-b311-f484976bb408', '3-055'),
	('7fc56218-eb1a-4382-9053-370a7b51d682', '3-022'),
	('c646fc38-e800-43ae-8608-55a10e0edd05', '3-059'),
	('f1c78465-bece-44c1-8957-25e665328d25', '3-055'),
	('884c6865-89d7-47e7-9fe5-cd137aab37d3', '3-055'),
	('d5f60197-89cd-4f6e-be12-3a2888f477eb', '3-060'),
	('335456c8-d26a-4a8f-95d2-4a5ffd02948e', '3-060'),
	('064cabef-b554-4992-8135-626c3e28c7d5', '3-060'),
	('f338e6ed-c7e4-4e66-a252-fb8e5aa11f80', '3-022'),
	('7a05fbcd-939e-45c0-9d0f-0511111c1b2d', '3-055'),
	('4bcfff83-b697-4415-a6a3-e661a1284ea4', '3-055'),
	('9b3a18a0-9679-48a2-8c96-6e013d57d283', '3-055'),
	('871db90b-e977-4182-b5e7-f6bba700eecb', '3-060'),
	('11cadd9d-1b9c-4c0e-8cdd-e68c2be8d391', '3-060'),
	('3482fda5-630f-4619-80fd-4afe49ee1e6f', '3-060');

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

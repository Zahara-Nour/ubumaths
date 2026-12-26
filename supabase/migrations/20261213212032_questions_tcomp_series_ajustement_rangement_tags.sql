-- ============================================================================
-- Lot tcomp-series-ajustement : nœud et tag de 20 modèle(s)
-- ============================================================================
--   f00a198a « Cours : le nuage de points d'une série à deux variables (carte) » (N1-cours-carte-nuage-de-points.json) → TCOMP-319, sur « Statistiques > Statistique à deux variables > nuage de points »
--   583d6552 « Cours : interpoler et extrapoler avec un ajustement (carte) » (N10-cours-carte-interpoler-extrapoler.json) → TCOMP-324, sur « Statistiques > Statistique à deux variables > ajustement affine »
--   387e71e4 « Méthode : quelle démarche pour estimer avec un ajustement ? » (N11-methode-quelle-demarche-pour-estimer.json) → TCOMP-328, sur « Statistiques > Statistique à deux variables > ajustement affine »
--   ffabe2ce « Problème : extrapoler avec un ajustement affine » (N12-probleme-extrapoler-avec-un-ajustement.json) → TCOMP-328, sur « Statistiques > Statistique à deux variables > ajustement affine »
--   3188ca53 « Cours : ajustement par changement de variable z = ln y (carte) » (N13-cours-carte-changement-de-variable.json) → TCOMP-323, sur « Statistiques > Statistique à deux variables > changement de variable »
--   3f34d4f1 « Cours : changement de variable z = ln y (choix) » (N14-cours-changement-de-variable.json) → TCOMP-323, sur « Statistiques > Statistique à deux variables > changement de variable »
--   5f6f1bb6 « Méthode : ajustement exponentiel par z = ln y (étapes) » (N15-methode-ajustement-exponentiel.json) → TCOMP-323, sur « Statistiques > Statistique à deux variables > changement de variable »
--   86acff60 « Problème : ajustement exponentiel en contexte (z = ln y) » (N16-probleme-ajustement-exponentiel.json) → TCOMP-323, sur « Statistiques > Statistique à deux variables > changement de variable »
--   01ec82c7 « Cours : les déciles D₁ et D₉ (carte) » (N17-cours-carte-deciles.json) → TCOMP-202, sur « Statistiques > Indicateurs > déciles et rapport interdécile »
--   b7c8fddc « Méthode : trouver un décile (étapes) » (N18-methode-trouver-un-decile.json) → TCOMP-202, sur « Statistiques > Indicateurs > déciles et rapport interdécile »
--   aec74820 « Cours : le rapport interdécile (carte) » (N19-cours-carte-rapport-interdecile.json) → TCOMP-331, sur « Statistiques > Indicateurs > déciles et rapport interdécile »
--   49d6cb57 « Cours : le point moyen d'un nuage (carte) » (N2-cours-carte-point-moyen.json) → TCOMP-320, sur « Statistiques > Statistique à deux variables > point moyen »
--   36c4ab7e « Problème : comparer deux répartitions par le rapport interdécile » (N20-probleme-comparer-deux-repartitions.json) → TCOMP-331, sur « Statistiques > Indicateurs > déciles et rapport interdécile »
--   a625b2ba « Cours : point moyen d'un nuage (choix) » (N3-cours-point-moyen.json) → TCOMP-320, sur « Statistiques > Statistique à deux variables > point moyen »
--   c47843f3 « Cours : le coefficient de corrélation (carte) » (N4-cours-carte-coefficient-de-correlation.json) → TCOMP-322, sur « Statistiques > Statistique à deux variables > coefficient de corrélation »
--   a7bd6deb « Cours : coefficient de corrélation (choix) » (N5-cours-coefficient-de-correlation.json) → TCOMP-322, sur « Statistiques > Statistique à deux variables > coefficient de corrélation »
--   c8ab29ff « Problème : corrélation ou causalité ? » (N6-probleme-correlation-et-causalite.json) → TCOMP-322, sur « Statistiques > Statistique à deux variables > coefficient de corrélation »
--   72224c16 « Cours : la droite des moindres carrés (carte) » (N7-cours-carte-droite-des-moindres-carres.json) → TCOMP-321, sur « Statistiques > Statistique à deux variables > ajustement affine »
--   48e2e682 « Cours : la droite des moindres carrés (choix) » (N8-cours-moindres-carres.json) → TCOMP-321, sur « Statistiques > Statistique à deux variables > ajustement affine »
--   726c15b3 « Méthode : trouver la droite des moindres carrés (étapes) » (N9-methode-droite-des-moindres-carres.json) → TCOMP-327, sur « Statistiques > Statistique à deux variables > ajustement affine »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-series-ajustement. État relevé en prod le 2026-12-13.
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
--   from (values ('01ec82c7-381b-4108-b77d-6dd48d181f18'::uuid), ('3188ca53-9909-491f-8b3e-f31fc181027c'::uuid), ('36c4ab7e-c775-43dc-b07a-c79a56e12752'::uuid), ('387e71e4-7207-4464-b638-94c97183cce5'::uuid), ('3f34d4f1-3046-49c0-bdf7-09d416a70a96'::uuid), ('48e2e682-3696-467b-b320-694670b8e4f0'::uuid), ('49d6cb57-9866-4a3c-8753-9b8c8b466dbb'::uuid), ('583d6552-e822-4a11-9404-646ada03c82b'::uuid), ('5f6f1bb6-c0d5-4c85-a9e0-a550b0b46e2a'::uuid), ('72224c16-7ef0-4e87-942a-173945ba34b2'::uuid), ('726c15b3-f736-4e10-87d8-abbf840266a5'::uuid), ('86acff60-b130-410f-8876-7b770a646e50'::uuid), ('a625b2ba-ddd4-4131-88d5-eddf0e875bcf'::uuid), ('a7bd6deb-5b31-44eb-8e6a-781b6af13f25'::uuid), ('aec74820-464c-4980-a585-b0b57585d02e'::uuid), ('b7c8fddc-876c-49ff-bc70-9140260f065f'::uuid), ('c47843f3-fcdd-46ba-96e6-2a83ac5c7c2f'::uuid), ('c8ab29ff-6de0-4602-a766-1e91e856d6e4'::uuid), ('f00a198a-2792-453a-90e4-ad48517c4077'::uuid), ('ffabe2ce-50b2-4e99-ac9f-f58f66cc004e'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('f00a198a-2792-453a-90e4-ad48517c4077'::uuid, 'TCOMP-319'),
-- 	('583d6552-e822-4a11-9404-646ada03c82b'::uuid, 'TCOMP-324'),
-- 	('387e71e4-7207-4464-b638-94c97183cce5'::uuid, 'TCOMP-328'),
-- 	('ffabe2ce-50b2-4e99-ac9f-f58f66cc004e'::uuid, 'TCOMP-328'),
-- 	('3188ca53-9909-491f-8b3e-f31fc181027c'::uuid, 'TCOMP-323'),
-- 	('3f34d4f1-3046-49c0-bdf7-09d416a70a96'::uuid, 'TCOMP-323'),
-- 	('5f6f1bb6-c0d5-4c85-a9e0-a550b0b46e2a'::uuid, 'TCOMP-323'),
-- 	('86acff60-b130-410f-8876-7b770a646e50'::uuid, 'TCOMP-323'),
-- 	('01ec82c7-381b-4108-b77d-6dd48d181f18'::uuid, 'TCOMP-202'),
-- 	('b7c8fddc-876c-49ff-bc70-9140260f065f'::uuid, 'TCOMP-202'),
-- 	('aec74820-464c-4980-a585-b0b57585d02e'::uuid, 'TCOMP-331'),
-- 	('49d6cb57-9866-4a3c-8753-9b8c8b466dbb'::uuid, 'TCOMP-320'),
-- 	('36c4ab7e-c775-43dc-b07a-c79a56e12752'::uuid, 'TCOMP-331'),
-- 	('a625b2ba-ddd4-4131-88d5-eddf0e875bcf'::uuid, 'TCOMP-320'),
-- 	('c47843f3-fcdd-46ba-96e6-2a83ac5c7c2f'::uuid, 'TCOMP-322'),
-- 	('a7bd6deb-5b31-44eb-8e6a-781b6af13f25'::uuid, 'TCOMP-322'),
-- 	('c8ab29ff-6de0-4602-a766-1e91e856d6e4'::uuid, 'TCOMP-322'),
-- 	('72224c16-7ef0-4e87-942a-173945ba34b2'::uuid, 'TCOMP-321'),
-- 	('48e2e682-3696-467b-b320-694670b8e4f0'::uuid, 'TCOMP-321'),
-- 	('726c15b3-f736-4e10-87d8-abbf840266a5'::uuid, 'TCOMP-327')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('f00a198a-2792-453a-90e4-ad48517c4077'::uuid, 'Statistiques', 'Statistique à deux variables', 'nuage de points'::text),
-- 	('583d6552-e822-4a11-9404-646ada03c82b'::uuid, 'Statistiques', 'Statistique à deux variables', 'ajustement affine'::text),
-- 	('387e71e4-7207-4464-b638-94c97183cce5'::uuid, 'Statistiques', 'Statistique à deux variables', 'ajustement affine'::text),
-- 	('ffabe2ce-50b2-4e99-ac9f-f58f66cc004e'::uuid, 'Statistiques', 'Statistique à deux variables', 'ajustement affine'::text),
-- 	('3188ca53-9909-491f-8b3e-f31fc181027c'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text),
-- 	('3f34d4f1-3046-49c0-bdf7-09d416a70a96'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text),
-- 	('5f6f1bb6-c0d5-4c85-a9e0-a550b0b46e2a'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text),
-- 	('86acff60-b130-410f-8876-7b770a646e50'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text),
-- 	('01ec82c7-381b-4108-b77d-6dd48d181f18'::uuid, 'Statistiques', 'Indicateurs', 'déciles et rapport interdécile'::text),
-- 	('b7c8fddc-876c-49ff-bc70-9140260f065f'::uuid, 'Statistiques', 'Indicateurs', 'déciles et rapport interdécile'::text),
-- 	('aec74820-464c-4980-a585-b0b57585d02e'::uuid, 'Statistiques', 'Indicateurs', 'déciles et rapport interdécile'::text),
-- 	('49d6cb57-9866-4a3c-8753-9b8c8b466dbb'::uuid, 'Statistiques', 'Statistique à deux variables', 'point moyen'::text),
-- 	('36c4ab7e-c775-43dc-b07a-c79a56e12752'::uuid, 'Statistiques', 'Indicateurs', 'déciles et rapport interdécile'::text),
-- 	('a625b2ba-ddd4-4131-88d5-eddf0e875bcf'::uuid, 'Statistiques', 'Statistique à deux variables', 'point moyen'::text),
-- 	('c47843f3-fcdd-46ba-96e6-2a83ac5c7c2f'::uuid, 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'::text),
-- 	('a7bd6deb-5b31-44eb-8e6a-781b6af13f25'::uuid, 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'::text),
-- 	('c8ab29ff-6de0-4602-a766-1e91e856d6e4'::uuid, 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'::text),
-- 	('72224c16-7ef0-4e87-942a-173945ba34b2'::uuid, 'Statistiques', 'Statistique à deux variables', 'ajustement affine'::text),
-- 	('48e2e682-3696-467b-b320-694670b8e4f0'::uuid, 'Statistiques', 'Statistique à deux variables', 'ajustement affine'::text),
-- 	('726c15b3-f736-4e10-87d8-abbf840266a5'::uuid, 'Statistiques', 'Statistique à deux variables', 'ajustement affine'::text)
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
	('f00a198a-2792-453a-90e4-ad48517c4077', 'Statistiques', 'Statistique à deux variables', 'nuage de points'),
	('583d6552-e822-4a11-9404-646ada03c82b', 'Statistiques', 'Statistique à deux variables', 'ajustement affine'),
	('387e71e4-7207-4464-b638-94c97183cce5', 'Statistiques', 'Statistique à deux variables', 'ajustement affine'),
	('ffabe2ce-50b2-4e99-ac9f-f58f66cc004e', 'Statistiques', 'Statistique à deux variables', 'ajustement affine'),
	('3188ca53-9909-491f-8b3e-f31fc181027c', 'Statistiques', 'Statistique à deux variables', 'changement de variable'),
	('3f34d4f1-3046-49c0-bdf7-09d416a70a96', 'Statistiques', 'Statistique à deux variables', 'changement de variable'),
	('5f6f1bb6-c0d5-4c85-a9e0-a550b0b46e2a', 'Statistiques', 'Statistique à deux variables', 'changement de variable'),
	('86acff60-b130-410f-8876-7b770a646e50', 'Statistiques', 'Statistique à deux variables', 'changement de variable'),
	('01ec82c7-381b-4108-b77d-6dd48d181f18', 'Statistiques', 'Indicateurs', 'déciles et rapport interdécile'),
	('b7c8fddc-876c-49ff-bc70-9140260f065f', 'Statistiques', 'Indicateurs', 'déciles et rapport interdécile'),
	('aec74820-464c-4980-a585-b0b57585d02e', 'Statistiques', 'Indicateurs', 'déciles et rapport interdécile'),
	('49d6cb57-9866-4a3c-8753-9b8c8b466dbb', 'Statistiques', 'Statistique à deux variables', 'point moyen'),
	('36c4ab7e-c775-43dc-b07a-c79a56e12752', 'Statistiques', 'Indicateurs', 'déciles et rapport interdécile'),
	('a625b2ba-ddd4-4131-88d5-eddf0e875bcf', 'Statistiques', 'Statistique à deux variables', 'point moyen'),
	('c47843f3-fcdd-46ba-96e6-2a83ac5c7c2f', 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'),
	('a7bd6deb-5b31-44eb-8e6a-781b6af13f25', 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'),
	('c8ab29ff-6de0-4602-a766-1e91e856d6e4', 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'),
	('72224c16-7ef0-4e87-942a-173945ba34b2', 'Statistiques', 'Statistique à deux variables', 'ajustement affine'),
	('48e2e682-3696-467b-b320-694670b8e4f0', 'Statistiques', 'Statistique à deux variables', 'ajustement affine'),
	('726c15b3-f736-4e10-87d8-abbf840266a5', 'Statistiques', 'Statistique à deux variables', 'ajustement affine');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('f00a198a-2792-453a-90e4-ad48517c4077', 'TCOMP-319'),
	('583d6552-e822-4a11-9404-646ada03c82b', 'TCOMP-324'),
	('387e71e4-7207-4464-b638-94c97183cce5', 'TCOMP-328'),
	('ffabe2ce-50b2-4e99-ac9f-f58f66cc004e', 'TCOMP-328'),
	('3188ca53-9909-491f-8b3e-f31fc181027c', 'TCOMP-323'),
	('3f34d4f1-3046-49c0-bdf7-09d416a70a96', 'TCOMP-323'),
	('5f6f1bb6-c0d5-4c85-a9e0-a550b0b46e2a', 'TCOMP-323'),
	('86acff60-b130-410f-8876-7b770a646e50', 'TCOMP-323'),
	('01ec82c7-381b-4108-b77d-6dd48d181f18', 'TCOMP-202'),
	('b7c8fddc-876c-49ff-bc70-9140260f065f', 'TCOMP-202'),
	('aec74820-464c-4980-a585-b0b57585d02e', 'TCOMP-331'),
	('49d6cb57-9866-4a3c-8753-9b8c8b466dbb', 'TCOMP-320'),
	('36c4ab7e-c775-43dc-b07a-c79a56e12752', 'TCOMP-331'),
	('a625b2ba-ddd4-4131-88d5-eddf0e875bcf', 'TCOMP-320'),
	('c47843f3-fcdd-46ba-96e6-2a83ac5c7c2f', 'TCOMP-322'),
	('a7bd6deb-5b31-44eb-8e6a-781b6af13f25', 'TCOMP-322'),
	('c8ab29ff-6de0-4602-a766-1e91e856d6e4', 'TCOMP-322'),
	('72224c16-7ef0-4e87-942a-173945ba34b2', 'TCOMP-321'),
	('48e2e682-3696-467b-b320-694670b8e4f0', 'TCOMP-321'),
	('726c15b3-f736-4e10-87d8-abbf840266a5', 'TCOMP-327');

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
	if v_presents not in (0, 20) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 20', v_presents;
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

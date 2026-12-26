-- ============================================================================
-- Lot 6e-series-symetrie : nœud et tag de 20 modèle(s)
-- ============================================================================
--   2f8cec2b « Cours : la médiatrice d'un segment » (C1-cours-carte-mediatrice.json) → 6-165, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   672ea377 « Cours : vrai ou faux sur la médiatrice d'un segment » (C2-cours-vrai-faux-mediatrice.json) → 6-165, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   cd7ce400 « Cours : la propriété de la médiatrice » (C3-cours-carte-propriete-mediatrice.json) → 6-166, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   cfe8b716 « Cours : vrai ou faux sur la propriété de la médiatrice » (C4-cours-vrai-faux-propriete-mediatrice.json) → 6-166, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   d5e7c9f6 « Cours : le symétrique d'un point par rapport à une droite » (C5-cours-carte-symetrique-point.json) → 6-179, sur « Géométrie > Symétrie axiale »
--   4855cf55 « Cours : vrai ou faux sur le symétrique d'un point » (C6-cours-vrai-faux-symetrique-point.json) → 6-179, sur « Géométrie > Symétrie axiale »
--   ec5f54a1 « Cours : ce que conserve la symétrie axiale » (C7-cours-carte-symetrie-conserve.json) → 6-180, sur « Géométrie > Symétrie axiale »
--   43af3427 « Cours : vrai ou faux sur la symétrie axiale » (C8-cours-vrai-faux-symetrie.json) → 6-180, sur « Géométrie > Symétrie axiale »
--   2d4b2b5a « Méthode : ce qu'il faut vérifier pour reconnaître la médiatrice » (M1-methode-reconnaitre-mediatrice.json) → 6-165, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   f8d03d51 « Méthode : construire le symétrique d'un cercle » (M10-methode-symetrique-cercle.json) → 6-180, sur « Géométrie > Symétrie axiale »
--   a12524c2 « Méthode : une longueur ou un angle par symétrie » (M11-methode-mesure-par-symetrie.json) → 6-180, sur « Géométrie > Symétrie axiale »
--   593eb878 « Méthode : les étapes pour construire la médiatrice au compas » (M2-methode-etapes-mediatrice-compas.json) → 6-166, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   00d5044f « Méthode : les étapes pour construire la médiatrice à la règle et à l'équerre » (M3-methode-etapes-mediatrice-regle-equerre.json) → 6-165, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   157acf82 « Méthode : pourquoi le compas donne la médiatrice » (M4-methode-pourquoi-compas-mediatrice.json) → 6-166, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   14cadd8e « Méthode : savoir si un point est sur la médiatrice » (M5-methode-point-sur-mediatrice.json) → 6-166, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   19fb5c7b « Méthode : trouver une distance avec la médiatrice » (M6-methode-distance-par-mediatrice.json) → 6-166, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   978b0ffe « Méthode : les étapes pour construire le symétrique d'un point » (M7-methode-etapes-symetrique-point.json) → 6-179, sur « Géométrie > Symétrie axiale »
--   cbe9702a « Méthode : placer un symétrique sur quadrillage » (M8-methode-symetrique-quadrillage.json) → 6-179, sur « Géométrie > Symétrie axiale »
--   48dea61e « Méthode : construire le symétrique d'un triangle » (M9-methode-symetrique-triangle.json) → 6-180, sur « Géométrie > Symétrie axiale »
--   d0a3c5af « Problème : le trésor, la médiatrice et le cercle » (P1-probleme-tresor-mediatrice-cercle.json) → 6-167, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/6e-series-symetrie. État relevé en prod le 2026-12-14.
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
--   from (values ('00d5044f-bed7-420e-bc7a-cda1dda85ba5'::uuid), ('14cadd8e-d1fa-4f4d-aecd-69ef79af7b46'::uuid), ('157acf82-eb59-4d03-8af4-1082f39f79cd'::uuid), ('19fb5c7b-1966-4014-8670-789dded382b5'::uuid), ('2d4b2b5a-3429-4975-9461-2d8315e56d93'::uuid), ('2f8cec2b-3a21-4938-a534-cae6b6314ef6'::uuid), ('43af3427-81b4-4d35-b173-66f602064d4c'::uuid), ('4855cf55-aba0-4351-8444-d6d39e13f4d6'::uuid), ('48dea61e-51fb-42e2-aa18-29aeec5b8c46'::uuid), ('593eb878-26e9-42f8-95ab-bcacc1258e93'::uuid), ('672ea377-97ba-4d75-9821-97654b524b96'::uuid), ('978b0ffe-cdcf-437f-af6d-9d433a5a6e91'::uuid), ('a12524c2-1317-48a3-aea3-4d99152da793'::uuid), ('cbe9702a-ffb5-4582-8f14-846914d53a87'::uuid), ('cd7ce400-9342-4e43-9858-6ba97cbf40b4'::uuid), ('cfe8b716-99eb-4b94-860d-1632fff6e875'::uuid), ('d0a3c5af-39b8-44e6-b563-e2dfb3dd0ec5'::uuid), ('d5e7c9f6-c28e-4a23-9d91-927a1a8a5a27'::uuid), ('ec5f54a1-4fcb-440d-846c-18a41f2490fe'::uuid), ('f8d03d51-0ffe-4407-bcf8-531e8b70667c'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('2f8cec2b-3a21-4938-a534-cae6b6314ef6'::uuid, '6-165'),
-- 	('672ea377-97ba-4d75-9821-97654b524b96'::uuid, '6-165'),
-- 	('cd7ce400-9342-4e43-9858-6ba97cbf40b4'::uuid, '6-166'),
-- 	('cfe8b716-99eb-4b94-860d-1632fff6e875'::uuid, '6-166'),
-- 	('d5e7c9f6-c28e-4a23-9d91-927a1a8a5a27'::uuid, '6-179'),
-- 	('4855cf55-aba0-4351-8444-d6d39e13f4d6'::uuid, '6-179'),
-- 	('ec5f54a1-4fcb-440d-846c-18a41f2490fe'::uuid, '6-180'),
-- 	('43af3427-81b4-4d35-b173-66f602064d4c'::uuid, '6-180'),
-- 	('2d4b2b5a-3429-4975-9461-2d8315e56d93'::uuid, '6-165'),
-- 	('f8d03d51-0ffe-4407-bcf8-531e8b70667c'::uuid, '6-180'),
-- 	('a12524c2-1317-48a3-aea3-4d99152da793'::uuid, '6-180'),
-- 	('593eb878-26e9-42f8-95ab-bcacc1258e93'::uuid, '6-166'),
-- 	('00d5044f-bed7-420e-bc7a-cda1dda85ba5'::uuid, '6-165'),
-- 	('157acf82-eb59-4d03-8af4-1082f39f79cd'::uuid, '6-166'),
-- 	('14cadd8e-d1fa-4f4d-aecd-69ef79af7b46'::uuid, '6-166'),
-- 	('19fb5c7b-1966-4014-8670-789dded382b5'::uuid, '6-166'),
-- 	('978b0ffe-cdcf-437f-af6d-9d433a5a6e91'::uuid, '6-179'),
-- 	('cbe9702a-ffb5-4582-8f14-846914d53a87'::uuid, '6-179'),
-- 	('48dea61e-51fb-42e2-aa18-29aeec5b8c46'::uuid, '6-180'),
-- 	('d0a3c5af-39b8-44e6-b563-e2dfb3dd0ec5'::uuid, '6-167')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('2f8cec2b-3a21-4938-a534-cae6b6314ef6'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('672ea377-97ba-4d75-9821-97654b524b96'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('cd7ce400-9342-4e43-9858-6ba97cbf40b4'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('cfe8b716-99eb-4b94-860d-1632fff6e875'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('d5e7c9f6-c28e-4a23-9d91-927a1a8a5a27'::uuid, 'Géométrie', 'Symétrie axiale', null::text),
-- 	('4855cf55-aba0-4351-8444-d6d39e13f4d6'::uuid, 'Géométrie', 'Symétrie axiale', null::text),
-- 	('ec5f54a1-4fcb-440d-846c-18a41f2490fe'::uuid, 'Géométrie', 'Symétrie axiale', null::text),
-- 	('43af3427-81b4-4d35-b173-66f602064d4c'::uuid, 'Géométrie', 'Symétrie axiale', null::text),
-- 	('2d4b2b5a-3429-4975-9461-2d8315e56d93'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('f8d03d51-0ffe-4407-bcf8-531e8b70667c'::uuid, 'Géométrie', 'Symétrie axiale', null::text),
-- 	('a12524c2-1317-48a3-aea3-4d99152da793'::uuid, 'Géométrie', 'Symétrie axiale', null::text),
-- 	('593eb878-26e9-42f8-95ab-bcacc1258e93'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('00d5044f-bed7-420e-bc7a-cda1dda85ba5'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('157acf82-eb59-4d03-8af4-1082f39f79cd'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('14cadd8e-d1fa-4f4d-aecd-69ef79af7b46'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('19fb5c7b-1966-4014-8670-789dded382b5'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('978b0ffe-cdcf-437f-af6d-9d433a5a6e91'::uuid, 'Géométrie', 'Symétrie axiale', null::text),
-- 	('cbe9702a-ffb5-4582-8f14-846914d53a87'::uuid, 'Géométrie', 'Symétrie axiale', null::text),
-- 	('48dea61e-51fb-42e2-aa18-29aeec5b8c46'::uuid, 'Géométrie', 'Symétrie axiale', null::text),
-- 	('d0a3c5af-39b8-44e6-b563-e2dfb3dd0ec5'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text)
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
	('2f8cec2b-3a21-4938-a534-cae6b6314ef6', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('672ea377-97ba-4d75-9821-97654b524b96', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('cd7ce400-9342-4e43-9858-6ba97cbf40b4', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('cfe8b716-99eb-4b94-860d-1632fff6e875', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('d5e7c9f6-c28e-4a23-9d91-927a1a8a5a27', 'Géométrie', 'Symétrie axiale', null),
	('4855cf55-aba0-4351-8444-d6d39e13f4d6', 'Géométrie', 'Symétrie axiale', null),
	('ec5f54a1-4fcb-440d-846c-18a41f2490fe', 'Géométrie', 'Symétrie axiale', null),
	('43af3427-81b4-4d35-b173-66f602064d4c', 'Géométrie', 'Symétrie axiale', null),
	('2d4b2b5a-3429-4975-9461-2d8315e56d93', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('f8d03d51-0ffe-4407-bcf8-531e8b70667c', 'Géométrie', 'Symétrie axiale', null),
	('a12524c2-1317-48a3-aea3-4d99152da793', 'Géométrie', 'Symétrie axiale', null),
	('593eb878-26e9-42f8-95ab-bcacc1258e93', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('00d5044f-bed7-420e-bc7a-cda1dda85ba5', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('157acf82-eb59-4d03-8af4-1082f39f79cd', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('14cadd8e-d1fa-4f4d-aecd-69ef79af7b46', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('19fb5c7b-1966-4014-8670-789dded382b5', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('978b0ffe-cdcf-437f-af6d-9d433a5a6e91', 'Géométrie', 'Symétrie axiale', null),
	('cbe9702a-ffb5-4582-8f14-846914d53a87', 'Géométrie', 'Symétrie axiale', null),
	('48dea61e-51fb-42e2-aa18-29aeec5b8c46', 'Géométrie', 'Symétrie axiale', null),
	('d0a3c5af-39b8-44e6-b563-e2dfb3dd0ec5', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('2f8cec2b-3a21-4938-a534-cae6b6314ef6', '6-165'),
	('672ea377-97ba-4d75-9821-97654b524b96', '6-165'),
	('cd7ce400-9342-4e43-9858-6ba97cbf40b4', '6-166'),
	('cfe8b716-99eb-4b94-860d-1632fff6e875', '6-166'),
	('d5e7c9f6-c28e-4a23-9d91-927a1a8a5a27', '6-179'),
	('4855cf55-aba0-4351-8444-d6d39e13f4d6', '6-179'),
	('ec5f54a1-4fcb-440d-846c-18a41f2490fe', '6-180'),
	('43af3427-81b4-4d35-b173-66f602064d4c', '6-180'),
	('2d4b2b5a-3429-4975-9461-2d8315e56d93', '6-165'),
	('f8d03d51-0ffe-4407-bcf8-531e8b70667c', '6-180'),
	('a12524c2-1317-48a3-aea3-4d99152da793', '6-180'),
	('593eb878-26e9-42f8-95ab-bcacc1258e93', '6-166'),
	('00d5044f-bed7-420e-bc7a-cda1dda85ba5', '6-165'),
	('157acf82-eb59-4d03-8af4-1082f39f79cd', '6-166'),
	('14cadd8e-d1fa-4f4d-aecd-69ef79af7b46', '6-166'),
	('19fb5c7b-1966-4014-8670-789dded382b5', '6-166'),
	('978b0ffe-cdcf-437f-af6d-9d433a5a6e91', '6-179'),
	('cbe9702a-ffb5-4582-8f14-846914d53a87', '6-179'),
	('48dea61e-51fb-42e2-aa18-29aeec5b8c46', '6-180'),
	('d0a3c5af-39b8-44e6-b563-e2dfb3dd0ec5', '6-167');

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

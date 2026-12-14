-- ============================================================================
-- Lot 2de_vecteurs : nœud et tag de 16 modèle(s)
-- ============================================================================
--   702c4f95 « Cours : égalité de vecteurs » (C1-cours-carte-egalite-de-vecteurs.json) → 2-287, sur « Géométrie > Vecteurs > égalité de vecteurs »
--   c02b749d « Cours : calculer avec des coordonnées, vrai ou faux » (C10-cours-vrai-faux-calculer-avec-des-coordonnees.json) → 2-293, sur « Géométrie > Vecteurs > norme »
--   1eb05c54 « Cours : distance et milieu dans un repère » (C11-cours-carte-distance-et-milieu.json) → 2-302, sur « Géométrie > Géométrie repérée > milieu et distance »
--   fde7baab « Cours : distance et milieu, vrai ou faux » (C12-cours-vrai-faux-distance-et-milieu.json) → 2-301, sur « Géométrie > Géométrie repérée > milieu et distance »
--   db376788 « Cours : déterminant et colinéarité » (C13-cours-carte-determinant-et-colinearite.json) → 2-295, sur « Géométrie > Vecteurs > colinéarité »
--   78a38d68 « Cours : déterminant et colinéarité, vrai ou faux » (C14-cours-vrai-faux-determinant.json) → 2-435, sur « Géométrie > Vecteurs > colinéarité »
--   7684d993 « Cours : égalité de vecteurs, vrai ou faux » (C2-cours-vrai-faux-egalite-de-vecteurs.json) → 2-288, sur « Géométrie > Vecteurs > égalité de vecteurs »
--   43a219d3 « Cours : somme de deux vecteurs » (C3-cours-carte-somme-de-vecteurs.json) → 2-297, sur « Géométrie > Vecteurs > somme et relation de Chasles »
--   648716fb « Cours : somme de vecteurs, vrai ou faux » (C4-cours-vrai-faux-somme-de-vecteurs.json) → 2-297, sur « Géométrie > Vecteurs > somme et relation de Chasles »
--   95117269 « Cours : produit par un réel, colinéarité » (C5-cours-carte-produit-et-colinearite.json) → 2-289, sur « Géométrie > Vecteurs > produit par un réel »
--   21d4c670 « Cours : produit par un réel et colinéarité, vrai ou faux » (C6-cours-vrai-faux-colinearite.json) → 2-290, sur « Géométrie > Vecteurs > colinéarité »
--   3d4b2216 « Cours : base orthonormée et coordonnées d'un vecteur » (C7-cours-carte-base-et-coordonnees.json) → 2-292, sur « Géométrie > Vecteurs > coordonnées »
--   a63115fc « Cours : coordonnées d'un vecteur, vrai ou faux » (C8-cours-vrai-faux-coordonnees.json) → 2-434, sur « Géométrie > Vecteurs > coordonnées »
--   f7ed03ed « Cours : calculer avec des coordonnées » (C9-cours-carte-calculer-avec-des-coordonnees.json) → 2-300, sur « Géométrie > Vecteurs > coordonnées »
--   a5663a1e « Méthode : vecteurs et coordonnées, quel calcul » (M1-methode-quel-calcul-avec-des-coordonnees.json) → 2-294, sur « Géométrie > Vecteurs > coordonnées »
--   bfc9252f « Méthode : problème de géométrie, quelle méthode » (M2-methode-quelle-methode-probleme-de-geometrie.json) → 2-493, sur « Géométrie > Vecteurs »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/2-series-vecteurs. État relevé en prod le 2026-12-14.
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
--   from (values ('1eb05c54-cece-40f8-91c8-8e8173a80abd'::uuid), ('21d4c670-9657-462e-9b3f-adc301a8fcb2'::uuid), ('3d4b2216-e140-4346-b7d6-3d5201e3177e'::uuid), ('43a219d3-841d-4fe8-8c61-28f1f5bbe00b'::uuid), ('648716fb-b95c-4e88-9937-9f0052b04b34'::uuid), ('702c4f95-1599-440d-9088-313b86f0e5e7'::uuid), ('7684d993-cc4c-4c8e-9ca1-dad4bc4233b7'::uuid), ('78a38d68-50ef-4073-a3d2-5371502a1eb5'::uuid), ('95117269-4765-4caf-ba18-e2989baaf16e'::uuid), ('a5663a1e-6da5-4800-a4cc-d6044c44016e'::uuid), ('a63115fc-0c20-49b5-af2a-903f501c545a'::uuid), ('bfc9252f-b849-4f57-ad54-b3853346845d'::uuid), ('c02b749d-7826-4d4a-8002-0fca1f6638c4'::uuid), ('db376788-e324-45bb-abd2-68f83dfaacbe'::uuid), ('f7ed03ed-55ed-4b36-9840-e0781c939434'::uuid), ('fde7baab-3004-47ce-9f0a-6f09cc23f1bf'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('702c4f95-1599-440d-9088-313b86f0e5e7'::uuid, '2-287'),
-- 	('c02b749d-7826-4d4a-8002-0fca1f6638c4'::uuid, '2-293'),
-- 	('1eb05c54-cece-40f8-91c8-8e8173a80abd'::uuid, '2-302'),
-- 	('fde7baab-3004-47ce-9f0a-6f09cc23f1bf'::uuid, '2-301'),
-- 	('db376788-e324-45bb-abd2-68f83dfaacbe'::uuid, '2-295'),
-- 	('78a38d68-50ef-4073-a3d2-5371502a1eb5'::uuid, '2-435'),
-- 	('7684d993-cc4c-4c8e-9ca1-dad4bc4233b7'::uuid, '2-288'),
-- 	('43a219d3-841d-4fe8-8c61-28f1f5bbe00b'::uuid, '2-297'),
-- 	('648716fb-b95c-4e88-9937-9f0052b04b34'::uuid, '2-297'),
-- 	('95117269-4765-4caf-ba18-e2989baaf16e'::uuid, '2-289'),
-- 	('21d4c670-9657-462e-9b3f-adc301a8fcb2'::uuid, '2-290'),
-- 	('3d4b2216-e140-4346-b7d6-3d5201e3177e'::uuid, '2-292'),
-- 	('a63115fc-0c20-49b5-af2a-903f501c545a'::uuid, '2-434'),
-- 	('f7ed03ed-55ed-4b36-9840-e0781c939434'::uuid, '2-300'),
-- 	('a5663a1e-6da5-4800-a4cc-d6044c44016e'::uuid, '2-294'),
-- 	('bfc9252f-b849-4f57-ad54-b3853346845d'::uuid, '2-493')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('702c4f95-1599-440d-9088-313b86f0e5e7'::uuid, 'Géométrie', 'Vecteurs', 'égalité de vecteurs'::text),
-- 	('c02b749d-7826-4d4a-8002-0fca1f6638c4'::uuid, 'Géométrie', 'Vecteurs', 'norme'::text),
-- 	('1eb05c54-cece-40f8-91c8-8e8173a80abd'::uuid, 'Géométrie', 'Géométrie repérée', 'milieu et distance'::text),
-- 	('fde7baab-3004-47ce-9f0a-6f09cc23f1bf'::uuid, 'Géométrie', 'Géométrie repérée', 'milieu et distance'::text),
-- 	('db376788-e324-45bb-abd2-68f83dfaacbe'::uuid, 'Géométrie', 'Vecteurs', 'colinéarité'::text),
-- 	('78a38d68-50ef-4073-a3d2-5371502a1eb5'::uuid, 'Géométrie', 'Vecteurs', 'colinéarité'::text),
-- 	('7684d993-cc4c-4c8e-9ca1-dad4bc4233b7'::uuid, 'Géométrie', 'Vecteurs', 'égalité de vecteurs'::text),
-- 	('43a219d3-841d-4fe8-8c61-28f1f5bbe00b'::uuid, 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'::text),
-- 	('648716fb-b95c-4e88-9937-9f0052b04b34'::uuid, 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'::text),
-- 	('95117269-4765-4caf-ba18-e2989baaf16e'::uuid, 'Géométrie', 'Vecteurs', 'produit par un réel'::text),
-- 	('21d4c670-9657-462e-9b3f-adc301a8fcb2'::uuid, 'Géométrie', 'Vecteurs', 'colinéarité'::text),
-- 	('3d4b2216-e140-4346-b7d6-3d5201e3177e'::uuid, 'Géométrie', 'Vecteurs', 'coordonnées'::text),
-- 	('a63115fc-0c20-49b5-af2a-903f501c545a'::uuid, 'Géométrie', 'Vecteurs', 'coordonnées'::text),
-- 	('f7ed03ed-55ed-4b36-9840-e0781c939434'::uuid, 'Géométrie', 'Vecteurs', 'coordonnées'::text),
-- 	('a5663a1e-6da5-4800-a4cc-d6044c44016e'::uuid, 'Géométrie', 'Vecteurs', 'coordonnées'::text),
-- 	('bfc9252f-b849-4f57-ad54-b3853346845d'::uuid, 'Géométrie', 'Vecteurs', null::text)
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
	('702c4f95-1599-440d-9088-313b86f0e5e7', 'Géométrie', 'Vecteurs', 'égalité de vecteurs'),
	('c02b749d-7826-4d4a-8002-0fca1f6638c4', 'Géométrie', 'Vecteurs', 'norme'),
	('1eb05c54-cece-40f8-91c8-8e8173a80abd', 'Géométrie', 'Géométrie repérée', 'milieu et distance'),
	('fde7baab-3004-47ce-9f0a-6f09cc23f1bf', 'Géométrie', 'Géométrie repérée', 'milieu et distance'),
	('db376788-e324-45bb-abd2-68f83dfaacbe', 'Géométrie', 'Vecteurs', 'colinéarité'),
	('78a38d68-50ef-4073-a3d2-5371502a1eb5', 'Géométrie', 'Vecteurs', 'colinéarité'),
	('7684d993-cc4c-4c8e-9ca1-dad4bc4233b7', 'Géométrie', 'Vecteurs', 'égalité de vecteurs'),
	('43a219d3-841d-4fe8-8c61-28f1f5bbe00b', 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'),
	('648716fb-b95c-4e88-9937-9f0052b04b34', 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'),
	('95117269-4765-4caf-ba18-e2989baaf16e', 'Géométrie', 'Vecteurs', 'produit par un réel'),
	('21d4c670-9657-462e-9b3f-adc301a8fcb2', 'Géométrie', 'Vecteurs', 'colinéarité'),
	('3d4b2216-e140-4346-b7d6-3d5201e3177e', 'Géométrie', 'Vecteurs', 'coordonnées'),
	('a63115fc-0c20-49b5-af2a-903f501c545a', 'Géométrie', 'Vecteurs', 'coordonnées'),
	('f7ed03ed-55ed-4b36-9840-e0781c939434', 'Géométrie', 'Vecteurs', 'coordonnées'),
	('a5663a1e-6da5-4800-a4cc-d6044c44016e', 'Géométrie', 'Vecteurs', 'coordonnées'),
	('bfc9252f-b849-4f57-ad54-b3853346845d', 'Géométrie', 'Vecteurs', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('702c4f95-1599-440d-9088-313b86f0e5e7', '2-287'),
	('c02b749d-7826-4d4a-8002-0fca1f6638c4', '2-293'),
	('1eb05c54-cece-40f8-91c8-8e8173a80abd', '2-302'),
	('fde7baab-3004-47ce-9f0a-6f09cc23f1bf', '2-301'),
	('db376788-e324-45bb-abd2-68f83dfaacbe', '2-295'),
	('78a38d68-50ef-4073-a3d2-5371502a1eb5', '2-435'),
	('7684d993-cc4c-4c8e-9ca1-dad4bc4233b7', '2-288'),
	('43a219d3-841d-4fe8-8c61-28f1f5bbe00b', '2-297'),
	('648716fb-b95c-4e88-9937-9f0052b04b34', '2-297'),
	('95117269-4765-4caf-ba18-e2989baaf16e', '2-289'),
	('21d4c670-9657-462e-9b3f-adc301a8fcb2', '2-290'),
	('3d4b2216-e140-4346-b7d6-3d5201e3177e', '2-292'),
	('a63115fc-0c20-49b5-af2a-903f501c545a', '2-434'),
	('f7ed03ed-55ed-4b36-9840-e0781c939434', '2-300'),
	('a5663a1e-6da5-4800-a4cc-d6044c44016e', '2-294'),
	('bfc9252f-b849-4f57-ad54-b3853346845d', '2-493');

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
	if v_presents not in (0, 16) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 16', v_presents;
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

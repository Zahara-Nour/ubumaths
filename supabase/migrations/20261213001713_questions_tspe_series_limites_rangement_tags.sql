-- ============================================================================
-- Lot tspe-series-limites : nœud et tag de 16 modèle(s)
-- ============================================================================
--   e74292a3 « Cours : limite d'une fonction en plus ou moins l'infini » (A1-cours-carte-limite-en-l-infini.json) → TSPE-397, sur « Fonctions > Limites de fonctions »
--   3155628e « Cours : vrai ou faux sur la limite d'une fonction à l'infini » (A2-cours-vrai-faux-limite-en-l-infini.json) → TSPE-572, sur « Fonctions > Limites de fonctions »
--   c359ce23 « Cours : limite d'une fonction en un point, à gauche et à droite » (B1-cours-carte-limite-en-un-point.json) → TSPE-573, sur « Fonctions > Limites de fonctions > limite en un point »
--   8862e724 « Cours : vrai ou faux sur la limite en un point » (B2-cours-vrai-faux-limite-en-un-point.json) → TSPE-573, sur « Fonctions > Limites de fonctions > limite en un point »
--   1623c603 « Cours : asymptotes parallèles aux axes » (C1-cours-carte-asymptotes.json) → TSPE-398, sur « Fonctions > Limites de fonctions > asymptotes »
--   072cd561 « Cours : quelle asymptote donne cette limite » (C2-cours-quelle-asymptote.json) → TSPE-398, sur « Fonctions > Limites de fonctions > asymptotes »
--   4be65e20 « Cours : limites des fonctions de référence » (D1-cours-carte-limites-des-fonctions-de-reference.json) → TSPE-403, sur « Fonctions > Limites de fonctions > limites usuelles »
--   ab482f21 « Cours : opérations sur les limites et formes indéterminées » (E1-cours-carte-operations-sur-les-limites.json) → TSPE-401, sur « Fonctions > Limites de fonctions > opérations »
--   13b56c66 « Méthode : quelle méthode pour calculer cette limite » (F1-methode-quelle-methode-pour-cette-limite.json) → TSPE-583, sur « Fonctions > Limites de fonctions > formes indéterminées »
--   94444aff « Méthode : par quoi factoriser pour lever une forme indéterminée » (F2-methode-par-quoi-factoriser.json) → TSPE-583, sur « Fonctions > Limites de fonctions > formes indéterminées »
--   a5defdbe « Méthode : les étapes d'un calcul de limite par encadrement » (F3-methode-encadrement-ranger-les-etapes.json) → TSPE-582, sur « Fonctions > Limites de fonctions > formes indéterminées »
--   a5d0401c « Cours : théorèmes de comparaison et des gendarmes pour les fonctions » (G1-cours-carte-comparaison-et-gendarmes.json) → TSPE-400, sur « Fonctions > Limites de fonctions > comparaison et encadrement »
--   6c0ffedf « Cours : croissances comparées de l'exponentielle et des puissances » (H1-cours-carte-croissances-comparees.json) → TSPE-405, sur « Fonctions > Limites de fonctions > croissances comparées »
--   e7e9472d « Cours : choisir une limite par croissances comparées » (H2-cours-croissances-comparees-choisir-la-limite.json) → TSPE-580, sur « Fonctions > Limites de fonctions > croissances comparées »
--   2264c9b4 « Limite en contexte : croissance logistique » (I1-probleme-croissance-logistique.json) → TSPE-581, sur « Fonctions > Limites de fonctions »
--   d5dc0cd2 « Limite en contexte : vitesse limite et charge d'un condensateur » (I2-probleme-vitesse-limite.json) → TSPE-581, sur « Fonctions > Limites de fonctions »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tspe-series-limites. État relevé en prod le 2026-12-13.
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
--   from (values ('072cd561-b979-4a32-8824-864870671b84'::uuid), ('13b56c66-6128-4370-98c2-dc639ae87553'::uuid), ('1623c603-831b-46a5-a8bd-5bfd90be3d50'::uuid), ('2264c9b4-89d3-4aaf-bfb7-95749ddab71d'::uuid), ('3155628e-c887-4fcb-88a4-8ebe7ffb03cd'::uuid), ('4be65e20-b3d5-4282-8f10-4755d78d2ea3'::uuid), ('6c0ffedf-ff8f-4d13-8027-a17f60373ddf'::uuid), ('8862e724-c3fb-4ef6-8b86-337560844428'::uuid), ('94444aff-600d-48f2-9356-1ae52d456c00'::uuid), ('a5d0401c-cec6-4a71-ad53-22d0f276d0d9'::uuid), ('a5defdbe-8c70-4b46-8fb7-307106c7d77f'::uuid), ('ab482f21-3026-469c-91d8-15cad268301c'::uuid), ('c359ce23-16b9-4e01-bb29-e0244416cb78'::uuid), ('d5dc0cd2-713f-45bc-80f9-318c15d4ad2b'::uuid), ('e74292a3-85c0-4dc7-accb-358c51e080dd'::uuid), ('e7e9472d-38db-4586-8213-1a6779c57412'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('e74292a3-85c0-4dc7-accb-358c51e080dd'::uuid, 'TSPE-397'),
-- 	('3155628e-c887-4fcb-88a4-8ebe7ffb03cd'::uuid, 'TSPE-572'),
-- 	('c359ce23-16b9-4e01-bb29-e0244416cb78'::uuid, 'TSPE-573'),
-- 	('8862e724-c3fb-4ef6-8b86-337560844428'::uuid, 'TSPE-573'),
-- 	('1623c603-831b-46a5-a8bd-5bfd90be3d50'::uuid, 'TSPE-398'),
-- 	('072cd561-b979-4a32-8824-864870671b84'::uuid, 'TSPE-398'),
-- 	('4be65e20-b3d5-4282-8f10-4755d78d2ea3'::uuid, 'TSPE-403'),
-- 	('ab482f21-3026-469c-91d8-15cad268301c'::uuid, 'TSPE-401'),
-- 	('13b56c66-6128-4370-98c2-dc639ae87553'::uuid, 'TSPE-583'),
-- 	('94444aff-600d-48f2-9356-1ae52d456c00'::uuid, 'TSPE-583'),
-- 	('a5defdbe-8c70-4b46-8fb7-307106c7d77f'::uuid, 'TSPE-582'),
-- 	('a5d0401c-cec6-4a71-ad53-22d0f276d0d9'::uuid, 'TSPE-400'),
-- 	('6c0ffedf-ff8f-4d13-8027-a17f60373ddf'::uuid, 'TSPE-405'),
-- 	('e7e9472d-38db-4586-8213-1a6779c57412'::uuid, 'TSPE-580'),
-- 	('2264c9b4-89d3-4aaf-bfb7-95749ddab71d'::uuid, 'TSPE-581'),
-- 	('d5dc0cd2-713f-45bc-80f9-318c15d4ad2b'::uuid, 'TSPE-581')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('e74292a3-85c0-4dc7-accb-358c51e080dd'::uuid, 'Fonctions', 'Limites de fonctions', null::text),
-- 	('3155628e-c887-4fcb-88a4-8ebe7ffb03cd'::uuid, 'Fonctions', 'Limites de fonctions', null::text),
-- 	('c359ce23-16b9-4e01-bb29-e0244416cb78'::uuid, 'Fonctions', 'Limites de fonctions', 'limite en un point'::text),
-- 	('8862e724-c3fb-4ef6-8b86-337560844428'::uuid, 'Fonctions', 'Limites de fonctions', 'limite en un point'::text),
-- 	('1623c603-831b-46a5-a8bd-5bfd90be3d50'::uuid, 'Fonctions', 'Limites de fonctions', 'asymptotes'::text),
-- 	('072cd561-b979-4a32-8824-864870671b84'::uuid, 'Fonctions', 'Limites de fonctions', 'asymptotes'::text),
-- 	('4be65e20-b3d5-4282-8f10-4755d78d2ea3'::uuid, 'Fonctions', 'Limites de fonctions', 'limites usuelles'::text),
-- 	('ab482f21-3026-469c-91d8-15cad268301c'::uuid, 'Fonctions', 'Limites de fonctions', 'opérations'::text),
-- 	('13b56c66-6128-4370-98c2-dc639ae87553'::uuid, 'Fonctions', 'Limites de fonctions', 'formes indéterminées'::text),
-- 	('94444aff-600d-48f2-9356-1ae52d456c00'::uuid, 'Fonctions', 'Limites de fonctions', 'formes indéterminées'::text),
-- 	('a5defdbe-8c70-4b46-8fb7-307106c7d77f'::uuid, 'Fonctions', 'Limites de fonctions', 'formes indéterminées'::text),
-- 	('a5d0401c-cec6-4a71-ad53-22d0f276d0d9'::uuid, 'Fonctions', 'Limites de fonctions', 'comparaison et encadrement'::text),
-- 	('6c0ffedf-ff8f-4d13-8027-a17f60373ddf'::uuid, 'Fonctions', 'Limites de fonctions', 'croissances comparées'::text),
-- 	('e7e9472d-38db-4586-8213-1a6779c57412'::uuid, 'Fonctions', 'Limites de fonctions', 'croissances comparées'::text),
-- 	('2264c9b4-89d3-4aaf-bfb7-95749ddab71d'::uuid, 'Fonctions', 'Limites de fonctions', null::text),
-- 	('d5dc0cd2-713f-45bc-80f9-318c15d4ad2b'::uuid, 'Fonctions', 'Limites de fonctions', null::text)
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
	('e74292a3-85c0-4dc7-accb-358c51e080dd', 'Fonctions', 'Limites de fonctions', null),
	('3155628e-c887-4fcb-88a4-8ebe7ffb03cd', 'Fonctions', 'Limites de fonctions', null),
	('c359ce23-16b9-4e01-bb29-e0244416cb78', 'Fonctions', 'Limites de fonctions', 'limite en un point'),
	('8862e724-c3fb-4ef6-8b86-337560844428', 'Fonctions', 'Limites de fonctions', 'limite en un point'),
	('1623c603-831b-46a5-a8bd-5bfd90be3d50', 'Fonctions', 'Limites de fonctions', 'asymptotes'),
	('072cd561-b979-4a32-8824-864870671b84', 'Fonctions', 'Limites de fonctions', 'asymptotes'),
	('4be65e20-b3d5-4282-8f10-4755d78d2ea3', 'Fonctions', 'Limites de fonctions', 'limites usuelles'),
	('ab482f21-3026-469c-91d8-15cad268301c', 'Fonctions', 'Limites de fonctions', 'opérations'),
	('13b56c66-6128-4370-98c2-dc639ae87553', 'Fonctions', 'Limites de fonctions', 'formes indéterminées'),
	('94444aff-600d-48f2-9356-1ae52d456c00', 'Fonctions', 'Limites de fonctions', 'formes indéterminées'),
	('a5defdbe-8c70-4b46-8fb7-307106c7d77f', 'Fonctions', 'Limites de fonctions', 'formes indéterminées'),
	('a5d0401c-cec6-4a71-ad53-22d0f276d0d9', 'Fonctions', 'Limites de fonctions', 'comparaison et encadrement'),
	('6c0ffedf-ff8f-4d13-8027-a17f60373ddf', 'Fonctions', 'Limites de fonctions', 'croissances comparées'),
	('e7e9472d-38db-4586-8213-1a6779c57412', 'Fonctions', 'Limites de fonctions', 'croissances comparées'),
	('2264c9b4-89d3-4aaf-bfb7-95749ddab71d', 'Fonctions', 'Limites de fonctions', null),
	('d5dc0cd2-713f-45bc-80f9-318c15d4ad2b', 'Fonctions', 'Limites de fonctions', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('e74292a3-85c0-4dc7-accb-358c51e080dd', 'TSPE-397'),
	('3155628e-c887-4fcb-88a4-8ebe7ffb03cd', 'TSPE-572'),
	('c359ce23-16b9-4e01-bb29-e0244416cb78', 'TSPE-573'),
	('8862e724-c3fb-4ef6-8b86-337560844428', 'TSPE-573'),
	('1623c603-831b-46a5-a8bd-5bfd90be3d50', 'TSPE-398'),
	('072cd561-b979-4a32-8824-864870671b84', 'TSPE-398'),
	('4be65e20-b3d5-4282-8f10-4755d78d2ea3', 'TSPE-403'),
	('ab482f21-3026-469c-91d8-15cad268301c', 'TSPE-401'),
	('13b56c66-6128-4370-98c2-dc639ae87553', 'TSPE-583'),
	('94444aff-600d-48f2-9356-1ae52d456c00', 'TSPE-583'),
	('a5defdbe-8c70-4b46-8fb7-307106c7d77f', 'TSPE-582'),
	('a5d0401c-cec6-4a71-ad53-22d0f276d0d9', 'TSPE-400'),
	('6c0ffedf-ff8f-4d13-8027-a17f60373ddf', 'TSPE-405'),
	('e7e9472d-38db-4586-8213-1a6779c57412', 'TSPE-580'),
	('2264c9b4-89d3-4aaf-bfb7-95749ddab71d', 'TSPE-581'),
	('d5dc0cd2-713f-45bc-80f9-318c15d4ad2b', 'TSPE-581');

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

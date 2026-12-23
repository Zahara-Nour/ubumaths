-- ============================================================================
-- Lot epures-lot1 : nœud et tag de 7 modèle(s)
-- ============================================================================
--   815ffa21 « Médiatrice au compas, avec le moins de traits possible » (01-epure-mediatrice.json) → 6-166, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   4ad75841 « Milieu au compas, avec le moins de traits possible » (02-epure-milieu.json) → 6-167, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   e244ad54 « Triangle équilatéral, avec le moins de traits possible » (03-epure-triangle-equilateral.json) → 6-173, sur « Géométrie > Figures planes > triangles »
--   227cdcce « Bissectrice au compas, avec le moins de traits possible » (04-epure-bissectrice.json) → 6-172, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   08c43f21 « Perpendiculaire au compas, avec le moins de traits possible » (05-epure-perpendiculaire.json) → 6-167, sur « Géométrie > Figures planes > médiatrice et bissectrice »
--   705ac6e1 « Hauteur d’un triangle au compas, avec le moins de traits possible » (06-epure-hauteur.json) → 5-131, sur « Géométrie > Figures planes > triangles »
--   2575b031 « Parallèle au compas, avec le moins de traits possible » (07-epure-parallele.json) → 5-133, sur « Géométrie > Figures planes > parallélogrammes »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/epures-lot1. État relevé en prod le 2026-12-23.
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche aucun modèle
-- et ses vérifications le tolèrent ; elle exige TOUT ou RIEN. Prouvée par
-- tests/integration/migrations-rangement-tags.test.ts, qui rejoue CE fichier sur des copies
-- portant les vrais identifiants (fixture rangement-tags/).
--
-- Gardes : chaque modèle à ranger doit être encore en BROUILLON, SANS nœud et SANS aucun tag,
-- chaque modèle qui gagne un niveau doit avoir EXACTEMENT les niveaux du relevé, chaque modèle qui gagne un tag
-- EXACTEMENT les tags du relevé (et, dans les deux cas, le statut du relevé), sinon une retouche
-- faite depuis à la main serait écrasée. Nœud désigné par son chemin, résolu STRICTEMENT.
--
-- Accès : aucune règle (policy) ne change ; personne ne gagne ni ne perd d'accès. Un brouillon
-- rangé apparaît sous son nœud dans l'admin, les élèves ne voient rien avant sa publication ; un
-- modèle publié qui gagne un niveau est aussi proposé dans ce niveau, celui qui gagne un tag compte
-- aussi pour ce point du programme. Données d'élèves : aucune.
--
-- Rollback : retire les tags posés (ceux d'avant restent), rend les modèles sans nœud (gardé : seulement s'ils sont
-- encore sur le nœud posé ici), rend les niveaux d'avant (gardé : seulement si les niveaux sont
-- encore ceux posés ici). Un modèle dont le statut a changé depuis (publié : les élèves le voient)
-- n'est PAS touché : le défaire à la main. Bloc éprouvé par le test d'intégration.
-- ⚠️ Coller TOUT le bloc, d'un seul envoi, entre `begin;` et `commit;` (ou `psql -1 -v
-- ON_ERROR_STOP=1 -f`). Le bloc éteint puis rallume le trigger `updated_at` : joué en partie, il
-- le laisserait éteint. Il ne porte pas lui-même `begin`/`commit` : les tests le jouent dans leur
-- propre transaction (tests/helpers/database/migration-rollback.ts).
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || r.id::text, 0))
--   from (values ('08c43f21-1cf8-4007-a6db-34cd017c0730'::uuid), ('227cdcce-8eb3-459d-85ee-4820eae97cb5'::uuid), ('2575b031-1c02-41a3-8698-e10cb7df902c'::uuid), ('4ad75841-9ebc-49fd-923c-a7715c738c8c'::uuid), ('705ac6e1-a617-40c0-ab4b-f2bb59c32c66'::uuid), ('815ffa21-d6e3-4d67-a0b7-40f9a9fc8812'::uuid), ('e244ad54-d294-4676-8af6-63392fd7315e'::uuid)) as r(id)
--  order by r.id;
-- select 1 from public.question_templates
--  where id in ('08c43f21-1cf8-4007-a6db-34cd017c0730', '227cdcce-8eb3-459d-85ee-4820eae97cb5', '2575b031-1c02-41a3-8698-e10cb7df902c', '4ad75841-9ebc-49fd-923c-a7715c738c8c', '705ac6e1-a617-40c0-ab4b-f2bb59c32c66', '815ffa21-d6e3-4d67-a0b7-40f9a9fc8812', 'e244ad54-d294-4676-8af6-63392fd7315e') order by id for update;
-- delete from public.question_template_points q
--  using public.curriculum_points p, public.question_templates t, (values
-- 	('815ffa21-d6e3-4d67-a0b7-40f9a9fc8812'::uuid, '6-166', 'draft'),
-- 	('4ad75841-9ebc-49fd-923c-a7715c738c8c'::uuid, '6-167', 'draft'),
-- 	('e244ad54-d294-4676-8af6-63392fd7315e'::uuid, '6-173', 'draft'),
-- 	('227cdcce-8eb3-459d-85ee-4820eae97cb5'::uuid, '6-172', 'draft'),
-- 	('08c43f21-1cf8-4007-a6db-34cd017c0730'::uuid, '6-167', 'draft'),
-- 	('705ac6e1-a617-40c0-ab4b-f2bb59c32c66'::uuid, '5-131', 'draft'),
-- 	('2575b031-1c02-41a3-8698-e10cb7df902c'::uuid, '5-133', 'draft')
--  ) as r(id, code, statut)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code
--    and t.id = r.id and t.status = r.statut;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('815ffa21-d6e3-4d67-a0b7-40f9a9fc8812'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('4ad75841-9ebc-49fd-923c-a7715c738c8c'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('e244ad54-d294-4676-8af6-63392fd7315e'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('227cdcce-8eb3-459d-85ee-4820eae97cb5'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('08c43f21-1cf8-4007-a6db-34cd017c0730'::uuid, 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'::text),
-- 	('705ac6e1-a617-40c0-ab4b-f2bb59c32c66'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('2575b031-1c02-41a3-8698-e10cb7df902c'::uuid, 'Géométrie', 'Figures planes', 'parallélogrammes'::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
--    and t.status = 'draft'
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` joue le fichier dans une transaction IMPLICITE, sans
-- bloc explicite : LOCK TABLE y est refusé (25P01). C'est cette transaction qui rend le fichier
-- atomique (TOUT ou RIEN) et qui borne `set local` et les verrous. Les verrous sont pris ligne
-- par ligne.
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
	('815ffa21-d6e3-4d67-a0b7-40f9a9fc8812', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('4ad75841-9ebc-49fd-923c-a7715c738c8c', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('e244ad54-d294-4676-8af6-63392fd7315e', 'Géométrie', 'Figures planes', 'triangles'),
	('227cdcce-8eb3-459d-85ee-4820eae97cb5', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('08c43f21-1cf8-4007-a6db-34cd017c0730', 'Géométrie', 'Figures planes', 'médiatrice et bissectrice'),
	('705ac6e1-a617-40c0-ab4b-f2bb59c32c66', 'Géométrie', 'Figures planes', 'triangles'),
	('2575b031-1c02-41a3-8698-e10cb7df902c', 'Géométrie', 'Figures planes', 'parallélogrammes');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('815ffa21-d6e3-4d67-a0b7-40f9a9fc8812', '6-166'),
	('4ad75841-9ebc-49fd-923c-a7715c738c8c', '6-167'),
	('e244ad54-d294-4676-8af6-63392fd7315e', '6-173'),
	('227cdcce-8eb3-459d-85ee-4820eae97cb5', '6-172'),
	('08c43f21-1cf8-4007-a6db-34cd017c0730', '6-167'),
	('705ac6e1-a617-40c0-ab4b-f2bb59c32c66', '5-131'),
	('2575b031-1c02-41a3-8698-e10cb7df902c', '5-133');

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

-- ---- 3. Gardes : présence TOUT ou RIEN, brouillon, sans nœud, sans aucun tag --------------
do $garde$
declare v_presents integer; v_publies integer; v_ranges integer; v_tags integer;
begin
	select count(*) into v_presents from _qr_modeles r join public.question_templates q on q.id = r.id;
	if v_presents not in (0, 7) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 7', v_presents;
	end if;
	-- Publié entre le relevé et db:migrate : les élèves le verraient déjà, le ranger change ce
	-- qu'ils voient. Il se range alors à la main.
	select count(*) into v_publies from _qr_modeles r
	  join public.question_templates q on q.id = r.id
	 where q.status <> 'draft';
	if v_publies <> 0 then
		raise exception 'modèles plus en brouillon depuis le relevé : %', v_publies;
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

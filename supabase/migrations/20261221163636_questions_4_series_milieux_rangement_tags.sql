-- ============================================================================
-- Lot 4_series_milieux : nœud et tag de 14 modèle(s)
-- ============================================================================
--   76e0c4c9 « Cours : la droite des milieux » (01-C1-carte-droite-des-milieux.json) → 4-033, sur « Géométrie > Théorème de Thalès > droite des milieux »
--   54850220 « Cours : vrai ou faux sur la droite des milieux » (02-C2-vrai-faux-droite-des-milieux.json) → 4-033, sur « Géométrie > Théorème de Thalès > droite des milieux »
--   56e6dbcc « Méthode : quel théorème des milieux ? » (03-M1-methode-quel-theoreme.json) → 4-033, sur « Géométrie > Théorème de Thalès > droite des milieux »
--   bc433b6d « Méthode : rédiger avec la droite des milieux » (04-M2-methode-rediger.json) → 4-033, sur « Géométrie > Théorème de Thalès > droite des milieux »
--   2aa15caa « Le triangle des milieux » (05-A1-triangle-des-milieux.json) → 4-033, sur « Géométrie > Théorème de Thalès > droite des milieux »
--   11e1044d « Problème : la droite des milieux en situation » (06-P1-probleme-milieux.json) → 4-033, sur « Géométrie > Théorème de Thalès > droite des milieux »
--   f53aab87 « Problème : le parallélogramme des milieux » (07-V1-parallelogramme-des-milieux.json) → 4-033, sur « Géométrie > Théorème de Thalès > droite des milieux »
--   90e44341 « Cours : triangle rectangle et cercle circonscrit » (08-C3-carte-cercle-triangle-rectangle.json) → 4-036, sur « Géométrie > Figures planes > triangles »
--   d4e15900 « Cours : vrai ou faux sur le triangle rectangle et son cercle » (09-C4-vrai-faux-cercle.json) → 4-036, sur « Géométrie > Figures planes > triangles »
--   1bd93dc4 « Méthode : cercle ou Pythagore pour prouver un angle droit ? » (10-M3-methode-angle-droit.json) → 4-036, sur « Géométrie > Figures planes > triangles »
--   7f227abb « La médiane issue de l'angle droit » (11-A3-mediane-angle-droit.json) → 4-037, sur « Géométrie > Figures planes > triangles »
--   7c570983 « Problème : voir un segment sous un angle droit » (12-P3-angle-droit-situation.json) → 4-036, sur « Géométrie > Figures planes > triangles »
--   50090408 « Méthode : construire un rectangle sans équerre » (13-M4-methode-rectangle.json) → 4-038, sur « Géométrie > Figures planes > triangles »
--   c76c5dd3 « La corde à treize nœuds » (14-A4-corde-treize-noeuds.json) → 4-038, sur « Géométrie > Figures planes > triangles »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/4e-series-milieux. État relevé en prod le 2026-12-21.
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche aucun modèle
-- et ses vérifications le tolèrent ; elle exige TOUT ou RIEN. Prouvée par
-- tests/integration/migrations-rangement-tags.test.ts, qui rejoue CE fichier sur des copies
-- portant les vrais identifiants (fixture rangement-tags/).
--
-- Gardes : chaque modèle à ranger doit être encore en BROUILLON, SANS nœud et SANS aucun tag,
-- chaque modèle qui gagne un niveau doit avoir EXACTEMENT les niveaux du relevé, chaque modèle qui gagne un tag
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
-- encore ceux posés ici). Bloc éprouvé par le test d'intégration.
-- ⚠️ Coller TOUT le bloc, d'un seul envoi, entre `begin;` et `commit;` (ou `psql -1 -v
-- ON_ERROR_STOP=1 -f`). Le bloc éteint puis rallume le trigger `updated_at` : joué en partie, il
-- le laisserait éteint. Il ne porte pas lui-même `begin`/`commit` : les tests le jouent dans leur
-- propre transaction (tests/helpers/database/migration-rollback.ts).
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || r.id::text, 0))
--   from (values ('11e1044d-2017-4ee6-9839-cb96f93e9844'::uuid), ('1bd93dc4-d374-4b6c-99c8-f770403ad4c2'::uuid), ('2aa15caa-89bf-483c-81a2-1bc1248084bf'::uuid), ('50090408-3f9d-412b-9a83-f19616232c9c'::uuid), ('54850220-af95-4e76-96dd-0eae03e23d6f'::uuid), ('56e6dbcc-f26d-465c-8c0e-478c17238d5a'::uuid), ('76e0c4c9-880e-4dee-b203-b38e72e188cf'::uuid), ('7c570983-3920-450e-8693-02f45add6a11'::uuid), ('7f227abb-b381-4ed8-92d3-fc8a81ae5dbd'::uuid), ('90e44341-b214-416a-97f5-326556125e83'::uuid), ('bc433b6d-36a8-4623-ac9a-ccb881fa5702'::uuid), ('c76c5dd3-798e-4d4a-989f-db3b22717cf3'::uuid), ('d4e15900-07e1-4edb-a9e2-ed28a29fce9b'::uuid), ('f53aab87-7982-4499-accf-5be9760b363f'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('76e0c4c9-880e-4dee-b203-b38e72e188cf'::uuid, '4-033'),
-- 	('54850220-af95-4e76-96dd-0eae03e23d6f'::uuid, '4-033'),
-- 	('56e6dbcc-f26d-465c-8c0e-478c17238d5a'::uuid, '4-033'),
-- 	('bc433b6d-36a8-4623-ac9a-ccb881fa5702'::uuid, '4-033'),
-- 	('2aa15caa-89bf-483c-81a2-1bc1248084bf'::uuid, '4-033'),
-- 	('11e1044d-2017-4ee6-9839-cb96f93e9844'::uuid, '4-033'),
-- 	('f53aab87-7982-4499-accf-5be9760b363f'::uuid, '4-033'),
-- 	('90e44341-b214-416a-97f5-326556125e83'::uuid, '4-036'),
-- 	('d4e15900-07e1-4edb-a9e2-ed28a29fce9b'::uuid, '4-036'),
-- 	('1bd93dc4-d374-4b6c-99c8-f770403ad4c2'::uuid, '4-036'),
-- 	('7f227abb-b381-4ed8-92d3-fc8a81ae5dbd'::uuid, '4-037'),
-- 	('7c570983-3920-450e-8693-02f45add6a11'::uuid, '4-036'),
-- 	('50090408-3f9d-412b-9a83-f19616232c9c'::uuid, '4-038'),
-- 	('c76c5dd3-798e-4d4a-989f-db3b22717cf3'::uuid, '4-038')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('76e0c4c9-880e-4dee-b203-b38e72e188cf'::uuid, 'Géométrie', 'Théorème de Thalès', 'droite des milieux'::text),
-- 	('54850220-af95-4e76-96dd-0eae03e23d6f'::uuid, 'Géométrie', 'Théorème de Thalès', 'droite des milieux'::text),
-- 	('56e6dbcc-f26d-465c-8c0e-478c17238d5a'::uuid, 'Géométrie', 'Théorème de Thalès', 'droite des milieux'::text),
-- 	('bc433b6d-36a8-4623-ac9a-ccb881fa5702'::uuid, 'Géométrie', 'Théorème de Thalès', 'droite des milieux'::text),
-- 	('2aa15caa-89bf-483c-81a2-1bc1248084bf'::uuid, 'Géométrie', 'Théorème de Thalès', 'droite des milieux'::text),
-- 	('11e1044d-2017-4ee6-9839-cb96f93e9844'::uuid, 'Géométrie', 'Théorème de Thalès', 'droite des milieux'::text),
-- 	('f53aab87-7982-4499-accf-5be9760b363f'::uuid, 'Géométrie', 'Théorème de Thalès', 'droite des milieux'::text),
-- 	('90e44341-b214-416a-97f5-326556125e83'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('d4e15900-07e1-4edb-a9e2-ed28a29fce9b'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('1bd93dc4-d374-4b6c-99c8-f770403ad4c2'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('7f227abb-b381-4ed8-92d3-fc8a81ae5dbd'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('7c570983-3920-450e-8693-02f45add6a11'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('50090408-3f9d-412b-9a83-f19616232c9c'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text),
-- 	('c76c5dd3-798e-4d4a-989f-db3b22717cf3'::uuid, 'Géométrie', 'Figures planes', 'triangles'::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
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
	('76e0c4c9-880e-4dee-b203-b38e72e188cf', 'Géométrie', 'Théorème de Thalès', 'droite des milieux'),
	('54850220-af95-4e76-96dd-0eae03e23d6f', 'Géométrie', 'Théorème de Thalès', 'droite des milieux'),
	('56e6dbcc-f26d-465c-8c0e-478c17238d5a', 'Géométrie', 'Théorème de Thalès', 'droite des milieux'),
	('bc433b6d-36a8-4623-ac9a-ccb881fa5702', 'Géométrie', 'Théorème de Thalès', 'droite des milieux'),
	('2aa15caa-89bf-483c-81a2-1bc1248084bf', 'Géométrie', 'Théorème de Thalès', 'droite des milieux'),
	('11e1044d-2017-4ee6-9839-cb96f93e9844', 'Géométrie', 'Théorème de Thalès', 'droite des milieux'),
	('f53aab87-7982-4499-accf-5be9760b363f', 'Géométrie', 'Théorème de Thalès', 'droite des milieux'),
	('90e44341-b214-416a-97f5-326556125e83', 'Géométrie', 'Figures planes', 'triangles'),
	('d4e15900-07e1-4edb-a9e2-ed28a29fce9b', 'Géométrie', 'Figures planes', 'triangles'),
	('1bd93dc4-d374-4b6c-99c8-f770403ad4c2', 'Géométrie', 'Figures planes', 'triangles'),
	('7f227abb-b381-4ed8-92d3-fc8a81ae5dbd', 'Géométrie', 'Figures planes', 'triangles'),
	('7c570983-3920-450e-8693-02f45add6a11', 'Géométrie', 'Figures planes', 'triangles'),
	('50090408-3f9d-412b-9a83-f19616232c9c', 'Géométrie', 'Figures planes', 'triangles'),
	('c76c5dd3-798e-4d4a-989f-db3b22717cf3', 'Géométrie', 'Figures planes', 'triangles');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('76e0c4c9-880e-4dee-b203-b38e72e188cf', '4-033'),
	('54850220-af95-4e76-96dd-0eae03e23d6f', '4-033'),
	('56e6dbcc-f26d-465c-8c0e-478c17238d5a', '4-033'),
	('bc433b6d-36a8-4623-ac9a-ccb881fa5702', '4-033'),
	('2aa15caa-89bf-483c-81a2-1bc1248084bf', '4-033'),
	('11e1044d-2017-4ee6-9839-cb96f93e9844', '4-033'),
	('f53aab87-7982-4499-accf-5be9760b363f', '4-033'),
	('90e44341-b214-416a-97f5-326556125e83', '4-036'),
	('d4e15900-07e1-4edb-a9e2-ed28a29fce9b', '4-036'),
	('1bd93dc4-d374-4b6c-99c8-f770403ad4c2', '4-036'),
	('7f227abb-b381-4ed8-92d3-fc8a81ae5dbd', '4-037'),
	('7c570983-3920-450e-8693-02f45add6a11', '4-036'),
	('50090408-3f9d-412b-9a83-f19616232c9c', '4-038'),
	('c76c5dd3-798e-4d4a-989f-db3b22717cf3', '4-038');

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
	if v_presents not in (0, 14) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 14', v_presents;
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

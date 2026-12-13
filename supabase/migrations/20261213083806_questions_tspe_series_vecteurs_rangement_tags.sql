-- ============================================================================
-- Lot tspe-series-vecteurs : nœud et tag de 19 modèle(s)
-- ============================================================================
--   ed8e5c1f « Cours : vecteurs de l'espace, translations et combinaisons linéaires » (A1-cours-carte-vecteurs-de-l-espace.json) → TSPE-326, sur « Géométrie > Espace > vecteurs de l'espace »
--   c5f2f4b4 « Cours : parallélogramme, translations et combinaisons linéaires dans l'espace » (A2-cours-parallelogramme-translations-combinaisons.json) → TSPE-327, sur « Géométrie > Espace > vecteurs de l'espace »
--   e931ae8f « Cours : droites de l'espace et vecteurs colinéaires » (B1-cours-carte-droites-et-colinearite.json) → TSPE-329, sur « Géométrie > Espace > colinéarité et alignement »
--   bc0e677f « Cours : vrai ou faux sur les vecteurs directeurs et la colinéarité » (B2-cours-vrai-faux-vecteurs-directeurs.json) → TSPE-550, sur « Géométrie > Espace > colinéarité et alignement »
--   614d481b « Espace : lire un vecteur directeur d'une droite sur un cube » (B3-espace-lire-un-vecteur-directeur.json) → TSPE-328, sur « Géométrie > Espace > colinéarité et alignement »
--   7463ee64 « Cours : plans de l'espace et vecteurs coplanaires » (C1-cours-carte-plans-et-coplanarite.json) → TSPE-331, sur « Géométrie > Espace > coplanarité et décomposition »
--   48ed0fea « Cours : direction d'un plan et coplanarité » (C2-cours-direction-d-un-plan-et-coplanarite.json) → TSPE-330, sur « Géométrie > Espace > coplanarité et décomposition »
--   bd038c3e « Espace : trois vecteurs du cube sont-ils coplanaires ? » (C3-espace-trois-vecteurs-du-cube-coplanaires.json) → TSPE-330, sur « Géométrie > Espace > coplanarité et décomposition »
--   e3212625 « Méthode : alignement, point d'un plan, parallélisme : quelle démarche » (D1-methode-alignement-coplanarite-quelle-demarche.json) → TSPE-339, sur « Géométrie > Espace »
--   2ef75a32 « Méthode : les étapes d'une preuve de coplanarité par les coordonnées » (D2-methode-coplanarite-par-les-coordonnees.json) → TSPE-339, sur « Géométrie > Espace »
--   0678eb00 « Cours : bases d'un plan et de l'espace, décomposition » (E1-cours-carte-bases-et-decomposition.json) → TSPE-333, sur « Géométrie > Espace > coplanarité et décomposition »
--   47610c7f « Cours : vrai ou faux sur les bases de l'espace » (E2-cours-vrai-faux-bases-de-l-espace.json) → TSPE-553, sur « Géométrie > Espace > coplanarité et décomposition »
--   f93ee7db « Cours : repère de l'espace et coordonnées » (F1-cours-carte-repere-et-coordonnees.json) → TSPE-332, sur « Géométrie > Espace > coordonnées »
--   63c1caf8 « Cours : coordonnées d'un vecteur, d'un milieu, d'une image dans l'espace » (F2-cours-coordonnees-vecteur-milieu-image.json) → TSPE-332, sur « Géométrie > Espace > coordonnées »
--   177e8d74 « Cours : positions relatives de droites et de plans » (G1-cours-carte-positions-relatives.json) → TSPE-336, sur « Géométrie > Espace > positions relatives et intersections »
--   88d8eb70 « Cours : vrai ou faux sur les positions relatives dans l'espace » (G2-cours-vrai-faux-positions-relatives.json) → TSPE-552, sur « Géométrie > Espace > positions relatives et intersections »
--   bca34573 « Méthode : parallélisme et intersection dans l'espace : quelle démarche » (G3-methode-parallelisme-intersection-quelle-demarche.json) → TSPE-551, sur « Géométrie > Espace > positions relatives et intersections »
--   24341535 « Espace : droite parallèle à un plan dans un tétraèdre » (H1-espace-droite-parallele-a-un-plan-dans-un-tetraedre.json) → TSPE-339, sur « Géométrie > Espace »
--   97639918 « Espace : points alignés ou coplanaires dans un cube » (H2-espace-points-alignes-ou-coplanaires-dans-un-cube.json) → TSPE-339, sur « Géométrie > Espace »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tspe-series-vecteurs. État relevé en prod le 2026-12-13.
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
--   from (values ('0678eb00-c693-411c-9c76-db75668b6763'::uuid), ('177e8d74-d452-4f0b-850c-73d1d08b0ad2'::uuid), ('24341535-1e55-4e09-bd1c-0b1a320dc9f8'::uuid), ('2ef75a32-cda6-4083-b2f9-1179aa7bf561'::uuid), ('47610c7f-560e-419d-a367-2814f776ec66'::uuid), ('48ed0fea-7b64-46f1-b47f-ccc26158486a'::uuid), ('614d481b-fdf7-43e5-9bec-84aa18aaa493'::uuid), ('63c1caf8-2f3d-447d-95a9-b04a307cb31f'::uuid), ('7463ee64-823b-4a1d-a678-f5d2528dd96f'::uuid), ('88d8eb70-3083-4010-bafc-e494a1cf5b9b'::uuid), ('97639918-b3d2-45e4-af69-a937fa8f63f4'::uuid), ('bc0e677f-3ea7-4ee4-9514-b3a37ebdc175'::uuid), ('bca34573-e58d-4c99-bf77-6f2f3730a301'::uuid), ('bd038c3e-e76a-44bb-8152-439a82512fd1'::uuid), ('c5f2f4b4-1c5c-4e47-9099-395e92db251f'::uuid), ('e3212625-405c-488e-9d6a-493e381e08e1'::uuid), ('e931ae8f-e575-4dea-b036-beceef360ae6'::uuid), ('ed8e5c1f-179e-471d-83c6-da4d40796348'::uuid), ('f93ee7db-8680-4aea-bb8d-50c12b5d3868'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('ed8e5c1f-179e-471d-83c6-da4d40796348'::uuid, 'TSPE-326'),
-- 	('c5f2f4b4-1c5c-4e47-9099-395e92db251f'::uuid, 'TSPE-327'),
-- 	('e931ae8f-e575-4dea-b036-beceef360ae6'::uuid, 'TSPE-329'),
-- 	('bc0e677f-3ea7-4ee4-9514-b3a37ebdc175'::uuid, 'TSPE-550'),
-- 	('614d481b-fdf7-43e5-9bec-84aa18aaa493'::uuid, 'TSPE-328'),
-- 	('7463ee64-823b-4a1d-a678-f5d2528dd96f'::uuid, 'TSPE-331'),
-- 	('48ed0fea-7b64-46f1-b47f-ccc26158486a'::uuid, 'TSPE-330'),
-- 	('bd038c3e-e76a-44bb-8152-439a82512fd1'::uuid, 'TSPE-330'),
-- 	('e3212625-405c-488e-9d6a-493e381e08e1'::uuid, 'TSPE-339'),
-- 	('2ef75a32-cda6-4083-b2f9-1179aa7bf561'::uuid, 'TSPE-339'),
-- 	('0678eb00-c693-411c-9c76-db75668b6763'::uuid, 'TSPE-333'),
-- 	('47610c7f-560e-419d-a367-2814f776ec66'::uuid, 'TSPE-553'),
-- 	('f93ee7db-8680-4aea-bb8d-50c12b5d3868'::uuid, 'TSPE-332'),
-- 	('63c1caf8-2f3d-447d-95a9-b04a307cb31f'::uuid, 'TSPE-332'),
-- 	('177e8d74-d452-4f0b-850c-73d1d08b0ad2'::uuid, 'TSPE-336'),
-- 	('88d8eb70-3083-4010-bafc-e494a1cf5b9b'::uuid, 'TSPE-552'),
-- 	('bca34573-e58d-4c99-bf77-6f2f3730a301'::uuid, 'TSPE-551'),
-- 	('24341535-1e55-4e09-bd1c-0b1a320dc9f8'::uuid, 'TSPE-339'),
-- 	('97639918-b3d2-45e4-af69-a937fa8f63f4'::uuid, 'TSPE-339')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('ed8e5c1f-179e-471d-83c6-da4d40796348'::uuid, 'Géométrie', 'Espace', 'vecteurs de l''espace'::text),
-- 	('c5f2f4b4-1c5c-4e47-9099-395e92db251f'::uuid, 'Géométrie', 'Espace', 'vecteurs de l''espace'::text),
-- 	('e931ae8f-e575-4dea-b036-beceef360ae6'::uuid, 'Géométrie', 'Espace', 'colinéarité et alignement'::text),
-- 	('bc0e677f-3ea7-4ee4-9514-b3a37ebdc175'::uuid, 'Géométrie', 'Espace', 'colinéarité et alignement'::text),
-- 	('614d481b-fdf7-43e5-9bec-84aa18aaa493'::uuid, 'Géométrie', 'Espace', 'colinéarité et alignement'::text),
-- 	('7463ee64-823b-4a1d-a678-f5d2528dd96f'::uuid, 'Géométrie', 'Espace', 'coplanarité et décomposition'::text),
-- 	('48ed0fea-7b64-46f1-b47f-ccc26158486a'::uuid, 'Géométrie', 'Espace', 'coplanarité et décomposition'::text),
-- 	('bd038c3e-e76a-44bb-8152-439a82512fd1'::uuid, 'Géométrie', 'Espace', 'coplanarité et décomposition'::text),
-- 	('e3212625-405c-488e-9d6a-493e381e08e1'::uuid, 'Géométrie', 'Espace', null::text),
-- 	('2ef75a32-cda6-4083-b2f9-1179aa7bf561'::uuid, 'Géométrie', 'Espace', null::text),
-- 	('0678eb00-c693-411c-9c76-db75668b6763'::uuid, 'Géométrie', 'Espace', 'coplanarité et décomposition'::text),
-- 	('47610c7f-560e-419d-a367-2814f776ec66'::uuid, 'Géométrie', 'Espace', 'coplanarité et décomposition'::text),
-- 	('f93ee7db-8680-4aea-bb8d-50c12b5d3868'::uuid, 'Géométrie', 'Espace', 'coordonnées'::text),
-- 	('63c1caf8-2f3d-447d-95a9-b04a307cb31f'::uuid, 'Géométrie', 'Espace', 'coordonnées'::text),
-- 	('177e8d74-d452-4f0b-850c-73d1d08b0ad2'::uuid, 'Géométrie', 'Espace', 'positions relatives et intersections'::text),
-- 	('88d8eb70-3083-4010-bafc-e494a1cf5b9b'::uuid, 'Géométrie', 'Espace', 'positions relatives et intersections'::text),
-- 	('bca34573-e58d-4c99-bf77-6f2f3730a301'::uuid, 'Géométrie', 'Espace', 'positions relatives et intersections'::text),
-- 	('24341535-1e55-4e09-bd1c-0b1a320dc9f8'::uuid, 'Géométrie', 'Espace', null::text),
-- 	('97639918-b3d2-45e4-af69-a937fa8f63f4'::uuid, 'Géométrie', 'Espace', null::text)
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
	('ed8e5c1f-179e-471d-83c6-da4d40796348', 'Géométrie', 'Espace', 'vecteurs de l''espace'),
	('c5f2f4b4-1c5c-4e47-9099-395e92db251f', 'Géométrie', 'Espace', 'vecteurs de l''espace'),
	('e931ae8f-e575-4dea-b036-beceef360ae6', 'Géométrie', 'Espace', 'colinéarité et alignement'),
	('bc0e677f-3ea7-4ee4-9514-b3a37ebdc175', 'Géométrie', 'Espace', 'colinéarité et alignement'),
	('614d481b-fdf7-43e5-9bec-84aa18aaa493', 'Géométrie', 'Espace', 'colinéarité et alignement'),
	('7463ee64-823b-4a1d-a678-f5d2528dd96f', 'Géométrie', 'Espace', 'coplanarité et décomposition'),
	('48ed0fea-7b64-46f1-b47f-ccc26158486a', 'Géométrie', 'Espace', 'coplanarité et décomposition'),
	('bd038c3e-e76a-44bb-8152-439a82512fd1', 'Géométrie', 'Espace', 'coplanarité et décomposition'),
	('e3212625-405c-488e-9d6a-493e381e08e1', 'Géométrie', 'Espace', null),
	('2ef75a32-cda6-4083-b2f9-1179aa7bf561', 'Géométrie', 'Espace', null),
	('0678eb00-c693-411c-9c76-db75668b6763', 'Géométrie', 'Espace', 'coplanarité et décomposition'),
	('47610c7f-560e-419d-a367-2814f776ec66', 'Géométrie', 'Espace', 'coplanarité et décomposition'),
	('f93ee7db-8680-4aea-bb8d-50c12b5d3868', 'Géométrie', 'Espace', 'coordonnées'),
	('63c1caf8-2f3d-447d-95a9-b04a307cb31f', 'Géométrie', 'Espace', 'coordonnées'),
	('177e8d74-d452-4f0b-850c-73d1d08b0ad2', 'Géométrie', 'Espace', 'positions relatives et intersections'),
	('88d8eb70-3083-4010-bafc-e494a1cf5b9b', 'Géométrie', 'Espace', 'positions relatives et intersections'),
	('bca34573-e58d-4c99-bf77-6f2f3730a301', 'Géométrie', 'Espace', 'positions relatives et intersections'),
	('24341535-1e55-4e09-bd1c-0b1a320dc9f8', 'Géométrie', 'Espace', null),
	('97639918-b3d2-45e4-af69-a937fa8f63f4', 'Géométrie', 'Espace', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('ed8e5c1f-179e-471d-83c6-da4d40796348', 'TSPE-326'),
	('c5f2f4b4-1c5c-4e47-9099-395e92db251f', 'TSPE-327'),
	('e931ae8f-e575-4dea-b036-beceef360ae6', 'TSPE-329'),
	('bc0e677f-3ea7-4ee4-9514-b3a37ebdc175', 'TSPE-550'),
	('614d481b-fdf7-43e5-9bec-84aa18aaa493', 'TSPE-328'),
	('7463ee64-823b-4a1d-a678-f5d2528dd96f', 'TSPE-331'),
	('48ed0fea-7b64-46f1-b47f-ccc26158486a', 'TSPE-330'),
	('bd038c3e-e76a-44bb-8152-439a82512fd1', 'TSPE-330'),
	('e3212625-405c-488e-9d6a-493e381e08e1', 'TSPE-339'),
	('2ef75a32-cda6-4083-b2f9-1179aa7bf561', 'TSPE-339'),
	('0678eb00-c693-411c-9c76-db75668b6763', 'TSPE-333'),
	('47610c7f-560e-419d-a367-2814f776ec66', 'TSPE-553'),
	('f93ee7db-8680-4aea-bb8d-50c12b5d3868', 'TSPE-332'),
	('63c1caf8-2f3d-447d-95a9-b04a307cb31f', 'TSPE-332'),
	('177e8d74-d452-4f0b-850c-73d1d08b0ad2', 'TSPE-336'),
	('88d8eb70-3083-4010-bafc-e494a1cf5b9b', 'TSPE-552'),
	('bca34573-e58d-4c99-bf77-6f2f3730a301', 'TSPE-551'),
	('24341535-1e55-4e09-bd1c-0b1a320dc9f8', 'TSPE-339'),
	('97639918-b3d2-45e4-af69-a937fa8f63f4', 'TSPE-339');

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
	if v_presents not in (0, 19) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 19', v_presents;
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

-- ============================================================================
-- Lot 6_series_volumes : nœud et tag de 19 modèle(s)
-- ============================================================================
--   cb29202a « Cours : compter les cubes d'un assemblage » (A-C1-cours-carte-compter-les-cubes.json) → 6-209, sur « Géométrie > Solides »
--   e2317b17 « Vrai ou faux : compter les cubes d'un assemblage » (A-C2-vrai-faux-compter-les-cubes.json) → 6-209, sur « Géométrie > Solides »
--   7ee67c81 « Méthode : compter les cubes d'un assemblage » (A-M1-methode-compter-les-cubes.json) → 6-209, sur « Géométrie > Solides »
--   0d845c87 « Méthode : compléter un assemblage en grand cube » (A-M2-methode-completer-en-grand-cube.json) → 6-209, sur « Géométrie > Solides »
--   1f82ac03 « Cours : les vues d'un assemblage de cubes » (B-C3-cours-carte-les-vues.json) → 6-181, sur « Géométrie > Solides »
--   a6420311 « Vrai ou faux : les vues d'un assemblage de cubes » (B-C4-vrai-faux-les-vues.json) → 6-181, sur « Géométrie > Solides »
--   f1b16f95 « Méthode : quelle vue regarder ? » (B-M3-methode-quelle-vue-regarder.json) → 6-181, sur « Géométrie > Solides »
--   97dbd4bb « Méthode : retrouver un assemblage d'après deux vues » (B-M4-methode-retrouver-d-apres-deux-vues.json) → 6-208, sur « Géométrie > Solides »
--   37f5ce57 « Problème : au plus combien de cubes ? » (C-P1-probleme-au-plus-combien-de-cubes.json) → 6-208, sur « Géométrie > Solides »
--   074f8a7e « Problème : au moins combien de cubes ? » (C-P2-probleme-au-moins-combien-de-cubes.json) → 6-208, sur « Géométrie > Solides »
--   05a6ced1 « Problème : le grand cube peint » (C-P3-probleme-le-grand-cube-peint.json) → 6-209, sur « Géométrie > Solides »
--   cfa73455 « Problème : l'escalier de cubes » (C-P4-probleme-l-escalier-de-cubes.json) → 6-209, sur « Géométrie > Solides »
--   2bbf37c8 « Cours : le centimètre cube » (D-C5-cours-carte-le-centimetre-cube.json) → 6-153, sur « Grandeurs et mesures > Volumes > conversions »
--   bd5e779b « Vrai ou faux : le centimètre cube » (D-C6-vrai-faux-le-centimetre-cube.json) → 6-153, sur « Grandeurs et mesures > Volumes > conversions »
--   96e8030e « Méthode : trouver le volume d'un assemblage de cubes » (E-M5-methode-trouver-un-volume.json) → 6-155, sur « Grandeurs et mesures > Volumes »
--   ca63e4af « Problème : ranger des cubes dans une boîte » (E-P5-probleme-ranger-des-cubes-dans-une-boite.json) → 6-155, sur « Grandeurs et mesures > Volumes »
--   00322414 « Problème : la boîte de sucres » (E-P6-probleme-la-boite-de-sucres.json) → 6-155, sur « Grandeurs et mesures > Volumes »
--   f3dea9f3 « Vrai ou faux : comparer des volumes » (F-C7-vrai-faux-comparer-des-volumes.json) → 6-154, sur « Grandeurs et mesures > Volumes »
--   51fbc503 « Méthode : comparer les volumes de deux assemblages » (F-M6-methode-comparer-deux-volumes.json) → 6-154, sur « Grandeurs et mesures > Volumes »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/6e-series-volumes. État relevé en prod le 2026-12-15.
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
--   from (values ('00322414-3a39-4fcb-ab6a-41e349f01e0c'::uuid), ('05a6ced1-d3a8-447b-be4a-8b7f922f1ba8'::uuid), ('074f8a7e-3330-439c-9311-c6447bd3021b'::uuid), ('0d845c87-5c91-4ef5-9599-b1171495ae5b'::uuid), ('1f82ac03-641c-49fd-b055-05c382f01d7e'::uuid), ('2bbf37c8-15cc-4c7b-910c-a8f000ce3c32'::uuid), ('37f5ce57-6636-45c5-9258-fbfac7af6102'::uuid), ('51fbc503-cc1b-4ea8-ac98-40d575691de8'::uuid), ('7ee67c81-4345-4310-9a1b-154b20b30308'::uuid), ('96e8030e-4c8f-4d87-a3de-858859310d6f'::uuid), ('97dbd4bb-5732-4910-ab7a-a98fe610b122'::uuid), ('a6420311-18d1-4157-818c-3d05ad639cfc'::uuid), ('bd5e779b-3d25-481f-b70c-20ee03fd49c6'::uuid), ('ca63e4af-788d-491a-a0a9-c9d3554877a5'::uuid), ('cb29202a-fdc1-4998-899a-b644bf780c49'::uuid), ('cfa73455-6b3d-4100-91e8-5608dd14846b'::uuid), ('e2317b17-2130-427a-8462-0bf5f89e0489'::uuid), ('f1b16f95-4ddc-46f6-80a7-68e9aa95105c'::uuid), ('f3dea9f3-51a2-46e3-8afa-008deb48c366'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('cb29202a-fdc1-4998-899a-b644bf780c49'::uuid, '6-209'),
-- 	('e2317b17-2130-427a-8462-0bf5f89e0489'::uuid, '6-209'),
-- 	('7ee67c81-4345-4310-9a1b-154b20b30308'::uuid, '6-209'),
-- 	('0d845c87-5c91-4ef5-9599-b1171495ae5b'::uuid, '6-209'),
-- 	('1f82ac03-641c-49fd-b055-05c382f01d7e'::uuid, '6-181'),
-- 	('a6420311-18d1-4157-818c-3d05ad639cfc'::uuid, '6-181'),
-- 	('f1b16f95-4ddc-46f6-80a7-68e9aa95105c'::uuid, '6-181'),
-- 	('97dbd4bb-5732-4910-ab7a-a98fe610b122'::uuid, '6-208'),
-- 	('37f5ce57-6636-45c5-9258-fbfac7af6102'::uuid, '6-208'),
-- 	('074f8a7e-3330-439c-9311-c6447bd3021b'::uuid, '6-208'),
-- 	('05a6ced1-d3a8-447b-be4a-8b7f922f1ba8'::uuid, '6-209'),
-- 	('cfa73455-6b3d-4100-91e8-5608dd14846b'::uuid, '6-209'),
-- 	('2bbf37c8-15cc-4c7b-910c-a8f000ce3c32'::uuid, '6-153'),
-- 	('bd5e779b-3d25-481f-b70c-20ee03fd49c6'::uuid, '6-153'),
-- 	('96e8030e-4c8f-4d87-a3de-858859310d6f'::uuid, '6-155'),
-- 	('ca63e4af-788d-491a-a0a9-c9d3554877a5'::uuid, '6-155'),
-- 	('00322414-3a39-4fcb-ab6a-41e349f01e0c'::uuid, '6-155'),
-- 	('f3dea9f3-51a2-46e3-8afa-008deb48c366'::uuid, '6-154'),
-- 	('51fbc503-cc1b-4ea8-ac98-40d575691de8'::uuid, '6-154')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('cb29202a-fdc1-4998-899a-b644bf780c49'::uuid, 'Géométrie', 'Solides', null::text),
-- 	('e2317b17-2130-427a-8462-0bf5f89e0489'::uuid, 'Géométrie', 'Solides', null::text),
-- 	('7ee67c81-4345-4310-9a1b-154b20b30308'::uuid, 'Géométrie', 'Solides', null::text),
-- 	('0d845c87-5c91-4ef5-9599-b1171495ae5b'::uuid, 'Géométrie', 'Solides', null::text),
-- 	('1f82ac03-641c-49fd-b055-05c382f01d7e'::uuid, 'Géométrie', 'Solides', null::text),
-- 	('a6420311-18d1-4157-818c-3d05ad639cfc'::uuid, 'Géométrie', 'Solides', null::text),
-- 	('f1b16f95-4ddc-46f6-80a7-68e9aa95105c'::uuid, 'Géométrie', 'Solides', null::text),
-- 	('97dbd4bb-5732-4910-ab7a-a98fe610b122'::uuid, 'Géométrie', 'Solides', null::text),
-- 	('37f5ce57-6636-45c5-9258-fbfac7af6102'::uuid, 'Géométrie', 'Solides', null::text),
-- 	('074f8a7e-3330-439c-9311-c6447bd3021b'::uuid, 'Géométrie', 'Solides', null::text),
-- 	('05a6ced1-d3a8-447b-be4a-8b7f922f1ba8'::uuid, 'Géométrie', 'Solides', null::text),
-- 	('cfa73455-6b3d-4100-91e8-5608dd14846b'::uuid, 'Géométrie', 'Solides', null::text),
-- 	('2bbf37c8-15cc-4c7b-910c-a8f000ce3c32'::uuid, 'Grandeurs et mesures', 'Volumes', 'conversions'::text),
-- 	('bd5e779b-3d25-481f-b70c-20ee03fd49c6'::uuid, 'Grandeurs et mesures', 'Volumes', 'conversions'::text),
-- 	('96e8030e-4c8f-4d87-a3de-858859310d6f'::uuid, 'Grandeurs et mesures', 'Volumes', null::text),
-- 	('ca63e4af-788d-491a-a0a9-c9d3554877a5'::uuid, 'Grandeurs et mesures', 'Volumes', null::text),
-- 	('00322414-3a39-4fcb-ab6a-41e349f01e0c'::uuid, 'Grandeurs et mesures', 'Volumes', null::text),
-- 	('f3dea9f3-51a2-46e3-8afa-008deb48c366'::uuid, 'Grandeurs et mesures', 'Volumes', null::text),
-- 	('51fbc503-cc1b-4ea8-ac98-40d575691de8'::uuid, 'Grandeurs et mesures', 'Volumes', null::text)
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
	('cb29202a-fdc1-4998-899a-b644bf780c49', 'Géométrie', 'Solides', null),
	('e2317b17-2130-427a-8462-0bf5f89e0489', 'Géométrie', 'Solides', null),
	('7ee67c81-4345-4310-9a1b-154b20b30308', 'Géométrie', 'Solides', null),
	('0d845c87-5c91-4ef5-9599-b1171495ae5b', 'Géométrie', 'Solides', null),
	('1f82ac03-641c-49fd-b055-05c382f01d7e', 'Géométrie', 'Solides', null),
	('a6420311-18d1-4157-818c-3d05ad639cfc', 'Géométrie', 'Solides', null),
	('f1b16f95-4ddc-46f6-80a7-68e9aa95105c', 'Géométrie', 'Solides', null),
	('97dbd4bb-5732-4910-ab7a-a98fe610b122', 'Géométrie', 'Solides', null),
	('37f5ce57-6636-45c5-9258-fbfac7af6102', 'Géométrie', 'Solides', null),
	('074f8a7e-3330-439c-9311-c6447bd3021b', 'Géométrie', 'Solides', null),
	('05a6ced1-d3a8-447b-be4a-8b7f922f1ba8', 'Géométrie', 'Solides', null),
	('cfa73455-6b3d-4100-91e8-5608dd14846b', 'Géométrie', 'Solides', null),
	('2bbf37c8-15cc-4c7b-910c-a8f000ce3c32', 'Grandeurs et mesures', 'Volumes', 'conversions'),
	('bd5e779b-3d25-481f-b70c-20ee03fd49c6', 'Grandeurs et mesures', 'Volumes', 'conversions'),
	('96e8030e-4c8f-4d87-a3de-858859310d6f', 'Grandeurs et mesures', 'Volumes', null),
	('ca63e4af-788d-491a-a0a9-c9d3554877a5', 'Grandeurs et mesures', 'Volumes', null),
	('00322414-3a39-4fcb-ab6a-41e349f01e0c', 'Grandeurs et mesures', 'Volumes', null),
	('f3dea9f3-51a2-46e3-8afa-008deb48c366', 'Grandeurs et mesures', 'Volumes', null),
	('51fbc503-cc1b-4ea8-ac98-40d575691de8', 'Grandeurs et mesures', 'Volumes', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('cb29202a-fdc1-4998-899a-b644bf780c49', '6-209'),
	('e2317b17-2130-427a-8462-0bf5f89e0489', '6-209'),
	('7ee67c81-4345-4310-9a1b-154b20b30308', '6-209'),
	('0d845c87-5c91-4ef5-9599-b1171495ae5b', '6-209'),
	('1f82ac03-641c-49fd-b055-05c382f01d7e', '6-181'),
	('a6420311-18d1-4157-818c-3d05ad639cfc', '6-181'),
	('f1b16f95-4ddc-46f6-80a7-68e9aa95105c', '6-181'),
	('97dbd4bb-5732-4910-ab7a-a98fe610b122', '6-208'),
	('37f5ce57-6636-45c5-9258-fbfac7af6102', '6-208'),
	('074f8a7e-3330-439c-9311-c6447bd3021b', '6-208'),
	('05a6ced1-d3a8-447b-be4a-8b7f922f1ba8', '6-209'),
	('cfa73455-6b3d-4100-91e8-5608dd14846b', '6-209'),
	('2bbf37c8-15cc-4c7b-910c-a8f000ce3c32', '6-153'),
	('bd5e779b-3d25-481f-b70c-20ee03fd49c6', '6-153'),
	('96e8030e-4c8f-4d87-a3de-858859310d6f', '6-155'),
	('ca63e4af-788d-491a-a0a9-c9d3554877a5', '6-155'),
	('00322414-3a39-4fcb-ab6a-41e349f01e0c', '6-155'),
	('f3dea9f3-51a2-46e3-8afa-008deb48c366', '6-154'),
	('51fbc503-cc1b-4ea8-ac98-40d575691de8', '6-154');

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

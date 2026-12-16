-- ============================================================================
-- Lot 3_series_espace : nœud et tag de 21 modèle(s)
-- ============================================================================
--   3d996f57 « Longueur d'un grand cercle » (A1-longueur-d-un-grand-cercle.json) → 3-019, sur « Géométrie > Solides > propriétés »
--   56ea5a2b « Aire de la section d'un pavé » (A2-aire-de-la-section-d-un-pave.json) → 3-020, sur « Géométrie > Solides > sections planes »
--   33d2af21 « Largeur de la section d'un cylindre parallèle à son axe » (A3-largeur-de-la-section-d-un-cylindre.json) → 3-020, sur « Géométrie > Solides > sections planes »
--   48e489f0 « Distance du centre au plan d'une section de boule » (A4-distance-du-centre-au-plan-de-section.json) → 3-020, sur « Géométrie > Solides > sections planes »
--   936f5f36 « Volume d'une boule en litres ou en cm³ » (A5-volume-d-une-boule-en-litres.json) → 3-021, sur « Grandeurs et mesures > Volumes > boule »
--   d9609e00 « Carte : sphère et boule » (C1-cours-carte-sphere-et-boule.json) → 3-018, sur « Géométrie > Solides > propriétés »
--   a8ce09fb « Cours : vrai ou faux sur la sphère et la boule » (C2-cours-vrai-faux-sphere-et-boule.json) → 3-019, sur « Géométrie > Solides > propriétés »
--   9018bbe4 « Carte : sections du pavé et du cylindre » (C3-cours-carte-sections-pave-cylindre.json) → 3-020, sur « Géométrie > Solides > sections planes »
--   c727b4b7 « Cours : vrai ou faux sur les sections du pavé et du cylindre » (C4-cours-vrai-faux-sections-pave-cylindre.json) → 3-020, sur « Géométrie > Solides > sections planes »
--   2db8bbd2 « Carte : section d'une boule » (C5-cours-carte-section-d-une-boule.json) → 3-020, sur « Géométrie > Solides > sections planes »
--   1ab02b1e « Cours : vrai ou faux sur la section d'une boule » (C6-cours-vrai-faux-section-d-une-boule.json) → 3-020, sur « Géométrie > Solides > sections planes »
--   338d8581 « Carte : volume d'une boule » (C7-cours-carte-volume-d-une-boule.json) → 3-021, sur « Grandeurs et mesures > Volumes > boule »
--   39b74e3b « Cours : la formule du volume d'une boule » (C8-cours-formule-du-volume-d-une-boule.json) → 3-021, sur « Grandeurs et mesures > Volumes > boule »
--   6bffab1b « Méthode : dimensions d'une section de pavé ou de cylindre » (M1-methode-dimensions-d-une-section.json) → 3-020, sur « Géométrie > Solides > sections planes »
--   cbf16d31 « Méthode : le triangle rectangle d'une section de boule » (M2-methode-le-triangle-d-une-section-de-boule.json) → 3-020, sur « Géométrie > Solides > sections planes »
--   d4ab52f9 « Méthode : les étapes pour le rayon d'une section de boule » (M3-methode-ranger-rayon-section-boule.json) → 3-020, sur « Géométrie > Solides > sections planes »
--   bc10dc8d « Méthode : avant et après la formule du volume d'une boule » (M4-methode-avant-et-apres-la-formule.json) → 3-021, sur « Grandeurs et mesures > Volumes > boule »
--   e3cd2a18 « Problème : le rayon d'un parallèle terrestre » (P1-probleme-rayon-d-un-parallele.json) → 3-020, sur « Géométrie > Solides > sections planes »
--   5f965c4c « Problème : la surface de l'eau dans un bol » (P2-probleme-surface-de-l-eau-dans-un-bol.json) → 3-020, sur « Géométrie > Solides > sections planes »
--   85da741b « Problème : combien de boules de glace ? » (P3-probleme-combien-de-boules-de-glace.json) → 3-021, sur « Grandeurs et mesures > Volumes > boule »
--   3a22f8b7 « Problème : l'eau monte dans le verre » (P4-probleme-l-eau-monte-dans-le-verre.json) → 3-021, sur « Grandeurs et mesures > Volumes > boule »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3-series-espace. État relevé en prod le 2026-12-16.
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
--   from (values ('1ab02b1e-0854-42b4-8ba0-411b7d1de80a'::uuid), ('2db8bbd2-871e-4116-8839-3de3023d7199'::uuid), ('338d8581-573c-42d6-b21e-789d5adbf3cb'::uuid), ('33d2af21-b9ce-4b0c-bd6b-de0328f81e28'::uuid), ('39b74e3b-80a0-415d-8dcb-1ec58a5b5c9f'::uuid), ('3a22f8b7-639d-423c-b8f7-34857c11eb12'::uuid), ('3d996f57-461a-42bf-9028-2c60bccd62fb'::uuid), ('48e489f0-3f06-4ea5-8517-fd9b2c79d403'::uuid), ('56ea5a2b-390d-4203-9fc8-209c266ea8ae'::uuid), ('5f965c4c-613b-4dfb-9996-55ddd19f68b1'::uuid), ('6bffab1b-6107-4593-b15f-d3011c28276b'::uuid), ('85da741b-9366-47db-a680-7363af94424d'::uuid), ('9018bbe4-3217-4cfb-bf49-4edaff1b272f'::uuid), ('936f5f36-fbf9-440e-be47-c38895b8ea88'::uuid), ('a8ce09fb-84cb-4dda-a7bc-085290ca4d0f'::uuid), ('bc10dc8d-fe4d-4fab-873e-98168d50f1ed'::uuid), ('c727b4b7-e96e-48b1-b5f9-20e9fb1e9f7b'::uuid), ('cbf16d31-6d64-4750-8e72-1918ec82fc6c'::uuid), ('d4ab52f9-7291-4433-93b0-842dfbba45ff'::uuid), ('d9609e00-ebb7-4be1-b5ee-caa505c97774'::uuid), ('e3cd2a18-23dd-4f5b-8286-094a9de9268c'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('3d996f57-461a-42bf-9028-2c60bccd62fb'::uuid, '3-019'),
-- 	('56ea5a2b-390d-4203-9fc8-209c266ea8ae'::uuid, '3-020'),
-- 	('33d2af21-b9ce-4b0c-bd6b-de0328f81e28'::uuid, '3-020'),
-- 	('48e489f0-3f06-4ea5-8517-fd9b2c79d403'::uuid, '3-020'),
-- 	('936f5f36-fbf9-440e-be47-c38895b8ea88'::uuid, '3-021'),
-- 	('d9609e00-ebb7-4be1-b5ee-caa505c97774'::uuid, '3-018'),
-- 	('a8ce09fb-84cb-4dda-a7bc-085290ca4d0f'::uuid, '3-019'),
-- 	('9018bbe4-3217-4cfb-bf49-4edaff1b272f'::uuid, '3-020'),
-- 	('c727b4b7-e96e-48b1-b5f9-20e9fb1e9f7b'::uuid, '3-020'),
-- 	('2db8bbd2-871e-4116-8839-3de3023d7199'::uuid, '3-020'),
-- 	('1ab02b1e-0854-42b4-8ba0-411b7d1de80a'::uuid, '3-020'),
-- 	('338d8581-573c-42d6-b21e-789d5adbf3cb'::uuid, '3-021'),
-- 	('39b74e3b-80a0-415d-8dcb-1ec58a5b5c9f'::uuid, '3-021'),
-- 	('6bffab1b-6107-4593-b15f-d3011c28276b'::uuid, '3-020'),
-- 	('cbf16d31-6d64-4750-8e72-1918ec82fc6c'::uuid, '3-020'),
-- 	('d4ab52f9-7291-4433-93b0-842dfbba45ff'::uuid, '3-020'),
-- 	('bc10dc8d-fe4d-4fab-873e-98168d50f1ed'::uuid, '3-021'),
-- 	('e3cd2a18-23dd-4f5b-8286-094a9de9268c'::uuid, '3-020'),
-- 	('5f965c4c-613b-4dfb-9996-55ddd19f68b1'::uuid, '3-020'),
-- 	('85da741b-9366-47db-a680-7363af94424d'::uuid, '3-021'),
-- 	('3a22f8b7-639d-423c-b8f7-34857c11eb12'::uuid, '3-021')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('3d996f57-461a-42bf-9028-2c60bccd62fb'::uuid, 'Géométrie', 'Solides', 'propriétés'::text),
-- 	('56ea5a2b-390d-4203-9fc8-209c266ea8ae'::uuid, 'Géométrie', 'Solides', 'sections planes'::text),
-- 	('33d2af21-b9ce-4b0c-bd6b-de0328f81e28'::uuid, 'Géométrie', 'Solides', 'sections planes'::text),
-- 	('48e489f0-3f06-4ea5-8517-fd9b2c79d403'::uuid, 'Géométrie', 'Solides', 'sections planes'::text),
-- 	('936f5f36-fbf9-440e-be47-c38895b8ea88'::uuid, 'Grandeurs et mesures', 'Volumes', 'boule'::text),
-- 	('d9609e00-ebb7-4be1-b5ee-caa505c97774'::uuid, 'Géométrie', 'Solides', 'propriétés'::text),
-- 	('a8ce09fb-84cb-4dda-a7bc-085290ca4d0f'::uuid, 'Géométrie', 'Solides', 'propriétés'::text),
-- 	('9018bbe4-3217-4cfb-bf49-4edaff1b272f'::uuid, 'Géométrie', 'Solides', 'sections planes'::text),
-- 	('c727b4b7-e96e-48b1-b5f9-20e9fb1e9f7b'::uuid, 'Géométrie', 'Solides', 'sections planes'::text),
-- 	('2db8bbd2-871e-4116-8839-3de3023d7199'::uuid, 'Géométrie', 'Solides', 'sections planes'::text),
-- 	('1ab02b1e-0854-42b4-8ba0-411b7d1de80a'::uuid, 'Géométrie', 'Solides', 'sections planes'::text),
-- 	('338d8581-573c-42d6-b21e-789d5adbf3cb'::uuid, 'Grandeurs et mesures', 'Volumes', 'boule'::text),
-- 	('39b74e3b-80a0-415d-8dcb-1ec58a5b5c9f'::uuid, 'Grandeurs et mesures', 'Volumes', 'boule'::text),
-- 	('6bffab1b-6107-4593-b15f-d3011c28276b'::uuid, 'Géométrie', 'Solides', 'sections planes'::text),
-- 	('cbf16d31-6d64-4750-8e72-1918ec82fc6c'::uuid, 'Géométrie', 'Solides', 'sections planes'::text),
-- 	('d4ab52f9-7291-4433-93b0-842dfbba45ff'::uuid, 'Géométrie', 'Solides', 'sections planes'::text),
-- 	('bc10dc8d-fe4d-4fab-873e-98168d50f1ed'::uuid, 'Grandeurs et mesures', 'Volumes', 'boule'::text),
-- 	('e3cd2a18-23dd-4f5b-8286-094a9de9268c'::uuid, 'Géométrie', 'Solides', 'sections planes'::text),
-- 	('5f965c4c-613b-4dfb-9996-55ddd19f68b1'::uuid, 'Géométrie', 'Solides', 'sections planes'::text),
-- 	('85da741b-9366-47db-a680-7363af94424d'::uuid, 'Grandeurs et mesures', 'Volumes', 'boule'::text),
-- 	('3a22f8b7-639d-423c-b8f7-34857c11eb12'::uuid, 'Grandeurs et mesures', 'Volumes', 'boule'::text)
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
	('3d996f57-461a-42bf-9028-2c60bccd62fb', 'Géométrie', 'Solides', 'propriétés'),
	('56ea5a2b-390d-4203-9fc8-209c266ea8ae', 'Géométrie', 'Solides', 'sections planes'),
	('33d2af21-b9ce-4b0c-bd6b-de0328f81e28', 'Géométrie', 'Solides', 'sections planes'),
	('48e489f0-3f06-4ea5-8517-fd9b2c79d403', 'Géométrie', 'Solides', 'sections planes'),
	('936f5f36-fbf9-440e-be47-c38895b8ea88', 'Grandeurs et mesures', 'Volumes', 'boule'),
	('d9609e00-ebb7-4be1-b5ee-caa505c97774', 'Géométrie', 'Solides', 'propriétés'),
	('a8ce09fb-84cb-4dda-a7bc-085290ca4d0f', 'Géométrie', 'Solides', 'propriétés'),
	('9018bbe4-3217-4cfb-bf49-4edaff1b272f', 'Géométrie', 'Solides', 'sections planes'),
	('c727b4b7-e96e-48b1-b5f9-20e9fb1e9f7b', 'Géométrie', 'Solides', 'sections planes'),
	('2db8bbd2-871e-4116-8839-3de3023d7199', 'Géométrie', 'Solides', 'sections planes'),
	('1ab02b1e-0854-42b4-8ba0-411b7d1de80a', 'Géométrie', 'Solides', 'sections planes'),
	('338d8581-573c-42d6-b21e-789d5adbf3cb', 'Grandeurs et mesures', 'Volumes', 'boule'),
	('39b74e3b-80a0-415d-8dcb-1ec58a5b5c9f', 'Grandeurs et mesures', 'Volumes', 'boule'),
	('6bffab1b-6107-4593-b15f-d3011c28276b', 'Géométrie', 'Solides', 'sections planes'),
	('cbf16d31-6d64-4750-8e72-1918ec82fc6c', 'Géométrie', 'Solides', 'sections planes'),
	('d4ab52f9-7291-4433-93b0-842dfbba45ff', 'Géométrie', 'Solides', 'sections planes'),
	('bc10dc8d-fe4d-4fab-873e-98168d50f1ed', 'Grandeurs et mesures', 'Volumes', 'boule'),
	('e3cd2a18-23dd-4f5b-8286-094a9de9268c', 'Géométrie', 'Solides', 'sections planes'),
	('5f965c4c-613b-4dfb-9996-55ddd19f68b1', 'Géométrie', 'Solides', 'sections planes'),
	('85da741b-9366-47db-a680-7363af94424d', 'Grandeurs et mesures', 'Volumes', 'boule'),
	('3a22f8b7-639d-423c-b8f7-34857c11eb12', 'Grandeurs et mesures', 'Volumes', 'boule');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('3d996f57-461a-42bf-9028-2c60bccd62fb', '3-019'),
	('56ea5a2b-390d-4203-9fc8-209c266ea8ae', '3-020'),
	('33d2af21-b9ce-4b0c-bd6b-de0328f81e28', '3-020'),
	('48e489f0-3f06-4ea5-8517-fd9b2c79d403', '3-020'),
	('936f5f36-fbf9-440e-be47-c38895b8ea88', '3-021'),
	('d9609e00-ebb7-4be1-b5ee-caa505c97774', '3-018'),
	('a8ce09fb-84cb-4dda-a7bc-085290ca4d0f', '3-019'),
	('9018bbe4-3217-4cfb-bf49-4edaff1b272f', '3-020'),
	('c727b4b7-e96e-48b1-b5f9-20e9fb1e9f7b', '3-020'),
	('2db8bbd2-871e-4116-8839-3de3023d7199', '3-020'),
	('1ab02b1e-0854-42b4-8ba0-411b7d1de80a', '3-020'),
	('338d8581-573c-42d6-b21e-789d5adbf3cb', '3-021'),
	('39b74e3b-80a0-415d-8dcb-1ec58a5b5c9f', '3-021'),
	('6bffab1b-6107-4593-b15f-d3011c28276b', '3-020'),
	('cbf16d31-6d64-4750-8e72-1918ec82fc6c', '3-020'),
	('d4ab52f9-7291-4433-93b0-842dfbba45ff', '3-020'),
	('bc10dc8d-fe4d-4fab-873e-98168d50f1ed', '3-021'),
	('e3cd2a18-23dd-4f5b-8286-094a9de9268c', '3-020'),
	('5f965c4c-613b-4dfb-9996-55ddd19f68b1', '3-020'),
	('85da741b-9366-47db-a680-7363af94424d', '3-021'),
	('3a22f8b7-639d-423c-b8f7-34857c11eb12', '3-021');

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
	if v_presents not in (0, 21) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 21', v_presents;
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

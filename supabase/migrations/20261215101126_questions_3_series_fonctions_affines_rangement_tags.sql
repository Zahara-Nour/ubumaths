-- ============================================================================
-- Lot questions_3_series_fonctions_affines : nœud et tag de 11 modèle(s)
-- ============================================================================
--   6dbcc10a « Cours : la fonction affine » (C1-cours-carte-fonction-affine.json) → 3-044, sur « Fonctions > Fonctions affines > expression et droite »
--   7a596506 « Cours : vrai ou faux sur les fonctions affines » (C2-cours-vrai-faux-fonction-affine.json) → 3-044, sur « Fonctions > Fonctions affines > expression et droite »
--   c6a30a08 « Cours : vrai ou faux sur la droite d'une fonction affine » (C3-cours-vrai-faux-droite-fonction-affine.json) → 3-044, sur « Fonctions > Fonctions affines > expression et droite »
--   d4886570 « Cours : lire a et b sur la droite d'une fonction affine » (C4-cours-carte-lire-a-et-b.json) → 3-067, sur « Fonctions > Fonctions affines > coefficient directeur et ordonnée à l'origine »
--   5f352295 « Cours : vrai ou faux, lire a et b sur une droite » (C5-cours-vrai-faux-lire-a-et-b.json) → 3-067, sur « Fonctions > Fonctions affines > coefficient directeur et ordonnée à l'origine »
--   d2f5d635 « Méthode : expression d'une fonction affine, que faire ? » (M1-methode-expression-fonction-affine.json) → 3-044, sur « Fonctions > Fonctions affines > expression et droite »
--   3b107d4d « Méthode : quels points pour tracer la droite d'une fonction affine ? » (M2-methode-points-pour-tracer-fonction-affine.json) → 3-044, sur « Fonctions > Fonctions affines > expression et droite »
--   bd86ee42 « Méthode : lire a et b sur la droite d'une fonction affine » (M3-methode-lire-a-et-b.json) → 3-067, sur « Fonctions > Fonctions affines > coefficient directeur et ordonnée à l'origine »
--   1250978f « Problème : un tarif affine, image et antécédent » (P1-probleme-tarif-affine.json) → 3-066, sur « Fonctions > Fonctions affines > expression et droite »
--   d65fe544 « Problème : comparer deux tarifs » (P2-probleme-comparer-deux-tarifs.json) → 3-066, sur « Fonctions > Fonctions affines > expression et droite »
--   8df7498a « Problème : lire a et b sur une droite en contexte » (P3-probleme-lire-a-et-b-en-contexte.json) → 3-067, sur « Fonctions > Fonctions affines > coefficient directeur et ordonnée à l'origine »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3-series-fonctions-affines. État relevé en prod le 2026-12-15.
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
--   from (values ('1250978f-1852-469b-970b-365d060fb3dc'::uuid), ('3b107d4d-297e-432a-81be-af9e0690a2af'::uuid), ('5f352295-0c9e-4a18-9c98-8b423d04886b'::uuid), ('6dbcc10a-9b41-459a-96c4-67782b1e190b'::uuid), ('7a596506-330a-49f4-aa16-3dbb3e0e1c75'::uuid), ('8df7498a-57b2-484f-b1cd-941206c3a6db'::uuid), ('bd86ee42-a529-43fb-ae24-a3d15265f719'::uuid), ('c6a30a08-357b-4766-9e1d-b31a9aadf644'::uuid), ('d2f5d635-07c8-45b2-907d-9d53993ca472'::uuid), ('d4886570-635f-40b1-a0ed-5e781a9c9a30'::uuid), ('d65fe544-5d34-44ee-aa50-be49d40ae126'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('6dbcc10a-9b41-459a-96c4-67782b1e190b'::uuid, '3-044'),
-- 	('7a596506-330a-49f4-aa16-3dbb3e0e1c75'::uuid, '3-044'),
-- 	('c6a30a08-357b-4766-9e1d-b31a9aadf644'::uuid, '3-044'),
-- 	('d4886570-635f-40b1-a0ed-5e781a9c9a30'::uuid, '3-067'),
-- 	('5f352295-0c9e-4a18-9c98-8b423d04886b'::uuid, '3-067'),
-- 	('d2f5d635-07c8-45b2-907d-9d53993ca472'::uuid, '3-044'),
-- 	('3b107d4d-297e-432a-81be-af9e0690a2af'::uuid, '3-044'),
-- 	('bd86ee42-a529-43fb-ae24-a3d15265f719'::uuid, '3-067'),
-- 	('1250978f-1852-469b-970b-365d060fb3dc'::uuid, '3-066'),
-- 	('d65fe544-5d34-44ee-aa50-be49d40ae126'::uuid, '3-066'),
-- 	('8df7498a-57b2-484f-b1cd-941206c3a6db'::uuid, '3-067')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('6dbcc10a-9b41-459a-96c4-67782b1e190b'::uuid, 'Fonctions', 'Fonctions affines', 'expression et droite'::text),
-- 	('7a596506-330a-49f4-aa16-3dbb3e0e1c75'::uuid, 'Fonctions', 'Fonctions affines', 'expression et droite'::text),
-- 	('c6a30a08-357b-4766-9e1d-b31a9aadf644'::uuid, 'Fonctions', 'Fonctions affines', 'expression et droite'::text),
-- 	('d4886570-635f-40b1-a0ed-5e781a9c9a30'::uuid, 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'::text),
-- 	('5f352295-0c9e-4a18-9c98-8b423d04886b'::uuid, 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'::text),
-- 	('d2f5d635-07c8-45b2-907d-9d53993ca472'::uuid, 'Fonctions', 'Fonctions affines', 'expression et droite'::text),
-- 	('3b107d4d-297e-432a-81be-af9e0690a2af'::uuid, 'Fonctions', 'Fonctions affines', 'expression et droite'::text),
-- 	('bd86ee42-a529-43fb-ae24-a3d15265f719'::uuid, 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'::text),
-- 	('1250978f-1852-469b-970b-365d060fb3dc'::uuid, 'Fonctions', 'Fonctions affines', 'expression et droite'::text),
-- 	('d65fe544-5d34-44ee-aa50-be49d40ae126'::uuid, 'Fonctions', 'Fonctions affines', 'expression et droite'::text),
-- 	('8df7498a-57b2-484f-b1cd-941206c3a6db'::uuid, 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'::text)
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
	('6dbcc10a-9b41-459a-96c4-67782b1e190b', 'Fonctions', 'Fonctions affines', 'expression et droite'),
	('7a596506-330a-49f4-aa16-3dbb3e0e1c75', 'Fonctions', 'Fonctions affines', 'expression et droite'),
	('c6a30a08-357b-4766-9e1d-b31a9aadf644', 'Fonctions', 'Fonctions affines', 'expression et droite'),
	('d4886570-635f-40b1-a0ed-5e781a9c9a30', 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'),
	('5f352295-0c9e-4a18-9c98-8b423d04886b', 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'),
	('d2f5d635-07c8-45b2-907d-9d53993ca472', 'Fonctions', 'Fonctions affines', 'expression et droite'),
	('3b107d4d-297e-432a-81be-af9e0690a2af', 'Fonctions', 'Fonctions affines', 'expression et droite'),
	('bd86ee42-a529-43fb-ae24-a3d15265f719', 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'),
	('1250978f-1852-469b-970b-365d060fb3dc', 'Fonctions', 'Fonctions affines', 'expression et droite'),
	('d65fe544-5d34-44ee-aa50-be49d40ae126', 'Fonctions', 'Fonctions affines', 'expression et droite'),
	('8df7498a-57b2-484f-b1cd-941206c3a6db', 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('6dbcc10a-9b41-459a-96c4-67782b1e190b', '3-044'),
	('7a596506-330a-49f4-aa16-3dbb3e0e1c75', '3-044'),
	('c6a30a08-357b-4766-9e1d-b31a9aadf644', '3-044'),
	('d4886570-635f-40b1-a0ed-5e781a9c9a30', '3-067'),
	('5f352295-0c9e-4a18-9c98-8b423d04886b', '3-067'),
	('d2f5d635-07c8-45b2-907d-9d53993ca472', '3-044'),
	('3b107d4d-297e-432a-81be-af9e0690a2af', '3-044'),
	('bd86ee42-a529-43fb-ae24-a3d15265f719', '3-067'),
	('1250978f-1852-469b-970b-365d060fb3dc', '3-066'),
	('d65fe544-5d34-44ee-aa50-be49d40ae126', '3-066'),
	('8df7498a-57b2-484f-b1cd-941206c3a6db', '3-067');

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
	if v_presents not in (0, 11) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 11', v_presents;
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

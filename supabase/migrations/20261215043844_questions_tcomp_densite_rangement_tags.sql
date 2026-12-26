-- ============================================================================
-- Lot tcomp_densite : nœud et tag de 13 modèle(s)
-- ============================================================================
--   845f312e « Cours : la loi à densité (carte) » (w01-cours-carte-la-loi-a-densite.json) → TCOMP-308, sur « Probabilités > Autres lois > densité et aire »
--   2e344d57 « Méthode : loi à densité, quelle démarche ? » (w02-methode-loi-a-densite-quelle-demarche.json) → TCOMP-314, sur « Probabilités > Autres lois > densité et aire »
--   720d9824 « Loi à densité : une probabilité par une intégrale » (w03-loi-a-densite-une-probabilite-par-une-integrale.json) → TCOMP-315, sur « Probabilités > Autres lois > densité et aire »
--   f5635e02 « Cours : la fonction de répartition (carte) » (w04-cours-carte-la-fonction-de-repartition.json) → TCOMP-309, sur « Probabilités > Autres lois > fonction de répartition »
--   e79af423 « Cours : espérance et variance d'une loi à densité (carte) » (w05-cours-carte-esperance-et-variance-d-une-loi-a-densite.json) → TCOMP-310, sur « Probabilités > Autres lois > espérance et variance »
--   b2e17f9d « Cours : la loi uniforme sur [a ; b] (carte) » (w06-cours-carte-la-loi-uniforme.json) → TCOMP-311, sur « Probabilités > Autres lois > loi uniforme continue »
--   46865530 « Cours : la loi uniforme sur [a ; b] (choix) » (w07-cours-la-loi-uniforme-choix.json) → TCOMP-373, sur « Probabilités > Autres lois > loi uniforme continue »
--   3d3327df « Problème : temps d'attente et loi uniforme » (w08-probleme-temps-d-attente-et-loi-uniforme.json) → TCOMP-372, sur « Probabilités > Autres lois > loi uniforme continue »
--   aaf28d57 « Cours : la loi exponentielle (carte) » (w09-cours-carte-la-loi-exponentielle.json) → TCOMP-312, sur « Probabilités > Autres lois > loi exponentielle »
--   b49baba0 « Cours : la loi exponentielle (choix) » (w10-cours-la-loi-exponentielle-choix.json) → TCOMP-376, sur « Probabilités > Autres lois > loi exponentielle »
--   01a856f8 « Problème : durée de vie et loi exponentielle » (w11-probleme-duree-de-vie-et-loi-exponentielle.json) → TCOMP-375, sur « Probabilités > Autres lois > loi exponentielle »
--   48bbed24 « Simuler un lancer de dé avec random() » (w12-simuler-un-lancer-de-de-avec-random.json) → TCOMP-317, sur « Statistiques > Échantillonnage > simulation »
--   727bbce8 « Simuler une loi exponentielle avec random() » (w13-simuler-une-loi-exponentielle-avec-random.json) → TCOMP-312, sur « Probabilités > Autres lois > loi exponentielle »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-series-densite. État relevé en prod le 2026-12-15.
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
--   from (values ('01a856f8-fd5d-4354-a2e9-5d80d74ece45'::uuid), ('2e344d57-eba3-4b3a-bd17-ab61416cd8eb'::uuid), ('3d3327df-4f2c-4fca-869b-e7514705b61d'::uuid), ('46865530-787a-4fb4-8b43-9acd1e06d01b'::uuid), ('48bbed24-eefe-42a6-8ec6-43719baf128b'::uuid), ('720d9824-67cd-4cbe-8d18-8f7ad1bd6d56'::uuid), ('727bbce8-e5ea-486b-b83c-03e019dd8549'::uuid), ('845f312e-c5b7-47f9-a26e-9806a521fa3d'::uuid), ('aaf28d57-e13d-4aa5-92bd-06fea808625e'::uuid), ('b2e17f9d-1dec-453e-9481-d4238ccf6c8e'::uuid), ('b49baba0-ba41-4982-b385-39fdb75626e0'::uuid), ('e79af423-a711-4328-9481-94bdedaace17'::uuid), ('f5635e02-6e69-40b8-a00e-235ca68e066e'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('845f312e-c5b7-47f9-a26e-9806a521fa3d'::uuid, 'TCOMP-308'),
-- 	('2e344d57-eba3-4b3a-bd17-ab61416cd8eb'::uuid, 'TCOMP-314'),
-- 	('720d9824-67cd-4cbe-8d18-8f7ad1bd6d56'::uuid, 'TCOMP-315'),
-- 	('f5635e02-6e69-40b8-a00e-235ca68e066e'::uuid, 'TCOMP-309'),
-- 	('e79af423-a711-4328-9481-94bdedaace17'::uuid, 'TCOMP-310'),
-- 	('b2e17f9d-1dec-453e-9481-d4238ccf6c8e'::uuid, 'TCOMP-311'),
-- 	('46865530-787a-4fb4-8b43-9acd1e06d01b'::uuid, 'TCOMP-373'),
-- 	('3d3327df-4f2c-4fca-869b-e7514705b61d'::uuid, 'TCOMP-372'),
-- 	('aaf28d57-e13d-4aa5-92bd-06fea808625e'::uuid, 'TCOMP-312'),
-- 	('b49baba0-ba41-4982-b385-39fdb75626e0'::uuid, 'TCOMP-376'),
-- 	('01a856f8-fd5d-4354-a2e9-5d80d74ece45'::uuid, 'TCOMP-375'),
-- 	('48bbed24-eefe-42a6-8ec6-43719baf128b'::uuid, 'TCOMP-317'),
-- 	('727bbce8-e5ea-486b-b83c-03e019dd8549'::uuid, 'TCOMP-312')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('845f312e-c5b7-47f9-a26e-9806a521fa3d'::uuid, 'Probabilités', 'Autres lois', 'densité et aire'::text),
-- 	('2e344d57-eba3-4b3a-bd17-ab61416cd8eb'::uuid, 'Probabilités', 'Autres lois', 'densité et aire'::text),
-- 	('720d9824-67cd-4cbe-8d18-8f7ad1bd6d56'::uuid, 'Probabilités', 'Autres lois', 'densité et aire'::text),
-- 	('f5635e02-6e69-40b8-a00e-235ca68e066e'::uuid, 'Probabilités', 'Autres lois', 'fonction de répartition'::text),
-- 	('e79af423-a711-4328-9481-94bdedaace17'::uuid, 'Probabilités', 'Autres lois', 'espérance et variance'::text),
-- 	('b2e17f9d-1dec-453e-9481-d4238ccf6c8e'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme continue'::text),
-- 	('46865530-787a-4fb4-8b43-9acd1e06d01b'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme continue'::text),
-- 	('3d3327df-4f2c-4fca-869b-e7514705b61d'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme continue'::text),
-- 	('aaf28d57-e13d-4aa5-92bd-06fea808625e'::uuid, 'Probabilités', 'Autres lois', 'loi exponentielle'::text),
-- 	('b49baba0-ba41-4982-b385-39fdb75626e0'::uuid, 'Probabilités', 'Autres lois', 'loi exponentielle'::text),
-- 	('01a856f8-fd5d-4354-a2e9-5d80d74ece45'::uuid, 'Probabilités', 'Autres lois', 'loi exponentielle'::text),
-- 	('48bbed24-eefe-42a6-8ec6-43719baf128b'::uuid, 'Statistiques', 'Échantillonnage', 'simulation'::text),
-- 	('727bbce8-e5ea-486b-b83c-03e019dd8549'::uuid, 'Probabilités', 'Autres lois', 'loi exponentielle'::text)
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
	('845f312e-c5b7-47f9-a26e-9806a521fa3d', 'Probabilités', 'Autres lois', 'densité et aire'),
	('2e344d57-eba3-4b3a-bd17-ab61416cd8eb', 'Probabilités', 'Autres lois', 'densité et aire'),
	('720d9824-67cd-4cbe-8d18-8f7ad1bd6d56', 'Probabilités', 'Autres lois', 'densité et aire'),
	('f5635e02-6e69-40b8-a00e-235ca68e066e', 'Probabilités', 'Autres lois', 'fonction de répartition'),
	('e79af423-a711-4328-9481-94bdedaace17', 'Probabilités', 'Autres lois', 'espérance et variance'),
	('b2e17f9d-1dec-453e-9481-d4238ccf6c8e', 'Probabilités', 'Autres lois', 'loi uniforme continue'),
	('46865530-787a-4fb4-8b43-9acd1e06d01b', 'Probabilités', 'Autres lois', 'loi uniforme continue'),
	('3d3327df-4f2c-4fca-869b-e7514705b61d', 'Probabilités', 'Autres lois', 'loi uniforme continue'),
	('aaf28d57-e13d-4aa5-92bd-06fea808625e', 'Probabilités', 'Autres lois', 'loi exponentielle'),
	('b49baba0-ba41-4982-b385-39fdb75626e0', 'Probabilités', 'Autres lois', 'loi exponentielle'),
	('01a856f8-fd5d-4354-a2e9-5d80d74ece45', 'Probabilités', 'Autres lois', 'loi exponentielle'),
	('48bbed24-eefe-42a6-8ec6-43719baf128b', 'Statistiques', 'Échantillonnage', 'simulation'),
	('727bbce8-e5ea-486b-b83c-03e019dd8549', 'Probabilités', 'Autres lois', 'loi exponentielle');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('845f312e-c5b7-47f9-a26e-9806a521fa3d', 'TCOMP-308'),
	('2e344d57-eba3-4b3a-bd17-ab61416cd8eb', 'TCOMP-314'),
	('720d9824-67cd-4cbe-8d18-8f7ad1bd6d56', 'TCOMP-315'),
	('f5635e02-6e69-40b8-a00e-235ca68e066e', 'TCOMP-309'),
	('e79af423-a711-4328-9481-94bdedaace17', 'TCOMP-310'),
	('b2e17f9d-1dec-453e-9481-d4238ccf6c8e', 'TCOMP-311'),
	('46865530-787a-4fb4-8b43-9acd1e06d01b', 'TCOMP-373'),
	('3d3327df-4f2c-4fca-869b-e7514705b61d', 'TCOMP-372'),
	('aaf28d57-e13d-4aa5-92bd-06fea808625e', 'TCOMP-312'),
	('b49baba0-ba41-4982-b385-39fdb75626e0', 'TCOMP-376'),
	('01a856f8-fd5d-4354-a2e9-5d80d74ece45', 'TCOMP-375'),
	('48bbed24-eefe-42a6-8ec6-43719baf128b', 'TCOMP-317'),
	('727bbce8-e5ea-486b-b83c-03e019dd8549', 'TCOMP-312');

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
	if v_presents not in (0, 13) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 13', v_presents;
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

-- ============================================================================
-- Lot series_2de_reference : nœud et tag de 17 modèle(s)
-- ============================================================================
--   a491a380 « Résoudre 1/x = k par le calcul » (A2-resoudre-inverse-egal-k-par-le-calcul.json) → 2-464, sur « Fonctions > Fonction inverse > 1/x = k, 1/x < k »
--   e0249b03 « Résoudre |x| = k par le calcul » (A3-resoudre-valeur-absolue-egal-k-par-le-calcul.json) → 2-458, sur « Fonctions > Fonction valeur absolue > équations et inéquations »
--   88e0b0b9 « Cours : la fonction carré » (C1-cours-carte-fonction-carre.json) → 2-334, sur « Fonctions > Fonction carré > définition et courbe »
--   e737f52e « Cours : le répertoire des courbes de référence » (C10-cours-carte-repertoire-des-courbes.json) → 2-356, sur « Fonctions > Généralités sur les fonctions > variations »
--   338a5f4b « Cours : comparer des images, vrai ou faux » (C11-cours-vrai-faux-comparer-des-images.json) → 2-356, sur « Fonctions > Généralités sur les fonctions > variations »
--   f4fd3a1a « Cours : la fonction carré, vrai ou faux » (C2-cours-vrai-faux-fonction-carre.json) → 2-355, sur « Fonctions > Fonction carré > variations »
--   9122223f « Cours : la fonction inverse » (C3-cours-carte-fonction-inverse.json) → 2-335, sur « Fonctions > Fonction inverse > définition et courbe »
--   44461dbd « Cours : la fonction inverse, vrai ou faux » (C4-cours-vrai-faux-fonction-inverse.json) → 2-335, sur « Fonctions > Fonction inverse > définition et courbe »
--   eb16edeb « Cours : la fonction valeur absolue » (C5-cours-carte-fonction-valeur-absolue.json) → 2-333, sur « Fonctions > Fonction valeur absolue > courbe »
--   87c4d22f « Cours : la fonction racine carrée » (C6-cours-carte-fonction-racine-carree.json) → 2-467, sur « Fonctions > Fonction racine carrée > √x = k, √x < k »
--   7b3a08c4 « Cours : la fonction racine carrée, vrai ou faux » (C7-cours-vrai-faux-fonction-racine-carree.json) → 2-469, sur « Fonctions > Fonction racine carrée > √x = k, √x < k »
--   efe5716d « Cours : la fonction cube » (C8-cours-carte-fonction-cube.json) → 2-470, sur « Fonctions > Fonction cube > x³ = k, x³ < k »
--   6b44a2fe « Cours : la fonction cube, vrai ou faux » (C9-cours-vrai-faux-fonction-cube.json) → 2-472, sur « Fonctions > Fonction cube > x³ = k, x³ < k »
--   37669651 « Méthode : x² = k ou x² < k, que faire ? » (M1-methode-carre-egal-k-que-faire.json) → 2-463, sur « Fonctions > Fonction carré > x² = k, x² < k »
--   2c7f6c4d « Méthode : 1/x = k ou 1/x < k, que faire ? » (M2-methode-inverse-egal-k-que-faire.json) → 2-466, sur « Fonctions > Fonction inverse > 1/x = k, 1/x < k »
--   4a9d6e7c « Méthode : comparer f(a) et f(b), que regarder ? » (M3-methode-comparer-des-images-que-regarder.json) → 2-356, sur « Fonctions > Généralités sur les fonctions > variations »
--   ee4937fa « Problème : modéliser avec une fonction de référence » (P1-probleme-modeliser-avec-une-fonction-de-reference.json) → 2-495, sur « Fonctions > Généralités sur les fonctions > équations et inéquations f(x) = k »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/2-series-reference. État relevé en prod le 2026-12-15.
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
--   from (values ('2c7f6c4d-8097-4974-9aef-edff76b68cb1'::uuid), ('338a5f4b-0b2a-438f-829b-a30ee7b8b59c'::uuid), ('37669651-8ef1-44d0-948c-e7b05558f98a'::uuid), ('44461dbd-cf6b-4eb7-96f3-87e7efd18977'::uuid), ('4a9d6e7c-16f9-4b05-bbc3-048c1d2a7e4a'::uuid), ('6b44a2fe-11ae-4cc6-8c81-1276cdbed516'::uuid), ('7b3a08c4-5171-44c8-a94b-4874718595e9'::uuid), ('87c4d22f-fa8f-42ed-82af-88505035cfcc'::uuid), ('88e0b0b9-e816-496e-82bd-ec82ffef749a'::uuid), ('9122223f-0fce-4d42-b4b9-ab6bba6beead'::uuid), ('a491a380-33ab-4d63-bce5-543c4d860efd'::uuid), ('e0249b03-99c1-4d35-90ba-65c229f33389'::uuid), ('e737f52e-485f-4e50-9e9d-0fd09ea97aa2'::uuid), ('eb16edeb-51d6-429b-91c6-3b53175f6f0e'::uuid), ('ee4937fa-90e6-411a-a1aa-5ddecce7b793'::uuid), ('efe5716d-8b65-40ab-816e-b8eee00e1590'::uuid), ('f4fd3a1a-deab-432d-bb08-cc106d8a0416'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('a491a380-33ab-4d63-bce5-543c4d860efd'::uuid, '2-464'),
-- 	('e0249b03-99c1-4d35-90ba-65c229f33389'::uuid, '2-458'),
-- 	('88e0b0b9-e816-496e-82bd-ec82ffef749a'::uuid, '2-334'),
-- 	('e737f52e-485f-4e50-9e9d-0fd09ea97aa2'::uuid, '2-356'),
-- 	('338a5f4b-0b2a-438f-829b-a30ee7b8b59c'::uuid, '2-356'),
-- 	('f4fd3a1a-deab-432d-bb08-cc106d8a0416'::uuid, '2-355'),
-- 	('9122223f-0fce-4d42-b4b9-ab6bba6beead'::uuid, '2-335'),
-- 	('44461dbd-cf6b-4eb7-96f3-87e7efd18977'::uuid, '2-335'),
-- 	('eb16edeb-51d6-429b-91c6-3b53175f6f0e'::uuid, '2-333'),
-- 	('87c4d22f-fa8f-42ed-82af-88505035cfcc'::uuid, '2-467'),
-- 	('7b3a08c4-5171-44c8-a94b-4874718595e9'::uuid, '2-469'),
-- 	('efe5716d-8b65-40ab-816e-b8eee00e1590'::uuid, '2-470'),
-- 	('6b44a2fe-11ae-4cc6-8c81-1276cdbed516'::uuid, '2-472'),
-- 	('37669651-8ef1-44d0-948c-e7b05558f98a'::uuid, '2-463'),
-- 	('2c7f6c4d-8097-4974-9aef-edff76b68cb1'::uuid, '2-466'),
-- 	('4a9d6e7c-16f9-4b05-bbc3-048c1d2a7e4a'::uuid, '2-356'),
-- 	('ee4937fa-90e6-411a-a1aa-5ddecce7b793'::uuid, '2-495')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('a491a380-33ab-4d63-bce5-543c4d860efd'::uuid, 'Fonctions', 'Fonction inverse', '1/x = k, 1/x < k'::text),
-- 	('e0249b03-99c1-4d35-90ba-65c229f33389'::uuid, 'Fonctions', 'Fonction valeur absolue', 'équations et inéquations'::text),
-- 	('88e0b0b9-e816-496e-82bd-ec82ffef749a'::uuid, 'Fonctions', 'Fonction carré', 'définition et courbe'::text),
-- 	('e737f52e-485f-4e50-9e9d-0fd09ea97aa2'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'variations'::text),
-- 	('338a5f4b-0b2a-438f-829b-a30ee7b8b59c'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'variations'::text),
-- 	('f4fd3a1a-deab-432d-bb08-cc106d8a0416'::uuid, 'Fonctions', 'Fonction carré', 'variations'::text),
-- 	('9122223f-0fce-4d42-b4b9-ab6bba6beead'::uuid, 'Fonctions', 'Fonction inverse', 'définition et courbe'::text),
-- 	('44461dbd-cf6b-4eb7-96f3-87e7efd18977'::uuid, 'Fonctions', 'Fonction inverse', 'définition et courbe'::text),
-- 	('eb16edeb-51d6-429b-91c6-3b53175f6f0e'::uuid, 'Fonctions', 'Fonction valeur absolue', 'courbe'::text),
-- 	('87c4d22f-fa8f-42ed-82af-88505035cfcc'::uuid, 'Fonctions', 'Fonction racine carrée', '√x = k, √x < k'::text),
-- 	('7b3a08c4-5171-44c8-a94b-4874718595e9'::uuid, 'Fonctions', 'Fonction racine carrée', '√x = k, √x < k'::text),
-- 	('efe5716d-8b65-40ab-816e-b8eee00e1590'::uuid, 'Fonctions', 'Fonction cube', 'x³ = k, x³ < k'::text),
-- 	('6b44a2fe-11ae-4cc6-8c81-1276cdbed516'::uuid, 'Fonctions', 'Fonction cube', 'x³ = k, x³ < k'::text),
-- 	('37669651-8ef1-44d0-948c-e7b05558f98a'::uuid, 'Fonctions', 'Fonction carré', 'x² = k, x² < k'::text),
-- 	('2c7f6c4d-8097-4974-9aef-edff76b68cb1'::uuid, 'Fonctions', 'Fonction inverse', '1/x = k, 1/x < k'::text),
-- 	('4a9d6e7c-16f9-4b05-bbc3-048c1d2a7e4a'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'variations'::text),
-- 	('ee4937fa-90e6-411a-a1aa-5ddecce7b793'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'équations et inéquations f(x) = k'::text)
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
	('a491a380-33ab-4d63-bce5-543c4d860efd', 'Fonctions', 'Fonction inverse', '1/x = k, 1/x < k'),
	('e0249b03-99c1-4d35-90ba-65c229f33389', 'Fonctions', 'Fonction valeur absolue', 'équations et inéquations'),
	('88e0b0b9-e816-496e-82bd-ec82ffef749a', 'Fonctions', 'Fonction carré', 'définition et courbe'),
	('e737f52e-485f-4e50-9e9d-0fd09ea97aa2', 'Fonctions', 'Généralités sur les fonctions', 'variations'),
	('338a5f4b-0b2a-438f-829b-a30ee7b8b59c', 'Fonctions', 'Généralités sur les fonctions', 'variations'),
	('f4fd3a1a-deab-432d-bb08-cc106d8a0416', 'Fonctions', 'Fonction carré', 'variations'),
	('9122223f-0fce-4d42-b4b9-ab6bba6beead', 'Fonctions', 'Fonction inverse', 'définition et courbe'),
	('44461dbd-cf6b-4eb7-96f3-87e7efd18977', 'Fonctions', 'Fonction inverse', 'définition et courbe'),
	('eb16edeb-51d6-429b-91c6-3b53175f6f0e', 'Fonctions', 'Fonction valeur absolue', 'courbe'),
	('87c4d22f-fa8f-42ed-82af-88505035cfcc', 'Fonctions', 'Fonction racine carrée', '√x = k, √x < k'),
	('7b3a08c4-5171-44c8-a94b-4874718595e9', 'Fonctions', 'Fonction racine carrée', '√x = k, √x < k'),
	('efe5716d-8b65-40ab-816e-b8eee00e1590', 'Fonctions', 'Fonction cube', 'x³ = k, x³ < k'),
	('6b44a2fe-11ae-4cc6-8c81-1276cdbed516', 'Fonctions', 'Fonction cube', 'x³ = k, x³ < k'),
	('37669651-8ef1-44d0-948c-e7b05558f98a', 'Fonctions', 'Fonction carré', 'x² = k, x² < k'),
	('2c7f6c4d-8097-4974-9aef-edff76b68cb1', 'Fonctions', 'Fonction inverse', '1/x = k, 1/x < k'),
	('4a9d6e7c-16f9-4b05-bbc3-048c1d2a7e4a', 'Fonctions', 'Généralités sur les fonctions', 'variations'),
	('ee4937fa-90e6-411a-a1aa-5ddecce7b793', 'Fonctions', 'Généralités sur les fonctions', 'équations et inéquations f(x) = k');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('a491a380-33ab-4d63-bce5-543c4d860efd', '2-464'),
	('e0249b03-99c1-4d35-90ba-65c229f33389', '2-458'),
	('88e0b0b9-e816-496e-82bd-ec82ffef749a', '2-334'),
	('e737f52e-485f-4e50-9e9d-0fd09ea97aa2', '2-356'),
	('338a5f4b-0b2a-438f-829b-a30ee7b8b59c', '2-356'),
	('f4fd3a1a-deab-432d-bb08-cc106d8a0416', '2-355'),
	('9122223f-0fce-4d42-b4b9-ab6bba6beead', '2-335'),
	('44461dbd-cf6b-4eb7-96f3-87e7efd18977', '2-335'),
	('eb16edeb-51d6-429b-91c6-3b53175f6f0e', '2-333'),
	('87c4d22f-fa8f-42ed-82af-88505035cfcc', '2-467'),
	('7b3a08c4-5171-44c8-a94b-4874718595e9', '2-469'),
	('efe5716d-8b65-40ab-816e-b8eee00e1590', '2-470'),
	('6b44a2fe-11ae-4cc6-8c81-1276cdbed516', '2-472'),
	('37669651-8ef1-44d0-948c-e7b05558f98a', '2-463'),
	('2c7f6c4d-8097-4974-9aef-edff76b68cb1', '2-466'),
	('4a9d6e7c-16f9-4b05-bbc3-048c1d2a7e4a', '2-356'),
	('ee4937fa-90e6-411a-a1aa-5ddecce7b793', '2-495');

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
	if v_presents not in (0, 17) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 17', v_presents;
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

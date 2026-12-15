-- ============================================================================
-- Lot 3-series-fonctions-lineaires : nœud et tag de 14 modèle(s)
-- ============================================================================
--   10d707b8 « Lire le coefficient d'une fonction linéaire sur sa droite » (A1-lire-le-coefficient-d-une-fonction-lineaire.json) → 3-043, sur « Fonctions > Fonctions affines > fonction linéaire »
--   43430df7 « Cours : la fonction linéaire » (C1-cours-carte-fonction-lineaire.json) → 3-041, sur « Fonctions > Fonctions affines > fonction linéaire »
--   e80c3182 « Cours : vrai ou faux sur les fonctions linéaires » (C2-cours-vrai-faux-fonction-lineaire.json) → 3-041, sur « Fonctions > Fonctions affines > fonction linéaire »
--   3e820908 « Cours : vrai ou faux sur la droite d'une fonction linéaire » (C3-cours-vrai-faux-droite-d-une-fonction-lineaire.json) → 3-041, sur « Fonctions > Fonctions affines > fonction linéaire »
--   e15a2da1 « Cours : augmenter ou diminuer de t % » (C4-cours-carte-augmenter-diminuer-pourcentage.json) → 3-036, sur « Proportionnalité > Évolutions > variations en pourcentage »
--   2338ae38 « Cours : vrai ou faux sur le coefficient multiplicateur (3e) » (C5-cours-vrai-faux-coefficient-multiplicateur.json) → 3-063, sur « Proportionnalité > Évolutions > variations en pourcentage »
--   cd5c813a « Problème : la méthode de fausse position » (F1-probleme-fausse-position.json) → 3-043, sur « Fonctions > Fonctions affines > fonction linéaire »
--   65774413 « Méthode : trouver le coefficient d'une fonction linéaire » (M1-methode-trouver-le-coefficient.json) → 3-043, sur « Fonctions > Fonctions affines > fonction linéaire »
--   f1d532d5 « Méthode : antécédent par une fonction linéaire » (M2-methode-antecedent-par-une-fonction-lineaire.json) → 3-043, sur « Fonctions > Fonctions affines > fonction linéaire »
--   98c4172a « Méthode : quels points pour tracer la droite d'une fonction linéaire ? » (M3-methode-points-pour-tracer.json) → 3-041, sur « Fonctions > Fonctions affines > fonction linéaire »
--   f63c8200 « Méthode : résoudre graphiquement avec une fonction linéaire » (M4-methode-resoudre-graphiquement.json) → 3-042, sur « Fonctions > Fonctions affines > fonction linéaire »
--   ea1ada2e « Méthode : évolution en pourcentage, quel calcul ? (3e) » (M5-methode-pourcentage-quel-calcul.json) → 3-036, sur « Proportionnalité > Évolutions > variations en pourcentage »
--   5f535e68 « Problème : une grandeur proportionnelle, image et antécédent » (P1-probleme-grandeur-proportionnelle.json) → 3-043, sur « Fonctions > Fonctions affines > fonction linéaire »
--   aa186981 « Tracer la droite d'une fonction linéaire » (T1-tracer-la-droite-d-une-fonction-lineaire.json) → 3-041, sur « Fonctions > Fonctions affines > fonction linéaire »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3-series-fonctions-lineaires. État relevé en prod le 2026-12-14.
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
--   from (values ('10d707b8-186c-4d0f-80f3-d42504c48444'::uuid), ('2338ae38-8e47-46c9-9412-a1cf50e4bdcf'::uuid), ('3e820908-5055-4220-be10-67ea70f73338'::uuid), ('43430df7-8af6-4ef3-b414-af6b541382ac'::uuid), ('5f535e68-105c-4eae-bfa9-cc766217e8f4'::uuid), ('65774413-4d91-4b33-8d36-6cecf7e985a3'::uuid), ('98c4172a-db95-45ae-84fd-fa7568119fab'::uuid), ('aa186981-fe41-4e3d-84a9-b578c71ec350'::uuid), ('cd5c813a-dc5d-4bf6-8dec-79a07efa9d9a'::uuid), ('e15a2da1-8761-49c5-b84d-464bb0c05f9a'::uuid), ('e80c3182-accb-4459-9210-7ff4a9f41a3c'::uuid), ('ea1ada2e-a1b9-4112-97b3-5ab4bb10cfdf'::uuid), ('f1d532d5-d40f-4a59-8b74-57097035db53'::uuid), ('f63c8200-9b91-40b6-9ec9-d365c3d4dd73'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('10d707b8-186c-4d0f-80f3-d42504c48444'::uuid, '3-043'),
-- 	('43430df7-8af6-4ef3-b414-af6b541382ac'::uuid, '3-041'),
-- 	('e80c3182-accb-4459-9210-7ff4a9f41a3c'::uuid, '3-041'),
-- 	('3e820908-5055-4220-be10-67ea70f73338'::uuid, '3-041'),
-- 	('e15a2da1-8761-49c5-b84d-464bb0c05f9a'::uuid, '3-036'),
-- 	('2338ae38-8e47-46c9-9412-a1cf50e4bdcf'::uuid, '3-063'),
-- 	('cd5c813a-dc5d-4bf6-8dec-79a07efa9d9a'::uuid, '3-043'),
-- 	('65774413-4d91-4b33-8d36-6cecf7e985a3'::uuid, '3-043'),
-- 	('f1d532d5-d40f-4a59-8b74-57097035db53'::uuid, '3-043'),
-- 	('98c4172a-db95-45ae-84fd-fa7568119fab'::uuid, '3-041'),
-- 	('f63c8200-9b91-40b6-9ec9-d365c3d4dd73'::uuid, '3-042'),
-- 	('ea1ada2e-a1b9-4112-97b3-5ab4bb10cfdf'::uuid, '3-036'),
-- 	('5f535e68-105c-4eae-bfa9-cc766217e8f4'::uuid, '3-043'),
-- 	('aa186981-fe41-4e3d-84a9-b578c71ec350'::uuid, '3-041')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('10d707b8-186c-4d0f-80f3-d42504c48444'::uuid, 'Fonctions', 'Fonctions affines', 'fonction linéaire'::text),
-- 	('43430df7-8af6-4ef3-b414-af6b541382ac'::uuid, 'Fonctions', 'Fonctions affines', 'fonction linéaire'::text),
-- 	('e80c3182-accb-4459-9210-7ff4a9f41a3c'::uuid, 'Fonctions', 'Fonctions affines', 'fonction linéaire'::text),
-- 	('3e820908-5055-4220-be10-67ea70f73338'::uuid, 'Fonctions', 'Fonctions affines', 'fonction linéaire'::text),
-- 	('e15a2da1-8761-49c5-b84d-464bb0c05f9a'::uuid, 'Proportionnalité', 'Évolutions', 'variations en pourcentage'::text),
-- 	('2338ae38-8e47-46c9-9412-a1cf50e4bdcf'::uuid, 'Proportionnalité', 'Évolutions', 'variations en pourcentage'::text),
-- 	('cd5c813a-dc5d-4bf6-8dec-79a07efa9d9a'::uuid, 'Fonctions', 'Fonctions affines', 'fonction linéaire'::text),
-- 	('65774413-4d91-4b33-8d36-6cecf7e985a3'::uuid, 'Fonctions', 'Fonctions affines', 'fonction linéaire'::text),
-- 	('f1d532d5-d40f-4a59-8b74-57097035db53'::uuid, 'Fonctions', 'Fonctions affines', 'fonction linéaire'::text),
-- 	('98c4172a-db95-45ae-84fd-fa7568119fab'::uuid, 'Fonctions', 'Fonctions affines', 'fonction linéaire'::text),
-- 	('f63c8200-9b91-40b6-9ec9-d365c3d4dd73'::uuid, 'Fonctions', 'Fonctions affines', 'fonction linéaire'::text),
-- 	('ea1ada2e-a1b9-4112-97b3-5ab4bb10cfdf'::uuid, 'Proportionnalité', 'Évolutions', 'variations en pourcentage'::text),
-- 	('5f535e68-105c-4eae-bfa9-cc766217e8f4'::uuid, 'Fonctions', 'Fonctions affines', 'fonction linéaire'::text),
-- 	('aa186981-fe41-4e3d-84a9-b578c71ec350'::uuid, 'Fonctions', 'Fonctions affines', 'fonction linéaire'::text)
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
	('10d707b8-186c-4d0f-80f3-d42504c48444', 'Fonctions', 'Fonctions affines', 'fonction linéaire'),
	('43430df7-8af6-4ef3-b414-af6b541382ac', 'Fonctions', 'Fonctions affines', 'fonction linéaire'),
	('e80c3182-accb-4459-9210-7ff4a9f41a3c', 'Fonctions', 'Fonctions affines', 'fonction linéaire'),
	('3e820908-5055-4220-be10-67ea70f73338', 'Fonctions', 'Fonctions affines', 'fonction linéaire'),
	('e15a2da1-8761-49c5-b84d-464bb0c05f9a', 'Proportionnalité', 'Évolutions', 'variations en pourcentage'),
	('2338ae38-8e47-46c9-9412-a1cf50e4bdcf', 'Proportionnalité', 'Évolutions', 'variations en pourcentage'),
	('cd5c813a-dc5d-4bf6-8dec-79a07efa9d9a', 'Fonctions', 'Fonctions affines', 'fonction linéaire'),
	('65774413-4d91-4b33-8d36-6cecf7e985a3', 'Fonctions', 'Fonctions affines', 'fonction linéaire'),
	('f1d532d5-d40f-4a59-8b74-57097035db53', 'Fonctions', 'Fonctions affines', 'fonction linéaire'),
	('98c4172a-db95-45ae-84fd-fa7568119fab', 'Fonctions', 'Fonctions affines', 'fonction linéaire'),
	('f63c8200-9b91-40b6-9ec9-d365c3d4dd73', 'Fonctions', 'Fonctions affines', 'fonction linéaire'),
	('ea1ada2e-a1b9-4112-97b3-5ab4bb10cfdf', 'Proportionnalité', 'Évolutions', 'variations en pourcentage'),
	('5f535e68-105c-4eae-bfa9-cc766217e8f4', 'Fonctions', 'Fonctions affines', 'fonction linéaire'),
	('aa186981-fe41-4e3d-84a9-b578c71ec350', 'Fonctions', 'Fonctions affines', 'fonction linéaire');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('10d707b8-186c-4d0f-80f3-d42504c48444', '3-043'),
	('43430df7-8af6-4ef3-b414-af6b541382ac', '3-041'),
	('e80c3182-accb-4459-9210-7ff4a9f41a3c', '3-041'),
	('3e820908-5055-4220-be10-67ea70f73338', '3-041'),
	('e15a2da1-8761-49c5-b84d-464bb0c05f9a', '3-036'),
	('2338ae38-8e47-46c9-9412-a1cf50e4bdcf', '3-063'),
	('cd5c813a-dc5d-4bf6-8dec-79a07efa9d9a', '3-043'),
	('65774413-4d91-4b33-8d36-6cecf7e985a3', '3-043'),
	('f1d532d5-d40f-4a59-8b74-57097035db53', '3-043'),
	('98c4172a-db95-45ae-84fd-fa7568119fab', '3-041'),
	('f63c8200-9b91-40b6-9ec9-d365c3d4dd73', '3-042'),
	('ea1ada2e-a1b9-4112-97b3-5ab4bb10cfdf', '3-036'),
	('5f535e68-105c-4eae-bfa9-cc766217e8f4', '3-043'),
	('aa186981-fe41-4e3d-84a9-b578c71ec350', '3-041');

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
	if v_presents not in (0, 14) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 14', v_presents;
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

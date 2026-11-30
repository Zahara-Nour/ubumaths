-- ============================================================================
-- automatismes-lycee-calcul : niveaux des brouillons du lot et trois modèles changés de point
-- ============================================================================
-- 1. Niveaux (ordre d'affichage dans la sous-notion) des neuf brouillons du lot, créés au niveau 1
--    le 2026-11-30 : chacun prend le premier niveau après les modèles déjà rangés sur son nœud
--    (relevé MCP du 2026-11-30, brouillons compris). `--mettre-a-jour` de create-questions ne
--    change pas le niveau, d'où cette migration (couvrir-un-niveau.md § 9). Les fichiers
--    scripts/questions/automatismes-lycee-calcul-neufs/*.json portent les mêmes niveaux.
--      76fad8ba Estimer un ordre de grandeur ............... arrondis et ordres de grandeur  1 → 14
--      c1efaedb S'assurer de la vraisemblance d'un résultat  arrondis et ordres de grandeur  1 → 15
--      5d8d9436 Développer, factoriser, réduire (1re) ...... factorisation                    1 → 14
--      b3f6aaf8 Calculer mentalement avec une identité ...... identités remarquables           1 → 13
--      1f44f932 Convertir dans une grandeur quotient ........ Vitesse                          1 → 2
--      62694d9b Énigmes de puissances ....................... Puissances : calculs             1 → 13
--      911fab6d Raisonner sans tout résoudre ................ ax + b = c                       1 → 8
--      304f7238 Isoler une lettre dans une somme d'inverses . isoler une variable              1 → 3
--      23751c95 Écrire une proportion sous une autre forme .. forme fractionnaire              1 → 13
-- 2. Points (fiches R1 et N1 de la phase 0, validées par David le 2026-11-30) : trois modèles
--    quittent un point qui ne leur va pas pour un point ⚙ posé par #3458 ; un tag retiré, un posé,
--    sur le même modèle, dans la même transaction :
--      ca1a1201 Ordre de grandeur : est-ce vraisemblable ? (publié)  2-254 → 2-503
--      9f01ca57 Encadrer entre deux puissances de 10 (publié) ...... 2-254 → 2-502
--      23751c95 Écrire une proportion sous une autre forme (brouillon) 6-106 → 2-501
--    2-502 et 2-503 sont sur la sous-notion des deux publiés, 2-501 sur la notion de 23751c95 : le
--    trigger des tags (question_template_points_check_rules) les accepte.
-- Ni le contenu, ni le nœud, ni le statut, ni les niveaux scolaires (`grades`) ne changent ;
-- `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Chantier `automatismes-lycee-calcul` (journal docs/wip/automatismes-lycee-calcul-progress.md,
-- § 4 et § 7 ; fiches docs/wip/automatismes-lycee-calcul-fiches.md).
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche rien et ses
-- vérifications le tolèrent. Elle est prouvée par
-- tests/integration/questions-automatismes-lycee-calcul-niveaux-et-retags.test.ts, qui fabrique
-- des copies portant les vrais identifiants, dans l'état relevé, puis rejoue CE fichier.
--
-- Gardes : modèles présents tous ou aucun (aucun = base locale) ; chaque modèle présent est dans
-- l'état relevé le 2026-11-30 (MCP) : brouillons au
-- niveau 1 ; tags exactement {ancien point} ; nouveaux points présents, non archivés, d'un niveau
-- scolaire du modèle. Sinon : exception, rien n'est écrit.
--
-- Données d'élèves : aucune n'est modifiée (cartes, tentatives, devoirs non touchés).
--
-- Accès : aucune règle (policy) ne change. Question d'accès de la phase 0, tranchée par David le
-- 2026-11-30 : personne ne gagne d'accès. En miroir, personne ne perd de lecture : ca1a1201 et
-- 9f01ca57 restent publiés et lisibles ; ils sortent seulement de la liste du point 2-254 pour
-- celles de 2-503 et 2-502 (mêmes listes d'automatismes, même nœud).
--
-- Rollback (aucune donnée d'élève). Il rend les niveaux et les anciens points. Garde : il refuse si
-- un modèle n'est plus au niveau ou au point posés par la migration.
-- Bloc éprouvé par le test d'intégration, à jouer dans UNE transaction
-- (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi) :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- drop table if exists pg_temp._alc_niveaux;
-- create temporary table _alc_niveaux (id uuid primary key, avant integer not null, apres integer not null);
-- insert into _alc_niveaux values
-- 	('76fad8ba-c075-4dac-8c8c-4185a61af099', 1, 14),
-- 	('c1efaedb-a44e-48b7-b9a4-0705fa76adce', 1, 15),
-- 	('5d8d9436-ea94-4e63-9470-21015b6e385e', 1, 14),
-- 	('b3f6aaf8-12f5-4c10-a5ac-7d546963a073', 1, 13),
-- 	('1f44f932-d96c-41d9-aba8-079f41cd7040', 1, 2),
-- 	('62694d9b-38a2-459c-95df-a13027e241ad', 1, 13),
-- 	('911fab6d-e392-4789-a819-29666ed9c082', 1, 8),
-- 	('304f7238-a67b-43ba-b615-c8982f92a8f3', 1, 3),
-- 	('23751c95-61ce-4e06-b77d-141b91f38307', 1, 13);
-- drop table if exists pg_temp._alc_points;
-- create temporary table _alc_points (id uuid primary key, ancien text not null, nouveau text not null);
-- insert into _alc_points values
-- 	('ca1a1201-e819-4ad2-8237-dd61c3d1dbc2', '2-254', '2-503'),
-- 	('9f01ca57-6330-40b6-a423-997ff357a6f3', '2-254', '2-502'),
-- 	('23751c95-61ce-4e06-b77d-141b91f38307', '6-106', '2-501');
-- select 1 from public.question_templates
--  where id in (select id from _alc_niveaux union select id from _alc_points) order by id for update;
-- do $garde_rollback$
-- declare v_presents integer; v_conformes integer;
-- begin
-- 	select count(*) into v_presents from _alc_niveaux r join public.question_templates q on q.id = r.id;
-- 	select count(*) into v_conformes from _alc_niveaux r
-- 	  join public.question_templates q on q.id = r.id and q.level = r.apres and q.status = 'draft';
-- 	if v_conformes <> v_presents then
-- 		raise exception 'rollback refusé : niveaux changés depuis la migration (% sur %)', v_conformes, v_presents;
-- 	end if;
-- 	select count(*) into v_presents from _alc_points r join public.question_templates q on q.id = r.id;
-- 	select count(*) into v_conformes from _alc_points r
-- 	 where exists (select 1 from public.question_templates q where q.id = r.id)
-- 	   and (select array_agg(p.code order by p.code)
-- 	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
-- 	         where t.template_id = r.id) = array[r.nouveau];
-- 	if v_conformes <> v_presents then
-- 		raise exception 'rollback refusé : tags changés depuis la migration (% sur %)', v_conformes, v_presents;
-- 	end if;
-- end $garde_rollback$;
-- delete from public.question_template_points t
--  using _alc_points r, public.curriculum_points p
--  where t.template_id = r.id and p.id = t.point_id and p.code = r.nouveau;
-- insert into public.question_template_points (template_id, point_id)
-- select r.id, p.id
--   from _alc_points r
--   join public.question_templates q on q.id = r.id
--   join public.curriculum_points p on p.code = r.ancien and p.archived_at is null;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates q set level = r.avant from _alc_niveaux r where q.id = r.id;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- drop table _alc_niveaux;
-- drop table _alc_points;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01). Les modèles (verrou consultatif des tags et lignes) sont verrouillés après
-- l'étape 1.
set local lock_timeout = '5s';

-- ---- 1. Le lot, en tables temporaires ---------------------------------------------------
drop table if exists pg_temp._alc_niveaux;
create temporary table _alc_niveaux (
	id uuid primary key,
	avant integer not null,
	apres integer not null
);
insert into _alc_niveaux values
	('76fad8ba-c075-4dac-8c8c-4185a61af099', 1, 14),
	('c1efaedb-a44e-48b7-b9a4-0705fa76adce', 1, 15),
	('5d8d9436-ea94-4e63-9470-21015b6e385e', 1, 14),
	('b3f6aaf8-12f5-4c10-a5ac-7d546963a073', 1, 13),
	('1f44f932-d96c-41d9-aba8-079f41cd7040', 1, 2),
	('62694d9b-38a2-459c-95df-a13027e241ad', 1, 13),
	('911fab6d-e392-4789-a819-29666ed9c082', 1, 8),
	('304f7238-a67b-43ba-b615-c8982f92a8f3', 1, 3),
	('23751c95-61ce-4e06-b77d-141b91f38307', 1, 13);

drop table if exists pg_temp._alc_points;
create temporary table _alc_points (
	id uuid primary key,
	ancien text not null,
	nouveau text not null
);
insert into _alc_points values
	('ca1a1201-e819-4ad2-8237-dd61c3d1dbc2', '2-254', '2-503'),
	('9f01ca57-6330-40b6-a423-997ff357a6f3', '2-254', '2-502'),
	('23751c95-61ce-4e06-b77d-141b91f38307', '6-106', '2-501');

-- Verrous avant les gardes : le verrou consultatif par modèle que prennent les triggers des tags
-- (un tag ou un déplacement saisi pendant la migration attend sa fin), et les lignes des modèles.
select pg_advisory_xact_lock(hashtextextended('question_template_points:' || id::text, 0))
  from (select id from _alc_niveaux union select id from _alc_points) m
 order by id;
select 1 from public.question_templates
 where id in (select id from _alc_niveaux union select id from _alc_points)
 order by id
   for update;

-- ---- 2. Gardes : état du relevé ------------------------------------------------------------
do $garde$
declare v_presents integer; v_conformes integer; v_points integer;
begin
	-- présence TOUT ou RIEN (rien = base locale) : 9 modèles d'un côté, 3 de l'autre
	select count(*) into v_presents from _alc_niveaux r join public.question_templates q on q.id = r.id;
	if v_presents not in (0, 9) then
		raise exception 'identifiants partiellement présents (niveaux) : % modèle(s) sur 9', v_presents;
	end if;
	select count(*) into v_presents from _alc_points r join public.question_templates q on q.id = r.id;
	if v_presents not in (0, 3) then
		raise exception 'identifiants partiellement présents (points) : % modèle(s) sur 3', v_presents;
	end if;

	-- brouillons au niveau relevé
	select count(*) into v_presents from _alc_niveaux r join public.question_templates q on q.id = r.id;
	select count(*) into v_conformes from _alc_niveaux r
	  join public.question_templates q on q.id = r.id and q.level = r.avant and q.status = 'draft';
	if v_conformes <> v_presents then
		raise exception 'niveaux différents du relevé : % sur % conformes', v_conformes, v_presents;
	end if;

	-- tags exactement {ancien point}
	select count(*) into v_presents from _alc_points r join public.question_templates q on q.id = r.id;
	select count(*) into v_conformes from _alc_points r
	 where exists (select 1 from public.question_templates q where q.id = r.id)
	   and (select array_agg(p.code order by p.code)
	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
	         where t.template_id = r.id) = array[r.ancien];
	if v_conformes <> v_presents then
		raise exception 'tags différents du relevé : % sur % conformes', v_conformes, v_presents;
	end if;

	-- nouveaux points présents, non archivés, d'un niveau scolaire du modèle
	select count(*) into v_points from _alc_points r
	  join public.question_templates q on q.id = r.id
	  join public.curriculum_points p on p.code = r.nouveau and p.archived_at is null
	 where p.grade = any(q.grades);
	if v_points <> v_presents then
		raise exception 'nouveaux points introuvables ou d''un autre niveau : % sur %', v_points, v_presents;
	end if;
end $garde$;

-- ---- 3. Niveaux ------------------------------------------------------------------------------
-- (en base locale, aucun modèle : les jointures ne rendent rien et rien n'est écrit)
alter table public.question_templates disable trigger update_question_templates_updated_at;
update public.question_templates q set level = r.apres
  from _alc_niveaux r
 where q.id = r.id;
alter table public.question_templates enable trigger update_question_templates_updated_at;

-- ---- 4. Points : l'ancien tag retiré, le nouveau posé -----------------------------------------
delete from public.question_template_points t
 using _alc_points r, public.curriculum_points p
 where t.template_id = r.id and p.id = t.point_id and p.code = r.ancien;

insert into public.question_template_points (template_id, point_id)
select r.id, p.id
  from _alc_points r
  join public.question_templates q on q.id = r.id
  join public.curriculum_points p on p.code = r.nouveau and p.archived_at is null;

-- ---- 5. Vérification ----------------------------------------------------------------------------
do $check$
declare v_presents integer; v_conformes integer;
begin
	select count(*) into v_presents from _alc_niveaux r join public.question_templates q on q.id = r.id;
	select count(*) into v_conformes from _alc_niveaux r
	  join public.question_templates q on q.id = r.id and q.level = r.apres and q.status = 'draft';
	if v_conformes <> v_presents then
		raise exception 'lot incohérent : niveaux % sur %', v_conformes, v_presents;
	end if;
	select count(*) into v_presents from _alc_points r join public.question_templates q on q.id = r.id;
	select count(*) into v_conformes from _alc_points r
	 where exists (select 1 from public.question_templates q where q.id = r.id)
	   and (select array_agg(p.code order by p.code)
	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
	         where t.template_id = r.id) = array[r.nouveau];
	if v_conformes <> v_presents then
		raise exception 'lot incohérent : tags % sur %', v_conformes, v_presents;
	end if;
end $check$;

drop table _alc_niveaux;
drop table _alc_points;

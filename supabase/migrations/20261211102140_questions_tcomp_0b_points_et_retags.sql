-- ============================================================================
-- questions-tcomp, lot 0b : sept points de Tle complémentaire déplacés, quatre modèles publiés
-- retagués (dont un qui gagne le niveau T_COMP)
-- ============================================================================
--   A. Points (décisions S4 et I1 de David, 2026-12-11) : ils passent sur la sous-notion où sont
--      rangés les modèles qui les traitent. Aucun n'est tagué (ni modèle ni exercice) au relevé.
--        TCOMP-221, 334, 335, 336, 337, 338 (limites des six fonctions de référence)
--              Fonctions > Limites de fonctions > opérations → … > limites usuelles
--        TCOMP-354 (encadrer une intégrale)
--              Intégration > Intégrale et aire > aire algébrique
--              → Intégration > Calcul d'intégrales > positivité et inégalités
--   B. Tags (décisions S5, I3, I1, P5) :
--        81ff485d Suite arithmético-géométrique : solution constante et limite  TCOMP-208 → TCOMP-213
--        7a0b795c Encadrer une valeur moyenne ............................... TCOMP-269 → TCOMP-355
--        dd0ee69a Encadrer une intégrale .................................... + TCOMP-354 (déplacé en A)
--        a9c71276 Test de dépistage ......................... + niveau T_COMP, + TCOMP-302 (sur la notion)
--      Chaque nouveau point est sur le nœud du modèle ou sur sa notion : le trigger des tags
--      (question_template_points_check_rules) les accepte, un point par programme.
--   Écarté (Q8, David, 2026-12-11) : a6b6db45 n'est pas déplacé (il garderait TSPE-441, posé sur
--   Logarithmes > courbe, que la règle du nœud refuserait ailleurs) ; 338 aura un modèle neuf.
-- Ni le contenu, ni le nœud, ni le statut des modèles ne changent ; `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Chantier `questions-tcomp` (journal docs/wip/questions-tcomp-progress.md, § 4 et § 7). Relevé de
-- la prod du 2026-12-11 (MCP, lecture seule) :
--   81ff485d publié, {T_SPE, T_COMP}, tags {TCOMP-208}
--   7a0b795c publié, {T_SPE, T_COMP}, tags {TCOMP-269, TSPE-609}
--   dd0ee69a publié, {T_SPE, T_COMP}, tags {TSPE-489}
--   a9c71276 publié, {1_SPE, T_TECHNO}, tags {1SPE-340, TTECHNO-056}
--   les sept points sur leur nœud d'origine, sans aucun tag.
--
-- Les modèles n'existent qu'en production : en base locale, la partie B ne touche rien et ses
-- vérifications le tolèrent ; elle exige TOUT ou RIEN (les 4 modèles). La partie A (points) joue
-- partout. Elle est prouvée par tests/integration/questions-tcomp-0b-points-et-retags.test.ts,
-- qui fabrique des copies portant les vrais identifiants, dans l'état relevé, puis rejoue CE
-- fichier.
--
-- Gardes (avant toute écriture) : les sept points encore sur leur nœud d'origine et sans tag ;
-- chaque modèle présent encore publié, aux niveaux et aux tags exactement relevés. Nœuds désignés
-- par leur chemin, points par leur code, résolus STRICTEMENT. Sinon : exception, rien n'est écrit.
--
-- Données d'élèves : aucune n'est modifiée (cartes, tentatives, devoirs non touchés).
--
-- Accès : aucune règle (policy) ne change. Question d'accès posée à David AVANT le SQL, tranchée
-- par lui le 2026-12-11 : personne ne gagne d'accès (les quatre modèles sont déjà publiés, donc
-- lisibles) ; seul a9c71276 apparaît en plus dans le niveau Tle complémentaire, comme au lot 0a.
-- En miroir, personne ne perd de lecture : 81ff485d et 7a0b795c changent seulement de point.
--
-- Rollback (aucune donnée d'élève). Il rend les anciens tags, retire T_COMP de a9c71276 et remet
-- les sept points sur leur nœud d'origine. Garde : il refuse si un modèle n'a plus exactement les
-- tags ou les niveaux laissés par la migration, ou si un point n'est plus sur son nœud d'arrivée ou
-- porte un autre tag que celui posé par elle.
-- Bloc éprouvé par le test d'intégration, à jouer dans UNE transaction
-- (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi) :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- drop table if exists pg_temp._tc0b_retour_points;
-- drop table if exists pg_temp._tc0b_retour;
-- create temporary table _tc0b_retour_points (
-- 	code text primary key, branche text not null,
-- 	notion_source text not null, sous_notion_source text not null,
-- 	notion_cible text not null, sous_notion_cible text not null,
-- 	source uuid, cible uuid
-- );
-- insert into _tc0b_retour_points values
-- 	('TCOMP-221', 'Fonctions', 'Limites de fonctions', 'opérations', 'Limites de fonctions', 'limites usuelles', null, null),
-- 	('TCOMP-334', 'Fonctions', 'Limites de fonctions', 'opérations', 'Limites de fonctions', 'limites usuelles', null, null),
-- 	('TCOMP-335', 'Fonctions', 'Limites de fonctions', 'opérations', 'Limites de fonctions', 'limites usuelles', null, null),
-- 	('TCOMP-336', 'Fonctions', 'Limites de fonctions', 'opérations', 'Limites de fonctions', 'limites usuelles', null, null),
-- 	('TCOMP-337', 'Fonctions', 'Limites de fonctions', 'opérations', 'Limites de fonctions', 'limites usuelles', null, null),
-- 	('TCOMP-338', 'Fonctions', 'Limites de fonctions', 'opérations', 'Limites de fonctions', 'limites usuelles', null, null),
-- 	('TCOMP-354', 'Intégration', 'Intégrale et aire', 'aire algébrique', 'Calcul d''intégrales', 'positivité et inégalités', null, null);
-- create temporary table _tc0b_retour (
-- 	id uuid primary key, ancien text, nouveau text not null,
-- 	grades_avant text[] not null, grades_apres text[] not null,
-- 	tags_apres text[] not null
-- );
-- insert into _tc0b_retour values
-- 	('81ff485d-b40a-4778-bb95-43c3c17818f2', 'TCOMP-208', 'TCOMP-213', array['T_COMP', 'T_SPE'], array['T_COMP', 'T_SPE'], array['TCOMP-213']),
-- 	('7a0b795c-b802-44c2-b06c-e3631610908c', 'TCOMP-269', 'TCOMP-355', array['T_COMP', 'T_SPE'], array['T_COMP', 'T_SPE'], array['TCOMP-355', 'TSPE-609']),
-- 	('dd0ee69a-2203-47a3-b2b8-af70a77281d3', null, 'TCOMP-354', array['T_COMP', 'T_SPE'], array['T_COMP', 'T_SPE'], array['TCOMP-354', 'TSPE-489']),
-- 	('a9c71276-30e3-406f-8082-248cce389824', null, 'TCOMP-302', array['1_SPE', 'T_TECHNO'], array['1_SPE', 'T_COMP', 'T_TECHNO'], array['1SPE-340', 'TCOMP-302', 'TTECHNO-056']);
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || id::text, 0))
--   from _tc0b_retour order by id;
-- select 1 from public.question_templates where id in (select id from _tc0b_retour) order by id for update;
-- select 1 from public.curriculum_points
--  where grade = 'T_COMP' and code in (select code from _tc0b_retour_points) and archived_at is null
--  order by code for update;
-- update _tc0b_retour_points x set source = ss.id, cible = sc.id
--   from public.classification_nodes b
--   join public.classification_nodes ns on ns.parent_id = b.id and ns.kind = 'notion' and ns.archived_at is null
--   join public.classification_nodes ss on ss.parent_id = ns.id and ss.kind = 'subnotion' and ss.archived_at is null
--   join public.classification_nodes nc on nc.parent_id = b.id and nc.kind = 'notion' and nc.archived_at is null
--   join public.classification_nodes sc on sc.parent_id = nc.id and sc.kind = 'subnotion' and sc.archived_at is null
--  where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = x.branche
--    and ns.name = x.notion_source and ss.name = x.sous_notion_source
--    and nc.name = x.notion_cible and sc.name = x.sous_notion_cible;
-- do $garde_retour$
-- declare v_presents integer; v_conformes integer; v_points integer; v_autres integer;
-- begin
-- 	if exists (select 1 from _tc0b_retour_points where source is null or cible is null) then
-- 		raise exception 'rollback : nœud introuvable';
-- 	end if;
-- 	select count(*) into v_points from public.curriculum_points p
-- 	  join _tc0b_retour_points x on x.code = p.code
-- 	 where p.grade = 'T_COMP' and p.archived_at is null and p.node_id = x.cible;
-- 	if v_points <> 7 then
-- 		raise exception 'rollback : % point(s) sur 7 encore sur leur nœud d''arrivée', v_points;
-- 	end if;
-- 	select count(*) into v_autres from public.question_template_points q
-- 	  join public.curriculum_points p on p.id = q.point_id and p.grade = 'T_COMP'
-- 	  join _tc0b_retour_points x on x.code = p.code
-- 	 where not exists (select 1 from _tc0b_retour r where r.id = q.template_id and r.nouveau = p.code);
-- 	select v_autres + count(*) into v_autres from public.exercise_curriculum_points e
-- 	  join public.curriculum_points p on p.id = e.point_id and p.grade = 'T_COMP'
-- 	  join _tc0b_retour_points x on x.code = p.code;
-- 	if v_autres <> 0 then
-- 		raise exception 'rollback : point(s) déplacé(s) tagué(s) ailleurs depuis la migration : % tag(s)', v_autres;
-- 	end if;
-- 	select count(*) into v_presents from _tc0b_retour r join public.question_templates q on q.id = r.id;
-- 	select count(*) into v_conformes from _tc0b_retour r
-- 	  join public.question_templates q on q.id = r.id
-- 	 where (select array_agg(g::text order by g::text) from unnest(q.grades) g) = r.grades_apres
-- 	   and (select array_agg(p.code order by p.code)
-- 	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
-- 	         where t.template_id = r.id) = r.tags_apres;
-- 	if v_conformes <> v_presents then
-- 		raise exception 'rollback : tags ou niveaux changés depuis la migration (% sur %)', v_conformes, v_presents;
-- 	end if;
-- end $garde_retour$;
-- delete from public.question_template_points t
--  using _tc0b_retour r, public.curriculum_points p
--  where t.template_id = r.id and p.id = t.point_id and p.code = r.nouveau;
-- insert into public.question_template_points (template_id, point_id)
-- select r.id, p.id
--   from _tc0b_retour r
--   join public.question_templates q on q.id = r.id
--   join public.curriculum_points p on p.code = r.ancien and p.archived_at is null
--  where r.ancien is not null;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates set grades = array_remove(grades, 'T_COMP')
--  where id = 'a9c71276-30e3-406f-8082-248cce389824';
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- update public.curriculum_points p set node_id = x.source
--   from _tc0b_retour_points x
--  where p.grade = 'T_COMP' and p.code = x.code and p.archived_at is null and p.node_id = x.cible;
-- drop table _tc0b_retour_points;
-- drop table _tc0b_retour;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01). Les verrous sont pris après l'étape 1, ligne par ligne.
set local lock_timeout = '5s';

-- ---- 1. Les points et les modèles, en tables temporaires ----------------------------------------
drop table if exists pg_temp._tc0b_points;
drop table if exists pg_temp._tc0b_modeles;
create temporary table _tc0b_points (
	code text primary key,
	branche text not null,
	notion_source text not null,
	sous_notion_source text not null,
	notion_cible text not null,
	sous_notion_cible text not null,
	source uuid,
	cible uuid
);
insert into _tc0b_points values
	('TCOMP-221', 'Fonctions', 'Limites de fonctions', 'opérations', 'Limites de fonctions', 'limites usuelles', null, null),
	('TCOMP-334', 'Fonctions', 'Limites de fonctions', 'opérations', 'Limites de fonctions', 'limites usuelles', null, null),
	('TCOMP-335', 'Fonctions', 'Limites de fonctions', 'opérations', 'Limites de fonctions', 'limites usuelles', null, null),
	('TCOMP-336', 'Fonctions', 'Limites de fonctions', 'opérations', 'Limites de fonctions', 'limites usuelles', null, null),
	('TCOMP-337', 'Fonctions', 'Limites de fonctions', 'opérations', 'Limites de fonctions', 'limites usuelles', null, null),
	('TCOMP-338', 'Fonctions', 'Limites de fonctions', 'opérations', 'Limites de fonctions', 'limites usuelles', null, null),
	('TCOMP-354', 'Intégration', 'Intégrale et aire', 'aire algébrique', 'Calcul d''intégrales', 'positivité et inégalités', null, null);

-- `ancien` : le tag retiré (null : aucun) ; niveaux et tags relevés (triés), puis attendus.
create temporary table _tc0b_modeles (
	id uuid primary key,
	ancien text,
	nouveau text not null,
	grades_avant text[] not null,
	grades_apres text[] not null,
	tags_avant text[] not null,
	tags_apres text[] not null
);
insert into _tc0b_modeles values
	('81ff485d-b40a-4778-bb95-43c3c17818f2', 'TCOMP-208', 'TCOMP-213',
	 array['T_COMP', 'T_SPE'], array['T_COMP', 'T_SPE'],
	 array['TCOMP-208'], array['TCOMP-213']),
	('7a0b795c-b802-44c2-b06c-e3631610908c', 'TCOMP-269', 'TCOMP-355',
	 array['T_COMP', 'T_SPE'], array['T_COMP', 'T_SPE'],
	 array['TCOMP-269', 'TSPE-609'], array['TCOMP-355', 'TSPE-609']),
	('dd0ee69a-2203-47a3-b2b8-af70a77281d3', null, 'TCOMP-354',
	 array['T_COMP', 'T_SPE'], array['T_COMP', 'T_SPE'],
	 array['TSPE-489'], array['TCOMP-354', 'TSPE-489']),
	('a9c71276-30e3-406f-8082-248cce389824', null, 'TCOMP-302',
	 array['1_SPE', 'T_TECHNO'], array['1_SPE', 'T_COMP', 'T_TECHNO'],
	 array['1SPE-340', 'TTECHNO-056'], array['1SPE-340', 'TCOMP-302', 'TTECHNO-056']);

-- Verrous avant les gardes : le verrou consultatif par modèle que prennent les triggers des tags
-- (un tag ou un déplacement saisi pendant la migration attend sa fin), les lignes des modèles, et
-- les lignes des sept points.
select pg_advisory_xact_lock(hashtextextended('question_template_points:' || id::text, 0))
  from _tc0b_modeles order by id;
select 1 from public.question_templates where id in (select id from _tc0b_modeles) order by id for update;
select 1 from public.curriculum_points
 where grade = 'T_COMP' and code in (select code from _tc0b_points) and archived_at is null
 order by code for update;

-- ---- 2. Résolution STRICTE des nœuds des points ------------------------------------------------
update _tc0b_points x set source = ss.id, cible = sc.id
  from public.classification_nodes b
  join public.classification_nodes ns on ns.parent_id = b.id and ns.kind = 'notion' and ns.archived_at is null
  join public.classification_nodes ss on ss.parent_id = ns.id and ss.kind = 'subnotion' and ss.archived_at is null
  join public.classification_nodes nc on nc.parent_id = b.id and nc.kind = 'notion' and nc.archived_at is null
  join public.classification_nodes sc on sc.parent_id = nc.id and sc.kind = 'subnotion' and sc.archived_at is null
 where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = x.branche
   and ns.name = x.notion_source and ss.name = x.sous_notion_source
   and nc.name = x.notion_cible and sc.name = x.sous_notion_cible;

-- ---- 3. Gardes (avant toute écriture) ----------------------------------------------------------
do $garde$
declare v_presents integer; v_conformes integer; v_points integer; v_tags_points integer;
begin
	if exists (select 1 from _tc0b_points where source is null or cible is null) then
		raise exception 'nœuds des points introuvables : % point(s)',
			(select count(*) from _tc0b_points where source is null or cible is null);
	end if;
	select count(*) into v_points from public.curriculum_points p
	  join _tc0b_points x on x.code = p.code
	 where p.grade = 'T_COMP' and p.archived_at is null and p.node_id = x.source;
	if v_points <> 7 then
		raise exception 'point(s) déplacé(s) ou archivé(s) depuis le relevé : % sur 7 sur leur nœud d''origine', v_points;
	end if;
	select count(*) into v_tags_points from public.question_template_points q
	  join public.curriculum_points p on p.id = q.point_id and p.grade = 'T_COMP'
	  join _tc0b_points x on x.code = p.code;
	select v_tags_points + count(*) into v_tags_points from public.exercise_curriculum_points e
	  join public.curriculum_points p on p.id = e.point_id and p.grade = 'T_COMP'
	  join _tc0b_points x on x.code = p.code;
	if v_tags_points <> 0 then
		raise exception 'point(s) déjà tagué(s) depuis le relevé : % tag(s)', v_tags_points;
	end if;

	-- présence TOUT ou RIEN (rien = base locale)
	select count(*) into v_presents from _tc0b_modeles r join public.question_templates q on q.id = r.id;
	if v_presents not in (0, 4) then
		raise exception 'lot partiel : % modèle(s) présent(s) sur 4', v_presents;
	end if;
	-- publiés, niveaux et tags exactement ceux du relevé
	select count(*) into v_conformes from _tc0b_modeles r
	  join public.question_templates q on q.id = r.id
	 where q.status = 'published'
	   and (select array_agg(g::text order by g::text) from unnest(q.grades) g) = r.grades_avant
	   and (select array_agg(p.code order by p.code)
	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
	         where t.template_id = r.id) = r.tags_avant;
	if v_conformes <> v_presents then
		raise exception 'modèle(s) changé(s) depuis le relevé (statut, niveaux ou tags) : % sur % conformes', v_conformes, v_presents;
	end if;
end $garde$;

-- ---- 4. Les sept points changent de nœud ------------------------------------------------------
update public.curriculum_points p set node_id = x.cible
  from _tc0b_points x
 where p.grade = 'T_COMP' and p.code = x.code and p.archived_at is null and p.node_id = x.source;

-- ---- 5. a9c71276 gagne le niveau T_COMP (avant son tag TCOMP-302) ----------------------------
-- (en base locale, aucun modèle : les écritures ci-dessous ne touchent rien)
alter table public.question_templates disable trigger update_question_templates_updated_at;
update public.question_templates q set grades = array_append(q.grades, 'T_COMP')
  from _tc0b_modeles r
 where q.id = r.id and not (r.grades_avant @> array['T_COMP']);
alter table public.question_templates enable trigger update_question_templates_updated_at;

-- ---- 6. Tags : l'ancien retiré, puis le nouveau posé (un point par programme) -------------------
delete from public.question_template_points t
 using _tc0b_modeles r, public.curriculum_points p
 where t.template_id = r.id and p.id = t.point_id and p.code = r.ancien;

insert into public.question_template_points (template_id, point_id)
select r.id, p.id
  from _tc0b_modeles r
  join public.question_templates q on q.id = r.id
  join public.curriculum_points p on p.code = r.nouveau and p.grade = 'T_COMP' and p.archived_at is null;

-- ---- 7. Vérifications ------------------------------------------------------------------------
do $check$
declare v_presents integer; v_conformes integer; v_points integer;
begin
	select count(*) into v_points from public.curriculum_points p
	  join _tc0b_points x on x.code = p.code
	 where p.grade = 'T_COMP' and p.archived_at is null and p.node_id = x.cible;
	if v_points <> 7 then
		raise exception 'points : % sur 7 sur leur nœud d''arrivée', v_points;
	end if;
	select count(*) into v_presents from _tc0b_modeles r join public.question_templates q on q.id = r.id;
	select count(*) into v_conformes from _tc0b_modeles r
	  join public.question_templates q on q.id = r.id
	 where (select array_agg(g::text order by g::text) from unnest(q.grades) g) = r.grades_apres
	   and (select array_agg(p.code order by p.code)
	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
	         where t.template_id = r.id) = r.tags_apres;
	if v_conformes <> v_presents then
		raise exception 'lot incohérent : niveaux ou tags % sur %', v_conformes, v_presents;
	end if;
end $check$;

drop table _tc0b_points;
drop table _tc0b_modeles;

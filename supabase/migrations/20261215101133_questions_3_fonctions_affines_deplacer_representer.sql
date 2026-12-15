-- ============================================================================
-- series-3e-fonctions-affines : « Représenter graphiquement une fonction affine » rangé dans
-- « Fonctions affines > expression et droite », point 3-044 (au lieu de 3-039)
-- ============================================================================
-- Décision de David (2026-12-15, chantier series-3e-fonctions-affines, question 5 de la composition) :
-- le modèle sert les séries de « Lire une droite : les fonctions affines » ; il est déplacé sous le
-- point du chapitre, là où l'élève l'apprend.
--
--   b213f446 Représenter graphiquement une fonction affine
--     Fonctions > Généralités sur les fonctions  →  Fonctions > Fonctions affines > expression et droite
--     tags {3-039}  →  {3-044}
--
-- Ni le contenu, ni le statut, ni les niveaux du modèle ne changent ; `updated_at` est PRÉSERVÉ.
-- Relevé de la prod du 2026-12-15 (MCP, lecture seule) : publié, niveaux {3}, rangé sur la NOTION
-- « Généralités sur les fonctions » (branche « Fonctions »), tag 3-039 (niveau 3, posé sur cette
-- notion) ; 3-044 (niveau 3) est posé sur la notion « Fonctions > Fonctions affines », dont
-- « expression et droite » est une sous-notion. 3-039 garde 9 modèles publiés après le retrait.
--
-- Ordre imposé par les triggers des tags : ancien tag retiré, déplacement, nouveau tag posé
-- (question_template_points_check_rules exige un point du nœud ou de sa notion).
--
-- Présence : pas de « tout ou rien ». Le modèle est en prod ; la pile de la CI ne l'a pas. S'il
-- est PRÉSENT, il doit être exactement dans l'état relevé ; absent, il est ignoré. Prouvée par
-- tests/integration/questions-3-fonctions-affines-deplacer-representer.test.ts, qui fabrique une
-- copie portant le vrai identifiant, dans l'état relevé, puis rejoue CE fichier.
--
-- Gardes (avant toute écriture) : modèle présent encore publié, aux niveaux {3}, sur la notion
-- relevée, avec exactement le tag 3-039. Nœuds désignés par leur chemin, points par leur code,
-- résolus STRICTEMENT. Sinon : exception, rien n'est écrit.
--
-- Données d'élèves : aucune n'est modifiée (cartes, tentatives, devoirs non touchés).
--
-- Accès : aucune règle (policy) ne change. Question d'accès tranchée par David le 2026-12-15 :
-- personne ne gagne d'accès (le modèle est déjà publié, donc lisible) ; en miroir, personne ne
-- perd de lecture : seul son rangement change.
--
-- Rollback (aucune donnée d'élève). Il retire le tag 3-044, remet le modèle sur la notion
-- « Généralités sur les fonctions » et repose 3-039. Garde : il refuse si le modèle présent n'est
-- plus exactement sur le nœud et le tag laissés par la migration. Bloc éprouvé par le test
-- d'intégration, à jouer dans UNE transaction (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en
-- un seul envoi) :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- drop table if exists pg_temp._fa3_retour;
-- create temporary table _fa3_retour (
-- 	id uuid primary key, ancien text not null, nouveau text not null, source uuid, cible uuid
-- );
-- insert into _fa3_retour values ('b213f446-242b-4177-851a-2c50978a9f5f', '3-039', '3-044', null, null);
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || id::text, 0))
--   from _fa3_retour order by id;
-- select 1 from public.question_templates where id in (select id from _fa3_retour) order by id for update;
-- update _fa3_retour x set source = n.id
--   from public.classification_nodes b
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
--  where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Fonctions'
--    and n.name = 'Généralités sur les fonctions';
-- update _fa3_retour x set cible = s.id
--   from public.classification_nodes b
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
--   join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.archived_at is null
--  where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Fonctions'
--    and n.name = 'Fonctions affines' and s.name = 'expression et droite';
-- do $garde_retour$
-- declare v_presents integer; v_conformes integer;
-- begin
-- 	if exists (select 1 from _fa3_retour where source is null or cible is null) then
-- 		raise exception 'rollback : nœud introuvable';
-- 	end if;
-- 	select count(*) into v_presents from _fa3_retour r join public.question_templates q on q.id = r.id;
-- 	select count(*) into v_conformes from _fa3_retour r
-- 	  join public.question_templates q on q.id = r.id
-- 	 where q.classification_node_id = r.cible
-- 	   and (select array_agg(p.code order by p.code)
-- 	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
-- 	         where t.template_id = r.id) = array[r.nouveau];
-- 	if v_conformes <> v_presents then
-- 		raise exception 'rollback : nœud ou tags changés depuis la migration (% sur %)', v_conformes, v_presents;
-- 	end if;
-- end $garde_retour$;
-- delete from public.question_template_points t
--  using _fa3_retour r, public.curriculum_points p
--  where t.template_id = r.id and p.id = t.point_id and p.code = r.nouveau;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates q set classification_node_id = r.source
--   from _fa3_retour r where q.id = r.id;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- insert into public.question_template_points (template_id, point_id)
-- select r.id, p.id
--   from _fa3_retour r
--   join public.question_templates q on q.id = r.id
--   join public.curriculum_points p on p.code = r.ancien and p.grade = '3' and p.archived_at is null;
-- drop table _fa3_retour;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01). Les verrous sont pris après l'étape 1, ligne par ligne.
set local lock_timeout = '5s';

-- ---- 1. Le modèle, en table temporaire ---------------------------------------------------------
drop table if exists pg_temp._fa3;
create temporary table _fa3 (
	id uuid primary key,
	ancien text not null,
	nouveau text not null,
	source uuid,
	cible uuid
);
insert into _fa3 values ('b213f446-242b-4177-851a-2c50978a9f5f', '3-039', '3-044', null, null);

-- Verrous avant les gardes : le verrou consultatif par modèle que prennent les triggers des tags
-- (un tag ou un déplacement saisi pendant la migration attend sa fin), puis la ligne du modèle.
select pg_advisory_xact_lock(hashtextextended('question_template_points:' || id::text, 0))
  from _fa3 order by id;
select 1 from public.question_templates where id in (select id from _fa3) order by id for update;

-- ---- 2. Résolution STRICTE des nœuds -----------------------------------------------------------
-- source = la notion « Fonctions > Généralités sur les fonctions »
update _fa3 x set source = n.id
  from public.classification_nodes b
  join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
 where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Fonctions'
   and n.name = 'Généralités sur les fonctions';
-- cible = la sous-notion « Fonctions > Fonctions affines > expression et droite »
update _fa3 x set cible = s.id
  from public.classification_nodes b
  join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
  join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.archived_at is null
 where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Fonctions'
   and n.name = 'Fonctions affines' and s.name = 'expression et droite';

-- ---- 3. Gardes (avant toute écriture) ----------------------------------------------------------
do $garde$
declare v_presents integer; v_conformes integer; v_points integer;
begin
	if exists (select 1 from _fa3 where source is null or cible is null) then
		raise exception 'nœuds introuvables : % modèle(s)',
			(select count(*) from _fa3 where source is null or cible is null);
	end if;
	-- le point d'arrivée, actif et sur la notion du nœud cible
	select count(distinct p.code) into v_points from public.curriculum_points p
	  join _fa3 x on x.nouveau = p.code
	  join public.classification_nodes s on s.id = x.cible
	 where p.grade = '3' and p.archived_at is null and p.node_id in (s.id, s.parent_id);
	if v_points <> 1 then
		raise exception 'point d''arrivée introuvable ou déplacé : % sur 1', v_points;
	end if;

	select count(*) into v_presents from _fa3 r join public.question_templates q on q.id = r.id;
	-- publié, {3}, sur la notion d'origine, avec exactement l'ancien tag
	select count(*) into v_conformes from _fa3 r
	  join public.question_templates q on q.id = r.id
	 where q.status = 'published'
	   and q.grades::text[] = array['3']
	   and q.classification_node_id = r.source
	   and (select array_agg(p.code order by p.code)
	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
	         where t.template_id = r.id) = array[r.ancien];
	if v_conformes <> v_presents then
		raise exception 'modèle(s) changé(s) depuis le relevé (statut, niveaux, nœud ou tags) : % sur % conformes', v_conformes, v_presents;
	end if;
end $garde$;

-- ---- 4. Ancien tag retiré, nœud changé, nouveau tag posé ---------------------------------------
-- (un modèle absent n'est pas touché)
delete from public.question_template_points t
 using _fa3 r, public.curriculum_points p
 where t.template_id = r.id and p.id = t.point_id and p.code = r.ancien;

alter table public.question_templates disable trigger update_question_templates_updated_at;
update public.question_templates q set classification_node_id = r.cible
  from _fa3 r
 where q.id = r.id and q.classification_node_id = r.source;
alter table public.question_templates enable trigger update_question_templates_updated_at;

insert into public.question_template_points (template_id, point_id)
select r.id, p.id
  from _fa3 r
  join public.question_templates q on q.id = r.id
  join public.curriculum_points p on p.code = r.nouveau and p.grade = '3' and p.archived_at is null;

-- ---- 5. Vérifications ------------------------------------------------------------------------
do $check$
declare v_presents integer; v_conformes integer;
begin
	select count(*) into v_presents from _fa3 r join public.question_templates q on q.id = r.id;
	select count(*) into v_conformes from _fa3 r
	  join public.question_templates q on q.id = r.id
	 where q.classification_node_id = r.cible
	   and (select array_agg(p.code order by p.code)
	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
	         where t.template_id = r.id) = array[r.nouveau];
	if v_conformes <> v_presents then
		raise exception 'lot incohérent : nœud ou tags % sur %', v_conformes, v_presents;
	end if;
end $check$;

drop table _fa3;

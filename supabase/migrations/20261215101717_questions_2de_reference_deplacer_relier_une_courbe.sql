-- ============================================================================
-- series-seconde-reference : « Relier une courbe à sa fonction de référence » rangé dans « signe », point 2-329
-- ============================================================================
-- Décision de David (2026-12-15, chantier series-seconde-reference) : le modèle sert les séries du
-- chapitre « Se faire un répertoire de courbes : les fonctions de référence » ; il était publié sans
-- aucun point. Il est relié à 2-329 « Signe des fonctions de référence » (phase 0 du lot), et donc
-- rangé dans la sous-notion « signe » de sa notion actuelle, où est posé 2-329 (option recommandée,
-- suivie par David le 2026-12-15).
--
--   5eec6d7d Relier une courbe à sa fonction de référence
--     Fonctions > Généralités sur les fonctions  →  Fonctions > Généralités sur les fonctions > signe
--     tags {}  →  {2-329}
--
-- Ni le contenu, ni le statut, ni les niveaux du modèle ne changent ; `updated_at` est PRÉSERVÉ.
-- Relevé de la prod du 2026-12-15 (MCP, lecture seule) : publié, niveaux {2}, rangé sur la NOTION
-- « Généralités sur les fonctions » (branche « Fonctions »), aucun tag ; 2-329 (niveau 2) est posé
-- sur « Fonctions > Généralités sur les fonctions > signe ». Aucun tag à retirer.
--
-- Ordre imposé par les triggers des tags : déplacement d'abord, tag ensuite
-- (question_template_points_check_rules exige un point du nœud ou de sa notion).
--
-- Présence : pas de « tout ou rien ». Le modèle est en prod ; la pile de la CI ne l'a pas. S'il
-- est PRÉSENT, il doit être exactement dans l'état relevé ; absent, il est ignoré. Prouvée par
-- tests/integration/questions-2de-reference-deplacer-relier-une-courbe.test.ts, qui fabrique
-- une copie portant le vrai identifiant, dans l'état relevé, puis rejoue CE fichier.
--
-- Gardes (avant toute écriture) : modèle présent encore publié, aux niveaux {2}, sur la notion
-- relevée, sans aucun tag. Nœuds désignés par leur chemin, point par son code, résolus
-- STRICTEMENT. Sinon : exception, rien n'est écrit.
--
-- Données d'élèves : aucune n'est modifiée (cartes, tentatives, devoirs non touchés).
--
-- Accès : aucune règle (policy) ne change. Personne ne gagne d'accès (le modèle est déjà publié,
-- donc lisible) ; en miroir, personne ne perd de lecture : seuls son rangement et son tag changent.
--
-- Rollback (aucune donnée d'élève). Il retire le tag 2-329 et remet le modèle sur la notion.
-- Garde : il refuse si le modèle présent n'est plus exactement sur le nœud et les tags laissés par
-- la migration. Bloc éprouvé par le test d'intégration.
-- ⚠️ Coller TOUT le bloc, d'un seul envoi, entre `begin;` et `commit;` (ou `psql -1 -v
-- ON_ERROR_STOP=1 -f`). Le bloc éteint puis rallume le trigger `updated_at` : joué en partie, il
-- le laisserait éteint. Il ne porte pas lui-même `begin`/`commit` : les tests le jouent dans leur
-- propre transaction (tests/helpers/database/migration-rollback.ts).
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- drop table if exists pg_temp._ref2_retour;
-- create temporary table _ref2_retour (
-- 	id uuid primary key, nouveau text not null, source uuid, cible uuid
-- );
-- insert into _ref2_retour values ('5eec6d7d-a69b-4ef9-bebd-524e28044929', '2-329', null, null);
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || id::text, 0))
--   from _ref2_retour order by id;
-- select 1 from public.question_templates where id in (select id from _ref2_retour) order by id for update;
-- update _ref2_retour x set source = n.id, cible = s.id
--   from public.classification_nodes b
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
--   join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.archived_at is null
--  where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Fonctions'
--    and n.name = 'Généralités sur les fonctions' and s.name = 'signe';
-- do $garde_retour$
-- declare v_presents integer; v_conformes integer;
-- begin
-- 	if exists (select 1 from _ref2_retour where source is null or cible is null) then
-- 		raise exception 'rollback : nœud introuvable';
-- 	end if;
-- 	select count(*) into v_presents from _ref2_retour r join public.question_templates q on q.id = r.id;
-- 	select count(*) into v_conformes from _ref2_retour r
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
--  using _ref2_retour r, public.curriculum_points p
--  where t.template_id = r.id and p.id = t.point_id and p.code = r.nouveau;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates q set classification_node_id = r.source
--   from _ref2_retour r where q.id = r.id;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- drop table _ref2_retour;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` joue le fichier dans une transaction IMPLICITE, sans
-- bloc explicite : LOCK TABLE y est refusé (25P01). C'est cette transaction qui rend le fichier
-- atomique. Les verrous sont pris après l'étape 1, ligne par ligne.
set local lock_timeout = '5s';

-- ---- 1. Le modèle, en table temporaire ---------------------------------------------------------
drop table if exists pg_temp._ref2;
create temporary table _ref2 (
	id uuid primary key,
	nouveau text not null,
	source uuid,
	cible uuid
);
insert into _ref2 values ('5eec6d7d-a69b-4ef9-bebd-524e28044929', '2-329', null, null);

-- Verrous avant les gardes : le verrou consultatif par modèle que prennent les triggers des tags
-- (un tag ou un déplacement saisi pendant la migration attend sa fin), puis la ligne du modèle.
select pg_advisory_xact_lock(hashtextextended('question_template_points:' || id::text, 0))
  from _ref2 order by id;
select 1 from public.question_templates where id in (select id from _ref2) order by id for update;

-- ---- 2. Résolution STRICTE des nœuds -----------------------------------------------------------
-- source = la notion « Fonctions > Généralités sur les fonctions » ; cible = sa sous-notion « signe »
update _ref2 x set source = n.id, cible = s.id
  from public.classification_nodes b
  join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
  join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.archived_at is null
 where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Fonctions'
   and n.name = 'Généralités sur les fonctions' and s.name = 'signe';

-- ---- 3. Gardes (avant toute écriture) ----------------------------------------------------------
do $garde$
declare v_presents integer; v_conformes integer; v_points integer;
begin
	if exists (select 1 from _ref2 where source is null or cible is null) then
		raise exception 'nœuds introuvables : % modèle(s)',
			(select count(*) from _ref2 where source is null or cible is null);
	end if;
	-- le point d'arrivée, actif et sur le nœud cible
	select count(distinct p.code) into v_points from public.curriculum_points p
	  join _ref2 x on x.nouveau = p.code
	 where p.grade = '2' and p.archived_at is null and p.node_id = x.cible;
	if v_points <> 1 then
		raise exception 'point d''arrivée introuvable ou déplacé : % sur 1', v_points;
	end if;

	select count(*) into v_presents from _ref2 r join public.question_templates q on q.id = r.id;
	-- publié, {2}, sur la notion d'origine, sans aucun tag
	select count(*) into v_conformes from _ref2 r
	  join public.question_templates q on q.id = r.id
	 where q.status = 'published'
	   and q.grades::text[] = array['2']
	   and q.classification_node_id = r.source
	   and not exists (select 1 from public.question_template_points t where t.template_id = r.id);
	if v_conformes <> v_presents then
		raise exception 'modèle(s) changé(s) depuis le relevé (statut, niveaux, nœud ou tags) : % sur % conformes', v_conformes, v_presents;
	end if;
end $garde$;

-- ---- 4. Nœud changé, tag posé ------------------------------------------------------------------
-- (un modèle absent n'est pas touché)
alter table public.question_templates disable trigger update_question_templates_updated_at;
update public.question_templates q set classification_node_id = r.cible
  from _ref2 r
 where q.id = r.id and q.classification_node_id = r.source;
alter table public.question_templates enable trigger update_question_templates_updated_at;

insert into public.question_template_points (template_id, point_id)
select r.id, p.id
  from _ref2 r
  join public.question_templates q on q.id = r.id
  join public.curriculum_points p on p.code = r.nouveau and p.grade = '2' and p.archived_at is null;

-- ---- 5. Vérifications ------------------------------------------------------------------------
do $check$
declare v_presents integer; v_conformes integer;
begin
	select count(*) into v_presents from _ref2 r join public.question_templates q on q.id = r.id;
	select count(*) into v_conformes from _ref2 r
	  join public.question_templates q on q.id = r.id
	 where q.classification_node_id = r.cible
	   and (select array_agg(p.code order by p.code)
	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
	         where t.template_id = r.id) = array[r.nouveau];
	if v_conformes <> v_presents then
		raise exception 'lot incohérent : nœud ou tags % sur %', v_conformes, v_presents;
	end if;
end $check$;

drop table _ref2;

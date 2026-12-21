-- ============================================================================
-- series-5e-calcul-litteral : la sous-notion « écriture simplifiée » est fusionnée dans « réduction »
-- ============================================================================
-- Décision de David (2026-12-21) : sous « Algèbre > Calcul littéral », « écriture simplifiée » et
-- « réduction » désignent le même savoir-faire (supprimer le signe ×, réduire un produit, une somme).
-- La sous-notion « réduction » garde son nom et reçoit tout ce qui était rangé sous « écriture
-- simplifiée », qui est ARCHIVÉE (archived_at), pas supprimée. Les positions des sœurs ne changent
-- pas.
--
--   Le point 3-012 (3e), posé sur « écriture simplifiée », passe sur « réduction ».
--   Les 8 modèles publiés passent sur « réduction » :
--     077c01e0 Simplifier le symbole de multiplication ............. {5}, aucun tag → + 5-039
--     33b1b496 Simplifier le symbole de multiplication ............. {5}, aucun tag → + 5-039
--     6fbf1ab2 Simplifier un produit par 0 ou 1 .................... {5}, aucun tag → + 5-039
--     7410800b Simplifier à l'aide d'un carré ou d'un cube ......... {5}, aucun tag → + 5-039
--     9282919f Simplifier un quotient d'expressions littérales ..... {3}, 3-012 (gardé)
--     93a5f7a9 Réduire un produit .................................. {3}, 3-012 (gardé)
--     df63e462 Cours : vrai ou faux sur l'écriture simplifiée ...... {3}, 3-012 (gardé)
--     36a37542 Calcul littéral multiplicatif ....................... {2}, 2-489 (gardé, sur la notion)
--   Les 2 rangements secondaires d'exercices (06c55f48, a9703028 ; non principaux, position 1)
--   passent sur « réduction » (ni l'un ni l'autre n'y est déjà rangé).
--
-- Ni le contenu, ni le statut, ni les niveaux des modèles ne changent ; leur `updated_at` est
-- PRÉSERVÉ. Le point 3-012 et le nœud archivé voient leur `updated_at` avancer (vrai changement).
-- Relevé de la prod du 2026-12-21 (MCP, lecture seule) : l'état ci-dessus ; 3-012 porté par les
-- 3 modèles de 3e seulement, par aucun exercice ; 5-039 déjà sur « réduction » ; aucune autre
-- référence au nœud source (autre point, modèle, rangement d'exercice ou de fiche, série,
-- student_mathoux, student_combat_moves, nœud enfant).
--
-- Ordre imposé par les triggers des tags (lus dans 20261013120000_tags_modeles_points.sql) :
--   - question_templates_guard_point_tags refuse de déplacer un modèle qui porte un point resté
--     sur l'ancien nœud, et curriculum_points_guard_tags refuse de déplacer un point porté par un
--     modèle resté sur l'ancien nœud : ni l'un ni l'autre ne peut passer en premier. Les tags
--     3-012 sont donc RETIRÉS d'abord, modèles et point déplacés, puis les tags REPOSÉS
--     (question_template_points_check_rules : point sur le nœud du modèle ou sur sa notion) ;
--   - 2-489 est sur la notion « Calcul littéral », compatible avec les deux sous-notions : gardé ;
--   - classification_target_is_leafish refuse un rangement vers un nœud archivé : l'archivage
--     vient EN DERNIER (et le rollback désarchive EN PREMIER) ;
--   - classification_nodes_check_children refuse d'archiver un nœud qui a un enfant actif.
--
-- Présence : pas de « tout ou rien ». La base locale porte les 8 modèles et les 2 exercices, la
-- pile de la CI aucun ; nœuds et points existent partout (posés par les migrations). Chaque modèle
-- ou exercice PRÉSENT doit être exactement dans l'état relevé, un absent est ignoré. Prouvée par
-- tests/integration/questions-5-calcul-litteral-fusion-ecriture-simplifiee.test.ts, qui fabrique des
-- copies portant les vrais identifiants, dans l'état relevé, puis rejoue CE fichier.
--
-- Gardes (avant toute écriture) : nœuds désignés par leur chemin, points par leur code, résolus
-- STRICTEMENT ; chaque modèle présent publié, aux niveaux, au nœud et aux tags relevés ; chaque
-- exercice présent rangé (non principal) sur la source et pas sur la cible ; 3-012 porté par aucun
-- autre modèle, par aucun exercice ; aucune autre référence au nœud source. Sinon : exception, rien
-- n'est écrit. Après les déplacements, l'archivage est refusé si quoi que ce soit reste sur la source.
--
-- Données d'élèves : aucune n'est modifiée (cartes, tentatives, devoirs non touchés) ; aucune ne
-- référence le nœud source (vérifié par la garde).
--
-- Accès : aucune règle (policy) ne change. Question d'accès posée à David AVANT le SQL, tranchée
-- par lui le 2026-12-21 : personne ne gagne d'accès (modèles et exercices déjà publiés, donc
-- lisibles) ; en miroir, personne ne perd de lecture : ils changent seulement de rangement.
--
-- Rollback (aucune donnée d'élève). Il désarchive « écriture simplifiée », y remet le point 3-012,
-- les 8 modèles et les 2 rangements d'exercices, retire les 4 tags 5-039 posés. Garde : il refuse
-- si un modèle ou un exercice présent n'est plus exactement dans l'état laissé par la migration,
-- ou si 3-012 est porté par un autre modèle ou par un exercice. Bloc éprouvé par le test
-- d'intégration, à jouer dans UNE transaction (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL
-- en un seul envoi) :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- drop table if exists pg_temp._fusion_es_retour, pg_temp._fusion_es_exos_retour, pg_temp._fusion_es_noeuds_retour;
-- create temporary table _fusion_es_retour (id uuid primary key, tags_avant text[] not null, tags_apres text[] not null);
-- insert into _fusion_es_retour values
-- 	('077c01e0-0c8a-4ff9-a57e-279ec35659ec', '{}', '{5-039}'),
-- 	('33b1b496-0de3-47bb-b19a-ff016fd08ef5', '{}', '{5-039}'),
-- 	('6fbf1ab2-c476-4a6c-bd98-ce2c58d8c459', '{}', '{5-039}'),
-- 	('7410800b-83d3-40a3-8a2d-dc4b16a4679d', '{}', '{5-039}'),
-- 	('9282919f-5f38-4978-b3a5-cd60025fbf50', '{3-012}', '{3-012}'),
-- 	('93a5f7a9-61f2-4553-a529-6f89c37b569c', '{3-012}', '{3-012}'),
-- 	('df63e462-502a-4d91-b9a1-2a39e9579e55', '{3-012}', '{3-012}'),
-- 	('36a37542-6efd-473d-9d2b-37227e1bcc2f', '{2-489}', '{2-489}');
-- create temporary table _fusion_es_exos_retour (id uuid primary key);
-- insert into _fusion_es_exos_retour values
-- 	('06c55f48-9517-4fde-8748-11f33dae2a6b'),
-- 	('a9703028-2db8-498e-a123-8268d4f16774');
-- create temporary table _fusion_es_noeuds_retour as
-- select (select ss.id
--           from public.classification_nodes b
--           join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
--           join public.classification_nodes ss on ss.parent_id = n.id and ss.kind = 'subnotion' and ss.archived_at is not null
--          where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Algèbre'
--            and n.name = 'Calcul littéral' and ss.name = 'écriture simplifiée') as source,
--        (select sc.id
--           from public.classification_nodes b
--           join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
--           join public.classification_nodes sc on sc.parent_id = n.id and sc.kind = 'subnotion' and sc.archived_at is null
--          where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Algèbre'
--            and n.name = 'Calcul littéral' and sc.name = 'réduction') as cible;
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || id::text, 0))
--   from _fusion_es_retour order by id;
-- select pg_advisory_xact_lock(hashtextextended('exercise_curriculum_points:' || id::text, 0))
--   from _fusion_es_exos_retour order by id;
-- select 1 from public.question_templates where id in (select id from _fusion_es_retour) order by id for update;
-- select 1 from public.classification_nodes where id in (select source from _fusion_es_noeuds_retour union all select cible from _fusion_es_noeuds_retour) order by id for update;
-- select 1 from public.curriculum_points where code = '3-012' and grade = '3' for update;
-- do $garde_retour$
-- declare v_source uuid; v_cible uuid; v_presents integer; v_conformes integer;
-- begin
-- 	select source, cible into v_source, v_cible from _fusion_es_noeuds_retour;
-- 	if v_source is null or v_cible is null then
-- 		raise exception 'rollback : nœud introuvable (source archivée ou cible active)';
-- 	end if;
-- 	if (select count(*) from public.curriculum_points
-- 	     where code = '3-012' and grade = '3' and archived_at is null and node_id = v_cible) <> 1 then
-- 		raise exception 'rollback : le point 3-012 n''est plus sur « réduction »';
-- 	end if;
-- 	if exists (select 1 from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
-- 	            where p.code = '3-012' and p.grade = '3'
-- 	              and t.template_id not in (select id from _fusion_es_retour where '3-012' = any(tags_avant)))
-- 	   or exists (select 1 from public.exercise_curriculum_points e join public.curriculum_points p on p.id = e.point_id
-- 	               where p.code = '3-012' and p.grade = '3') then
-- 		raise exception 'rollback : le point 3-012 est porté par un autre contenu depuis la migration';
-- 	end if;
-- 	select count(*) into v_presents from _fusion_es_retour r join public.question_templates q on q.id = r.id;
-- 	select count(*) into v_conformes from _fusion_es_retour r
-- 	  join public.question_templates q on q.id = r.id
-- 	 where q.classification_node_id = v_cible
-- 	   and coalesce((select array_agg(p.code order by p.code)
-- 	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
-- 	         where t.template_id = r.id), '{}') = r.tags_apres;
-- 	if v_conformes <> v_presents then
-- 		raise exception 'rollback : nœud ou tags changés depuis la migration (% sur %)', v_conformes, v_presents;
-- 	end if;
-- 	select count(*) into v_presents from _fusion_es_exos_retour r join public.exercises x on x.id = r.id;
-- 	select count(*) into v_conformes from _fusion_es_exos_retour r
-- 	  join public.exercise_classifications c on c.exercise_id = r.id and c.node_id = v_cible and not c.is_primary;
-- 	if v_conformes <> v_presents then
-- 		raise exception 'rollback : rangement d''exercice changé depuis la migration (% sur %)', v_conformes, v_presents;
-- 	end if;
-- end $garde_retour$;
-- update public.classification_nodes set archived_at = null where id = (select source from _fusion_es_noeuds_retour);
-- delete from public.question_template_points t
--  using _fusion_es_retour r, public.curriculum_points p
--  where t.template_id = r.id and p.id = t.point_id and p.code in ('3-012', '5-039') and p.code = any(r.tags_apres);
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates q set classification_node_id = (select source from _fusion_es_noeuds_retour)
--  where q.id in (select id from _fusion_es_retour);
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- update public.exercise_classifications c set node_id = (select source from _fusion_es_noeuds_retour)
--  where c.exercise_id in (select id from _fusion_es_exos_retour) and c.node_id = (select cible from _fusion_es_noeuds_retour);
-- update public.curriculum_points set node_id = (select source from _fusion_es_noeuds_retour)
--  where code = '3-012' and grade = '3' and archived_at is null;
-- insert into public.question_template_points (template_id, point_id)
-- select r.id, p.id
--   from _fusion_es_retour r
--   join public.question_templates q on q.id = r.id
--   join public.curriculum_points p on p.code = '3-012' and p.grade = '3' and p.archived_at is null
--  where '3-012' = any(r.tags_avant);
-- drop table _fusion_es_retour, _fusion_es_exos_retour, _fusion_es_noeuds_retour;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01). Les verrous sont pris après l'étape 1, ligne par ligne.
set local lock_timeout = '5s';

-- ---- 1. Le relevé, en tables temporaires -------------------------------------------------------
drop table if exists pg_temp._fusion_es, pg_temp._fusion_es_exos, pg_temp._fusion_es_noeuds;
create temporary table _fusion_es (
	id uuid primary key,
	grades text[] not null,
	tags_avant text[] not null,
	tags_apres text[] not null
);
insert into _fusion_es values
	('077c01e0-0c8a-4ff9-a57e-279ec35659ec', '{5}', '{}', '{5-039}'),
	('33b1b496-0de3-47bb-b19a-ff016fd08ef5', '{5}', '{}', '{5-039}'),
	('6fbf1ab2-c476-4a6c-bd98-ce2c58d8c459', '{5}', '{}', '{5-039}'),
	('7410800b-83d3-40a3-8a2d-dc4b16a4679d', '{5}', '{}', '{5-039}'),
	('9282919f-5f38-4978-b3a5-cd60025fbf50', '{3}', '{3-012}', '{3-012}'),
	('93a5f7a9-61f2-4553-a529-6f89c37b569c', '{3}', '{3-012}', '{3-012}'),
	('df63e462-502a-4d91-b9a1-2a39e9579e55', '{3}', '{3-012}', '{3-012}'),
	('36a37542-6efd-473d-9d2b-37227e1bcc2f', '{2}', '{2-489}', '{2-489}');

create temporary table _fusion_es_exos (id uuid primary key);
insert into _fusion_es_exos values
	('06c55f48-9517-4fde-8748-11f33dae2a6b'),
	('a9703028-2db8-498e-a123-8268d4f16774');

-- ---- 2. Résolution STRICTE des nœuds (actifs, par leur chemin) ---------------------------------
create temporary table _fusion_es_noeuds as
select
	(select array_agg(s.id)
	   from public.classification_nodes b
	   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
	   join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.archived_at is null
	  where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Algèbre'
	    and n.name = 'Calcul littéral' and s.name = 'écriture simplifiée') as sources,
	(select array_agg(s.id)
	   from public.classification_nodes b
	   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
	   join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.archived_at is null
	  where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Algèbre'
	    and n.name = 'Calcul littéral' and s.name = 'réduction') as cibles;

do $resolution$
begin
	if (select coalesce(cardinality(sources), 0) <> 1 or coalesce(cardinality(cibles), 0) <> 1 from _fusion_es_noeuds) then
		raise exception 'nœuds introuvables ou ambigus : « écriture simplifiée » et « réduction » sous « Algèbre > Calcul littéral »';
	end if;
end $resolution$;

-- Verrous avant les gardes : le verrou consultatif par modèle et par exercice que prennent les
-- triggers des tags (un tag ou un déplacement saisi pendant la migration attend sa fin), puis les
-- lignes des modèles, des deux nœuds et des deux points.
select pg_advisory_xact_lock(hashtextextended('question_template_points:' || id::text, 0))
  from _fusion_es order by id;
select pg_advisory_xact_lock(hashtextextended('exercise_curriculum_points:' || id::text, 0))
  from _fusion_es_exos order by id;
select 1 from public.question_templates where id in (select id from _fusion_es) order by id for update;
select 1 from public.classification_nodes
 where id in (select sources[1] from _fusion_es_noeuds union all select cibles[1] from _fusion_es_noeuds)
 order by id for update;
select 1 from public.curriculum_points
 where (code = '3-012' and grade = '3') or (code = '5-039' and grade = '5') order by id for update;

-- ---- 3. Gardes (avant toute écriture) ----------------------------------------------------------
do $garde$
declare
	v_source uuid;
	v_cible uuid;
	v_presents integer;
	v_conformes integer;
	v_n integer;
begin
	select sources[1], cibles[1] into v_source, v_cible from _fusion_es_noeuds;

	-- les points, résolus strictement : 3-012 sur la source, 5-039 sur la cible
	if (select count(*) from public.curriculum_points
	     where code = '3-012' and grade = '3' and archived_at is null and node_id = v_source) <> 1 then
		raise exception 'point 3-012 introuvable ou déjà déplacé';
	end if;
	if (select count(*) from public.curriculum_points
	     where code = '5-039' and grade = '5' and archived_at is null and node_id = v_cible) <> 1 then
		raise exception 'point 5-039 introuvable ou hors de « réduction »';
	end if;
	-- aucun autre point sur la source
	select count(*) into v_n from public.curriculum_points where node_id = v_source and code <> '3-012';
	if v_n <> 0 then
		raise exception 'autre(s) point(s) sur « écriture simplifiée » : %', v_n;
	end if;
	-- 3-012 porté par les seuls modèles relevés, par aucun exercice
	if exists (select 1 from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
	            where p.code = '3-012' and p.grade = '3'
	              and t.template_id not in (select id from _fusion_es where '3-012' = any(tags_avant)))
	   or exists (select 1 from public.exercise_curriculum_points e join public.curriculum_points p on p.id = e.point_id
	               where p.code = '3-012' and p.grade = '3') then
		raise exception 'le point 3-012 est porté par un contenu hors du relevé';
	end if;

	-- aucun autre contenu ni référence sur la source
	select count(*) into v_n from public.question_templates
	 where classification_node_id = v_source and id not in (select id from _fusion_es);
	if v_n <> 0 then
		raise exception 'modèle(s) hors du relevé sur « écriture simplifiée » : %', v_n;
	end if;
	select count(*) into v_n from public.exercise_classifications
	 where node_id = v_source and exercise_id not in (select id from _fusion_es_exos);
	if v_n <> 0 then
		raise exception 'exercice(s) hors du relevé sur « écriture simplifiée » : %', v_n;
	end if;
	if exists (select 1 from public.classification_nodes where parent_id = v_source)
	   or exists (select 1 from public.worksheet_classifications where node_id = v_source)
	   or exists (select 1 from public.series where notion_node_id = v_source)
	   or exists (select 1 from public.student_mathoux where notion_id = v_source)
	   or exists (select 1 from public.student_combat_moves where notion_id = v_source) then
		raise exception 'référence inattendue à « écriture simplifiée » (enfant, fiche, série ou donnée d''élève)';
	end if;

	-- modèles présents : publiés, aux niveaux, au nœud et aux tags relevés
	select count(*) into v_presents from _fusion_es r join public.question_templates q on q.id = r.id;
	select count(*) into v_conformes from _fusion_es r
	  join public.question_templates q on q.id = r.id
	 where q.status = 'published'
	   and q.grades::text[] = r.grades
	   and q.classification_node_id = v_source
	   and coalesce((select array_agg(p.code order by p.code)
	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
	         where t.template_id = r.id), '{}') = r.tags_avant;
	if v_conformes <> v_presents then
		raise exception 'modèle(s) changé(s) depuis le relevé (statut, niveaux, nœud ou tags) : % sur % conformes', v_conformes, v_presents;
	end if;

	-- exercices présents : rangés (non principal) sur la source, pas déjà sur la cible
	select count(*) into v_presents from _fusion_es_exos r join public.exercises x on x.id = r.id;
	select count(*) into v_conformes from _fusion_es_exos r
	  join public.exercise_classifications c on c.exercise_id = r.id and c.node_id = v_source and not c.is_primary
	 where not exists (select 1 from public.exercise_classifications c2
	                    where c2.exercise_id = r.id and c2.node_id = v_cible);
	if v_conformes <> v_presents then
		raise exception 'exercice(s) changé(s) depuis le relevé (rangement) : % sur % conformes', v_conformes, v_presents;
	end if;
end $garde$;

-- ---- 4. Tags 3-012 retirés, modèles, exercices et point déplacés, tags posés -------------------
-- (un modèle ou un exercice absent n'est pas touché)
delete from public.question_template_points t
 using _fusion_es r, public.curriculum_points p
 where t.template_id = r.id and p.id = t.point_id and p.code = '3-012' and p.grade = '3';

alter table public.question_templates disable trigger update_question_templates_updated_at;
update public.question_templates q set classification_node_id = (select cibles[1] from _fusion_es_noeuds)
 where q.id in (select id from _fusion_es)
   and q.classification_node_id = (select sources[1] from _fusion_es_noeuds);
alter table public.question_templates enable trigger update_question_templates_updated_at;

update public.exercise_classifications c set node_id = (select cibles[1] from _fusion_es_noeuds)
 where c.exercise_id in (select id from _fusion_es_exos)
   and c.node_id = (select sources[1] from _fusion_es_noeuds);

update public.curriculum_points set node_id = (select cibles[1] from _fusion_es_noeuds)
 where code = '3-012' and grade = '3' and archived_at is null
   and node_id = (select sources[1] from _fusion_es_noeuds);

-- 3-012 reposé sur les trois modèles de 3e, 5-039 posé sur les quatre de 5e (2-489, jamais retiré,
-- n'est pas dans la jointure)
insert into public.question_template_points (template_id, point_id)
select r.id, p.id
  from _fusion_es r
  join public.question_templates q on q.id = r.id
  join public.curriculum_points p on p.archived_at is null
   and ((p.code = '3-012' and p.grade = '3') or (p.code = '5-039' and p.grade = '5'))
 where p.code = any(r.tags_apres);

-- ---- 5. La source, vide, est archivée ----------------------------------------------------------
do $vide$
declare v_source uuid;
begin
	select sources[1] into v_source from _fusion_es_noeuds;
	if exists (select 1 from public.question_templates where classification_node_id = v_source)
	   or exists (select 1 from public.exercise_classifications where node_id = v_source)
	   or exists (select 1 from public.curriculum_points where node_id = v_source)
	   or exists (select 1 from public.worksheet_classifications where node_id = v_source)
	   or exists (select 1 from public.series where notion_node_id = v_source)
	   or exists (select 1 from public.student_mathoux where notion_id = v_source)
	   or exists (select 1 from public.student_combat_moves where notion_id = v_source)
	   or exists (select 1 from public.classification_nodes where parent_id = v_source) then
		raise exception '« écriture simplifiée » n''est pas vide après les déplacements : archivage refusé';
	end if;
end $vide$;

update public.classification_nodes set archived_at = now()
 where id = (select sources[1] from _fusion_es_noeuds);

-- ---- 6. Vérifications ------------------------------------------------------------------------
do $check$
declare v_cible uuid; v_presents integer; v_conformes integer;
begin
	select cibles[1] into v_cible from _fusion_es_noeuds;
	select count(*) into v_presents from _fusion_es r join public.question_templates q on q.id = r.id;
	select count(*) into v_conformes from _fusion_es r
	  join public.question_templates q on q.id = r.id
	 where q.classification_node_id = v_cible
	   and coalesce((select array_agg(p.code order by p.code)
	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
	         where t.template_id = r.id), '{}') = r.tags_apres;
	if v_conformes <> v_presents then
		raise exception 'lot incohérent : nœud ou tags % sur %', v_conformes, v_presents;
	end if;
	select count(*) into v_presents from _fusion_es_exos r join public.exercises x on x.id = r.id;
	select count(*) into v_conformes from _fusion_es_exos r
	  join public.exercise_classifications c on c.exercise_id = r.id and c.node_id = v_cible;
	if v_conformes <> v_presents then
		raise exception 'exercices incohérents : % sur %', v_conformes, v_presents;
	end if;
	if (select count(*) from public.curriculum_points
	     where code = '3-012' and grade = '3' and archived_at is null and node_id = v_cible) <> 1 then
		raise exception 'point 3-012 non déplacé';
	end if;
end $check$;

drop table _fusion_es, _fusion_es_exos, _fusion_es_noeuds;

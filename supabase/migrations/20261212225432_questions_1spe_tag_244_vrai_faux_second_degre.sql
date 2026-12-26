-- ============================================================================
-- series-1spe-second-degre : le vrai ou faux du second degré reçoit le point 1SPE-244
-- ============================================================================
-- Décision de David (2026-12-12, composition du chapitre « Sortir du modèle linéaire : le second
-- degré ») : le modèle publié f8ccc8b6 « Vrai ou Faux sur les polynômes du second degré », pris dans
-- la série « Racines et factorisation · Cours », n'a aucun point du programme ; il reçoit 1SPE-244
-- (fonction polynôme du second degré donnée sous forme factorisée ; racines).
--
-- Relevé de la prod du 2026-12-12 (MCP, lecture seule) : modèle publié, niveaux {1_SPE}, rangé sous
-- « Fonctions > Second degré », aucun tag ; 1SPE-244 (1_SPE, actif) est sur ce même nœud. Le modèle ne
-- change donc pas de nœud : un seul tag ajouté. Ni le contenu, ni le statut, ni les niveaux, ni
-- `updated_at` ne changent.
--
-- Présence : la base locale et la pile de la CI n'ont pas ce modèle (il n'existe qu'en prod) ; s'il
-- est absent, la migration ne fait rien. S'il est présent, il doit être exactement dans l'état
-- relevé, sinon exception et rien n'est écrit. Prouvée par
-- tests/integration/questions-1spe-tag-244-vrai-faux-second-degre.test.ts, qui fabrique une copie
-- portant le vrai identifiant dans l'état relevé, puis rejoue CE fichier.
--
-- Données d'élèves : aucune n'est modifiée.
--
-- Accès : aucune règle (policy) ne change. Question d'accès posée à David, tranchée le 2026-12-12
-- (« oui ») : personne ne gagne de lecture (le modèle est déjà publié, donc lisible) ; en miroir,
-- personne n'en perd. Le point sert au rangement et aux statistiques par point.
--
-- Rollback (aucune donnée d'élève) : retire ce seul tag. Garde : il refuse si le modèle présent ne
-- porte plus exactement 1SPE-244. Bloc éprouvé par le test d'intégration, à jouer dans UNE
-- transaction (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi) :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:f8ccc8b6-b5ec-4fce-9c74-8dd1520bb709', 0));
-- do $garde_retour$
-- begin
-- 	if exists (select 1 from public.question_templates where id = 'f8ccc8b6-b5ec-4fce-9c74-8dd1520bb709')
-- 	   and coalesce((select array_agg(p.code order by p.code)
-- 	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
-- 	         where t.template_id = 'f8ccc8b6-b5ec-4fce-9c74-8dd1520bb709'), array[]::text[]) <> array['1SPE-244'] then
-- 		raise exception 'rollback : tags changés depuis la migration';
-- 	end if;
-- end $garde_retour$;
-- delete from public.question_template_points t
--  using public.curriculum_points p
--  where t.template_id = 'f8ccc8b6-b5ec-4fce-9c74-8dd1520bb709' and p.id = t.point_id and p.code = '1SPE-244';
-- ROLLBACK:END
-- ============================================================================

set local lock_timeout = '5s';

-- Verrous avant les gardes : le verrou consultatif que prennent les triggers des tags, puis la ligne.
select pg_advisory_xact_lock(hashtextextended('question_template_points:f8ccc8b6-b5ec-4fce-9c74-8dd1520bb709', 0));
select 1 from public.question_templates where id = 'f8ccc8b6-b5ec-4fce-9c74-8dd1520bb709' for update;

-- ---- Gardes (avant toute écriture) -------------------------------------------------------------
do $garde$
declare v_noeud uuid; v_points integer;
begin
	if not exists (select 1 from public.question_templates where id = 'f8ccc8b6-b5ec-4fce-9c74-8dd1520bb709') then
		return; -- base sans le modèle (locale, CI) : rien à faire
	end if;
	-- « Fonctions > Second degré », résolu strictement
	select n.id into strict v_noeud
	  from public.classification_nodes b
	  join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
	 where b.kind = 'branch' and b.parent_id is null and b.archived_at is null
	   and b.name = 'Fonctions' and n.name = 'Second degré';
	-- le point, actif, de 1re spé, sur ce nœud
	select count(*) into v_points from public.curriculum_points p
	 where p.code = '1SPE-244' and p.grade = '1_SPE' and p.archived_at is null and p.node_id = v_noeud;
	if v_points <> 1 then
		raise exception 'point 1SPE-244 introuvable ou déplacé';
	end if;
	-- le modèle : publié, {1_SPE}, sur ce nœud, sans aucun tag
	if not exists (
		select 1 from public.question_templates q
		 where q.id = 'f8ccc8b6-b5ec-4fce-9c74-8dd1520bb709'
		   and q.status = 'published'
		   and q.grades::text[] = array['1_SPE']
		   and q.classification_node_id = v_noeud
		   and not exists (select 1 from public.question_template_points t where t.template_id = q.id)
	) then
		raise exception 'modèle f8ccc8b6 changé depuis le relevé (statut, niveaux, nœud ou tags)';
	end if;
end $garde$;

-- ---- Le tag (un modèle absent n'est pas touché) ------------------------------------------------
insert into public.question_template_points (template_id, point_id)
select q.id, p.id
  from public.question_templates q
  join public.curriculum_points p on p.code = '1SPE-244' and p.grade = '1_SPE' and p.archived_at is null
 where q.id = 'f8ccc8b6-b5ec-4fce-9c74-8dd1520bb709';

-- ---- Vérification ------------------------------------------------------------------------------
do $check$
begin
	if exists (select 1 from public.question_templates where id = 'f8ccc8b6-b5ec-4fce-9c74-8dd1520bb709')
	   and coalesce((select array_agg(p.code order by p.code)
	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
	         where t.template_id = 'f8ccc8b6-b5ec-4fce-9c74-8dd1520bb709'), array[]::text[]) <> array['1SPE-244'] then
		raise exception 'tag incohérent après la migration';
	end if;
end $check$;

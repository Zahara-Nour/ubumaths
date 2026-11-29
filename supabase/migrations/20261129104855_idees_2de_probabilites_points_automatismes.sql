-- ============================================================================
-- Chantier « idees-2de-probabilites » : quatre points neufs, automatismes de probabilités de 2de
-- ============================================================================
--   Le BO de 2de (automatismes, p. 6, bloc « Probabilités ») liste quatre puces qu'aucun point de
--   2de ne portait (relevé de la prod du 2026-11-29, MCP : 295 points de 2de, code maximal 2-496,
--   aucune rubrique « Automatismes > Probabilités ») :
--     2-497 « Savoir qu'une probabilité est un nombre entre 0 et 1 » (connaissance)
--           → Probabilités > Expériences aléatoires > probabilité simple
--     2-498 « Calculer la probabilité de l'évènement contraire » (savoir-faire)
--           → Probabilités > Expériences aléatoires > probabilité simple (comme 4-079)
--     2-499 « Calculer la probabilité d'un évènement comme somme des probabilités des issues qui
--           le composent » (savoir-faire) → Probabilités > Expériences aléatoires > événements
--     2-500 « Utiliser la relation P(A) = Card(A)/Card(Ω) dans le cas de l'équiprobabilité »
--           (savoir-faire) → Probabilités > Expériences aléatoires > équiprobabilité
--   Rubrique « Automatismes > Probabilités », attendu, fluence (comme les autres automatismes).
--   Rangs d'affichage 57 à 60, juste après 2-402 (rang 56, dernier automatisme) : les points de
--   2de de rang ⩾ 57 descendent de quatre rangs (l'ordre de chaque niveau reste 1..N, sans trou ni
--   doublon, ce qu'exige tests/integration/passe-points-lycee.test.ts).
--   Références d'automatismes : 2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP (décision C16 : la 1re
--   reprend toute la liste des automatismes de 2de ; décision A1 : T_SPE et T_COMP reprennent celle
--   de 1re spé ; T_TECHNO non, décision T4). Comme 2-496, sauf T_TECHNO (son BO ne liste pas ces
--   puces).
-- Points validés par David le 2026-11-29 (question Q1, journal docs/wip/idees-2de-probabilites-progress.md).
--
-- Aucun modèle n'est rangé ni tagué ici : le rangement viendra avec le lot de modèles du chantier.
--
-- Gardes : les codes 2-497 à 2-500 doivent être libres ; 2-402 doit être encore au rang 56 ; nœuds
-- désignés par leur chemin, résolus STRICTEMENT (un nœud absent ou archivé fait échouer).
--
-- Données d'élèves : aucune (points neufs, sans suivi ni tag).
--
-- Accès : personne ne gagne ni ne perd d'accès (question posée à David avant le SQL, tranchée le
-- 2026-11-29 : personne ne lit rien de neuf). Aucune règle (policy) ne change. Effet visible :
-- quatre points de plus au programme de 2de (lus par les mêmes personnes que les autres).
--
-- Rollback (aucune donnée d'élève). Il supprime les références et les points, puis remonte de
-- quatre rangs les points de 2de qui suivaient. Toutes les tables qui visent un point ne bloquent
-- pas son `delete` (relevé de la prod du 2026-11-29 : srs_anti_fraud_flags et
-- exercise_curriculum_points en CASCADE, student_beasts en SET NULL) : une garde refuse donc le
-- rollback dès qu'une ligne, hors références d'automatismes, vise un des quatre points. Bloc
-- éprouvé par le test d'intégration, à jouer dans UNE transaction (`psql -1 -v ON_ERROR_STOP=1 -f`,
-- ou l'éditeur SQL en un seul envoi) :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- do $garde_rollback$
-- declare v_ids uuid[];
-- begin
-- 	select array_agg(id) into v_ids from public.curriculum_points
-- 	 where code in ('2-497', '2-498', '2-499', '2-500');
-- 	if exists (select 1 from public.question_template_points where point_id = any(v_ids))
-- 	   or exists (select 1 from public.student_point_state where point_id = any(v_ids))
-- 	   or exists (select 1 from public.journal_entry_points where point_id = any(v_ids))
-- 	   or exists (select 1 from public.exercise_curriculum_points where point_id = any(v_ids))
-- 	   or exists (select 1 from public.srs_anti_fraud_flags where capacity_point_id = any(v_ids))
-- 	   or exists (select 1 from public.student_beasts where point_id = any(v_ids)) then
-- 		raise exception 'rollback refuse : un contenu ou un suivi vise un des points 2-497 a 2-500';
-- 	end if;
-- end $garde_rollback$;
-- delete from public.curriculum_point_automatismes a
--  using public.curriculum_points p
--  where p.id = a.point_id and p.code in ('2-497', '2-498', '2-499', '2-500');
-- delete from public.curriculum_points where code in ('2-497', '2-498', '2-499', '2-500');
-- update public.curriculum_points set display_order = display_order - 4
--  where grade = '2' and display_order > 60;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01).
set local lock_timeout = '5s';

-- ---- 1. Gardes ---------------------------------------------------------------------
do $garde_codes$
begin
	if exists (select 1 from public.curriculum_points
	           where code in ('2-497', '2-498', '2-499', '2-500')) then
		raise exception 'un des codes 2-497 a 2-500 est deja pris';
	end if;
	if (select display_order from public.curriculum_points where code = '2-402') is distinct from 56 then
		raise exception 'le rang de 2-402 a change depuis le releve (56 attendu)';
	end if;
end $garde_codes$;

-- ---- 2. Points neufs ---------------------------------------------------------------
update public.curriculum_points set display_order = display_order + 4
 where grade = '2' and display_order >= 57;

insert into public.curriculum_points
	(code, grade, name, kind, exigence, regime_acquisition, rubrique, display_order, node_id)
select v.code, '2', v.name, v.kind, 'attendu', 'fluence', 'Automatismes > Probabilités', v.rang, s.id
  from (values
	('2-497', $pt$Savoir qu'une probabilité est un nombre entre 0 et 1$pt$,
	 'connaissance', 57, 'probabilité simple'),
	('2-498', $pt$Calculer la probabilité de l'évènement contraire$pt$,
	 'savoir_faire', 58, 'probabilité simple'),
	('2-499', $pt$Calculer la probabilité d'un évènement comme somme des probabilités des issues qui le composent$pt$,
	 'savoir_faire', 59, 'événements'),
	('2-500', $pt$Utiliser la relation $P(A) = \tfrac{\text{Card}(A)}{\text{Card}(\Omega)}$ dans le cas de l'équiprobabilité$pt$,
	 'savoir_faire', 60, 'équiprobabilité')
  ) as v(code, name, kind, rang, sous_notion)
  join public.classification_nodes b
    on b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Probabilités'
  join public.classification_nodes n
    on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
   and n.name = 'Expériences aléatoires'
  join public.classification_nodes s
    on s.parent_id = n.id and s.kind = 'subnotion' and s.archived_at is null
   and s.name = v.sous_notion;

do $points$
begin
	if (select count(*) from public.curriculum_points
	    where code in ('2-497', '2-498', '2-499', '2-500')) <> 4 then
		raise exception 'points 2-497 a 2-500 non crees : un noeud de « Probabilites > Experiences aleatoires » est introuvable';
	end if;
	if exists (select display_order from public.curriculum_points where grade = '2'
	           group by display_order having count(*) > 1) then
		raise exception 'ordre d''affichage de 2de en doublon apres l''insertion';
	end if;
end $points$;

-- ---- 3. Références d'automatismes ---------------------------------------------------
insert into public.curriculum_point_automatismes (point_id, grade)
select p.id, g.grade
  from public.curriculum_points p,
       (values ('2'), ('1_SPE'), ('1_GEN'), ('1_TECHNO'), ('T_SPE'), ('T_COMP')) as g(grade)
 where p.code in ('2-497', '2-498', '2-499', '2-500');

do $check$
begin
	if (select count(*) from public.curriculum_point_automatismes a
	      join public.curriculum_points p on p.id = a.point_id
	     where p.code in ('2-497', '2-498', '2-499', '2-500')) <> 24 then
		raise exception 'references d''automatismes incompletes pour 2-497 a 2-500';
	end if;
end $check$;

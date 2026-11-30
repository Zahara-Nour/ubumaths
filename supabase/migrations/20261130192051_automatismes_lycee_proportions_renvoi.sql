-- ============================================================================
-- Chantier « automatismes-lycee-proportions » : renvoi du bloc « proportions et pourcentages »
-- ============================================================================
--   Bloc « Proportions et pourcentages » des automatismes de 2de (BO de 2de, § Automatismes) :
--   « Calculer, appliquer, exprimer une proportion sous différentes formes » et « Utiliser une
--   proportion pour calculer une partie connaissant le tout, ou le tout connaissant une partie ».
--   La 1re (spé, générale, techno) reprend la liste de 2de, T_SPE et T_COMP celle de 1re ; le BO de
--   T_TECHNO contient la première puce.
--
--   Décision de David du 2026-11-30 (journal docs/wip/automatismes-lycee-proportions-progress.md,
--   § 3, S1) : le point de 2de 2-375 « Exploiter la relation entre effectifs, proportions et
--   pourcentages », qui porte ce bloc au niveau de la 2de, n'est visé par aucune liste (relevé de la
--   prod du 2026-11-30, MCP) ; il est ajouté aux sept listes 2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE,
--   T_COMP, T_TECHNO. Pour la liste 2, auto-référence (précédent C13, comme 2-264 au bloc « calcul »).
--   Aucun point neuf (S2), aucun modèle rangé ni tagué ici.
--
-- Gardes : 2-375 présent et non archivé, sans aucune référence d'automatismes (le rollback efface
-- toutes celles de ces sept listes : il ne doit rien y avoir eu avant).
--
-- Données d'élèves : aucune (renvois = lignes de liste).
--
-- Accès : personne ne gagne ni ne perd d'accès (question posée à David avant le SQL, tranchée le
-- 2026-11-30 avec S1 : personne ne lit rien de neuf). Aucune règle (policy) ne change. Effet
-- visible : un automatisme de plus dans sept listes (lues par les mêmes personnes que les autres).
--
-- Rollback (aucune donnée d'élève). Il efface TOUTES les références de 2-375 dans ces sept listes :
-- la garde de l'aller exige qu'il n'y en ait aucune avant, mais une référence ajoutée à la main
-- plus tard serait effacée aussi (à vérifier avant un rollback tardif). À jouer dans UNE transaction (`psql -1 -v ON_ERROR_STOP=1 -f`,
-- ou l'éditeur SQL en un seul envoi). Éprouvé par le test d'intégration :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- delete from public.curriculum_point_automatismes a
--  using public.curriculum_points p
--  where p.id = a.point_id
--    and p.code = '2-375'
--    and a.grade in ('2', '1_SPE', '1_GEN', '1_TECHNO', 'T_SPE', 'T_COMP', 'T_TECHNO');
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01).
set local lock_timeout = '5s';

-- ---- 1. Gardes ---------------------------------------------------------------------
do $garde$
begin
	if (select count(*) from public.curriculum_points
	    where archived_at is null and code = '2-375') <> 1 then
		raise exception 'le point 2-375 est absent ou archive';
	end if;
	if exists (select 1 from public.curriculum_point_automatismes a
	             join public.curriculum_points p on p.id = a.point_id
	            where p.code = '2-375') then
		raise exception 'le point 2-375 a deja une reference d''automatismes';
	end if;
end $garde$;

-- ---- 2. Renvoi ---------------------------------------------------------------------
insert into public.curriculum_point_automatismes (point_id, grade)
select p.id, g.grade
  from public.curriculum_points p
  cross join (values ('2'), ('1_SPE'), ('1_GEN'), ('1_TECHNO'), ('T_SPE'), ('T_COMP'), ('T_TECHNO'))
       as g(grade)
 where p.archived_at is null and p.code = '2-375';

do $check$
begin
	if (select count(*) from public.curriculum_point_automatismes a
	      join public.curriculum_points p on p.id = a.point_id
	     where p.code = '2-375') <> 7 then
		raise exception 'renvoi 2-375 incomplet';
	end if;
end $check$;

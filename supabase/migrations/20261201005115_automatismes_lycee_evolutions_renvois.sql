-- ============================================================================
-- Chantier « automatismes-lycee-evolutions » : renvois du bloc « évolutions et variations »
-- ============================================================================
--   Bloc « Évolutions et variations » des automatismes : en 2de (et T_TECHNO) « Passer d'une
--   formulation additive (augmenter de 5 %) à une formulation multiplicative (multiplier par
--   1,05) » ; en 1re (spé, générale, techno) appliquer, calculer un taux, évolutions successives,
--   taux réciproque. T_SPE et T_COMP reprennent la liste de 1re.
--
--   Décision de David du 2026-12-01 (journal docs/wip/automatismes-lycee-evolutions-progress.md,
--   § 3, S1) : trois points de 2de du bloc ne sont visés par aucune liste (relevé de la prod du
--   2026-12-01, MCP) :
--     - 2-366 « coefficient multiplicateur (variation multiplicative) », la ligne de 2de mot pour
--       mot → sept listes 2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP, T_TECHNO (auto-référence pour
--       la liste 2, précédent C13) ;
--     - 2-368 « évolutions successives : produit des coefficients » et 2-478 « évolution
--       réciproque : inverse des coefficients » → les six listes de 1re et Tle (1_SPE, 1_GEN,
--       1_TECHNO, T_SPE, T_COMP, T_TECHNO), comme 2-378 et 2-379 déjà en place.
--   Aucun point neuf (S2), aucun modèle rangé ni tagué ici.
--
-- Gardes : les trois points présents et non archivés, sans aucune référence d'automatismes (le
-- rollback efface toutes celles de ces trois points : il ne doit rien y avoir eu avant).
--
-- Données d'élèves : aucune (renvois = lignes de liste).
--
-- Accès : personne ne gagne ni ne perd d'accès (question posée à David avec S1, tranchée le
-- 2026-12-01 : personne ne lit rien de neuf). Aucune règle (policy) ne change. Effet visible :
-- trois automatismes de plus dans les listes (lues par les mêmes personnes que les autres).
--
-- Rollback (aucune donnée d'élève). Il efface TOUTES les références de 2-366, 2-368 et 2-478 :
-- la garde de l'aller exige qu'il n'y en ait aucune avant, mais une référence ajoutée à la main
-- plus tard serait effacée aussi (à vérifier avant un rollback tardif). À jouer dans UNE
-- transaction (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi). Éprouvé par
-- le test d'intégration :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- delete from public.curriculum_point_automatismes a
--  using public.curriculum_points p
--  where p.id = a.point_id
--    and p.code in ('2-366', '2-368', '2-478');
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01).
set local lock_timeout = '5s';

-- ---- 1. Gardes ---------------------------------------------------------------------
do $garde$
begin
	if (select count(*) from public.curriculum_points
	    where archived_at is null and code in ('2-366', '2-368', '2-478')) <> 3 then
		raise exception 'un des points 2-366, 2-368, 2-478 est absent ou archive';
	end if;
	if exists (select 1 from public.curriculum_point_automatismes a
	             join public.curriculum_points p on p.id = a.point_id
	            where p.code in ('2-366', '2-368', '2-478')) then
		raise exception 'un des points 2-366, 2-368, 2-478 a deja une reference d''automatismes';
	end if;
end $garde$;

-- ---- 2. Renvois --------------------------------------------------------------------
insert into public.curriculum_point_automatismes (point_id, grade)
select p.id, r.grade
  from (values
          ('2-366', '2'), ('2-366', '1_SPE'), ('2-366', '1_GEN'), ('2-366', '1_TECHNO'),
          ('2-366', 'T_SPE'), ('2-366', 'T_COMP'), ('2-366', 'T_TECHNO'),
          ('2-368', '1_SPE'), ('2-368', '1_GEN'), ('2-368', '1_TECHNO'),
          ('2-368', 'T_SPE'), ('2-368', 'T_COMP'), ('2-368', 'T_TECHNO'),
          ('2-478', '1_SPE'), ('2-478', '1_GEN'), ('2-478', '1_TECHNO'),
          ('2-478', 'T_SPE'), ('2-478', 'T_COMP'), ('2-478', 'T_TECHNO')
       ) as r(code, grade)
  join public.curriculum_points p on p.code = r.code and p.archived_at is null;

do $check$
begin
	if (select count(*) from public.curriculum_point_automatismes a
	      join public.curriculum_points p on p.id = a.point_id
	     where p.code in ('2-366', '2-368', '2-478')) <> 19 then
		raise exception 'renvois 2-366, 2-368, 2-478 incomplets';
	end if;
end $check$;

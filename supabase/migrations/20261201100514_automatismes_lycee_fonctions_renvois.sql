-- ============================================================================
-- Chantier « automatismes-lycee-fonctions » : renvois du bloc « fonctions et représentations »
-- ============================================================================
--   Bloc « Fonctions et représentations » des automatismes : en 2de, lire graphiquement images,
--   antécédents, solutions d'équations et d'inéquations, extrémums, tableaux de variations,
--   équations de droites ; la 1re (spé, générale, techno) et la Tle (T_SPE, T_COMP, T_TECHNO)
--   reprennent ces lignes.
--
--   Décision de David du 2026-12-01 (journal docs/wip/automatismes-lycee-fonctions-progress.md,
--   § 3, S1) : six points de 2de du bloc ne sont visés par aucune liste (relevé de la prod du
--   2026-12-01, MCP), on les ajoute aux six listes de 1re et Tle (1_SPE, 1_GEN, 1_TECHNO, T_SPE,
--   T_COMP, T_TECHNO), comme 2-336 et 2-349 déjà en place :
--     - 2-338 « résoudre graphiquement f(x) = g(x) » et 2-453 « résoudre graphiquement
--       f(x) < g(x) » (ligne L4 du relevé) ;
--     - 2-350 « extrémums lus graphiquement » et 2-473 « tableau de variations » (L5) ;
--     - 2-439 « équation réduite d'une droite » et 2-442 « pente d'une droite donnée par une
--       équation » (L7).
--   Pas 2-313, 2-441 ni 2-319 (S1). Aucun point neuf, aucun modèle rangé ni tagué ici.
--
-- Gardes : les six points présents et non archivés, sans aucune référence d'automatismes (le
-- rollback efface toutes celles de ces six points : il ne doit rien y avoir eu avant).
--
-- Données d'élèves : aucune (renvois = lignes de liste).
--
-- Accès : personne ne gagne ni ne perd d'accès (question posée à David en phase 0, tranchée le
-- 2026-12-01 : les listes reprennent le BO, déjà lisibles par tous). Aucune règle (policy) ne
-- change. Effet visible : six automatismes de plus dans chacune des six listes.
--
-- Rollback (aucune donnée d'élève). Il efface TOUTES les références des six points : la garde de
-- l'aller exige qu'il n'y en ait aucune avant, mais une référence ajoutée à la main plus tard
-- serait effacée aussi (à vérifier avant un rollback tardif). À jouer dans UNE transaction
-- (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi). Éprouvé par le test
-- d'intégration :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- delete from public.curriculum_point_automatismes a
--  using public.curriculum_points p
--  where p.id = a.point_id
--    and p.code in ('2-338', '2-453', '2-350', '2-473', '2-439', '2-442');
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01).
set local lock_timeout = '5s';

-- ---- 1. Gardes ---------------------------------------------------------------------
do $garde$
begin
	if (select count(*) from public.curriculum_points
	    where archived_at is null
	      and code in ('2-338', '2-453', '2-350', '2-473', '2-439', '2-442')) <> 6 then
		raise exception 'un des points 2-338, 2-453, 2-350, 2-473, 2-439, 2-442 est absent ou archive';
	end if;
	if exists (select 1 from public.curriculum_point_automatismes a
	             join public.curriculum_points p on p.id = a.point_id
	            where p.code in ('2-338', '2-453', '2-350', '2-473', '2-439', '2-442')) then
		raise exception 'un des points 2-338, 2-453, 2-350, 2-473, 2-439, 2-442 a deja une reference d''automatismes';
	end if;
end $garde$;

-- ---- 2. Renvois (6 points x 6 listes) ----------------------------------------------
insert into public.curriculum_point_automatismes (point_id, grade)
select p.id, g.grade
  from (values ('2-338'), ('2-453'), ('2-350'), ('2-473'), ('2-439'), ('2-442')) as c(code)
 cross join (values ('1_SPE'), ('1_GEN'), ('1_TECHNO'), ('T_SPE'), ('T_COMP'), ('T_TECHNO')) as g(grade)
  join public.curriculum_points p on p.code = c.code and p.archived_at is null;

do $check$
begin
	if (select count(*) from public.curriculum_point_automatismes a
	      join public.curriculum_points p on p.id = a.point_id
	     where p.code in ('2-338', '2-453', '2-350', '2-473', '2-439', '2-442')) <> 36 then
		raise exception 'renvois 2-338, 2-453, 2-350, 2-473, 2-439, 2-442 incomplets';
	end if;
end $check$;

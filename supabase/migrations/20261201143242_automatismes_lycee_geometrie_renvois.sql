-- ============================================================================
-- Chantier « automatismes-lycee-geometrie » : renvois du bloc « géométrie »
-- ============================================================================
--   Bloc « Géométrie » des automatismes de 2de : sur une droite graduée, repérer ou placer un
--   point dont l'abscisse est un nombre relatif ; repère ; périmètres, aires, volumes ;
--   Pythagore, Thalès ; trigonométrie. La 1re et la Tle n'ont pas de bloc de géométrie : elles
--   reprennent celui de 2de par les renvois de leurs listes.
--
--   Décision de David du 2026-12-01 (journal docs/wip/automatismes-lycee-geometrie-progress.md,
--   § 3, S1) : 2-249 « lire l'abscisse d'un nombre réel sur une droite graduée » et 2-250
--   « placer un nombre réel d'abscisse donnée » ne sont visés par aucune liste (relevé de la prod
--   du 2026-12-01, MCP) ; on les ajoute aux SEPT listes d'automatismes (2, 1_SPE, 1_GEN,
--   1_TECHNO, T_SPE, T_COMP, T_TECHNO), comme 2-375 pour les proportions. Les abscisses
--   fractionnaires reprises d'ailleurs (tiers, quarts, cinquièmes) vont en variations du modèle
--   de 2-249. Aucun point neuf, aucun modèle rangé ni tagué ici.
--
-- Gardes : les deux points présents et non archivés, sans aucune référence d'automatismes (le
-- rollback efface toutes celles de ces deux points : il ne doit rien y avoir eu avant).
--
-- Données d'élèves : aucune (renvois = lignes de liste).
--
-- Accès : personne ne gagne ni ne perd d'accès (question posée à David en phase 0, tranchée le
-- 2026-12-01 : les listes reprennent le BO, déjà lisibles par tous). Aucune règle (policy) ne
-- change. Effet visible : deux automatismes de plus dans chacune des sept listes.
--
-- Rollback (aucune donnée d'élève). Il efface TOUTES les références des deux points : la garde
-- de l'aller exige qu'il n'y en ait aucune avant, mais une référence ajoutée à la main plus tard
-- serait effacée aussi (à vérifier avant un rollback tardif). À jouer dans UNE transaction
-- (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi). Éprouvé par le test
-- d'intégration :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- delete from public.curriculum_point_automatismes a
--  using public.curriculum_points p
--  where p.id = a.point_id
--    and p.code in ('2-249', '2-250');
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
	      and code in ('2-249', '2-250')) <> 2 then
		raise exception 'un des points 2-249, 2-250 est absent ou archive';
	end if;
	if exists (select 1 from public.curriculum_point_automatismes a
	             join public.curriculum_points p on p.id = a.point_id
	            where p.code in ('2-249', '2-250')) then
		raise exception 'un des points 2-249, 2-250 a deja une reference d''automatismes';
	end if;
end $garde$;

-- ---- 2. Renvois (2 points x 7 listes) ----------------------------------------------
insert into public.curriculum_point_automatismes (point_id, grade)
select p.id, g.grade
  from (values ('2-249'), ('2-250')) as c(code)
 cross join (values ('2'), ('1_SPE'), ('1_GEN'), ('1_TECHNO'), ('T_SPE'), ('T_COMP'), ('T_TECHNO')) as g(grade)
  join public.curriculum_points p on p.code = c.code and p.archived_at is null;

do $check$
begin
	if (select count(*) from public.curriculum_point_automatismes a
	      join public.curriculum_points p on p.id = a.point_id
	     where p.code in ('2-249', '2-250')) <> 14 then
		raise exception 'renvois 2-249, 2-250 incomplets';
	end if;
end $check$;

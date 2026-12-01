-- ============================================================================
-- Chantier « automatismes-lycee-statistiques » : renvois du bloc « statistiques »
-- ============================================================================
--   Bloc « Statistiques » des automatismes : en 2de, lire et commenter des graphiques usuels,
--   calculer et interpréter des indicateurs (moyenne, médiane, quartiles), comparer des
--   distributions par des boîtes à moustaches ; en 1re (spé, générale), lire toute représentation,
--   passer du graphique aux données, calculer et interpréter des indicateurs. T_SPE et T_COMP
--   reprennent la liste de 1re.
--
--   Décision de David du 2026-12-01 (journal docs/wip/automatismes-lycee-statistiques-progress.md,
--   § 3, S1) : 2-371 « influence sur la moyenne de l'ajout ou de la suppression d'une valeur » et
--   2-479 « influence sur la médiane de l'ajout ou de la suppression d'une valeur » ne sont visés
--   par aucune liste (relevé de la prod du 2026-12-01, MCP) ; on les ajoute aux SIX listes qui
--   portent déjà les indicateurs statistiques (2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP).
--   T_TECHNO n'a aucun point d'indicateur statistique : à voir avec le bloc techno, en dernier.
--   Aucun point neuf, aucun modèle rangé ni tagué ici.
--
-- Gardes : les deux points présents et non archivés, sans aucune référence d'automatismes (le
-- rollback efface toutes celles de ces deux points : il ne doit rien y avoir eu avant).
--
-- Données d'élèves : aucune (renvois = lignes de liste).
--
-- Accès : personne ne gagne ni ne perd d'accès (question posée à David en phase 0, tranchée le
-- 2026-12-01 : les listes reprennent le BO, déjà lisibles par tous). Aucune règle (policy) ne
-- change. Effet visible : deux automatismes de plus dans chacune des six listes.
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
--    and p.code in ('2-371', '2-479');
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
	      and code in ('2-371', '2-479')) <> 2 then
		raise exception 'un des points 2-371, 2-479 est absent ou archive';
	end if;
	if exists (select 1 from public.curriculum_point_automatismes a
	             join public.curriculum_points p on p.id = a.point_id
	            where p.code in ('2-371', '2-479')) then
		raise exception 'un des points 2-371, 2-479 a deja une reference d''automatismes';
	end if;
end $garde$;

-- ---- 2. Renvois (2 points x 6 listes) ----------------------------------------------
insert into public.curriculum_point_automatismes (point_id, grade)
select p.id, g.grade
  from (values ('2-371'), ('2-479')) as c(code)
 cross join (values ('2'), ('1_SPE'), ('1_GEN'), ('1_TECHNO'), ('T_SPE'), ('T_COMP')) as g(grade)
  join public.curriculum_points p on p.code = c.code and p.archived_at is null;

do $check$
begin
	if (select count(*) from public.curriculum_point_automatismes a
	      join public.curriculum_points p on p.id = a.point_id
	     where p.code in ('2-371', '2-479')) <> 12 then
		raise exception 'renvois 2-371, 2-479 incomplets';
	end if;
end $check$;

-- ============================================================================
-- Chantier « automatismes-lycee-probabilites » : renvois du bloc « probabilités »
-- ============================================================================
--   Bloc « Probabilités » des automatismes : en 2de, une probabilité est entre 0 et 1, évènement
--   contraire, somme des probabilités des issues, Card(A)/Card(Ω) ; en 1re (spé, générale),
--   probabilités conditionnelles sur un tableau croisé ou un arbre pondéré, distinguer P(A ∩ B),
--   P_A(B), P_B(A). T_SPE et T_COMP reprennent la liste de 1re spé.
--
--   Décisions de David du 2026-12-02 (journal docs/wip/automatismes-lycee-probabilites-progress.md,
--   § 3), relevé de la prod du 2026-12-02 (MCP) : aucun de ces 17 renvois n'existe.
--   S1 : 1SPE-340 (probabilités totales, cas simples) dans 1_SPE, T_SPE, T_COMP. Pas 1_GEN : le BO
--        ne le met qu'en 1re spé (et la 1re générale ne peut pas viser un point de 1re spé).
--   S2 : 4-049 (probabilité à deux épreuves) dans les six listes 2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE,
--        T_COMP.
--   S3 : 2-390 (probabilité conditionnelle, notation P_A(B)) et 2-383 (tableau croisé d'effectifs),
--        déjà dans 1_GEN seulement, ajoutés à 1_SPE, 1_TECHNO, T_SPE, T_COMP.
--   T_TECHNO : à voir avec le bloc techno, en dernier. Aucun point neuf, aucun modèle rangé ni tagué.
--
-- Gardes : les quatre points présents et non archivés ; aucun des 17 couples (point, liste) déjà
-- posé (le rollback efface exactement ces 17 couples : il ne doit y en avoir eu aucun avant). Les
-- renvois 1_GEN existants de 2-390 et 2-383 ne sont ni lus ni touchés.
--
-- Données d'élèves : aucune (renvois = lignes de liste).
--
-- Accès : personne ne gagne ni ne perd d'accès (question posée à David en phase 0, tranchée le
-- 2026-12-02 : les listes reprennent le BO, déjà lisibles par tous). Aucune règle (policy) ne
-- change. Effet visible : des automatismes de plus dans les listes du lycée.
--
-- Rollback (aucune donnée d'élève). Il efface les 17 couples, et eux seuls : la garde de l'aller
-- exige qu'aucun n'existe avant ; un même couple remis à la main plus tard serait effacé aussi (à
-- vérifier avant un rollback tardif). À jouer dans UNE transaction (`psql -1 -v ON_ERROR_STOP=1 -f`,
-- ou l'éditeur SQL en un seul envoi). Éprouvé par le test d'intégration :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- delete from public.curriculum_point_automatismes a
--  using public.curriculum_points p,
--        (values ('1SPE-340', '1_SPE'), ('1SPE-340', 'T_SPE'), ('1SPE-340', 'T_COMP'),
--                ('4-049', '2'), ('4-049', '1_SPE'), ('4-049', '1_GEN'), ('4-049', '1_TECHNO'),
--                ('4-049', 'T_SPE'), ('4-049', 'T_COMP'),
--                ('2-390', '1_SPE'), ('2-390', '1_TECHNO'), ('2-390', 'T_SPE'), ('2-390', 'T_COMP'),
--                ('2-383', '1_SPE'), ('2-383', '1_TECHNO'), ('2-383', 'T_SPE'), ('2-383', 'T_COMP'))
--          as r(code, grade)
--  where p.id = a.point_id
--    and p.code = r.code
--    and a.grade = r.grade;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01).
set local lock_timeout = '5s';

-- Les 17 couples (point, liste) sont écrits trois fois à l'identique : garde, insertion, contrôle.

-- ---- 1. Gardes ---------------------------------------------------------------------
do $garde$
begin
	if (select count(*) from public.curriculum_points
	    where archived_at is null
	      and code in ('1SPE-340', '4-049', '2-390', '2-383')) <> 4 then
		raise exception 'un des points 1SPE-340, 4-049, 2-390, 2-383 est absent ou archive';
	end if;
	if exists (select 1 from public.curriculum_point_automatismes a
	             join public.curriculum_points p on p.id = a.point_id
	             join (values ('1SPE-340', '1_SPE'), ('1SPE-340', 'T_SPE'), ('1SPE-340', 'T_COMP'),
	        ('4-049', '2'), ('4-049', '1_SPE'), ('4-049', '1_GEN'), ('4-049', '1_TECHNO'),
	        ('4-049', 'T_SPE'), ('4-049', 'T_COMP'),
	        ('2-390', '1_SPE'), ('2-390', '1_TECHNO'), ('2-390', 'T_SPE'), ('2-390', 'T_COMP'),
	        ('2-383', '1_SPE'), ('2-383', '1_TECHNO'), ('2-383', 'T_SPE'), ('2-383', 'T_COMP'))
	  as r(code, grade)
	             on r.code = p.code and r.grade = a.grade) then
		raise exception 'un des renvois du bloc probabilites est deja pose';
	end if;
end $garde$;

-- ---- 2. Renvois (17 couples) -------------------------------------------------------
insert into public.curriculum_point_automatismes (point_id, grade)
select p.id, r.grade
  from (values ('1SPE-340', '1_SPE'), ('1SPE-340', 'T_SPE'), ('1SPE-340', 'T_COMP'),
        ('4-049', '2'), ('4-049', '1_SPE'), ('4-049', '1_GEN'), ('4-049', '1_TECHNO'),
        ('4-049', 'T_SPE'), ('4-049', 'T_COMP'),
        ('2-390', '1_SPE'), ('2-390', '1_TECHNO'), ('2-390', 'T_SPE'), ('2-390', 'T_COMP'),
        ('2-383', '1_SPE'), ('2-383', '1_TECHNO'), ('2-383', 'T_SPE'), ('2-383', 'T_COMP'))
  as r(code, grade)
  join public.curriculum_points p on p.code = r.code and p.archived_at is null;

do $check$
begin
	if (select count(*) from public.curriculum_point_automatismes a
	      join public.curriculum_points p on p.id = a.point_id
	      join (values ('1SPE-340', '1_SPE'), ('1SPE-340', 'T_SPE'), ('1SPE-340', 'T_COMP'),
	        ('4-049', '2'), ('4-049', '1_SPE'), ('4-049', '1_GEN'), ('4-049', '1_TECHNO'),
	        ('4-049', 'T_SPE'), ('4-049', 'T_COMP'),
	        ('2-390', '1_SPE'), ('2-390', '1_TECHNO'), ('2-390', 'T_SPE'), ('2-390', 'T_COMP'),
	        ('2-383', '1_SPE'), ('2-383', '1_TECHNO'), ('2-383', 'T_SPE'), ('2-383', 'T_COMP'))
	  as r(code, grade)
	        on r.code = p.code and r.grade = a.grade) <> 17 then
		raise exception 'renvois du bloc probabilites incomplets';
	end if;
end $check$;

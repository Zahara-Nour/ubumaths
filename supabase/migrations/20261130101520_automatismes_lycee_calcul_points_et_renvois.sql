-- ============================================================================
-- Chantier « automatismes-lycee-calcul » : points ⚙ et renvois du bloc « calcul numérique et algébrique »
-- ============================================================================
--   Bloc « Calcul numérique et algébrique » des automatismes de 2de (BO de 2de p.6) et de 1re spé
--   (BO de 1re spé, automatismes). Décisions de David du 2026-11-30 (journal
--   docs/wip/automatismes-lycee-calcul-progress.md, § 3, « je valide tout ») :
--
--   Q2 — quatre points ⚙ neufs (relevé de la prod du 2026-11-30, MCP : codes maximaux 2-500 et
--   1SPE-437 ; aucun point de 2de ou de 1re spé ne porte ces puces) :
--     2-501 « Passer d'une écriture d'un nombre à une autre (décimale, fractionnaire, pourcentage) »
--           → Nombres et calculs > Décimaux : numération (notion : ses modèles vont dans
--           « écritures » ou « forme fractionnaire »)
--     2-502 « Estimer un ordre de grandeur »
--           → Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur
--     2-503 « S'assurer de la vraisemblance, de la cohérence d'un résultat »
--           → Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur
--     1SPE-438 « Développer, factoriser, réduire une expression algébrique simple » (au niveau de la
--           1re : forme canonique développée, différence de carrés de binômes, facteur commun non
--           apparent) → Algèbre > Calcul littéral (notion : développement ou factorisation)
--   Rubrique « Automatismes > Calcul numérique et algébrique », attendu, fluence, savoir-faire
--   (comme 2-489 et 2-496). Rangs : 2-501 à 2-503 aux rangs 52 à 54 de la 2de, juste après 2-496
--   (rang 51) ; 1SPE-438 au rang 13 de la 1re spé, juste avant 1SPE-432 (premier automatisme,
--   « Fonctions et représentations », bloc qui suit le calcul dans le BO). Les points suivants
--   descendent (l'ordre de chaque niveau reste 1..N, sans trou ni doublon).
--
--   Références d'automatismes des points neufs, d'après les listes qui contiennent la puce :
--     2-501, 2-502 : 2, 1_SPE, 1_GEN, 1_TECHNO (C16), T_SPE, T_COMP (A1), T_TECHNO (son BO liste la
--                    puce, comme 6-106 et 6-119 qui la portaient déjà) ;
--     2-503        : 2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP (puce absente du BO de T_TECHNO) ;
--     1SPE-438     : 1_SPE, T_SPE, T_COMP (comme 1SPE-251 ; aucune liste ne vise un point d'un autre
--                    programme de 1re).
--
--   Q1 — renvois ajoutés vers des points existants, pour les listes qui contiennent la puce (mêmes
--   listes que les renvois déjà posés sur la puce) ; pour la liste 2, auto-référence (précédent C13) :
--     2-264, 2-425 (comparer, comme 2-276)             : 2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP
--     2-262 (calcul littéral élémentaire, comme 2-489) : idem
--     2-266 (inéquation, comme 3-008)                  : idem
--     2-272 (fractions, comme 4-013)                   : idem + T_TECHNO
--     2-260, 2-270 (puissances, comme 3-005)           : idem + T_TECHNO
--     3-013 (développer, comme 3-016)                  : idem + T_TECHNO
--
-- Aucun modèle n'est rangé ni tagué ici : le rangement viendra avec le lot de modèles du chantier.
--
-- Gardes : codes neufs libres ; 2-496 au rang 51 et 1SPE-432 au rang 13 ; points visés par les
-- renvois présents et non archivés, sans aucune référence d'automatismes (le rollback efface toutes
-- celles de leurs listes : il ne doit rien y avoir eu avant) ; nœuds désignés par leur
-- chemin, résolus STRICTEMENT (un nœud absent ou archivé fait échouer).
--
-- Données d'élèves : aucune (points neufs sans suivi ni tag ; renvois = lignes de liste).
--
-- Accès : personne ne gagne ni ne perd d'accès (question posée à David avant le SQL, tranchée le
-- 2026-11-30 avec Q1 : personne ne lit rien de neuf). Aucune règle (policy) ne change. Effet
-- visible : quatre points de plus aux programmes, des automatismes de plus dans les listes (lus par
-- les mêmes personnes que les autres).
--
-- Rollback (aucune donnée d'élève). Il vérifie que les quatre points sont encore à leurs rangs
-- (sinon une migration postérieure a réordonné les niveaux : le rollback refuse plutôt que de
-- laisser des trous ou des doublons), puis il supprime les renvois ajoutés, les références et les points
-- neufs, puis remonte les rangs qui avaient descendu. Une garde refuse le rollback dès qu'une ligne,
-- hors références d'automatismes, vise un des quatre points (tables relevées le 2026-11-29 pour le
-- précédent `20261129104855` : srs_anti_fraud_flags et exercise_curriculum_points en CASCADE,
-- student_beasts en SET NULL). Bloc éprouvé par le test d'intégration, à jouer dans UNE
-- transaction (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi) :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- do $garde_rollback$
-- declare v_ids uuid[];
-- begin
-- 	select array_agg(id) into v_ids from public.curriculum_points
-- 	 where code in ('2-501', '2-502', '2-503', '1SPE-438');
-- 	if exists (select 1 from public.question_template_points where point_id = any(v_ids))
-- 	   or exists (select 1 from public.student_point_state where point_id = any(v_ids))
-- 	   or exists (select 1 from public.journal_entry_points where point_id = any(v_ids))
-- 	   or exists (select 1 from public.exercise_curriculum_points where point_id = any(v_ids))
-- 	   or exists (select 1 from public.srs_anti_fraud_flags where capacity_point_id = any(v_ids))
-- 	   or exists (select 1 from public.student_beasts where point_id = any(v_ids)) then
-- 		raise exception 'rollback refuse : un contenu ou un suivi vise un des points 2-501 a 2-503, 1SPE-438';
-- 	end if;
-- 	if (select count(*) from public.curriculum_points
-- 	     where (code, display_order) in (('2-501', 52), ('2-502', 53), ('2-503', 54), ('1SPE-438', 13))) <> 4 then
-- 		raise exception 'rollback refuse : les points 2-501 a 2-503, 1SPE-438 sont absents ou ont change de rang';
-- 	end if;
-- end $garde_rollback$;
-- delete from public.curriculum_point_automatismes a
--  using public.curriculum_points p
--  where p.id = a.point_id and p.code in ('2-501', '2-502', '2-503', '1SPE-438');
-- delete from public.curriculum_point_automatismes a
--  using public.curriculum_points p
--  where p.id = a.point_id
--    and (   (p.code in ('2-264', '2-425', '2-262', '2-266')
--             and a.grade in ('2', '1_SPE', '1_GEN', '1_TECHNO', 'T_SPE', 'T_COMP'))
--         or (p.code in ('2-272', '2-260', '2-270', '3-013')
--             and a.grade in ('2', '1_SPE', '1_GEN', '1_TECHNO', 'T_SPE', 'T_COMP', 'T_TECHNO')));
-- delete from public.curriculum_points where code in ('2-501', '2-502', '2-503', '1SPE-438');
-- update public.curriculum_points set display_order = display_order - 3
--  where grade = '2' and display_order > 54;
-- update public.curriculum_points set display_order = display_order - 1
--  where grade = '1_SPE' and display_order > 13;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01).
set local lock_timeout = '5s';

-- ---- 1. Gardes ---------------------------------------------------------------------
do $garde$
begin
	if exists (select 1 from public.curriculum_points
	           where code in ('2-501', '2-502', '2-503', '1SPE-438')) then
		raise exception 'un des codes 2-501 a 2-503, 1SPE-438 est deja pris';
	end if;
	if (select display_order from public.curriculum_points where code = '2-496') is distinct from 51 then
		raise exception 'le rang de 2-496 a change depuis le releve (51 attendu)';
	end if;
	if (select display_order from public.curriculum_points where code = '1SPE-432') is distinct from 13 then
		raise exception 'le rang de 1SPE-432 a change depuis le releve (13 attendu)';
	end if;
	if (select count(*) from public.curriculum_points
	    where archived_at is null
	      and code in ('2-264', '2-425', '2-262', '2-266', '2-272', '2-260', '2-270', '3-013')) <> 8 then
		raise exception 'un des points vises par les renvois est absent ou archive';
	end if;
	if exists (select 1 from public.curriculum_point_automatismes a
	             join public.curriculum_points p on p.id = a.point_id
	            where p.code in ('2-264', '2-425', '2-262', '2-266', '2-272', '2-260', '2-270', '3-013')) then
		raise exception 'un des points vises a deja une reference d''automatismes';
	end if;
end $garde$;

-- ---- 2. Points neufs de 2de --------------------------------------------------------
update public.curriculum_points set display_order = display_order + 3
 where grade = '2' and display_order >= 52;

insert into public.curriculum_points
	(code, grade, name, kind, exigence, regime_acquisition, rubrique, display_order, node_id)
select v.code, '2', v.name, 'savoir_faire', 'attendu', 'fluence',
       'Automatismes > Calcul numérique et algébrique', v.rang, coalesce(s.id, n.id)
  from (values
	('2-501', $pt$Passer d'une écriture d'un nombre à une autre (décimale, fractionnaire, pourcentage)$pt$,
	 52, null),
	('2-502', $pt$Estimer un ordre de grandeur$pt$, 53, 'arrondis et ordres de grandeur'),
	('2-503', $pt$S'assurer de la vraisemblance, de la cohérence d'un résultat$pt$,
	 54, 'arrondis et ordres de grandeur')
  ) as v(code, name, rang, sous_notion)
  join public.classification_nodes b
    on b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Nombres et calculs'
  join public.classification_nodes n
    on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
   and n.name = 'Décimaux : numération'
  left join public.classification_nodes s
    on s.parent_id = n.id and s.kind = 'subnotion' and s.archived_at is null
   and s.name = v.sous_notion
 where v.sous_notion is null or s.id is not null;

-- ---- 3. Point neuf de 1re spé ------------------------------------------------------
update public.curriculum_points set display_order = display_order + 1
 where grade = '1_SPE' and display_order >= 13;

insert into public.curriculum_points
	(code, grade, name, kind, exigence, regime_acquisition, rubrique, display_order, node_id)
select '1SPE-438', '1_SPE',
       $pt$Développer, factoriser, réduire une expression algébrique simple$pt$,
       'savoir_faire', 'attendu', 'fluence', 'Automatismes > Calcul numérique et algébrique', 13, n.id
  from public.classification_nodes b
  join public.classification_nodes n
    on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null and n.name = 'Calcul littéral'
 where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Algèbre';

do $points$
begin
	if (select count(*) from public.curriculum_points
	    where code in ('2-501', '2-502', '2-503', '1SPE-438')) <> 4 then
		raise exception 'points 2-501 a 2-503, 1SPE-438 non crees : un noeud est introuvable';
	end if;
	if exists (select 1 from public.curriculum_points where grade in ('2', '1_SPE')
	           group by grade, display_order having count(*) > 1) then
		raise exception 'ordre d''affichage de 2de ou de 1re spe en doublon apres l''insertion';
	end if;
end $points$;

-- ---- 4. Références d'automatismes : points neufs et renvois ------------------------
insert into public.curriculum_point_automatismes (point_id, grade)
select p.id, g.grade
  from public.curriculum_points p
  join (values
	('2-501', '2'), ('2-501', '1_SPE'), ('2-501', '1_GEN'), ('2-501', '1_TECHNO'),
	('2-501', 'T_SPE'), ('2-501', 'T_COMP'), ('2-501', 'T_TECHNO'),
	('2-502', '2'), ('2-502', '1_SPE'), ('2-502', '1_GEN'), ('2-502', '1_TECHNO'),
	('2-502', 'T_SPE'), ('2-502', 'T_COMP'), ('2-502', 'T_TECHNO'),
	('2-503', '2'), ('2-503', '1_SPE'), ('2-503', '1_GEN'), ('2-503', '1_TECHNO'),
	('2-503', 'T_SPE'), ('2-503', 'T_COMP'),
	('1SPE-438', '1_SPE'), ('1SPE-438', 'T_SPE'), ('1SPE-438', 'T_COMP')
  ) as g(code, grade) on g.code = p.code
 where p.archived_at is null;

insert into public.curriculum_point_automatismes (point_id, grade)
select p.id, g.grade
  from public.curriculum_points p
  cross join (values ('2'), ('1_SPE'), ('1_GEN'), ('1_TECHNO'), ('T_SPE'), ('T_COMP')) as g(grade)
 where p.archived_at is null
   and p.code in ('2-264', '2-425', '2-262', '2-266', '2-272', '2-260', '2-270', '3-013');

insert into public.curriculum_point_automatismes (point_id, grade)
select p.id, 'T_TECHNO'
  from public.curriculum_points p
 where p.archived_at is null and p.code in ('2-272', '2-260', '2-270', '3-013');

do $check$
begin
	if (select count(*) from public.curriculum_point_automatismes a
	      join public.curriculum_points p on p.id = a.point_id
	     where p.code in ('2-501', '2-502', '2-503', '1SPE-438')) <> 23 then
		raise exception 'references d''automatismes incompletes pour 2-501 a 2-503, 1SPE-438';
	end if;
	if (select count(*) from public.curriculum_point_automatismes a
	      join public.curriculum_points p on p.id = a.point_id
	     where p.code in ('2-264', '2-425', '2-262', '2-266', '2-272', '2-260', '2-270', '3-013')) <> 52 then
		raise exception 'renvois d''automatismes incomplets';
	end if;
end $check$;

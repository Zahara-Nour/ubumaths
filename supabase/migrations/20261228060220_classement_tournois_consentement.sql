-- ============================================================================
-- Classement d'un tournoi de démineur : consentement parental et prénom seul
-- ============================================================================
--
-- Question d'accès (David, 2026-12-28). Personne ne gagne d'accès.
--   · Élève sans consentement parental valide : voit le tournoi et ses propres parties, plus
--     aucun autre participant (classement, parties, fiche de co-participant).
--   · Autres élèves : le classement donne le prénom, plus le nom.
--   · Prof et admin : inchangés, prénom et nom.
-- Même règle que 20261227095315, 20261227102045 et 20261227105214.
--
-- La vue reste `security_invoker` : elle suit la policy des parties et celles des profils, donc
-- les trois se ferment ensemble. `finalize_tournament` et `redistribute_tournament_rewards` la
-- lisent en propriétaire et n'utilisent pas le nom : inchangées.
--
-- Aucune donnée touchée, aucun objet retiré.
-- Preuve : tests/integration/classement-tournois-consentement.test.ts
--
-- ROLLBACK :
--   · vue et policy : rejouer celles de 20260616220000_baseline_schema.sql (ALTER POLICY) ;
--   · shares_tournament : rejouer le SEUL bloc M21 de 20260902105000_security_frontier_hardening.sql
--     (le reste du fichier est dépassé), avec SET search_path = public, pg_temp ;
--   · puis DROP FUNCTION public.i_have_full_access();
-- ============================================================================

-- ---------------------------------------------------------------------------
-- 1. Le lecteur a-t-il l'accès complet ? Utilisable dans une policy : `has_full_access(uuid)`
--    est réservée au serveur (elle dirait le consentement d'autrui), celle-ci ne parle que de soi.
-- ---------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.i_have_full_access()
RETURNS boolean
LANGUAGE sql
STABLE
SECURITY DEFINER
SET search_path = public, pg_temp
AS $$
	SELECT auth.uid() IS NOT NULL AND public.has_full_access(auth.uid());
$$;

COMMENT ON FUNCTION public.i_have_full_access() IS
	'has_full_access pour le compte connecté lui-même : false pour un élève sans consentement parental valide.';

REVOKE EXECUTE ON FUNCTION public.i_have_full_access() FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.i_have_full_access() TO authenticated, service_role;

-- ---------------------------------------------------------------------------
-- 2. Parties d'un tournoi : celles des autres demandent l'accès complet
-- ---------------------------------------------------------------------------
ALTER POLICY "Users can view tournament games" ON public.minesweeper_tournament_games
	USING (
		EXISTS (
			SELECT 1 FROM public.profiles
			WHERE profiles.id = auth.uid() AND profiles.role = 'admin'::public.user_role
		)
		OR student_id = auth.uid()
		OR EXISTS (
			SELECT 1 FROM public.minesweeper_tournaments t
			WHERE t.id = minesweeper_tournament_games.tournament_id AND t.creator_id = auth.uid()
		)
		OR (
			(SELECT public.i_have_full_access())
			AND EXISTS (
				SELECT 1
				FROM public.minesweeper_tournament_classes tc
				JOIN public.class_members cm ON cm.class_id = tc.class_id
				WHERE tc.tournament_id = minesweeper_tournament_games.tournament_id
					AND cm.student_id = auth.uid()
			)
		)
	);

-- ---------------------------------------------------------------------------
-- 3. Fiche d'un co-participant : même condition
-- ---------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.shares_tournament(target_user_id uuid)
RETURNS boolean
LANGUAGE sql
STABLE
SECURITY DEFINER
SET search_path = public, pg_temp
AS $$
	-- Même tournoi, même école, et accès complet du lecteur
	SELECT EXISTS (
		SELECT 1
		FROM minesweeper_tournament_games g1
		JOIN minesweeper_tournament_games g2 ON g1.tournament_id = g2.tournament_id
		WHERE g1.student_id = auth.uid()
			AND g2.student_id = target_user_id
	)
	AND public.same_school(target_user_id)
	AND public.has_full_access(auth.uid());
$$;

-- ---------------------------------------------------------------------------
-- 4. Classement : le nom pour le prof et l'admin seulement
-- ---------------------------------------------------------------------------
CREATE OR REPLACE VIEW public.minesweeper_tournament_standings WITH (security_invoker = on) AS
WITH ranked_games AS (
	SELECT
		g.tournament_id,
		g.student_id,
		g.score,
		g.grid_3bv,
		g.time_seconds,
		row_number() OVER (
			PARTITION BY g.tournament_id, g.student_id ORDER BY g.score DESC NULLS LAST
		) AS rank_in_student
	FROM public.minesweeper_tournament_games g
	WHERE g.status = 'won'::text
), top_games AS (
	SELECT rg.tournament_id, rg.student_id, rg.score, rg.grid_3bv, rg.time_seconds
	FROM ranked_games rg
	JOIN public.minesweeper_tournaments t ON t.id = rg.tournament_id
	WHERE rg.rank_in_student <= t.top_x_games AND rg.score IS NOT NULL
), aggregated AS (
	SELECT
		top_games.tournament_id,
		top_games.student_id,
		count(*) AS games_won,
		avg(top_games.score) AS average_score,
		avg(top_games.grid_3bv::numeric / GREATEST(1, top_games.time_seconds)::numeric) AS average_3bvs
	FROM top_games
	GROUP BY top_games.tournament_id, top_games.student_id
)
SELECT
	a.tournament_id,
	a.student_id,
	p.firstname,
	CASE WHEN (SELECT public.is_teacher_or_admin()) THEN p.lastname END AS lastname,
	a.games_won::integer AS games_won,
	round(a.average_score, 1) AS average_score,
	round(a.average_3bvs, 3) AS average_3bvs,
	(row_number() OVER (PARTITION BY a.tournament_id ORDER BY a.average_score DESC))::integer AS "position"
FROM aggregated a
JOIN public.profiles p ON p.id = a.student_id;

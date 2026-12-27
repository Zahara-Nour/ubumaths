-- ============================================================================
-- Classement des énigmes de l'école : consentement parental requis
-- ============================================================================
--
-- Question d'accès (David, 2026-12-27) : un élève sans consentement parental valide ne lit plus
-- le classement des énigmes de son école (rang, prénom, gidouilles, énigmes réussies). Personne
-- ne gagne d'accès. Élève au consentement accordé, non requis ou en période de grâce, prof et
-- admin : inchangés. Même règle que les Comptes, Épures et Péages (20261227095315).
--
-- Corps repris tel quel de 20261015090800, la garde `has_full_access` en plus. Signature et
-- droits d'exécution inchangés (CREATE OR REPLACE les garde).
--
-- Additive : aucune donnée touchée.
-- Preuve : tests/integration/classements-ecole-consentement.test.ts
--
-- ROLLBACK : rejouer en CREATE OR REPLACE le corps de 20261015090800_classement_enigmes_ecole.sql
-- ============================================================================

CREATE OR REPLACE FUNCTION public.riddle_school_leaderboard(p_limit integer DEFAULT 50)
RETURNS TABLE (
	rank integer,
	student_id uuid,
	firstname text,
	riddles_gidouilles bigint,
	riddles_completed bigint,
	is_me boolean
)
LANGUAGE plpgsql
STABLE
SECURITY DEFINER
SET search_path TO 'public', 'pg_temp'
AS $function$
DECLARE
	v_uid    uuid := auth.uid();
	v_school uuid := public.my_school();
	v_limit  int  := least(greatest(coalesce(p_limit, 50), 1), 200);  -- borné à [1, 200]
BEGIN
	IF v_uid IS NULL OR v_school IS NULL THEN
		RETURN;
	END IF;

	-- Élève sans consentement parental valide : aucun prénom
	IF NOT public.has_full_access(v_uid) THEN
		RETURN;
	END IF;

	RETURN QUERY
	WITH scores AS (
		SELECT p.id,
		       p.firstname,
		       coalesce(sum(ra.gidouilles_awarded), 0)::bigint AS gidouilles,
		       count(DISTINCT ra.riddle_id) FILTER (WHERE ra.is_correct)::bigint AS completed
		FROM public.profiles p
		LEFT JOIN public.riddle_attempts ra ON ra.student_id = p.id
		WHERE p.role = 'student'
		  AND coalesce(p.is_test, false) = false
		  AND p.school_id = v_school
		GROUP BY p.id, p.firstname
		HAVING count(ra.id) > 0  -- pas d'annuaire : seuls les élèves qui ont tenté une énigme
	)
	SELECT rank() OVER (ORDER BY s.gidouilles DESC)::int,
	       s.id,
	       s.firstname,
	       s.gidouilles,
	       s.completed,
	       s.id = v_uid
	FROM scores s
	ORDER BY s.gidouilles DESC, s.firstname
	LIMIT v_limit;
END;
$function$;

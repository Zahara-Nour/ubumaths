-- ============================================================================
-- Classements d'école des Comptes, des Épures et des Péages : consentement parental requis
-- ============================================================================
--
-- Question d'accès (David, 2026-12-27) : un élève sans consentement parental valide ne lit plus
-- ces trois classements (rang, prénom, nombre du mois) ; l'écran ne les lui montrait déjà pas.
-- Personne ne gagne d'accès. Élève au consentement accordé, non requis ou en période de grâce,
-- prof et admin : inchangés.
--
-- Garde : `has_full_access`, copie SQL de `hasValidConsent`. Corps repris tels quels des
-- migrations d'origine, la garde en plus. Signatures et droits d'exécution inchangés
-- (CREATE OR REPLACE les garde).
--
-- Additive : aucune donnée touchée.
-- Preuve : tests/integration/classements-ecole-consentement.test.ts
--
-- ROLLBACK : rejouer en CREATE OR REPLACE le corps d'origine de chaque fonction
--   comptes_school_leaderboard : 20261219210445_comptes_mere_ubu_recreation.sql
--   epures_school_leaderboard : 20261224015157_epures_du_jour.sql
--   peages_school_leaderboard : 20261227083736_peages_recreation.sql
-- ============================================================================

CREATE OR REPLACE FUNCTION public.comptes_school_leaderboard(p_limit integer DEFAULT 50)
RETURNS TABLE (
  rank integer,
  firstname text,
  wins bigint,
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
  -- Premier jour du mois en cours, à Paris (comme les dates du Compte du jour)
  v_month  date := date_trunc('month', (now() AT TIME ZONE 'Europe/Paris'))::date;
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
    SELECT p.id, p.firstname, count(*)::bigint AS n
    FROM public.comptes_daily_wins w
    JOIN public.profiles p ON p.id = w.student_id
    WHERE p.role = 'student'
      AND coalesce(p.is_test, false) = false
      AND p.school_id = v_school
      AND w.played_on >= v_month
    GROUP BY p.id, p.firstname
  )
  SELECT rank() OVER (ORDER BY s.n DESC)::int,
         s.firstname,
         s.n,
         s.id = v_uid
  FROM scores s
  ORDER BY s.n DESC, s.firstname
  LIMIT v_limit;
END;
$function$;

CREATE OR REPLACE FUNCTION public.epures_school_leaderboard(p_limit integer DEFAULT 50)
RETURNS TABLE (
  rank integer,
  firstname text,
  wins bigint,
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
  -- Premier jour du mois en cours, à Paris (comme les dates de l'épure du jour)
  v_month  date := date_trunc('month', (now() AT TIME ZONE 'Europe/Paris'))::date;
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
    SELECT p.id, p.firstname, count(*)::bigint AS n
    FROM public.epures_daily_wins w
    JOIN public.profiles p ON p.id = w.student_id
    WHERE p.role = 'student'
      AND coalesce(p.is_test, false) = false
      AND p.school_id = v_school
      AND w.played_on >= v_month
    GROUP BY p.id, p.firstname
  )
  SELECT rank() OVER (ORDER BY s.n DESC)::int,
         s.firstname,
         s.n,
         s.id = v_uid
  FROM scores s
  ORDER BY s.n DESC, s.firstname
  LIMIT v_limit;
END;
$function$;

CREATE OR REPLACE FUNCTION public.peages_school_leaderboard(p_limit integer DEFAULT 50)
RETURNS TABLE (
  rank integer,
  firstname text,
  wins bigint,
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
  -- Premier jour du mois en cours, à Paris (comme les dates des grilles du jour)
  v_month  date := date_trunc('month', (now() AT TIME ZONE 'Europe/Paris'))::date;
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
    SELECT p.id, p.firstname, count(*)::bigint AS n
    FROM public.peages_daily_wins w
    JOIN public.profiles p ON p.id = w.student_id
    WHERE p.role = 'student'
      AND coalesce(p.is_test, false) = false
      AND p.school_id = v_school
      AND w.played_on >= v_month
    GROUP BY p.id, p.firstname
  )
  SELECT rank() OVER (ORDER BY s.n DESC)::int,
         s.firstname,
         s.n,
         s.id = v_uid
  FROM scores s
  ORDER BY s.n DESC, s.firstname
  LIMIT v_limit;
END;
$function$;

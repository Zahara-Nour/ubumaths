-- Les Épures d'Achras : épure du jour et classement de l'école (chantier epures-achras)
-- ======================================================================================
--
-- Phase 0 et question d'accès validées par David le 2026-12-24
-- (docs/wip/epures-achras-progress.md, § Épure du jour).
--
-- 1. `epures_daily_wins` : les épures du jour gagnées (élève, date de Paris). Écrite par le
--    serveur seul (client service), après avoir rejugé la construction ; l'élève lit ses lignes.
-- 2. `epures_school_leaderboard` : le classement de l'école, nombre d'épures du jour gagnées
--    dans le mois (Paris). Même forme que `comptes_school_leaderboard` (20261219210445).
--
-- La gidouille ne change pas : type `epures`, déjà en place (20261223215719).
--
-- Qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
--   - un élève : ses propres épures du jour gagnées ; pour les élèves de SON école qui en ont
--     gagné ce mois-ci (hors comptes de test), rang, prénom, nombre et `is_me` : ni identifiant
--     ni date ;
--   - tout compte connecté rattaché à l'école (`my_school()`), prof compris : ce même
--     classement ; aucune policy de lecture de la table pour lui ;
--   - personne d'une autre école ; anon : rien.
-- Prouvé par tests/integration/epures-achras.test.ts.
--
-- Additive : une table et une fonction neuves ; aucune donnée touchée.
--
-- Rollback :
--   DROP FUNCTION public.epures_school_leaderboard(integer);
--   DROP TABLE public.epures_daily_wins;

-- ============================================================================
-- 1. Épures du jour gagnées
-- ============================================================================

CREATE TABLE public.epures_daily_wins (
  student_id uuid NOT NULL REFERENCES public.profiles(id) ON DELETE CASCADE,
  -- Date de l'épure du jour, à Paris (la figure est tirée de cette date)
  played_on date NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (student_id, played_on)
);

COMMENT ON TABLE public.epures_daily_wins IS
  'Épures d''Achras : épures du jour gagnées (élève, date de Paris). Écrite par le serveur seul (POST /api/games/epures, client service).';

ALTER TABLE public.epures_daily_wins ENABLE ROW LEVEL SECURITY;

-- L'élève lit ses lignes ; aucune policy d'écriture : seul le client service écrit.
CREATE POLICY "Students read own epures daily wins" ON public.epures_daily_wins
  FOR SELECT TO authenticated
  USING (student_id = (SELECT auth.uid()));

REVOKE ALL ON TABLE public.epures_daily_wins FROM anon;
REVOKE INSERT, UPDATE, DELETE, TRUNCATE, REFERENCES, TRIGGER ON TABLE public.epures_daily_wins
  FROM authenticated;
GRANT SELECT ON TABLE public.epures_daily_wins TO authenticated;
GRANT ALL ON TABLE public.epures_daily_wins TO service_role;

-- ============================================================================
-- 2. Classement de l'école : épures du jour gagnées dans le mois
-- ============================================================================

CREATE FUNCTION public.epures_school_leaderboard(p_limit integer DEFAULT 50)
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

REVOKE ALL ON FUNCTION public.epures_school_leaderboard(integer) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.epures_school_leaderboard(integer) TO authenticated, service_role;

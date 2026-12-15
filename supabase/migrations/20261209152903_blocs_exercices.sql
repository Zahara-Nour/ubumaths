-- ============================================================================
-- Exercices Blocs : l'exercice, et à part sa solution et ses cas
-- ============================================================================
-- Chantier blockly-playground, étape 2, PR 2b (docs/wip/blockly-playground-progress.md, § 6-7).
-- Un exercice Blocs : une consigne, un programme de départ (blocs figés compris), vérifié
-- par le serveur contre la solution du prof ou des affichages attendus.
--
-- ── QUESTION D'ACCÈS (tranchée par David, 2026-12-09, Q1) ───────────────────
-- Deux tables neuves : personne ne lisait rien avant.
--   · `blockly_exercises` : un exercice PUBLIC se lit par tout le monde, même sans compte
--     (titre, consigne, niveau, programme de départ) ; un exercice non public, par son
--     auteur seul. Seul un prof crée, modifie, supprime, et seulement ce qui est à lui.
--   · `blockly_exercise_solutions` : solution et configuration (cas, cachés compris,
--     affichages attendus, exigences) : l'AUTEUR SEUL. Ni l'élève, ni anon, ni l'admin.
--     Le serveur la lit par le client service pour « Vérifier », seulement pour un
--     exercice déjà lu sous la RLS de la personne (modèle de `riddle_solutions`).
-- Contre-exemple à ne pas reproduire : `python_exercises.solution_code` est lisible en
-- base pour un exercice public (seule l'API le retire).
--
-- ── ADDITIVE ────────────────────────────────────────────────────────────────
-- Deux tables neuves et une fonction (SECURITY INVOKER), aucune donnée, aucun objet existant touché.
--
-- ── ROLLBACK ────────────────────────────────────────────────────────────────
--   DROP FUNCTION IF EXISTS public.save_blockly_exercise(text, text, text, boolean, jsonb, jsonb, jsonb, uuid);
--   DROP TABLE IF EXISTS public.blockly_exercise_solutions;
--   DROP TABLE IF EXISTS public.blockly_exercises;

-- ----------------------------------------------------------------------------
-- L'exercice (ce que voit l'élève)
-- ----------------------------------------------------------------------------

CREATE TABLE public.blockly_exercises (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  author_id uuid NOT NULL REFERENCES public.profiles(id) ON DELETE CASCADE,
  title text NOT NULL CHECK (char_length(btrim(title)) BETWEEN 1 AND 200),
  instructions text NOT NULL DEFAULT '' CHECK (char_length(instructions) <= 10000),
  level text NOT NULL DEFAULT 'college' CHECK (level IN ('ecole', 'college', 'lycee')),
  is_public boolean NOT NULL DEFAULT false,
  -- État sérialisé Blockly du programme de départ (blocs figés : `deletable: false`).
  starter jsonb NOT NULL DEFAULT '{}'::jsonb CHECK (octet_length(starter::text) <= 200000),
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);

COMMENT ON TABLE public.blockly_exercises IS
  'Exercice Blocs : public = lisible par tous (anon compris), sinon auteur seul. Solution à part (blockly_exercise_solutions).';

CREATE INDEX blockly_exercises_author_id_idx ON public.blockly_exercises (author_id);
CREATE INDEX blockly_exercises_public_idx ON public.blockly_exercises (updated_at DESC)
  WHERE is_public;

ALTER TABLE public.blockly_exercises ENABLE ROW LEVEL SECURITY;

REVOKE ALL ON public.blockly_exercises FROM PUBLIC, anon, authenticated;
GRANT SELECT ON public.blockly_exercises TO anon;
GRANT SELECT, INSERT, UPDATE, DELETE ON public.blockly_exercises TO authenticated;
GRANT ALL ON public.blockly_exercises TO service_role;

CREATE POLICY "blockly_exercises_select_public"
  ON public.blockly_exercises FOR SELECT TO anon, authenticated
  USING (is_public);

CREATE POLICY "blockly_exercises_select_own"
  ON public.blockly_exercises FOR SELECT TO authenticated
  USING (author_id = (SELECT auth.uid()));

CREATE POLICY "blockly_exercises_insert_teacher"
  ON public.blockly_exercises FOR INSERT TO authenticated
  WITH CHECK (
    author_id = (SELECT auth.uid())
    AND EXISTS (
      SELECT 1 FROM public.profiles p
      WHERE p.id = (SELECT auth.uid()) AND p.role = 'teacher'::public.user_role
    )
  );

CREATE POLICY "blockly_exercises_update_own"
  ON public.blockly_exercises FOR UPDATE TO authenticated
  USING (
    author_id = (SELECT auth.uid())
    AND EXISTS (
      SELECT 1 FROM public.profiles p
      WHERE p.id = (SELECT auth.uid()) AND p.role = 'teacher'::public.user_role
    )
  )
  WITH CHECK (author_id = (SELECT auth.uid()));

CREATE POLICY "blockly_exercises_delete_own"
  ON public.blockly_exercises FOR DELETE TO authenticated
  USING (
    author_id = (SELECT auth.uid())
    AND EXISTS (
      SELECT 1 FROM public.profiles p
      WHERE p.id = (SELECT auth.uid()) AND p.role = 'teacher'::public.user_role
    )
  );

-- ----------------------------------------------------------------------------
-- La solution et la configuration (l'auteur seul)
-- ----------------------------------------------------------------------------

CREATE TABLE public.blockly_exercise_solutions (
  exercise_id uuid PRIMARY KEY REFERENCES public.blockly_exercises(id) ON DELETE CASCADE,
  -- État sérialisé Blockly de la solution du prof.
  solution jsonb NOT NULL CHECK (octet_length(solution::text) <= 200000),
  -- `configurationSchema` (src/lib/shared/blockly/exercices/configuration.ts) : mode, cas, exigences.
  configuration jsonb NOT NULL CHECK (octet_length(configuration::text) <= 500000),
  updated_at timestamptz NOT NULL DEFAULT now()
);

COMMENT ON TABLE public.blockly_exercise_solutions IS
  'Solution et cas (cachés compris) d''un exercice Blocs : auteur seul. Le serveur la lit par le client service pour vérifier.';

ALTER TABLE public.blockly_exercise_solutions ENABLE ROW LEVEL SECURITY;

REVOKE ALL ON public.blockly_exercise_solutions FROM PUBLIC, anon, authenticated;
GRANT SELECT, INSERT, UPDATE, DELETE ON public.blockly_exercise_solutions TO authenticated;
GRANT ALL ON public.blockly_exercise_solutions TO service_role;

-- Le sous-select lit `blockly_exercises` sous la RLS de l'appelant : l'auteur y voit ses
-- exercices (policy « select_own »), et la condition exige qu'il en soit l'auteur ; un
-- exercice public d'un autre est visible, mais `author_id` ne correspond pas.
CREATE POLICY "blockly_exercise_solutions_author"
  ON public.blockly_exercise_solutions FOR ALL TO authenticated
  USING (
    EXISTS (
      SELECT 1 FROM public.blockly_exercises e
      WHERE e.id = exercise_id AND e.author_id = (SELECT auth.uid())
    )
  )
  WITH CHECK (
    EXISTS (
      SELECT 1 FROM public.blockly_exercises e
      WHERE e.id = exercise_id AND e.author_id = (SELECT auth.uid())
    )
  );

-- ----------------------------------------------------------------------------
-- Écrire l'exercice ET sa solution d'un coup (revue de la PR 2b)
-- ----------------------------------------------------------------------------
-- Deux écritures séparées laissaient une fenêtre : exercice publié avec l'ancienne solution,
-- ou exercice sans solution. Une seule fonction, une seule transaction.
-- SECURITY INVOKER : la RLS de l'appelant s'applique aux deux tables (seul un prof écrit, ce
-- qui est à lui) ; la fonction n'ouvre aucun accès. Messages sans accent (PostgREST).
--   p_id NULL : création ; sinon modification de l'exercice p_id (P0002 s'il n'est pas à lui).

CREATE FUNCTION public.save_blockly_exercise(
  p_title text,
  p_instructions text,
  p_level text,
  p_is_public boolean,
  p_starter jsonb,
  p_solution jsonb,
  p_configuration jsonb,
  p_id uuid DEFAULT NULL
)
RETURNS uuid
LANGUAGE plpgsql
SECURITY INVOKER
SET search_path = public, pg_temp
AS $$
DECLARE
  v_id uuid;
BEGIN
  IF p_id IS NULL THEN
    INSERT INTO public.blockly_exercises (author_id, title, instructions, level, is_public, starter)
    VALUES ((SELECT auth.uid()), p_title, p_instructions, p_level, p_is_public, p_starter)
    RETURNING id INTO v_id;
  ELSE
    UPDATE public.blockly_exercises
    SET title = p_title,
        instructions = p_instructions,
        level = p_level,
        is_public = p_is_public,
        starter = p_starter,
        updated_at = now()
    WHERE id = p_id AND author_id = (SELECT auth.uid())
    RETURNING id INTO v_id;
    IF v_id IS NULL THEN
      RAISE EXCEPTION 'exercice introuvable' USING ERRCODE = 'P0002';
    END IF;
  END IF;

  INSERT INTO public.blockly_exercise_solutions (exercise_id, solution, configuration, updated_at)
  VALUES (v_id, p_solution, p_configuration, now())
  ON CONFLICT (exercise_id) DO UPDATE
    SET solution = EXCLUDED.solution,
        configuration = EXCLUDED.configuration,
        updated_at = now();

  RETURN v_id;
END;
$$;

REVOKE ALL ON FUNCTION public.save_blockly_exercise(text, text, text, boolean, jsonb, jsonb, jsonb, uuid)
  FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.save_blockly_exercise(text, text, text, boolean, jsonb, jsonb, jsonb, uuid)
  TO authenticated;

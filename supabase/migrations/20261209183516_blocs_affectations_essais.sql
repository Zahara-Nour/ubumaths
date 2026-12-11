-- ============================================================================
-- Exercices Blocs : affectations et essais
-- ============================================================================
-- Chantier blockly-playground, étape 3, PR 3a (docs/wip/blockly-playground-progress.md, § 11).
-- Le prof « donne » un exercice Blocs à une classe ou à un élève (date limite, nombre d'essais
-- facultatifs) ; sur un exercice donné, chaque « Vérifier » de l'élève est un essai enregistré
-- (programme + verdict), vérifié et écrit PAR LE SERVEUR.
--
-- ── QUESTION D'ACCÈS (tranchée par David, 2026-12-09, § 11) ─────────────────
-- Qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
--   · Le PROF (rôle teacher, mono-professeur, ADR 0002) : les programmes et verdicts des
--     élèves sur les exercices Blocs, et les affectations. Neuf : personne ne les lisait.
--   · L'ÉLÈVE : ses affectations (classe où il est ACTIF, ou à son nom) et ses propres essais ;
--     un exercice NON PUBLIC qu'on lui a donné (titre, consigne, programme de départ) — jamais
--     la solution ni les cas cachés (`blockly_exercise_solutions` n'est pas touchée). Neuf :
--     seul l'auteur lisait un exercice non public.
--   · L'élève ARCHIVÉ (sorti de la classe) : ne voit plus ce qui a été donné à la classe ;
--     garde ce qui est à son nom et relit ses propres essais.
--   · L'ADMIN : rien de neuf (`is_teacher()` exclut l'admin, comme pour les solutions en 2b).
--   · anon : rien.
-- ÉCRITURE : un essai est écrit par le serveur seul (client service, après sa vérification) ;
-- aucune personne connectée n'a INSERT, UPDATE ni DELETE sur les essais.
--
-- ── SUPPRESSIONS ────────────────────────────────────────────────────────────
--   · un exercice donné ne se supprime pas (FK NO ACTION depuis les affectations : vérifiée en fin d'instruction, une cascade qui retire aussi les affectations passe), ni un
--     exercice qui a des essais (FK NO ACTION depuis les essais : le travail de l'élève reste) ;
--   · retirer une affectation GARDE les essais (`assignment_id` mis à NULL).
--
-- ── ADDITIVE ────────────────────────────────────────────────────────────────
-- Deux tables neuves, un prédicat SECURITY DEFINER, une policy SELECT de plus sur `blockly_exercises` (permissive : elle
-- élargit en OU, à l'élève à qui l'exercice est donné, et à lui seul). Aucune donnée touchée.
--
-- ── ROLLBACK ────────────────────────────────────────────────────────────────
--   DROP POLICY IF EXISTS "blockly_exercises_select_assigned" ON public.blockly_exercises;
--   DROP FUNCTION IF EXISTS public.is_blockly_exercise_assigned_to_me(uuid);
--   DROP TABLE IF EXISTS public.blockly_exercise_attempts;
--   DROP TABLE IF EXISTS public.blockly_exercise_assignments;

-- ----------------------------------------------------------------------------
-- Les affectations
-- ----------------------------------------------------------------------------

CREATE TABLE public.blockly_exercise_assignments (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  exercise_id uuid NOT NULL REFERENCES public.blockly_exercises(id),
  class_id uuid REFERENCES public.classes(id) ON DELETE CASCADE,
  student_id uuid REFERENCES public.profiles(id) ON DELETE CASCADE,
  assigned_by uuid NOT NULL REFERENCES public.profiles(id) ON DELETE CASCADE,
  due_date timestamptz,
  max_attempts integer CHECK (max_attempts BETWEEN 1 AND 100),
  created_at timestamptz NOT NULL DEFAULT now(),
  -- Une classe OU un élève, jamais les deux, jamais aucun.
  CONSTRAINT blockly_exercise_assignments_cible CHECK (num_nonnulls(class_id, student_id) = 1)
);

COMMENT ON TABLE public.blockly_exercise_assignments IS
  'Exercice Blocs donné à une classe ou à un élève. Lu par le prof et par l''élève concerné (actif dans la classe, ou à son nom).';

-- Un exercice n'est donné qu'une fois à la même classe, ou au même élève.
CREATE UNIQUE INDEX blockly_exercise_assignments_classe_uniq
  ON public.blockly_exercise_assignments (exercise_id, class_id) WHERE class_id IS NOT NULL;
CREATE UNIQUE INDEX blockly_exercise_assignments_eleve_uniq
  ON public.blockly_exercise_assignments (exercise_id, student_id) WHERE student_id IS NOT NULL;
CREATE INDEX blockly_exercise_assignments_class_id_idx
  ON public.blockly_exercise_assignments (class_id) WHERE class_id IS NOT NULL;
CREATE INDEX blockly_exercise_assignments_student_id_idx
  ON public.blockly_exercise_assignments (student_id) WHERE student_id IS NOT NULL;

ALTER TABLE public.blockly_exercise_assignments ENABLE ROW LEVEL SECURITY;

REVOKE ALL ON public.blockly_exercise_assignments FROM PUBLIC, anon, authenticated;
GRANT SELECT, INSERT, DELETE ON public.blockly_exercise_assignments TO authenticated;
GRANT ALL ON public.blockly_exercise_assignments TO service_role;

CREATE POLICY "blockly_exercise_assignments_select_teacher"
  ON public.blockly_exercise_assignments FOR SELECT TO authenticated
  USING ((SELECT public.is_teacher()));

CREATE POLICY "blockly_exercise_assignments_select_student"
  ON public.blockly_exercise_assignments FOR SELECT TO authenticated
  USING (
    student_id = (SELECT auth.uid())
    OR EXISTS (
      SELECT 1 FROM public.class_members cm
      WHERE cm.class_id = blockly_exercise_assignments.class_id
        AND cm.student_id = (SELECT auth.uid())
        AND cm.status = 'active'
    )
  );

-- Le prof donne, à son nom, un exercice qui est à lui ou public (sous-select sous SA RLS),
-- à une classe, ou à un élève inscrit dans une classe (actif ou non : un rattrapage nominal
-- d'un ancien élève reste permis, comme en Python).
CREATE POLICY "blockly_exercise_assignments_insert_teacher"
  ON public.blockly_exercise_assignments FOR INSERT TO authenticated
  WITH CHECK (
    assigned_by = (SELECT auth.uid())
    AND (SELECT public.is_teacher())
    AND EXISTS (
      SELECT 1 FROM public.blockly_exercises e
      WHERE e.id = exercise_id
        AND (e.author_id = (SELECT auth.uid()) OR e.is_public)
    )
    AND (
      student_id IS NULL
      OR EXISTS (
        SELECT 1 FROM public.class_members cm
        JOIN public.profiles p ON p.id = cm.student_id
        WHERE cm.student_id = blockly_exercise_assignments.student_id
          AND p.role = 'student'::public.user_role
      )
    )
  );

CREATE POLICY "blockly_exercise_assignments_delete_teacher"
  ON public.blockly_exercise_assignments FOR DELETE TO authenticated
  USING (assigned_by = (SELECT auth.uid()) AND (SELECT public.is_teacher()));

-- ----------------------------------------------------------------------------
-- Les essais (écrits par le serveur seul)
-- ----------------------------------------------------------------------------

CREATE TABLE public.blockly_exercise_attempts (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  exercise_id uuid NOT NULL REFERENCES public.blockly_exercises(id),
  -- NULL une fois l'affectation retirée : l'essai reste à l'élève.
  assignment_id uuid REFERENCES public.blockly_exercise_assignments(id) ON DELETE SET NULL,
  student_id uuid NOT NULL REFERENCES public.profiles(id) ON DELETE CASCADE,
  attempt_number integer NOT NULL CHECK (attempt_number BETWEEN 1 AND 10000),
  -- État sérialisé Blockly du programme envoyé.
  program jsonb NOT NULL CHECK (octet_length(program::text) <= 200000),
  -- `VerdictExercice` tel que l'élève l'a reçu (cas cachés réduits à leur verdict).
  verdict jsonb NOT NULL CHECK (octet_length(verdict::text) <= 1000000),
  is_correct boolean NOT NULL,
  is_late boolean NOT NULL DEFAULT false,
  -- Version de l'exercice vérifiée (son `updated_at` d'alors) : un verdict reste celui d'alors.
  exercise_updated_at timestamptz NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(),
  -- Deux « Vérifier » simultanés ne prennent pas le même numéro (ni un essai de trop).
  CONSTRAINT blockly_exercise_attempts_numero_uniq UNIQUE (assignment_id, student_id, attempt_number)
);

COMMENT ON TABLE public.blockly_exercise_attempts IS
  'Essai d''un élève sur un exercice Blocs donné : écrit par le serveur seul après vérification. Lu par l''élève (les siens) et le prof.';

CREATE INDEX blockly_exercise_attempts_eleve_idx
  ON public.blockly_exercise_attempts (student_id, exercise_id, created_at DESC);
CREATE INDEX blockly_exercise_attempts_exercice_idx
  ON public.blockly_exercise_attempts (exercise_id);

ALTER TABLE public.blockly_exercise_attempts ENABLE ROW LEVEL SECURITY;

REVOKE ALL ON public.blockly_exercise_attempts FROM PUBLIC, anon, authenticated;
GRANT SELECT ON public.blockly_exercise_attempts TO authenticated;
GRANT ALL ON public.blockly_exercise_attempts TO service_role;

CREATE POLICY "blockly_exercise_attempts_select_own"
  ON public.blockly_exercise_attempts FOR SELECT TO authenticated
  USING (student_id = (SELECT auth.uid()));

CREATE POLICY "blockly_exercise_attempts_select_teacher"
  ON public.blockly_exercise_attempts FOR SELECT TO authenticated
  USING ((SELECT public.is_teacher()));

-- ----------------------------------------------------------------------------
-- L'élève lit l'exercice qu'on lui a donné (même non public)
-- ----------------------------------------------------------------------------
-- Prédicat SECURITY DEFINER : un sous-select direct sur les affectations bouclait (la policy
-- INSERT des affectations lit `blockly_exercises`, dont cette policy relisait les
-- affectations : « infinite recursion detected in policy »). La fonction ne regarde que
-- `auth.uid()` (aucun paramètre de compte) et ne rend qu'un booléen sur l'exercice demandé :
-- donné à l'appelant, à son nom ou à une classe où il est ACTIF. Ni la solution ni les cas :
-- autre table, inchangée.

CREATE FUNCTION public.is_blockly_exercise_assigned_to_me(p_exercise_id uuid)
RETURNS boolean
LANGUAGE sql
STABLE
SECURITY DEFINER
SET search_path = public, pg_temp
AS $$
  SELECT EXISTS (
    SELECT 1 FROM public.blockly_exercise_assignments a
    WHERE a.exercise_id = p_exercise_id
      AND (
        a.student_id = auth.uid()
        OR EXISTS (
          SELECT 1 FROM public.class_members cm
          WHERE cm.class_id = a.class_id
            AND cm.student_id = auth.uid()
            AND cm.status = 'active'
        )
      )
  );
$$;

REVOKE ALL ON FUNCTION public.is_blockly_exercise_assigned_to_me(uuid) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.is_blockly_exercise_assigned_to_me(uuid) TO authenticated;

CREATE POLICY "blockly_exercises_select_assigned"
  ON public.blockly_exercises FOR SELECT TO authenticated
  USING ((SELECT public.is_blockly_exercise_assigned_to_me(id)));

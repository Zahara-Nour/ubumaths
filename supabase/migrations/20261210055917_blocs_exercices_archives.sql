-- ============================================================================
-- Exercices Blocs : archiver (chantier `blockly-suites`, § 2, Q6 A, validé le 2026-12-10)
-- ============================================================================
--
-- Le prof archive un exercice de « Mes exercices » : il sort de la liste (onglet « Archivés »)
-- et de la liste publique, rien n'est effacé, il ne peut plus être donné. Ce qui a déjà été donné
-- continue (l'élève le voit et le vérifie, le prof lit les résultats) ; le lien direct reste
-- ouvert ; désarchiver le rend de nouveau donnable ; il se modifie comme les autres.
--
-- Question d'accès (tranchée par David le 2026-12-10) : personne ne gagne de lecture. Les
-- policies de lecture ne changent pas ; seule l'écriture d'une affectation se resserre.
-- L'auteur archive par la policy `blockly_exercises_update_own` existante.
--
-- `archived_at` n'a pas de trigger : archiver ne touche pas `updated_at`, qui nomme le
-- programme gardé par l'élève (`chiphre:blocs:exercice:<id>:<updated_at>`) et les essais.
--
-- Rollback (additif, rien à récupérer) :
--   DROP POLICY "blockly_exercise_assignments_insert_teacher" ON public.blockly_exercise_assignments;
--   -- puis recréer la policy de 20261209183516_blocs_affectations_essais.sql (sans `archived_at`)
--   ALTER TABLE public.blockly_exercises DROP COLUMN archived_at;  -- emporte l'index partiel
--   CREATE INDEX blockly_exercises_public_idx ON public.blockly_exercises (updated_at DESC)
--     WHERE is_public;

ALTER TABLE public.blockly_exercises ADD COLUMN archived_at timestamptz;

COMMENT ON COLUMN public.blockly_exercises.archived_at IS
  'Archivé par son auteur : hors des listes, ne se donne plus ; ce qui a été donné continue.';

-- La liste publique ne montre que les exercices non archivés.
DROP INDEX public.blockly_exercises_public_idx;
CREATE INDEX blockly_exercises_public_idx ON public.blockly_exercises (updated_at DESC)
  WHERE is_public AND archived_at IS NULL;

-- Donner : comme avant, et seulement un exercice non archivé.
DROP POLICY "blockly_exercise_assignments_insert_teacher" ON public.blockly_exercise_assignments;
CREATE POLICY "blockly_exercise_assignments_insert_teacher"
  ON public.blockly_exercise_assignments FOR INSERT TO authenticated
  WITH CHECK (
    assigned_by = (SELECT auth.uid())
    AND (SELECT public.is_teacher())
    AND EXISTS (
      SELECT 1 FROM public.blockly_exercises e
      WHERE e.id = exercise_id
        AND (e.author_id = (SELECT auth.uid()) OR e.is_public)
        AND e.archived_at IS NULL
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

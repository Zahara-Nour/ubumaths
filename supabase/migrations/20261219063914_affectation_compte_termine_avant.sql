-- =============================================================================
-- V285 (suite) : un « terminé » posé AVANT l'affectation compte sur la page
-- « Donner » du professeur.
-- =============================================================================
--
-- Décision de David (2026-12-19, journal docs/wip/ecarts-exercices-2-progress.md) :
-- l'élève qui a déjà fini un exercice voit « ✓ Complété » et ne le recochera pas ;
-- il doit compter quand le prof le lui donne ensuite.
--
-- Changement : `get_assignment_completion_stats` cherchait les marquages par
-- `assignment_id` ; elle les cherche désormais par EXERCICE + ÉLÈVE CIBLÉ, comme
-- `get_exercise_completion_stats` le fait déjà (la ligne `exercise_completions`
-- est unique par (exercise_id, student_id)). Affectation « public » (aucun élève
-- ciblé) : règle inchangée, par `assignment_id`.
--
-- Accès : AUCUN nouvel accès. Même garde (`assert_teacher_or_admin`), mêmes
-- colonnes ; le prof lisait déjà ces marquages par `get_exercise_completion_stats`.
-- Droits : CREATE OR REPLACE garde les EXECUTE actuels (authenticated, service_role).
--
-- Tests : tests/integration/exercice-complete-compte-affectation.test.ts
--
-- Rollback : reprendre le corps de 20261003130000_rpc_lot1_donnees_mineurs.sql
-- (jointure `ON ec.assignment_id = p_assignment_id AND (public OR élève ciblé)`).
-- =============================================================================

CREATE OR REPLACE FUNCTION public.get_assignment_completion_stats(p_assignment_id uuid)
 RETURNS TABLE(total_target_students bigint, students_viewed bigint, students_completed bigint, total_views bigint, avg_views_per_student numeric, completion_rate numeric)
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public', 'extensions', 'pg_temp'
AS $function$
    -- Garde (lot 1) : réservé au professeur et à l'admin.
    SELECT public.assert_teacher_or_admin();
    WITH assignment_details AS (
        SELECT
            exercise_id,
            assigned_to_type,
            student_id,
            class_id
        FROM exercise_assignments
        WHERE id = p_assignment_id
    ),
    target_students AS (
        SELECT
            CASE
                WHEN ad.assigned_to_type = 'student' THEN ARRAY[ad.student_id]
                WHEN ad.assigned_to_type = 'class' THEN ARRAY_AGG(cm.student_id)
                ELSE ARRAY[]::UUID[]  -- Public has no specific target
            END as student_ids
        FROM assignment_details ad
        LEFT JOIN class_members cm ON ad.class_id = cm.class_id
        GROUP BY ad.assigned_to_type, ad.student_id
    )
    SELECT
        CARDINALITY((SELECT student_ids FROM target_students)) as total_target_students,
        COUNT(DISTINCT ec.student_id) FILTER (WHERE ec.id IS NOT NULL) as students_viewed,
        COUNT(DISTINCT ec.student_id) FILTER (WHERE ec.completed_at IS NOT NULL) as students_completed,
        COALESCE(SUM(ec.view_count), 0) as total_views,
        COALESCE(AVG(ec.view_count), 0) as avg_views_per_student,
        CASE
            WHEN CARDINALITY((SELECT student_ids FROM target_students)) > 0
            THEN ROUND(
                COUNT(DISTINCT ec.student_id) FILTER (WHERE ec.completed_at IS NOT NULL)::NUMERIC /
                CARDINALITY((SELECT student_ids FROM target_students))::NUMERIC * 100,
                2
            )
            ELSE 0
        END as completion_rate
    FROM target_students
    LEFT JOIN exercise_completions ec ON
        CASE
            -- Public : seuls les marquages rattachés à cette affectation
            WHEN (SELECT assigned_to_type FROM assignment_details) = 'public'
            THEN ec.assignment_id = p_assignment_id
            -- Élève ou classe : tout marquage de l'exercice par un élève ciblé,
            -- qu'il soit posé avant ou après l'affectation (V285)
            ELSE ec.exercise_id = (SELECT exercise_id FROM assignment_details)
                AND ec.student_id IN (SELECT unnest(student_ids) FROM target_students)
        END;
$function$
;

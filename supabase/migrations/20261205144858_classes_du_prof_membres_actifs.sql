-- =============================================================================
-- Classes du prof : seulement les élèves encore dans la classe (écart L147)
-- =============================================================================
--
-- `get_teacher_classes_with_students` joignait `class_members` sans filtre de
-- statut : un élève qui avait quitté une classe (`status = 'archived'`) restait
-- listé dans l'affectation des paquets de cartes, l'affectation des exercices et
-- le dialogue de restriction de la modération.
--
-- Question d'accès (tranchée par David le 2026-12-05) : personne ne gagne de
-- lecture. Le professeur ne voit plus, dans ces trois listes, les élèves qui ont
-- quitté la classe (ni, en modération, l'ancien élève qui n'est plus dans aucune
-- classe).
--
-- Le filtre est dans la condition de jointure, pas dans le WHERE : une classe
-- dont tous les membres sont partis reste listée, avec une liste d'élèves vide.
-- Garde d'appelant (Q139) et droits inchangés.
--
-- Tests : tests/integration/classes-du-prof-membres-actifs.test.ts
--
-- Rollback : rejouer cette définition avec
-- `LEFT JOIN class_members cm ON c.id = cm.class_id` (sans
-- `AND cm.status = 'active'`), en gardant `SET search_path = public, pg_temp`
-- (le rollback écrit dans 20261003120000 porte un search_path périmé).
-- =============================================================================

CREATE OR REPLACE FUNCTION public.get_teacher_classes_with_students(p_is_test_mode boolean DEFAULT false)
 RETURNS TABLE(id uuid, name text, description text, join_code text, is_active boolean, created_at timestamp with time zone, updated_at timestamp with time zone, students jsonb)
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path = public, pg_temp
AS $function$
BEGIN
  -- Q139 : réservé au professeur / à l'admin.
  IF NOT public.is_teacher_or_admin() THEN
    RAISE EXCEPTION 'Accès réservé au professeur' USING ERRCODE = '42501';
  END IF;

  RETURN QUERY
  SELECT
    c.id,
    c.name,
    c.description,
    c.join_code,
    c.is_active,
    c.created_at,
    c.updated_at,
    COALESCE(
      JSONB_AGG(
        JSONB_BUILD_OBJECT(
          'id', p.id,
          'firstname', p.firstname,
          'lastname', p.lastname,
          'full_name', p.full_name,
          'avatar_url', p.avatar_url,
          'gidouilles', p.gidouilles,
          'vip_cards', p.vip_cards,
          'role', p.role,
          'is_test', p.is_test
        )
        ORDER BY p.firstname NULLS LAST
      ) FILTER (WHERE p.id IS NOT NULL AND p.is_test = p_is_test_mode),
      '[]'::JSONB
    ) AS students
  FROM classes c
  -- L147 : seuls les élèves encore dans la classe.
  LEFT JOIN class_members cm ON c.id = cm.class_id AND cm.status = 'active'
  LEFT JOIN profiles p ON cm.student_id = p.id
  WHERE c.is_active = TRUE
  GROUP BY c.id, c.name, c.description, c.join_code,
           c.is_active, c.created_at, c.updated_at
  ORDER BY c.name;
END;
$function$;

REVOKE ALL ON FUNCTION public.get_teacher_classes_with_students(boolean) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.get_teacher_classes_with_students(boolean) TO authenticated, service_role;

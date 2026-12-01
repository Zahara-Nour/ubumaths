-- Recherche d'utilisateurs de l'admin : classes ACTIVES seulement
-- ================================================================
--
-- Retirer un élève d'une classe ARCHIVE son inscription (décision de David du
-- 2026-09-13 : garder la trace du passage). `search_users_unaccent` agrégeait
-- toutes les inscriptions : la classe quittée restait en étiquette dans la
-- fiche de l'élève (Admin › Utilisateurs), et l'admin croyait que le retrait
-- n'avait rien fait.
--
-- Seul changement : la jointure sur `class_members` ne garde que
-- `status = 'active'` (dans le ON, pas dans le WHERE : un élève sans classe
-- active reste trouvé, avec `class_ids = {}`).
--
-- Accès (validé par David le 2026-12-01) : personne ne lit rien de nouveau ;
-- l'admin ne voit plus, dans cette fiche, les classes que l'élève a quittées.
-- Garde inchangée (is_admin, refus 42501), signature et droits inchangés.
--
-- Rollback : rejouer la définition précédente, identique sauf la jointure :
--   LEFT JOIN class_members cm ON p.id = cm.student_id

CREATE OR REPLACE FUNCTION public.search_users_unaccent(search_term text, result_limit integer DEFAULT 50)
 RETURNS TABLE(id uuid, email text, firstname text, lastname text, role user_role, school_id uuid, grade text, is_test boolean, created_at timestamp with time zone, updated_at timestamp with time zone, school_name text, class_ids uuid[])
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $function$
  BEGIN
      -- SECURITY: admin-only directory search.
      IF NOT public.is_admin() THEN
        RAISE EXCEPTION 'unauthorized' USING ERRCODE = '42501';
      END IF;

      -- Clamp the page size and require a minimum search length.
      result_limit := LEAST(COALESCE(result_limit, 20), 100);

      IF length(coalesce(btrim(search_term), '')) < 2 THEN
        RETURN;
      END IF;

      RETURN QUERY
      SELECT
          p.id,
          p.email,
          p.firstname,
          p.lastname,
          p.role,
          p.school_id,
          p.grade,
          p.is_test,
          p.created_at,
          p.updated_at,
          s.name AS school_name,
          COALESCE(
              ARRAY_AGG(cm.class_id) FILTER (WHERE cm.class_id IS NOT NULL),
              '{}'::UUID[]
          ) AS class_ids
      FROM profiles p
      LEFT JOIN schools s ON p.school_id = s.id
      -- Classes d'aujourd'hui : une classe quittée garde son inscription, archivée.
      LEFT JOIN class_members cm ON p.id = cm.student_id AND cm.status = 'active'
      WHERE
          unaccent(LOWER(p.email)) LIKE '%' || unaccent(LOWER(search_term)) || '%'
          OR unaccent(LOWER(COALESCE(p.firstname, ''))) LIKE '%' || unaccent(LOWER(search_term)) || '%'
          OR unaccent(LOWER(COALESCE(p.lastname, ''))) LIKE '%' || unaccent(LOWER(search_term)) || '%'
      GROUP BY p.id, p.email, p.firstname, p.lastname, p.role, p.school_id,
               p.grade, p.is_test, p.created_at, p.updated_at, s.name
      ORDER BY p.lastname ASC, p.firstname ASC
      LIMIT result_limit;
  END;
  $function$;

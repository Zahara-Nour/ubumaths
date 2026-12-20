-- ==============================================================================
-- Question de démonstration — LOCAL UNIQUEMENT
-- ==============================================================================
-- Une seule question, dans la base locale, pour que le lien question ↔ programme
-- soit visible sans avoir à en écrire une d'abord : la table
-- `question_template_points` est vide partout, y compris en production, et
-- l'écran de tagging (`/dashboard/admin/questions/[id]/edit`) n'a donc rien à
-- montrer sur une base fraîche.
--
-- Elle est liée à UN point du programme de seconde :
--
--   2-301  Calculer la distance entre deux points
--
-- Un modèle porte au plus un point par programme, pris sur son nœud ou sa
-- notion (trigger `question_template_points_check_rules`) : les deux autres
-- sous-questions (coordonnées de AB : 2-294, nœud « coordonnées » ; milieu :
-- 2-302) ne sont pas taguées.
--
-- Le point est retrouvé par son `code`, identique d'un environnement à l'autre
-- et lisible ici (les UUID sont régénérés à chaque amorçage). Un code peut
-- changer quand le programme est renuméroté (2-096 devenu 2-301, écart L196) :
-- la garde exige TOUS les points, pour que la prochaine renumérotation se voie
-- au lieu de créer en silence une question sans point.
--
-- Trois variations, toutes construites sur un déplacement (dx ; dy) dont dx et
-- dy sont pairs et forment un triplet pythagoricien : la distance tombe juste
-- ET le milieu reste à coordonnées entières. Une variation à distance
-- irrationnelle (racine à simplifier) demanderait de contraindre la forme de la
-- réponse — c'est un autre sujet que celui de ce seed.
-- ==============================================================================

do $demo_question$
DECLARE
    v_template constant uuid := '55555555-5555-4555-8555-555555555555';
    v_codes constant text[] := ARRAY['2-301'];
    v_author uuid;
    v_owner uuid;
    v_tagged int;
    v_node uuid;
BEGIN
    -- Le référentiel de seconde est amorcé par une migration, donc avant ce
    -- seed. Si la garde saute, c'est que l'ordre a changé : on le dit plutôt
    -- que d'échouer sur une contrainte de clé étrangère.
    IF (SELECT count(*) FROM public.curriculum_points WHERE code = ANY(v_codes))
       <> cardinality(v_codes) THEN
        RAISE WARNING 'Points du programme de seconde % introuvables (codes renumérotés ?) : question de démonstration non créée.', v_codes;
        RETURN;
    END IF;

    SELECT id INTO v_author FROM public.profiles WHERE email = 'admin@local.test';
    -- La série appartient au PROF et non à l'admin : les politiques RLS de
    -- `series` / `evaluations` sont à `created_by = auth.uid()` (plus l'admin).
    -- Une série créée par l'admin serait donc invisible depuis le compte prof.
    SELECT id INTO v_owner FROM public.profiles WHERE email = 'teacher@local.test';

    -- Rangée dans l'arbre des notions (ADR 0035) : Géométrie > Géométrie repérée >
    -- milieu et distance, nœud posé par une migration (identifiant non figé, d'où le chemin).
    SELECT s.id INTO v_node
      FROM public.classification_nodes s
      JOIN public.classification_nodes n ON n.id = s.parent_id
      JOIN public.classification_nodes b ON b.id = n.parent_id
     WHERE b.name = 'Géométrie' AND n.name = 'Géométrie repérée' AND s.name = 'milieu et distance';

    INSERT INTO public.question_templates (
        id, title, description, status, type, grades,
        classification_node_id, level, shared, variations, created_by
    ) VALUES (
        v_template,
        'Distance et milieu dans un repère orthonormé',
        'Trois sous-questions sur un même couple de points : coordonnées du vecteur, distance, milieu.',
        'published',
        'fill_in_blanks',
        ARRAY['2'],
        v_node,
        1,
        '{"statement": "Le plan est muni d''un repère orthonormé.\n\nOn donne les points $A({{xa}} ; {{ya}})$ et $B({{xb}} ; {{yb}})$.\n\n1. Les coordonnées du vecteur $\\vec{AB}$ sont $(? ; ?)$.\n2. La distance entre $A$ et $B$ vaut $?$.\n3. Le milieu $I$ du segment $[AB]$ a pour coordonnées $I(? ; ?)$.", "correction": {"steps": ["On retranche les coordonnées de $A$ à celles de $B$ : $x_{\\vec{AB}} = x_B - x_A$ et $y_{\\vec{AB}} = y_B - y_A$. Ici $\\vec{AB}({{dx}} ; {{dy}})$.", "Le repère est orthonormé, donc la distance est la norme de $\\vec{AB}$ : $\\sqrt{x_{\\vec{AB}}^2 + y_{\\vec{AB}}^2} = \\sqrt{{{eval:dx*dx}} + {{eval:dy*dy}}} = \\sqrt{{{eval:dx*dx+dy*dy}}} = {{d}}$.", "Les coordonnées du milieu sont les moyennes de celles des extrémités : $x_I = \\frac{x_A + x_B}{2}$ et $y_I = \\frac{y_A + y_B}{2}$. Ici $I({{eval:xa+dx/2}} ; {{eval:ya+dy/2}})$."], "feedback": {"correct": "Les trois formules de la géométrie repérée sont en place.", "incorrect": "Attention au sens de la soustraction : $\\vec{AB}$ se lit « arrivée moins départ », donc $x_B - x_A$ — et le milieu, lui, s''obtient par une somme divisée par deux."}}}'::jsonb,
        '[{"variables": [{"name": "dx", "expression": "6"}, {"name": "dy", "expression": "8"}, {"name": "d", "expression": "10"}, {"name": "xa", "expression": "{{-4..4}}"}, {"name": "ya", "expression": "{{-4..4}}"}, {"name": "xb", "expression": "{{eval:xa+dx}}"}, {"name": "yb", "expression": "{{eval:ya+dy}}"}], "blanks": [{"expectedAnswer": "{{dx}}"}, {"expectedAnswer": "{{dy}}"}, {"expectedAnswer": "{{d}}"}, {"expectedAnswer": "{{eval:xa+dx/2}}"}, {"expectedAnswer": "{{eval:ya+dy/2}}"}]}, {"variables": [{"name": "dx", "expression": "-8"}, {"name": "dy", "expression": "6"}, {"name": "d", "expression": "10"}, {"name": "xa", "expression": "{{-4..4}}"}, {"name": "ya", "expression": "{{-4..4}}"}, {"name": "xb", "expression": "{{eval:xa+dx}}"}, {"name": "yb", "expression": "{{eval:ya+dy}}"}], "blanks": [{"expectedAnswer": "{{dx}}"}, {"expectedAnswer": "{{dy}}"}, {"expectedAnswer": "{{d}}"}, {"expectedAnswer": "{{eval:xa+dx/2}}"}, {"expectedAnswer": "{{eval:ya+dy/2}}"}]}, {"variables": [{"name": "dx", "expression": "12"}, {"name": "dy", "expression": "-16"}, {"name": "d", "expression": "20"}, {"name": "xa", "expression": "{{-4..4}}"}, {"name": "ya", "expression": "{{-4..4}}"}, {"name": "xb", "expression": "{{eval:xa+dx}}"}, {"name": "yb", "expression": "{{eval:ya+dy}}"}], "blanks": [{"expectedAnswer": "{{dx}}"}, {"expectedAnswer": "{{dy}}"}, {"expectedAnswer": "{{d}}"}, {"expectedAnswer": "{{eval:xa+dx/2}}"}, {"expectedAnswer": "{{eval:ya+dy/2}}"}]}]'::jsonb,
        v_author
    )
    ON CONFLICT (id) DO NOTHING;

    INSERT INTO public.question_template_points (template_id, point_id)
    SELECT v_template, p.id FROM public.curriculum_points p WHERE p.code = ANY(v_codes)
    ON CONFLICT DO NOTHING;

    GET DIAGNOSTICS v_tagged = ROW_COUNT;
    RAISE NOTICE 'Question de démonstration : % point(s) du programme rattaché(s).', v_tagged;

    -- ------------------------------------------------------------------
    -- Une série contenant cette question, et son évaluation publiée
    -- ------------------------------------------------------------------
    -- Sans elle, le troisième sélecteur du cahier de texte reste invisible :
    -- il ne s'affiche que s'il a quelque chose à proposer.
    --
    -- Elle désigne sa question par son identifiant (ligne de modèle, ADR 0035) ;
    -- ce seed exerce aussi la couverture du programme (`evaluationCurriculumPoints`).
    -- Tables `series` / `evaluations` depuis le 2026-09-30 (`assessments` supprimée).
    INSERT INTO public.series (id, title, grade, description, created_by, items)
    VALUES (
        '66666666-6666-4666-8666-666666666666',
        'Géométrie repérée — série de démonstration',
        '2',
        'Une seule question, pour rendre visible le rattachement d''une série à une séance.',
        v_owner,
        jsonb_build_array(jsonb_build_object(
            'templateId', v_template,
            'quantity', 3,
            'delay', 45
        ))
    )
    ON CONFLICT (id) DO NOTHING;

    INSERT INTO public.evaluations (id, series_id, form, status, created_by)
    VALUES (
        '66666666-6666-4666-8666-666666666667',
        '66666666-6666-4666-8666-666666666666',
        'interactive',
        'published',
        v_owner
    )
    ON CONFLICT (id) DO NOTHING;
END $demo_question$;

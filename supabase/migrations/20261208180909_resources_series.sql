-- ============================================================================
-- Les SÉRIES entrent dans le catalogue `resources` (sélecteur `[[` du cahier)
-- ============================================================================
-- Chantier cahier-de-texte, PR 1 (docs/wip/cahier-de-texte-progress.md). Le
-- préfixe `serie:` cherchait les CONTRÔLES (`kind = 'assessment'`) : une série
-- de questions — ce qu'on travaille en Automatismes — n'était pas citable.
--
-- Une branche AJOUTÉE en fin de vue, `kind = 'series'`, qui lit `series` :
--   id = series.id · title = titre · subtitle = description
--   grades = ARRAY[series.grade] · status = NULL · is_public = false
--   owner_id = series.created_by · slug = NULL · updated_at = series.updated_at
-- Les neuf autres branches, la liste des colonnes, leurs types et leur ordre sont
-- repris À L'IDENTIQUE de 20261104224856. Une série utilisée par un contrôle
-- apparaît deux fois : comme série et comme contrôle, chacun étiqueté (décision
-- de David, 2026-12-08).
--
-- ── QUESTION D'ACCÈS (tranchée par David, 2026-12-08) : AUCUN accès nouveau ──
-- La vue reste `security_invoker = true` : la RLS de `series` s'applique à
-- l'appelant, ligne par ligne, comme s'il lisait la table elle-même.
--   · prof : ses séries (`series_select_owner`) ;
--   · admin : toutes (`series_admin_all`) ;
--   · élève : celles qu'il lit déjà (`student_can_read_series` : contrôle
--     publié qui lui est assigné, série publiée d'un chapitre visible) ;
--   · anon : rien (aucun droit sur la vue, inchangé).
-- `search_resources` (seule fonction qui lit la vue) est SECURITY INVOKER,
-- vérifié (pg_proc.prosecdef = false) avant d'écrire cette migration. Son
-- plafond `p_kinds` (12) dépasse les onze types. Droits de la vue inchangés.
-- `resource_tags` n'est pas touchée : les points d'une série viennent des tags
-- de ses modèles, pas d'un tag posé sur la série.
--
-- ── ADDITIVE ────────────────────────────────────────────────────────────────
-- Une branche de plus dans une vue ; aucune table, aucune donnée.
--
-- ── ROLLBACK : recréer la vue telle que définie en 20261104224856 ───────────
-- create or replace view public.resources with (security_invoker = true) as
--  SELECT 'exercise'::text AS kind,
--     e.id,
--     COALESCE(NULLIF(btrim(e.title), ''::text), e.slug, '(sans titre)'::text) AS title,
--     e.topic AS subtitle,
--     e.grades,
--     NULL::text AS status,
--     e.is_public,
--     e.created_by AS owner_id,
--     e.slug,
--     e.updated_at
--    FROM public.exercises e
-- UNION ALL
--  SELECT 'worksheet'::text AS kind,
--     w.id,
--     COALESCE(NULLIF(btrim(w.title), ''::text), '(sans titre)'::text) AS title,
--     w.description AS subtitle,
--     w.grades,
--     w.status,
--     false AS is_public,
--     w.created_by AS owner_id,
--     NULL::text AS slug,
--     w.updated_at
--    FROM public.worksheets w
-- UNION ALL
--  SELECT 'question'::text AS kind,
--     q.id,
--     COALESCE(NULLIF(btrim(q.title), ''::text), '(sans titre)'::text) AS title,
--     NULLIF(concat_ws(' · '::text, g.name, p.name, n.name), ''::text) AS subtitle,
--     q.grades,
--     q.status,
--     false AS is_public,
--     q.created_by AS owner_id,
--     NULL::text AS slug,
--     COALESCE(q.updated_at, q.created_at) AS updated_at
--    FROM public.question_templates q
--      LEFT JOIN public.classification_nodes n ON n.id = q.classification_node_id
--      LEFT JOIN public.classification_nodes p ON p.id = n.parent_id
--      LEFT JOIN public.classification_nodes g ON g.id = p.parent_id
-- UNION ALL
--  SELECT 'assessment'::text AS kind,
--     ev.id,
--     COALESCE(NULLIF(btrim(s.title), ''::text), '(sans titre)'::text) AS title,
--     s.description AS subtitle,
--     ARRAY[s.grade] AS grades,
--     ev.status,
--     false AS is_public,
--     ev.created_by AS owner_id,
--     NULL::text AS slug,
--     GREATEST(ev.updated_at, s.updated_at) AS updated_at
--    FROM public.evaluations ev
--      JOIN public.series s ON s.id = ev.series_id
-- UNION ALL
--  SELECT 'chapter'::text AS kind,
--     c.id,
--     COALESCE(NULLIF(btrim(c.title), ''::text), '(sans titre)'::text) AS title,
--     c.description AS subtitle,
--     NULL::text[] AS grades,
--         CASE
--             WHEN c.is_visible THEN 'visible'::text
--             ELSE 'masque'::text
--         END AS status,
--     false AS is_public,
--     NULL::uuid AS owner_id,
--     NULL::text AS slug,
--     c.updated_at
--    FROM public.class_chapters c
-- UNION ALL
--  SELECT 'python_exercise'::text AS kind,
--     px.id,
--     COALESCE(NULLIF(btrim(px.title), ''::text), '(sans titre)'::text) AS title,
--     NULLIF(concat_ws(' · '::text, px.level, px.source), ''::text) AS subtitle,
--     NULL::text[] AS grades,
--     NULL::text AS status,
--     px.is_public,
--     px.author_id AS owner_id,
--     NULL::text AS slug,
--     px.updated_at
--    FROM public.python_exercises px
-- UNION ALL
--  SELECT 'python_notebook'::text AS kind,
--     pn.id,
--     COALESCE(NULLIF(btrim(pn.title), ''::text), '(sans titre)'::text) AS title,
--     pn.description AS subtitle,
--     NULL::text[] AS grades,
--         CASE
--             WHEN pn.is_template THEN 'modele'::text
--             ELSE NULL::text
--         END AS status,
--     pn.is_public,
--     pn.author_id AS owner_id,
--     NULL::text AS slug,
--     pn.updated_at
--    FROM public.python_notebooks pn
-- UNION ALL
--  SELECT 'construction'::text AS kind,
--     cn.id,
--     COALESCE(NULLIF(btrim(cn.title), ''::text), '(sans titre)'::text) AS title,
--     NULLIF(concat_ws(' · '::text, cn.description, cn.format), ''::text) AS subtitle,
--     NULL::text[] AS grades,
--     NULL::text AS status,
--     cn.is_public,
--     NULL::uuid AS owner_id,
--     NULL::text AS slug,
--     cn.updated_at
--    FROM public.constructions cn
-- UNION ALL
--  SELECT 'document'::text AS kind,
--     d.id,
--     COALESCE(NULLIF(btrim(d.title), ''::text), '(sans titre)'::text) AS title,
--     NULLIF(array_to_string(d.topics, ' · '::text), ''::text) AS subtitle,
--     d.grades,
--     NULL::text AS status,
--     false AS is_public,
--     d.teacher_id AS owner_id,
--     NULL::text AS slug,
--     d.updated_at
--    FROM public.rag_documents d;
-- ============================================================================

create or replace view public.resources with (security_invoker = true) as
 SELECT 'exercise'::text AS kind,
    e.id,
    COALESCE(NULLIF(btrim(e.title), ''::text), e.slug, '(sans titre)'::text) AS title,
    e.topic AS subtitle,
    e.grades,
    NULL::text AS status,
    e.is_public,
    e.created_by AS owner_id,
    e.slug,
    e.updated_at
   FROM public.exercises e
UNION ALL
 SELECT 'worksheet'::text AS kind,
    w.id,
    COALESCE(NULLIF(btrim(w.title), ''::text), '(sans titre)'::text) AS title,
    w.description AS subtitle,
    w.grades,
    w.status,
    false AS is_public,
    w.created_by AS owner_id,
    NULL::text AS slug,
    w.updated_at
   FROM public.worksheets w
UNION ALL
 SELECT 'question'::text AS kind,
    q.id,
    COALESCE(NULLIF(btrim(q.title), ''::text), '(sans titre)'::text) AS title,
    NULLIF(concat_ws(' · '::text, g.name, p.name, n.name), ''::text) AS subtitle,
    q.grades,
    q.status,
    false AS is_public,
    q.created_by AS owner_id,
    NULL::text AS slug,
    COALESCE(q.updated_at, q.created_at) AS updated_at
   FROM public.question_templates q
     LEFT JOIN public.classification_nodes n ON n.id = q.classification_node_id
     LEFT JOIN public.classification_nodes p ON p.id = n.parent_id
     LEFT JOIN public.classification_nodes g ON g.id = p.parent_id
UNION ALL
 SELECT 'assessment'::text AS kind,
    ev.id,
    COALESCE(NULLIF(btrim(s.title), ''::text), '(sans titre)'::text) AS title,
    s.description AS subtitle,
    ARRAY[s.grade] AS grades,
    ev.status,
    false AS is_public,
    ev.created_by AS owner_id,
    NULL::text AS slug,
    GREATEST(ev.updated_at, s.updated_at) AS updated_at
   FROM public.evaluations ev
     JOIN public.series s ON s.id = ev.series_id
UNION ALL
 SELECT 'chapter'::text AS kind,
    c.id,
    COALESCE(NULLIF(btrim(c.title), ''::text), '(sans titre)'::text) AS title,
    c.description AS subtitle,
    NULL::text[] AS grades,
        CASE
            WHEN c.is_visible THEN 'visible'::text
            ELSE 'masque'::text
        END AS status,
    false AS is_public,
    NULL::uuid AS owner_id,
    NULL::text AS slug,
    c.updated_at
   FROM public.class_chapters c
UNION ALL
 SELECT 'python_exercise'::text AS kind,
    px.id,
    COALESCE(NULLIF(btrim(px.title), ''::text), '(sans titre)'::text) AS title,
    NULLIF(concat_ws(' · '::text, px.level, px.source), ''::text) AS subtitle,
    NULL::text[] AS grades,
    NULL::text AS status,
    px.is_public,
    px.author_id AS owner_id,
    NULL::text AS slug,
    px.updated_at
   FROM public.python_exercises px
UNION ALL
 SELECT 'python_notebook'::text AS kind,
    pn.id,
    COALESCE(NULLIF(btrim(pn.title), ''::text), '(sans titre)'::text) AS title,
    pn.description AS subtitle,
    NULL::text[] AS grades,
        CASE
            WHEN pn.is_template THEN 'modele'::text
            ELSE NULL::text
        END AS status,
    pn.is_public,
    pn.author_id AS owner_id,
    NULL::text AS slug,
    pn.updated_at
   FROM public.python_notebooks pn
UNION ALL
 SELECT 'construction'::text AS kind,
    cn.id,
    COALESCE(NULLIF(btrim(cn.title), ''::text), '(sans titre)'::text) AS title,
    NULLIF(concat_ws(' · '::text, cn.description, cn.format), ''::text) AS subtitle,
    NULL::text[] AS grades,
    NULL::text AS status,
    cn.is_public,
    NULL::uuid AS owner_id,
    NULL::text AS slug,
    cn.updated_at
   FROM public.constructions cn
UNION ALL
 SELECT 'document'::text AS kind,
    d.id,
    COALESCE(NULLIF(btrim(d.title), ''::text), '(sans titre)'::text) AS title,
    NULLIF(array_to_string(d.topics, ' · '::text), ''::text) AS subtitle,
    d.grades,
    NULL::text AS status,
    false AS is_public,
    d.teacher_id AS owner_id,
    NULL::text AS slug,
    d.updated_at
   FROM public.rag_documents d
UNION ALL
 SELECT 'series'::text AS kind,
    s.id,
    COALESCE(NULLIF(btrim(s.title), ''::text), '(sans titre)'::text) AS title,
    s.description AS subtitle,
    ARRAY[s.grade] AS grades,
    NULL::text AS status,
    false AS is_public,
    s.created_by AS owner_id,
    NULL::text AS slug,
    s.updated_at
   FROM public.series s;

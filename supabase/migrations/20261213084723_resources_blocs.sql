-- ============================================================================
-- Les exercices BLOCS entrent dans le catalogue `resources` (sélecteur `[[` du cahier)
-- ============================================================================
-- Chantier mon-travail, PR 4 (docs/wip/mon-travail-progress.md, ADR 0053) : une
-- ligne du cahier de texte peut citer un exercice Blocs (`[[blockly_exercise:…]]`,
-- préfixe `blocs:`) ; il arrive alors dans « Mon travail » avec l'échéance de la ligne.
--
-- Une branche AJOUTÉE en fin de vue, `kind = 'blockly_exercise'`, qui lit
-- `blockly_exercises` :
--   id = id · title = titre · subtitle = niveau (`ecole`, `college`, `lycee`)
--   grades = NULL · status = 'archive' si archivé, sinon NULL · is_public
--   owner_id = author_id · slug = NULL · updated_at
-- Les dix autres branches, la liste des colonnes, leurs types et leur ordre sont
-- repris À L'IDENTIQUE de 20261208180909.
--
-- ── QUESTION D'ACCÈS (tranchée par David, 2026-12-13) : AUCUN accès nouveau ──
-- La vue reste `security_invoker = true` : la RLS de `blockly_exercises`
-- s'applique à l'appelant, ligne par ligne, comme s'il lisait la table.
--   · prof : les siens et les publics (ce que `GET /api/blockly-exercises` lui
--     montre déjà) ;
--   · élève : les publics et ceux qu'on lui a donnés (`select_assigned`) ;
--   · admin : les publics (aucune policy admin sur la table, inchangé) ;
--   · anon : rien (aucun droit sur la vue, inchangé).
-- Jamais la solution ni les cas cachés (`blockly_exercise_solutions`, non lue).
-- `search_resources` (seule fonction qui lit la vue) est SECURITY INVOKER ; son
-- plafond `p_kinds` (12) couvre les onze types du catalogue. Droits de la vue
-- inchangés.
--
-- ── ADDITIVE ────────────────────────────────────────────────────────────────
-- Une branche de plus dans une vue ; aucune table, aucune donnée.
--
-- ── ROLLBACK ────────────────────────────────────────────────────────────────
-- Rejouer le `create or replace view` de 20261208180909_resources_series.sql
-- (la vue sans la branche `blockly_exercise`). Les références déjà écrites dans
-- le cahier restent lisibles (elles vivent dans le texte), seule la recherche
-- ne les propose plus.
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
   FROM public.series s
UNION ALL
 SELECT 'blockly_exercise'::text AS kind,
    bx.id,
    COALESCE(NULLIF(btrim(bx.title), ''::text), '(sans titre)'::text) AS title,
    bx.level AS subtitle,
    NULL::text[] AS grades,
        CASE
            WHEN bx.archived_at IS NOT NULL THEN 'archive'::text
            ELSE NULL::text
        END AS status,
    bx.is_public,
    bx.author_id AS owner_id,
    NULL::text AS slug,
    bx.updated_at
   FROM public.blockly_exercises bx;

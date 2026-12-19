# Lot `rls-lecture` : journal

## Reprendre ici

- **État** : phase 0 posée à David (2026-12-19), rien codé. Écarts T45, L205 (même policy) et L204.
- **Prochaine action** : réponse de David aux deux questions d'accès (§ Phase 0), puis tests
  d'intégration rouges, migration, `code-reviewer` + `security-auditor`.
- **En attente de David** : Q1 (liens modèle ↔ point des brouillons), Q2 (droits de `school_holidays`).
- **Pièges** : MCP Supabase prod refusé (jeton absent) : mesures sur les données réelles à faire.
  `student-progression.ts` : `trainable` lit `question_template_points` sans filtre de statut.
- **Worktree** : `../ubumaths-wt-ecarts-rls-lecture`, branche `fix/ecarts-rls-lecture`.

## Constat (vérifié dans les migrations, 2026-12-19)

### T45 et L205 : `question_template_points`

- Policy `question_template_points_read_authenticated` : `for select to authenticated using (true)`
  (baseline, renommée par `20260829100000`). Tout compte connecté lit tous les liens.
- `question_templates` : l'élève ne lit que `status = 'published'` (« Students can view published
  templates ») ; le prof et l'admin lisent tout. anon : modèles publiés et leurs liens
  (`20261118204254`).
- Lectures côté élève : `student-today.ts` (déjà `!inner` + publié), `buddy-themes.ts`,
  `srs/curriculum-point-badge.ts`, `progression/student-progression.ts` (`trainable` : un point
  dont les modèles sont tous en brouillon s'affiche « à s'entraîner » chez l'élève),
  `skill-attempts/record-attempt.ts` (embarqué sous le modèle, déjà filtré par sa RLS).

### L204 : `school_holidays`

- Baseline : `GRANT ALL` à anon et authenticated (TRUNCATE, REFERENCES, TRIGGER compris).
- Policies : « Admins can create / manage school holidays » en `{public}` ; « Teachers can read »
  et « Students can read their school holidays » en `to authenticated`.
- Code : lectures serveur (prof, élève), écritures par l'admin depuis
  `dashboard/admin/schools/[schoolId]/organisation/+page.server.ts`, client de l'utilisateur.
  Aucune lecture anonyme.

## Phase 0

Questions posées à David le 2026-12-19 : voir le message de la session (Q1, Q2).

# Lot `rls-lecture` : journal

## Reprendre ici

- **État** : phase 0 validée (2026-12-19) ; migration, tests et revues faits. Une seule PR.
- **Prochaine action** : PR, `pr:merger`, puis
  `db:migrate` (additive : accès retiré, aucune donnée), barrer T45, L205, L204.
- **En attente de David** : rien.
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

Questions posées à David le 2026-12-19, **validées par lui le jour même** (« je valide tes
propositions ») :

- **Q1** (T45, L205) : l'élève ne lit plus que les liens modèle ↔ point des modèles publiés ; le prof
  et l'admin lisent tout. Effet visible accepté : un point dont tous les modèles sont en brouillon
  ne s'affiche plus « à s'entraîner » chez l'élève.
- **Q2** (L204) : anon perd tous ses droits sur `school_holidays` ; les deux policies de l'admin
  passent `to authenticated` ; authenticated garde ses droits (l'admin écrit par le client de
  l'utilisateur).

## PR 1

- Tests `tests/integration/rls-lecture-ecarts.test.ts` : 4 rouges sans la migration (élève lit le
  lien du brouillon ×2, droits anon, rôles des policies), 7 verts de non-régression ; 11 verts
  avec `20261219060937_rls_lecture_liens_brouillons_et_vacances.sql`.
- 44 fichiers d'intégration voisins verts (1188 tests).
- `db:types` : aucun changement (policies seulement).
- Docs : `mathoux.md`, `base-de-donnees.md`, `srs.md`.
- Revues : `security-auditor` sans bloquant ; rollback corrigé (TRUNCATE retiré à anon depuis
  `20260910160000`), tests d'écriture élève et prof et test par embed ajoutés ; hors lot au
  registre : **T48** (`curriculum_point_reference_counts` appelable par un élève), **L221**
  (`/api/skill-attempts` sur un brouillon). `code-reviewer` : badge de la Chatterie différent entre
  vue élève et vue prof après un modèle repassé en brouillon. Tranché par David (« je te suis ») :
  `computeStudentPointBadges` ne compte que les modèles publiés ; test rouge puis vert dans
  `badges-en-une-demande.test.ts`.
- 45 fichiers d'intégration voisins verts (1202 tests), `check:incremental` 0 erreur.

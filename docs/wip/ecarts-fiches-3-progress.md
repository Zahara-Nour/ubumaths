# Lot d'écarts `fiches-3`

## Reprendre ici

_Mis à jour le 2026-12-18, à l'ouverture._

- **État** : les 10 écarts sont vérifiés dans le code et tous encore vrais (détail ci-dessous). V256 est rangé avec le tuteur suspendu, sans code. Phase 0 posée à David pour V255, V273, M68 et L208.
- **Prochaine action** : PR 1 sans question (C46, C48, L157, L158, L160) ; puis V255 et V273 une fois la phase 0 tranchée.
- **En attente de David** : la phase 0 (V255, V273), la question d'accès de M68 et le choix pour L208.
- **Pièges** : M68 est une migration (policies de `worksheet_exercises` et `worksheet_sections`) : question d'accès en miroir tranchée par David avant le SQL. L208 touche 36 scripts.
- **Worktree** : `../ubumaths-wt-ecarts-fiches-3`, branche `fix/ecarts-fiches-3`.

## Journal

### 2026-12-18 : vérification des écarts

- **C46** : vrai. `sections/[sectionId]/+server.ts` (l. 221) cite `idx_worksheet_exercises_unique_position`, remplacé par `worksheet_exercises_unique_position_in_version` (par version, 20261203192014) ; `pdf-generator.ts` (l. 109) donne `PRIORITY.HIGH` en exemple (n'existe pas : BATCH, NORMAL, PREVIEW, URGENT).
- **C48** : vrai. La doc de `textSize` annonce le passage à une colonne, refusé par David (`text-size.ts`, 2026-10-16) ; le test d'intégration dit « 8 styles » ; l'exemple de `student-worksheet-typst.ts` montre `getTypstService().compile`.
- **L157** : vrai. `releaseCorrections` : `update` sans `.select()`.
- **L158** : vrai. Lecture des membres d'une classe en échec : `continue`.
- **L160** : vrai. `format` vaut `'pdf'` par défaut avant Zod, alors que l'enum n'accepte que `typst` et `json` (son propre défaut est `typst`).
- **V255** : vrai. `worksheet-generator.ts` (l. 494) passe la consigne par `escapeTypst` (crochets non échappés).
- **V256** : vrai, mais la route `api/tutor/conversations` est celle du tuteur IA, suspendu (D21) : ses écarts sont tous dans « Suspendus ou reportés ». V256 y est rangé, sans code.
- **V273** : vrai. `typstError` rempli à l'échec de compilation (l. 410) n'est affiché que si `!typst` (l. 794) ; textes sans accents dans `PdfPreview.svelte` et `WorksheetHeader.svelte:106`.
- **M68** : vrai. La policy `Users can view worksheets` (20260618093000:208) ne montre au prof que ses fiches : la branche « fiche publiée, même établissement » des policies de `worksheet_exercises` et `worksheet_sections` ne peut jamais servir.
- **L208** : vrai. 36 scripts de `scripts/` insèrent dans `worksheet_exercises` sans `worksheet_version_id`. La skill `fiches-exercices` dit déjà de ne pas les recopier.

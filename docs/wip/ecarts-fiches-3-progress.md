# Lot d'écarts `fiches-3`

## Reprendre ici

_Mis à jour le 2026-12-18, PR 2 prête (revues en cours)._

- **État** : PR 1 #4226 (L157, L158, L160, C46, C48) ouverte, `pr:merger` en route. PR 2 sur `fix/ecarts-fiches-3-suite` (worktree `../ubumaths-wt-ecarts-fiches-3-suite`, branchée sur la PR 1) : V255, V273, M68 commités. V256 → « Suspendus » (tuteur, D21). L208 faux, clos sans code.
- **Prochaine action** : PR 1 mergée → rebaser la PR 2 sur `main`, l'ouvrir, `pnpm check:migrations --pr <n>`, `pr:merger`.
- **En attente de David** : `db:migrate` de M68 après le merge : la preuve rouge du test est le rollback (la branche morte ne peut pas rendre un accès rouge), condition (2) non remplie à la lettre → lui demander.
- **Pièges** : un seul compte prof en base (invariant mono-professeur) : aucun décor « collègue prof » possible. Au rangement de clôture (main) : V256 dans « Suspendus », L208 clos au registre.
- **Worktree** : `../ubumaths-wt-ecarts-fiches-3-suite`, branche `fix/ecarts-fiches-3-suite`.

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

### 2026-12-18 : PR 1 (L157, L158, L160, C46, C48)

- **L157** : `releaseCorrections` relit la ligne (`.select('id')`) ; zéro ligne = échec « Erreur lors de la publication des corrections ». Tests : 2 rouges avant, verts.
- **L158** : membres d'une classe illisibles → 500 « Impossible de charger les élèves des classes ». Test neuf `students/__tests__/membres-illisibles.test.ts` (rouge avant) + témoin.
- **L160** : `format` absent → défaut du schéma (`typst`). Test dans `correction/__tests__/copie.test.ts` (400 avant).
- **C46, C48** : commentaires remis d'accord avec le code (index par version, `PRIORITY.NORMAL`, taille du texte sans passage à une colonne, « les styles » sans nombre, exemple par `generateAndDownloadPdf`).
- `check:incremental` 0 erreur, `types:cliquet` tenu. Revue `code-reviewer` + `security-auditor` (API, données d'élèves).

### 2026-12-18 : phase 0 posée à David

1. **V255** : consigne d'affectation « Exercices 1 à 3 [calculatrice autorisée] » → le PDF ne se compile plus. Proposé : les crochets s'impriment tels quels (`escapeTypstBrackets`, comme le titre).
2. **V273** : compilation du PDF en échec → seulement un toast « Erreur lors de la generation du PDF ». Proposé : un encadré rouge dans la carte « Génération PDF » avec le message de l'erreur et « Réessayer », comme l'encadré d'échec du chargement ; accents remis sur les textes relevés.
3. **M68** (question d'accès en miroir) : « qui ne pourra plus lire ce qu'il lisait ? » → personne : un prof ne voit déjà pas la fiche d'un collègue (`Users can view worksheets`), donc ni ses exercices ni ses sections. Proposé : migration qui réécrit les deux policies sans la branche « même établissement ».
4. **L208** : 36 vieux scripts de création de fiches ne marchent plus s'ils sont relancés. (a) les corriger tous ; (b) une ligne en tête de chacun, « ne se relance plus, modèle : `scripts/create-evaluation-suites-1spe.ts` », et clore. Recommandé : (b).

### 2026-12-18 : phase 0 tranchée, PR 2

David : « oui » aux quatre recommandations (V255 crochets tels quels ; V273 encadré + « Réessayer » + accents ; M68 retrait, personne ne perd d'accès ; L208 (b)).

- **V255** : `escapeTypstBrackets` pour la consigne d'affectation. Le gabarit « Fiche élève » ne pose pas `{{instructions}}` (consigne rendue par `renderDocumentPreamble`, déjà échappée par L140) : seuls Standard et Contrôle étaient touchés. Test sur ces deux styles (rouge avant).
- **V273** : état `compileError` (remis à zéro à chaque génération), encadré `role="alert"` dans l'onglet Aperçu, « Réessayer » → `generatePreview`. Accents remis sur tous les textes visibles de `PdfPreview.svelte` et sur deux toasts de `WorksheetHeader.svelte`. Tests client (`PdfPreview-echec-compilation`, rouge avant) ; tests client et e2e qui cherchaient « Telecharger », « Apercu », « Generer pour tous les eleves », « Aucun eleve disponible » mis d'accord ; « Télécharger » cherché exactement (sinon « Tout télécharger (.zip) » répond aussi).
- **M68** : migration `20261218061845_fiche_policies_sans_collegue` (policies réécrites sans la branche, rollback commenté). Test `fiche-policies-sans-collegue.test.ts` : la branche absente, l'auteur lit toujours, rollback éprouvé (il remet la branche : c'est la preuve rouge). Un cas « collègue » est impossible à créer : la base refuse un second compte prof. Tests d'intégration voisins (versions de fiche, anon) : 593 verts.
- **L208 : faux, clos sans code.** Le déclencheur `worksheet_line_default_version` (20261203192014) remplit encore `worksheet_version_id` (version de la section, sinon la dernière) et `line_id` (l'id) ; le service n'est pas gardé par VF012. Vérifié par l'insert du test de M68 et par `versions-fiche-socle.test.ts` (point 2). Les lignes d'avertissement de (b) n'ont donc pas lieu d'être. `scripts/evaluations/creer.ts` (`pnpm evaluation:creer`) marche donc aussi.

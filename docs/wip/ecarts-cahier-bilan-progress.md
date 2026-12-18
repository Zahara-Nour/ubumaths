---
title: Écarts, lot cahier-bilan (V277, V278, L183, D52) — journal
date: 2026-12-18
status: en cours
---

## Reprendre ici

_Mis à jour le 2026-12-18, ouverture._

- **État** : les quatre écarts traités sur la branche (tests rouges puis verts, vus à l'écran) ; revue `code-reviewer` (Sonnet) faite, ses 3 défauts de coupe corrigés · **Prochaine action** : PR, `pnpm pr:merger`, barrer V277 V278 L183 D52 au registre · **En attente de David** : rien · **Pièges** : la pastille est en `inline-flex` (texte dans un seul `<span>` intérieur, sinon les espaces autour des formules tombent) ; `markdownToTipTap` ne lit les pastilles qu'avec `curriculumPoints: true` · **Worktree / branche** : `../ubumaths-wt-ecarts-cahier-bilan`, `fix/ecarts-cahier-bilan`

---

## Phase 0 (David, 2026-12-18)

- **D52** : la pastille garde le **début et la fin** de l'intitulé (« Succession de deux épreuv… par un arbre »), même longueur qu'aujourd'hui.
- **V277, pastilles** : les **formules rendues** (MathLive) ; la coupe compte les caractères visibles et ne coupe jamais au milieu d'une formule.
- **V277, bilan** : le point s'affiche avec ses formules, pas « Notations : , , , ».
- **V278** : une référence au libellé en partie en gras (« **Ex** 3 ») donne sa pastille automatique, comme sans gras.
- **L183** (latent, comportement écrit au registre) : une fiche citée illisible est ignorée seule ; le reste du bilan se calcule.

## L183

`coverageOfTexts` (`curriculum-coverage.ts`) attrape l'échec de `resolveExercisesAtDisplayNumbers` pour une fiche citée : journalisé, la fiche n'apporte aucun point et ne compte pas en numéros introuvables. Test : `curriculum-coverage-references.test.ts` (rouge sans le correctif : « Déclinaison principale … illisible »).

## D52 et V277 (pastilles)

`pointLabelParts` (`point-catalog.ts`) : morceaux texte / formule ; au-delà de 40 caractères visibles, début + « … » + fin (15 caractères, à partir d'un mot entier) ; formule jamais coupée. `point-label-dom.ts` rend les formules par `convertLatexToMarkup` après `isSafeLatex`. Vu à l'écran (Chrome, séance fictive locale retirée ensuite) : « Notations : u(n), uₙ, (u(n)), (uₙ) », « Succession de deux épreuve… par un arbre » / « … par un tableau ». Pastille automatique : pas d'exercice tagué en 1re spé dans la base locale ; même fonction de dessin, tests dans Chromium.

## V277 (bilan)

Pas reproduit : le bilan rend les formules en Chrome et en WebKit (iPhone), test `ProgrammePointLabel.svelte.test.ts` vert sans correctif. « Notations : , , , » venait sans doute d'une lecture du texte de la page (les formules MathLive n'y ont pas de texte), pas de l'écran. Rien codé ; le test reste comme garde.

## V278

`referencePositions` lit le texte du paragraphe entier (`textBetween`, un caractère par feuille). Le cas réel est le gras posé dans l'éditeur (à l'import, `**Ex**` reste du texte dans la référence). Test rouge sans le correctif.

## Revue (code-reviewer, Sonnet)

Aucun bloquant ; `innerHTML` et positions de V278 jugés sûrs. Corrigés : première formule trop longue perdue (gardée entière, quitte à dépasser), `$` entourés d'espaces lus comme formule, mot sauté quand la coupe tombe pile avant lui. Gardé : le `catch` de L183 avale aussi une vraie panne de lecture (journalisée) ; c'est le comportement demandé par le registre.

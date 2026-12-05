---
title: Lot d'écarts mathast-accolades (E100, V209) — journal
date: 2026-12-05
status: E100 corrigé, revue appliquée, PR ouverte
---

## Reprendre ici

_Mis à jour le 2026-12-05, revue appliquée, PR ouverte._

- **État** : phase 0 validée par David (« je te suis », Q1 et Q2). E100 corrigé
  (`BRACE_AFTER_OPERAND` dans `cli/core/input-detector.ts`, test
  `cli/__tests__/input-detector-accolades.test.ts`, preuve retirée de `tests/ecarts/`) ; #1333 vert
  à l'écran (`test:verifs`, ordi-chrome). V209 : à clore au registre, non visible, sans code.
- **Prochaine action** : revue Opus appliquée (regard arrière `\s*`, test des valeurs) → merge de la PR → registre (E100 barré avec la PR, V209 clos) →
  « fait » dans `ecarts-lots.md` → journal archivé.
- **En attente de David** : rien.
- **Pièges en cours** : la virgule décimale LaTeX `0{,}5` est exclue de la règle (rouge sans).
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-accolades`, `fix/ecarts-mathast-accolades`.

## Constats (2026-12-05)

### E100

- La vue Graphe écrit `.integrate 3{x^2}/(x^3-2) de -5 à 5` (`toCustom` de 3 × x²/(x³ − 2)).
- `detectInputFormat` la classe **LaTeX** (aucune marque, repli à 0,5) ; le parseur LaTeX refuse
  un nombre collé à `{` (« « { » inattendu ici »). Le parseur maison la lit.
- `{x^2}/(x^3-2)` et `3*{x^2}/(x^3-2)` passent déjà (le LaTeX lit une accolade en tête ou après
  `*`). `3{x^12}/(x-2)`, `-3{x^2}/(x^3-2)`, `x^2+3{x^2}/(x-1)` : même refus.
- `3{x^{-1}}/(x-2)` : la marque LaTeX `^{` l'emporte, même refus.
- Un élève qui tape `2{x+1}/3` a le même refus aujourd'hui.

### V209

- `.tangente sqrt(x-3) en 3.0000001` → texte `y = 500sqrt(10)x-{29999999sqrt(10)}/20000`, mais la
  réponse porte aussi son arbre (`answer`).
- Atelier : montre le LaTeX ; « Copier » part du LaTeX (`answerToCopy`), l'export Ubumark aussi
  (`history-export.ts`). Calculatrice : une commande avec `answer` est composée depuis l'arbre
  (`calculator/calculs.ts`). Grapheur : lit les points rangés, pas le texte.
- Seul lieu trouvé où le texte brut passe : l'annonce au lecteur d'écran d'une ligne écrite par un
  outil de la figure (`AtelierContainer.svelte`, `writeFromFigure`), qui n'écrit pas de tangente.

## Phase 0 (posée le 2026-12-05)

- **Q1 (E100)** : proposition — une saisie où un nombre, une lettre ou `)` est collé à `{`
  (`3{x^2}/(x^3-2)`, `2{x+1}/3`) est lue en notation maison, même si elle porte aussi `^{`. Le
  LaTeX la refusait de toute façon ; `\frac{1}{2}`, `\sqrt{x}`, `e^{x}` ne changent pas. Exemple :
  l'aire sous 3x²/(x³ − 2) entre −5 et 5 dit « … singularité en x ≈ 1,26 » ; `2{x+1}/3` donne
  2(x+1)/3 au lieu d'une erreur.
- **Q2 (V209)** : aucun élève ne voit ce texte (lieux ci-dessus) → le clore au registre comme non
  visible, sans code ?

**Réponse de David (2026-12-05)** : « je te suis » — Q1 et Q2 acceptées.

## Correction (2026-12-05)

- Règle `BRACE_AFTER_OPERAND` : `(?<!\\[a-zA-Z]*)[\p{L}\p{N})]\{(?!,\})`, testée avant les marques
  LaTeX. Premier essai sans `(?!,\})` : `virgule-decimale.test.ts` rouge (`0{,}5x+3=1`).
- Suites `mathAST/cli`, `atelier`, `grapheur`, `calculator` : 12 209 verts. Preuves de
  `tests/ecarts/mathast.test.ts` : 24 rouges au lieu de 25 (E100 retiré), aucune autre ne change.
- Doc : `docs/systeme/mathast/README.md`, paragraphe du portier.

## Revue Opus (2026-12-05) — appliquée

- **Important** : `\frac 1{2}`, `\dfrac 1{x}` (espace après la commande) partent au parseur maison
  et cassent. Regard arrière → `(?<!\\[a-zA-Z]+\s*)` ; ajouter `\frac 1{2}` aux cas « reste du
  LaTeX ».
- **Mineur** : le test des cas maison vérifie seulement « sans erreur » ; asserter aussi la lecture
  (3x²/(x³ − 2) en x = 2 vaut 2, ou `toCustom` du lu).
- Appliqué : `(?<!\\[a-zA-Z]*\s*)` (`\frac 1{2}` rouge avec l'ancien motif, vert avec le neuf) ;
  les cas maison comparent leur valeur en x = 3 à la lecture attendue.
- Au merge : barrer E100 au registre (sa preuve `tests/ecarts/… › E100` n'existe plus).

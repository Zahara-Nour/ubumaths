---
title: Lot d'écarts mathast-accolades (E100, V209) — journal
date: 2026-12-05
status: phase 0 posée, en attente de David
---

## Reprendre ici

_Mis à jour le 2026-12-05, avant la première PR._

- **État** : causes trouvées pour E100 et V209, phase 0 posée à David (ci-dessous) ; rien de codé.
- **Prochaine action** : selon la réponse, test rouge E100 (déjà dans `tests/ecarts/mathast.test.ts`)
  → correctif dans `src/lib/mathAST/cli/core/input-detector.ts` → test ordinaire à côté.
- **En attente de David** : Q1 (E100) et Q2 (V209).
- **Pièges en cours** : `3{x^{-1}}/(x-2)` porte `^{`, marque du LaTeX qui l'emporte aujourd'hui ;
  la nouvelle règle doit passer AVANT les marques LaTeX, comme `sin(`.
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

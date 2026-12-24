---
title: Écarts, lot typst-formules (V364, V365)
date: 2026-12-24
status: phase 0 posée, attend la réponse de David
---

# Lot `typst-formules` : formules cassées au PDF

## Reprendre ici

_Mis à jour le 2026-12-24, avant toute PR._

- **État** : V364 et V365 reproduits avec le compilateur de prod, causes trouvées, rien codé.
- **Prochaine action** : après la réponse de David, tests rouges, puis correctif dans
  `src/lib/ubumark/generators/typst-generator.ts` (voir « Causes »).
- **En attente de David** : validation de la phase 0 ci-dessous.
- **Pièges** : témoin = `scripts/fiches/compile-prod.mjs`, pas le Typst local ; mesurer l'effet sur
  les exercices réels par `scripts/fiches/empreinte-typst.ts` avant et après.
- **Worktree / branche** : `../ubumaths-wt-ecarts-typst-formules`, `fix/ecarts-typst-formules`.

## Phase 0 : comportements attendus (posée le 2026-12-24)

- **Nominal, V364** : `1\times2\times\cdots\times n` s'imprime « 1 × 2 × ⋯ × n », avec ou sans espace
  dans la source. Même règle pour `\vdots` et `\ddots` (mêmes lignes de code).
- **Nominal, V365** : un système de deux lignes qui contiennent des crochets s'imprime sur deux lignes.
- **Limite** : l'intervalle `[0;1]` garde son point-virgule, y compris dans une ligne d'un système.
- **Inchangé** : tout le reste des formules des fiches.

## Causes

- V364 : `\cdots`, `\vdots`, `\ddots` remplacés par un `replace` nu, sans l'espace que
  `replaceLatexCmd` met devant un nom collé : `\times\cdots` → `\timesdots.c`.
- V365 : les lignes de `mat(…)` sont jointes par `;` ; la règle des intervalles (crochet, `;`,
  crochet) prend ce `;` entre le `]` d'une ligne et le `[` de la suivante. Remède : un marqueur de
  fin de ligne, rendu `;` tout à la fin.

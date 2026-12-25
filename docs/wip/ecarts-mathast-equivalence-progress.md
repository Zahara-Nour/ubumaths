---
title: Lot d'écarts mathast-equivalence
date: 2026-12-25
status: en cours
---

# Lot d'écarts `mathast-equivalence`

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : V281, V199, L168 vérifiés, tous les trois encore vrais. Aucun code écrit.
- **Prochaine action** : après la réponse de David à la phase 0, tests rouges puis V281 en premier.
- **En attente de David** : la question de phase 0 (section « Phase 0 »), sans réponse à ce jour.
- **Pièges** : le parseur LaTeX à importer dans un test est `parsePratt` (`parser/latex/parser-pratt`).
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-equivalence` · `fix/ecarts-mathast-equivalence`.

## Constats (sonde du 2026-12-25, `areEquivalent` et juge des questions)

- **V281** : `q^{k-1} − q^k` pour `q^{k-1}(1 − q)` → `incorrect`. Même cause : `q·q^{k-1} ≢ q^k`,
  `q^k/q ≢ q^{k-1}`, `q^{n+1}/q^n ≢ q`, `x^{n+1} − x^n ≢ x^n(x − 1)`,
  `(1−p)^{k-1} − (1−p)^k ≢ p(1−p)^{k-1}`. Avec une base numérique (`2^{k-1} − 2^k`), c'est juste.
- **V199** : `∛(1/2) ≢ 1/∛2`, `∛(1/2) ≢ 2^(−1/3)`, `1/∛2 ≢ ∛4/2`, `(1/2)^(4/3) ≢ 2^(−4/3)`,
  `5^(−1/3) ≢ ∛25/5`, `∜(1/5) ≢ 1/∜5` ; juste pour la racine carrée. Jugé `incorrect` pour une case.
- **L168** : `2^{3!} ≢ 64`. Même cause que `2^{2+1} ≢ 8` et `2^{\binom{4}{2}} ≢ 64` : un exposant
  numérique qui reste à calculer n'est pas calculé. `2^6` pour 64 est `bad_form`.

## Phase 0

Proposé à David : ces écritures deviennent « bonne valeur, pas la forme demandée » (`bad_form`,
0 point) là où une forme est exigée, comme `x² − x` pour `x(x − 1)`, et justes là où aucune forme
n'est exigée. Restent faux : `q^k(1 − q)`, et `x^a·x^b` pour `x^{a+b}` (ADR 0012, inchangé).

## Piste technique

- V281 : `a^{u+k} = a^u·a^k` pour k entier, vraie pour toute base là où les deux membres existent ;
  déjà appliquée aux bases rationnelles négatives (`mergeNegativeBasePowers`,
  `src/lib/mathAST/normal/normalize.ts`). À étendre aux bases variables, chemin de l'équivalence seul.
- V199 : une racine n-ième (n ≥ 3) au dénominateur n'est pas rationalisée dans la forme normale.

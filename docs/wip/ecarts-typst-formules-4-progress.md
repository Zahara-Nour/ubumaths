---
title: Écarts, lot typst-formules-4 (V412, V414)
date: 2026-12-26
status: corrigé, PR à merger
---

# Lot `typst-formules-4` : deux formules fausses au PDF

## Reprendre ici

_Mis à jour le 2026-12-26._

- **État** : V412 et V414 corrigés, tests et PDF vérifiés ; PR à merger.
- **Prochaine action** : merger, puis clore le lot (registre, `ecarts-lots.md`, archive du journal).
- **En attente de David** : `deploy:prod`, après le merge.
- **Pièges** : aucun.
- **Worktree** : `../ubumaths-wt-ecarts-typst-formules-4`, branche `fix/ecarts-typst-formules-4`.

## Phase 0 : comportements attendus (validée par David le 2026-12-26)

- **V414** : `P\!\left(A\right)` s'imprime P(A), la parenthèse un peu plus près du P, comme à l'écran ; le PDF ne casse plus.
- **V412** : dans `\int_c^d f(x)\,dx`, le d en haut du signe s'imprime en italique, comme à l'écran. Vaut pour tout d écrit sans accolades en exposant ou en indice (`u_d x`). Le d de dx reste droit.

## Constats

- V414 : la conversion écrit `negthin`, inconnu de Typst. Remède essayé avec le compilateur de la production : `#h(-1em/6)`, la valeur de `\!` en LaTeX.
- V412 : la règle « d suivi d'une lettre = différentielle » prend aussi la borne (`integral_c^dif f(x)`). Avec des accolades, `\int_{c}^{d}`, le PDF est déjà juste. Remède : ignorer un d précédé de `^` ou de `_`.
- V412, écran : le balisage de MathLive donne la borne d en italique (la page n'a pas été ouverte).

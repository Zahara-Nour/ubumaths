---
title: Lot d'écarts mathast-divers
date: 2026-12-25
status: en cours — PR 1 (#4640) mergée, V34, V79, V83, V87, V97, L67 codés et relus, PR 2 à ouvrir
---

# Lot `mathast-divers`

## Reprendre ici

_Mis à jour le 2026-12-26._

- **État** : PR 1 = #4640 mergée le 2026-12-25, M39, M80, L15, L25, L66, L72 barrés au registre. V34, V79, V83, V87, V97 et L67 codés sur `fix/ecarts-mathast-visibles` ; revue Opus du 2026-12-26 corrigée (`mathast-divers-revue.test.ts`) ; V78 fermé (voulu). V102 et L68 déjà clos.
- **Prochaine action** : PR 2 (`pnpm pr:merger`) ; après le merge, clore le lot et inscrire au registre : `.développer i(x+iy)` donne `ix − y`, ordre par degré, V34 non suivie (point 6 de la revue).
- **En attente de David** : rien. Tranché le 2026-12-26 : L67, la ligne donne `2/(1/x)`, le bouton `2x` ne change pas ; V97, espace seulement après un exposant d'une lettre suivi d'une lettre (`2^x e^x`, `x^2y` inchangé) ; pas visible dans l'Atelier, dont les deux saisies lisent `2^xe^x`. Tranché le 2026-12-25 : V34, les termes sans i d'abord, avec des lettres aussi ; V78, voulu, rien ne change ; V79, la ligne garde `(√x)⁴`, le bouton donne `x²` pour x ⩾ 0 ; V83, `x(−eˣ)e` → `−x e^{x+1}` ; V87, l'ordre reste, l'étape dit « On range les nombres ».
- **Pièges** : V87, l'ordre `√2 − 1 − √3` suit Q14 (décision du 2026-10-26), seule la phrase de l'étape est fausse ; V78, `x/x` gardé sur la ligne suit S3 (2026-10-23).
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-visibles`, `fix/ecarts-mathast-visibles`.

## Sonde du 2026-12-25 (avant tout code)

| Écart | Saisie                                     | Réponse aujourd'hui                                             |
| ----- | ------------------------------------------ | --------------------------------------------------------------- |
| V34   | `.simplifier x+iy`, `a+ib`                 | `iy + x`, `ib + a`, étape « On range par degré décroissant »    |
| V78   | `.developper x(1/x − 1)`                   | `−x + x/x` ; bouton `−x + 1, pour x ≠ 0`                        |
| V79   | `.developper √x³·√x` (et simplifier)       | `(√x)⁴`                                                         |
| V83   | `.simplifier x(−eˣ)e`                      | `−e x eˣ` ; `x eˣ e` donne pourtant `x e^{x+1}`                 |
| V87   | `.simplifier √2 − √3 − 1`                  | `√2 − 1 − √3`, étape « par puissances décroissantes de x »      |
| V97   | `toCustom` de `(1/2)ˣ eˣ`, `2ˣ eˣ`, `aᵇ c` | `(1/2)^xe^x`, `2^xe^x`, `a^bc` : `parseCustom` refuse les trois |
| L67   | `.simplifier 1/(1/x) + 1/(1/x)`            | inchangé ; bouton `2x, pour x ≠ 0`                              |

## PR 1 : écarts sans décision

- L25 : exposants lus jusqu'à 1000 (16 avant), coefficient de 100 chiffres au plus. La revue avait trouvé un gel sur `((3x)^{1000})^{1000} + x` : corrigé, testé.
- L72 : autant de tours que de fractions, 20 au plus (l'Atelier vérifie le domaine à chaque étape : environ 6 s pour 20 fractions, 2,5 s avant).
- L66 : la revue a comparé 1 034 expressions à `main`, aucun bouton ne perd ses étapes.
- L15 : avertissement en console seulement s'il restait des règles à appliquer.

## PR 2 : bugs visibles

- V34 : `splitByImaginaryUnit` (`tidy/order.ts`), étape propre `tidy-without-i-first`. `ix − 2` devient `−2 + ix` (un témoin le fixait dans l'autre sens). `.developper` garde son ordre.
- V79, V83 : règles rejouées après `tidy` dans `cleanest` (`after-tidy-rules.ts`), base e seulement pour V83 (`2ˣ + 2ˣ` reste `2 × 2ˣ`). V79 : règle `even-power-sqrt` (`pattern/rule-sets/powers.ts`) ; `x√x√x` a aussi son bouton `x²`. `(√x)³` reste tel quel.
- V87 : étape `tidy-sort-numbers` pour une somme sans lettre ; l'explication de `tidy-number-first`, qui parlait d'un produit, est corrigée aussi.

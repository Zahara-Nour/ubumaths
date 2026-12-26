---
title: Lot d'écarts mathast-divers
date: 2026-12-25
status: terminé — #4640 et #4653 mergées, lot clos le 2026-12-26
---

# Lot `mathast-divers`

## Reprendre ici

_Mis à jour le 2026-12-26._

- **État** : lot fini. #4640 (L15, L25, L66, L72, M39, M80) et #4653 (V34, V79, V83, V87, V97, L67) mergées ; V78 voulu ; V102 et L68 déjà clos. Pas encore en prod.
- **Reste** : rien. D64 tranché par David le 2026-12-26 (termes sans i d'abord, #4659) ; V411 au registre pour un prochain lot.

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

---
title: Lot d'écarts mathast-atelier-2
date: 2026-12-26
status: en cours — phase 0 validée, à coder
---

# Lot d'écarts `mathast-atelier-2`

## Reprendre ici

_Mis à jour le 2026-12-26._

- **État** : V325, V328, V397, V398, V399 rejoués, tous vrais ; causes lues ; phase 0 validée par David le 2026-12-26 ; rien de codé.
- **Prochaine action** : preuves rouges dans `tests/ecarts/mathast.test.ts`, puis les cinq corrections, revue `code-reviewer` en opus, PR.
- **En attente de David** : rien.
- **Pièges** : V399 touche aussi `.dériver` (`x ln(x²)` → `2ln(x)+2`), pas seulement `.variations`.
- **Worktree** : `../ubumaths-wt-ecarts-mathast-atelier-2`, branche `fix/ecarts-mathast-atelier-2`.

## Vérification des écarts (2026-12-26, `pnpm math`)

| Écart | Constat rejoué                                                                                                                                    | Cause lue                                                                                                                                                             |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| V325  | Vrai, aussi en 0 : `e^(x+1)`, `√(x+2)`. Avec une lettre (`a e^x`), les coefficients sont déjà exacts.                                             | `taylor/expand.ts` : dérivée évaluée en décimal, fraction devinée, sinon repli décimal ; `symbolicCoefficient` ne sert que s'il y a un paramètre.                     |
| V328  | Vrai. `2d en m` et `d+1 km en m` convertissent déjà ; `v en m/s` donne `emnv/s`.                                                                  | `conduite/line.ts`, `NATURAL_CONVERSION` exige un chiffre à gauche de « en ».                                                                                         |
| V397  | Vrai pour toute valeur absolue irrationnelle en exposant (`e^(\|√2−2\|)`). Hors exposant (`\|1/e−3\|+1`, `cos(…)`, `ln(…)`) la réponse est juste. | `eval/evaluate.ts`, `evaluateRoundingFunctions` : `abs` passe par un rationnel tiré d'un flottant. Piste : `common/constant-sign.ts`.                                 |
| V398  | Vrai, aussi pour `1/(\|x²−4\|−4)`. `ln(\|x²−1\|−1)` et `√(…)` sont justes.                                                                        | Probable : `domain/algebra.ts`, `union` ne garde un point exclu que s'il l'est des deux côtés, même quand l'autre ensemble ne le contient pas. À prouver par le test. |
| V399  | Vrai, et plus large : `.dériver` de `x ln(x²)`, `(x⁴)^x`, `((x−1)²)^x`.                                                                           | Simplification de la dérivée qui écrit ln(x²) = 2 ln(x) ; `.simplifier`, lui, garde `ln(x²)`. Endroit exact à trouver.                                                |

## Phase 0 (validée par David le 2026-12-26)

Réponse de David : **V325, choix A**, toujours la valeur exacte, même longue. Le reste validé tel quel.

1. **V325** : coefficients exacts. `e^x` ordre 3 en 1 → `e + e(x−1) + e/2 (x−1)² + e/6 (x−1)³` ; `ln(x)` en 2 → `ln(2) + 1/2 (x−2) − …`. **Question** : quand l'exact est long (`tan(x)` en 1), exact quand même (A, recommandé) ou décimales (B) ?
2. **V328** : `d en m` → `5 km = 5000 m`, comme `5 km en m`. Lettre qui n'est pas une grandeur (`a = 3`) ou pas définie : un refus qui le dit, jamais un produit de lettres.
3. **V397** : `e^(−|1/e−3|)` → `e^{1/e−3}`.
4. **V398** : `1/(|x²−1|−1)` → ℝ sauf −√2, 0 et √2.
5. **V399** : la dérivée garde `ln(x²)` : `(x²)^x (ln(x²)+2)`, et `ln(x²)+2` pour `x ln(x²)`.

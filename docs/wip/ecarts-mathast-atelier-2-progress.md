---
title: Lot d'écarts mathast-atelier-2
date: 2026-12-26
status: en cours — codé, revue en cours
---

# Lot d'écarts `mathast-atelier-2`

## Reprendre ici

_Mis à jour le 2026-12-26._

- **État** : les cinq écarts corrigés, preuves vertes, vus à l'écran dans l'Atelier ; doc à jour.
- **Prochaine action** : traiter la revue `code-reviewer` (opus), ouvrir la PR, merger, barrer les cinq lignes du registre et le lot.
- **En attente de David** : rien.
- **Pièges** : les preuves se jouent par `ECARTS_PREUVES=1 pnpm exec vitest run --project=ecarts` (pas `test:server`).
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

## Ce qui a été fait (2026-12-26)

- **V325** : `exactCoefficient` (`taylor/expand.ts`) sur la dérivée réduite à chaque ordre. La dérivée brute remplissait la mémoire (`tan(x)` en 1 dès l'ordre 10 environ) : la réduite la remplace au-delà de 2000 nœuds.
- **V328** : `NATURAL_CONVERSION` n'exige plus de chiffre à gauche de « en ».
- **V397** : signe garanti par encadrement (`guaranteedSign`), dans `evaluate` ; `|e^40|` n'est plus un entier arrondi (`normalize`).
- **V398** : `union` garde un point exclu que l'autre ensemble ne contient pas.
- **V399** : `rewriteWithinDomain` (`pedagogical-simplify/within-domain.ts`), pour `.dériver` et `.variations`.

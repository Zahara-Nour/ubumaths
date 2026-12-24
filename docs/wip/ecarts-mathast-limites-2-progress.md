---
title: Écarts — lot mathast-limites-2
date: 2026-12-24
status: en cours
---

# Chantier `ecarts-mathast-limites-2`

## Reprendre ici

_Mis à jour le 2026-12-24, aucune PR encore._

- **État** : V212 et V274 reproduits par `.limite` et `.asymptotes` ; aucun code écrit.
- **Prochaine action** : après la réponse de David, tests rouges puis code (`src/lib/mathAST/limits/`).
- **En attente de David** : validation de la phase 0 ci-dessous.
- **Pièges en cours** : `parseCustom('infinity')` lit un produit de lettres ; sonder par `runInput('.limite … en +inf')`.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-limites-2`, `fix/ecarts-mathast-limites-2`.

## Phase 0 (posée le 2026-12-24)

1. V212, `.limite` donne la valeur exacte au lieu de « Je ne sais pas calculer cette limite » :

   | Expression             | En      | Réponse attendue |
   | ---------------------- | ------- | ---------------- |
   | `arctan(x)`            | +∞ ; −∞ | π/2 ; −π/2       |
   | `1/(1+e^(-x))`         | +∞      | 1                |
   | `abs(x-2)`             | ±∞      | +∞               |
   | `x e^(1/x) - x`        | ±∞      | 1                |
   | `x e^(1/x) - x`        | 0⁺      | +∞               |
   | `ln(1+e^x) - x`        | +∞      | 0                |
   | `(x - ln(x))/x`        | +∞      | 1                |
   | `(2x - 1 + ln(x)/x)/x` | +∞      | 2                |

2. V212, `.asymptotes` écrit l'asymptote exacte : `y = 1` et `x = 0` (à droite) pour
   `x e^(1/x) - x`, `y = 2x - 1` pour `2x - 1 + ln(x)/x`, `y = ±π/2` pour `arctan(x)`.
   `abs(x-2)` garde « Aucune asymptote. », comme `x - 2` et `abs(x)`.
3. V274, `1/(e^(-1/x) sin(1/x))` en 0⁺ : « Pas de limite en 0⁺ : l'expression oscille sans se
   rapprocher d'aucune valeur » (la phrase de `sin(1/x)`), au lieu de +∞.
4. Une expression encore hors de portée garde « Je ne sais pas calculer cette limite. » ;
   jamais de valeur approchée présentée comme exacte.

## Journal

### 2026-12-24 — ouverture

- Lot réservé et worktree créé par `pnpm ecarts lancer`.
- Sonde : les réponses fausses ou manquantes de V212 et V274 sont toutes encore là. `x e^(1/x) - x`
  en 0⁻ (0) et `ln(1+e^x)` en −∞ (0) sont déjà justes.
- Même défaut que V274, vu à la sonde : `1/(e^(-x) sin(x))` en +∞ rend +∞.

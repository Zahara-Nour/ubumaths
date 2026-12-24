---
title: Écarts — lot mathast-limites-2
date: 2026-12-24
status: en cours
---

# Chantier `ecarts-mathast-limites-2`

## Reprendre ici

_Mis à jour le 2026-12-24, PR ouverte._

- **État** : V212 et V274 corrigés, revue Opus passée et ses défauts corrigés.
- **Prochaine action** : après le merge, barrer V212 et V274, clore le lot, archiver ce journal.
- **En attente de David** : rien.
- **Pièges en cours** : `x sin x` et `1/(x sin(1/x))` restent refusés (décision V71).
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

### 2026-12-24 — phase 0 validée (« oui »), correction

- Règles neuves : `tryLateRules` (`limits/evaluate.ts`, stratégie 7.8), `limits/exponential-rewrites.ts`,
  `oscillatingFactorWithoutLimit` (2.4), signe des zéros de flottants (`limits/sign-tracking.ts`).
- V71 : la règle d'oscillation est restreinte aux amplitudes exponentielles, pour ne pas changer
  la décision d'octobre.
- `x e^(1/x) - x` en 0 sans côté rendait +∞ sur `main` : « Pas de limite en 0 » (0 à gauche, +∞ à droite).
- Revue `code-reviewer` (Opus) : quatre bloquants, tous corrigés et mis en tests. Des valeurs justes
  devenues fausses (règles placées trop tôt, signe d'un zéro de flottants), un point fini sans
  comparaison des côtés, une oscillation rendue infinie, un temps de calcul sans borne. Un de ses
  cas était faux : `(e^(1/x)-1)/(x(x-1))` en 0 vaut bien −∞ des deux côtés.
- Contrôle : 1 422 limites tirées au hasard, branche contre `main` et contre un calcul à 60 chiffres.
  Aucune valeur fausse nouvelle ; une réponse juste perdue, sur une expression artificielle
  (`(sin x/ln(1+e^x))/((e^(1/x)-1)/sin(1/x))` en 0, vaut 0, refusée). Au pire 0,5 s (43 s sur `main`).
- Vu, déjà sur `main`, laissé (pas de cas réel) : `(|x-2|/e^(-1/x))/(cos x-e^(2x))` en 0⁺ rend +∞
  (vaut −∞) ; `1/(sin(x/100)/x)` en +∞ rend +∞ (pas de limite).

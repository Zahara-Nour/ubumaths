---
title: Lot d'écarts mathast-solveur-2
date: 2026-12-06
status: PR ouverte
---

# Lot `mathast-solveur-2`

## Reprendre ici

_Mis à jour le 2026-12-06, PR ouverte._

- **État** : V223 corrigé (phase 0 validée par David), revu (Opus : 1 finding corrigé, fausse racine près d'un trou isolé), PR ouverte sur `fix/ecarts-mathast-solveur-2`.
- **Prochaine action** : CI verte → merge ; puis sur `main` : V223 barré au registre, `fait (#PR)` dans `ecarts-lots.md`, journal archivé.
- **En attente de David** : rien.
- **Pièges en cours** : aucun.
- **Worktree / branche** : `ubumaths-wt-ecarts-mathast-solveur-2` · `fix/ecarts-mathast-solveur-2`.

## Sonde du 2026-12-06 (avant tout code)

| Saisie                                | Réponse aujourd'hui                                     | Attendu               |
| ------------------------------------- | ------------------------------------------------------- | --------------------- |
| `.résoudre ln(x)=x-3 dans [-10;10]`   | S ≈ {4,5052}                                            | S ≈ {0,0525 ; 4,5052} |
| `.résoudre ln(x)=x-3 dans [0;1]`      | S ≈ {0,0525}                                            | idem                  |
| `.résoudre ln(x)=x-10 dans [-10;10]`  | « Je n'ai trouvé aucune solution dans cet intervalle. » | S ≈ {0,0000454}       |
| `.résoudre ln(x)=x-10 dans [0;0.001]` | idem                                                    | S ≈ {0,0000454}       |

## Cause

`findNumericRoots` (`src/lib/mathAST/analysis/roots.ts`) coupe l'intervalle en 200 pas et cherche
un changement de signe entre deux points voisins. En 0, ln(x) − x + 3 vaut −∞ : ce point n'est pas
« fini », le pas [0 ; 0,1] est sauté, et la racine 0,0525 qui s'y trouve n'est jamais vue. Même
chose à n'importe quel bord du domaine de définition (ln, racine carrée, 1/x…).

## Phase 0 — V223

- **Nominal** : `.résoudre ln(x)=x-3 dans [-10;10]` → S ≈ {0,0525 ; 4,5052} ; la calculatrice
  (recherche entre −10 et 10 sans intervalle donné) trouve les deux.
- **Limite** : racine très collée au bord, `ln(x)=x-10` → x ≈ 0,0000454 trouvée.
- **Erreur (rien à inventer)** : au bord d'une asymptote sans racine (`1/x = 5` cherché du côté
  négatif, `ln(x) = 5 + x`…), aucune fausse solution ajoutée.

Validée par David le 2026-12-06 (« je valide »).

## Correctif

`rootNearDomainEdge` (`roots.ts`) : dans un pas dont une seule extrémité est définie, dichotomie
sur « défini ou non » jusqu'au bord, puis bissection entre le point défini le plus proche du bord
et l'échantillon. Le point n'est gardé que si |f| y est presque nul (sinon c'est un saut : près
de `(eˣ − 1)/x` en 0, l'arrondi simule un changement de signe — finding de la revue Opus), et la
sonde d'asymptote est raccourcie à la distance au bord. Preuve : `tests/ecarts/mathast.test.ts › V223`.

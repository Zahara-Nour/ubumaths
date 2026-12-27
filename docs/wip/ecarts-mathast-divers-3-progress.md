---
title: Lot d'écarts mathast-divers-3
date: 2026-12-27
status: PR ouverte
---

# Lot d'écarts `mathast-divers-3`

## Reprendre ici

_Mis à jour le 2026-12-27._

- **État** : phase 0 validée par David (« oui », 2026-12-27) ; les cinq écarts corrigés, revue
  Opus faite et suivie ; PR ouverte.
- **Prochaine action** : merger la PR (`pnpm pr:merger`), puis clore le lot (registre, `ecarts-lots.md`,
  archive de ce journal).
- **En attente de David** : rien.
- **Pièges** : dans `expand.ts`, multiplier les racines d'entiers partout où elles se trouvent, fraction
  en facteur comprise (`(√3√6/8)·i`), sinon les termes ne se regroupent plus.
- **Worktree** : `../ubumaths-wt-ecarts-mathast-divers-3`, branche `fix/ecarts-mathast-divers-3`.

## Revue Opus (2026-12-27)

- Corrigés : `(e^{iπ/12})³` ne se réduisait plus ; `log(0,02) + cos(π/3)` laissait `cos(π/3)` écrit
  (tout se calcule désormais, sauf le logarithme de décimal) ; `0,25^{0,5} + log(0,1)` redevenait une
  expression au lieu de `−0,5` ; `√0`.
- Suites du choix A, sans changement de valeur : `log(0,125)` reste écrit, `2 log(0,5) + 1` aussi.
- Laissé : `(eˣ/2 + e/2)²` donne `½e^{x+1}` mais n'a plus d'étapes, comme `(eˣ + e)²` avant.
- Comparés avant/après : environ 15 800 cas, aucune valeur fausse.

## Phase 0 validée par David (2026-12-27)

| Écart | Saisie                                   | Aujourd'hui                               | Proposé                     |
| ----- | ---------------------------------------- | ----------------------------------------- | --------------------------- |
| V417  | `ln(0,1)+0,5`                            | `1/2 − ln 2 − ln 5`                       | `1/2 + ln(0,1)`             |
| V417  | `0,5 ln(0,1)`                            | `−(ln 2 + ln 5)/2`                        | `ln(0,1)/2`                 |
| V418  | `log(0,02)`                              | `−log 2 − 2 log 5`                        | `log(0,02)`                 |
| V418  | `log(0,5)`                               | `−log 2`                                  | `log(0,5)`                  |
| V418  | `log(0,01)`                              | `−2`                                      | `−2` (inchangé)             |
| V419  | `.intégrer 1/x^(2/5) de -1 à 1`          | `−5/3 ⁵√((−1)³) + 5/3`                    | `10/3`                      |
| V426  | `.développer ((√6 + √2)/4)²`             | `1/2 + √2√6/8`                            | `1/2 + √3/4`                |
| V427  | `.développer ((e^(ix) − e^(−ix))/(2i))²` | `e^(2ix)/(4i²) − e^(−ix)e^(ix)/(2i²) + …` | `−¼e^(2ix) − ¼e^(−2ix) + ½` |
| V427  | `.développer ((e^(ix) + e^(−ix))/2)²`    | `¼e^(2ix) + ½e^(−ix)e^(ix) + ¼e^(−2ix)`   | `¼e^(2ix) + ¼e^(−2ix) + ½`  |

Le décimal hors du logarithme reste écrit en fraction (Q22), comme aujourd'hui pour `0,5√2 → √2/2`.

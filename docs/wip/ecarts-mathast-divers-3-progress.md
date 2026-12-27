---
title: Lot d'écarts mathast-divers-3
date: 2026-12-27
status: phase 0 proposée, réponse de David attendue
---

# Lot d'écarts `mathast-divers-3`

## Reprendre ici

_Mis à jour le 2026-12-27._

- **État** : les cinq écarts rejoués, tous vrais ; rien codé.
- **Prochaine action** : après la réponse de David, tests rouges puis correction, revue Opus, une PR.
- **En attente de David** : le tableau de la phase 0 ci-dessous.
- **Pièges** : V426, ne pas calculer `√2√6` terme par terme dans `expand.ts`
  (`withImaginaryFactorsReduced`) : la racine cinquième de l'unité ne se réduisait plus (revue de
  V411) ; le faire sur la somme finie. Réponse et étapes de `.développer` doivent s'accorder.
- **Worktree** : `../ubumaths-wt-ecarts-mathast-divers-3`, branche `fix/ecarts-mathast-divers-3`.

## Phase 0 proposée à David (2026-12-27)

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

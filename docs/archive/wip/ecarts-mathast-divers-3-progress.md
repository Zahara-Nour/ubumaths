---
title: Lot d'écarts mathast-divers-3
date: 2026-12-27
status: terminé — #4720 mergée, lot clos le 2026-12-27
---

# Lot d'écarts `mathast-divers-3`

## Reprendre ici

_Mis à jour le 2026-12-27._

- **État** : lot fini, #4720 mergée. Pas encore en prod.
- **Prochaine action** : rien ici ; barrer V417 à V419, V426 et V427 au registre après `deploy:prod`.
- **Question posée à David, sans réponse** : calculer écrit `0,5√2` en `√2/2` (Q22) et `0,5x+1/3` en
  `x/2+1/3`, `.simplifier` garde le décimal. Garder cette différence, ou garder le décimal partout ?
- **Pièges** : dans `expand.ts`, multiplier les racines d'entiers partout où elles se trouvent, fraction
  en facteur comprise (`(√3√6/8)·i`), sinon les termes ne se regroupent plus.
- **Worktree** : retiré.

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

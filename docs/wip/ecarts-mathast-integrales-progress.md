---
title: Lot d'écarts mathast-integrales
date: 2026-12-05
---

# Lot `mathast-integrales`

## Reprendre ici

_Mis à jour le 2026-12-05, à l'ouverture (aucune PR)._

- **État** : lot pris (V17, V64, V98, V99, V100, V101, V205, V206, V210) ; les neuf écarts revérifiés le 2026-12-05, tous encore vrais (sondes par `runInput`, preuves rouges).
- **Prochaine action** : phase 0 posée à David (ci-dessous) ; coder après sa réponse.
- **En attente de David** : réponses de la phase 0.
- **Pièges en cours** : lot mathAST, un seul à la fois ; sondes par `runInput`, jamais `pnpm math`.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-integrales` · `fix/ecarts-mathast-integrales`.

## Vérification du 2026-12-05 (ce que répond l'Atelier)

| Écart | Saisie                                  | Réponse aujourd'hui                                                              |
| ----- | --------------------------------------- | -------------------------------------------------------------------------------- |
| V17   | `.intégrer e^x\sin x`                   | `½ eˣ sin x − ½ cos x eˣ + C`                                                    |
| V64   | `.intégrer 1/(x^2+2x+a^2)`              | « Je ne sais pas calculer cette intégrale »                                      |
| V64   | `.intégrer 1/(x^2+a^2+1)`               | « Je ne sais pas calculer cette intégrale »                                      |
| V64   | `.intégrer (x+1)^a de 0 à 1`            | « Le résultat dépend de a : donne-lui une valeur (a = 2) pour l'étudier. »       |
| V98   | `.intégrer \sqrt{a-1.5} x de 0 à 1`     | `½√(a − 3/2)   (a − 3/2 ⩾ 0, a ⩾ 1,5)`                                           |
| V99   | `.intégrer \ln(a+0) x de 0 à 1`         | `ln(a)/2   (a > 0, a > −0)`                                                      |
| V100  | `.intégrer \ln(a-3)\ln(3-a) x de 0 à 1` | `ln(3 − a) ln(a − 3)/2   (a < 3, a > 3)`                                         |
| V101  | `.intégrer \frac{x}{\ln(a)} de 0 à 1`   | `1/(2 ln a)   (a > 0, ln(a) ≠ 0)`                                                |
| V205  | `.intégrer floor(x) de 0 à 2,5`         | « L'intégrale diverge ou n'est pas définie […] singularité en x ≈ 1 »            |
| V206  | `.intégrer e^(-x^2)/sqrt(x) de 0 à 1`   | « L'intégrale diverge ou n'est pas définie […] la fonction diverge en x = 0 »    |
| V210  | `.intégrer 1/sqrt(abs(x-1.3)) de 1 à 2` | « L'intégrale diverge ou n'est pas définie […] la fonction n'y est pas définie » |

Témoin : `.intégrer 1/sqrt(x) de 0 à 1` répond bien 2.

## Phase 0

Posée à David le 2026-12-05 (questions dans la conversation, réponses à reporter ici).

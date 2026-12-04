---
title: Lot d'écarts « lois-2 » (V202) — journal
date: 2026-12-04
status: phase 0 posée, attend David
---

# Lot d'écarts « lois-2 » — journal

## Reprendre ici

_Mis à jour le 2026-12-04, avant la première PR._

- **État** : V202 confirmé à la sonde (ci-dessous). Phase 0 posée à David le 2026-12-04.
- **Prochaine action** : réponse de David → test rouge dans `lois-retenues.test.ts`, puis le refus
  (ou le remplacement) dans `src/lib/atelier/calcul.ts`, à côté du refus de V187.
- **En attente de David** : la phase 0 ci-dessous.
- **Pièges** : la sonde passe par `pnpm test:server` (pas `test:client`) ; fichier de sonde
  `src/lib/atelier/__tests__/sonde-v202.test.ts`, à transformer en vrai test ou retirer avant la PR.
- **Worktree / branche** : `../ubumaths-wt-ecarts-lois-2` · `fix/ecarts-lois-2`.

## Sonde du 2026-12-04 (chemin de l'Atelier, session neuve à chaque bloc)

| Saisies                             | Réponse aujourd'hui                                                |
| ----------------------------------- | ------------------------------------------------------------------ |
| `.binomiale X 10 0,3`, `X = 5`, `X` | `X = 5` accepté ; `X` répond 5                                     |
| … puis `P(X ⩽ 3)`, `E(X)`           | `≈ 0,650` et `3` : la loi sert encore, X est deux choses           |
| `.binomiale X 10 0,3`, `X = 1;2;3`  | liste acceptée ; `P(X ⩽ 3)` répond encore par la loi               |
| `.binomiale X 10 0,3`, `X(t) = 2t`  | fonction acceptée ; `P(X ⩽ 3)` répond encore par la loi            |
| `.binomiale X 10 0,3`, `X := 5`     | refus « Pour définir « X », écris X = 5. » (mène au cas ci-dessus) |

## Phase 0 (posée le 2026-12-04)

Après `.binomiale X 10 0,3`, l'élève tape `X = 5` (ou une liste, ou une fonction X).

- **A (recommandé)** : refus, en miroir de V187 : « X est déjà une variable aléatoire
  (X suit B(10 ; 0,3)) : choisis une autre lettre ». Retaper une loi sur X la remplace, comme
  aujourd'hui.
- **B** : `X = 5` remplace la loi ; ensuite `P(X ⩽ 3)` répond « X n'a pas de loi ».

---
title: Lot d'écarts « lois-2 » (V202) — journal
date: 2026-12-04
status: clos (#3646, 2026-12-04)
---

# Lot d'écarts « lois-2 » — journal

## Reprendre ici

_Mis à jour le 2026-12-04, après #3646._

- **État** : lot clos. V202 corrigé (#3646, mergée), barré au registre, lot « fait » dans
  `ecarts-lots.md`, journal archivé.
- **Prochaine action** : aucune.
- **En attente de David** : rien (en prod au prochain `deploy:prod`).
- **Pièges** : `pnpm math` ne refuse pas (Atelier seulement, comme V187).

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

**Réponse de David (2026-12-04) : A.**

## Fait (2026-12-04)

- `calcul.ts` (`computeInput`, branche des définitions) : refus quand le nom a une loi retenue
  (`atelier.lawOf`), phrase tirée de la ligne de tête (`X ~ B(10 ; 0,3)` → `X suit B(10 ; 0,3)`).
- Tests : `lois-retenues.test.ts` (valeur, liste, fonction refusées ; loi retapée remplace) ;
  preuve `tests/ecarts/mathast.test.ts › V202`, verte.
- Doc : `docs/systeme/atelier.md` (section des lois).

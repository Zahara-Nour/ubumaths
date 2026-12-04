---
title: Lot d'écarts « lois » (V187, V191) — journal
date: 2026-12-04
status: phase 0 posée à David, rien codé
---

# Lot d'écarts « lois » — journal

## Reprendre ici

_Mis à jour le 2026-12-04, à l'ouverture (aucune PR)._

- **État** : V187 et V191 vérifiés à la sonde (`runInput`), tous deux vrais. Phase 0 posée à
  David (section « Phase 0 » ci-dessous). Rien codé.
- **Prochaine action** : lire la réponse de David, écrire les preuves rouges dans
  `tests/ecarts/mathast.test.ts`, puis corriger.
- **En attente de David** : les quatre questions de la phase 0.
- **Pièges en cours** : `registre-reference` touche le même code (lecture des lois dans le
  contexte de calcul, `law-lines.ts`, `eventProbability` de `calcul.ts`) ; sa prochaine PR est
  C10b-2 (extremums), sans rapport direct. Sonde : `ECARTS_PREUVES=1 npx vitest run
--project=ecarts <fichier sous tests/ecarts/>` (`tsx` ne lit pas les `.svelte.ts`).
- **Worktree / branche** : `../ubumaths-wt-ecarts-lois`, `fix/ecarts-lois`.

## Sonde du 2026-12-04 (chemin de l'Atelier, session neuve à chaque bloc)

| Saisies                                           | Réponse aujourd'hui                                 |
| ------------------------------------------------- | --------------------------------------------------- |
| `E(X)` (aucune loi)                               | `EX`                                                |
| `.binomiale X 10 0,3` puis `E(X)`, `V(X)`, `σ(X)` | `EX`, `VX`, `Xσ` (la carte de la loi dit 3, 2,1, …) |
| `.binomiale X 10 0,3` puis `P(X ⩽ 3)`             | `P(X ⩽ 3) ≈ 0,650` (juste)                          |
| `E(x) = 2x`, `.binomiale X 10 0,3`, `E(X)`        | `2X` (la fonction E de l'élève)                     |
| `X = 4`, `.binomiale X 10 0,3`, `X`               | la loi est acceptée ; `X` répond toujours 4         |
| `L = 1;2;3`, `.binomiale L 10 0,3`, `P(L ⩽ 3)`    | loi acceptée ; `P(L ⩽ 3) ≈ 0,650`                   |
| `.binomiale X 10 0,3` puis `P(X ⩽ 3) ; P(X ⩽ 4)`  | « Nombre « 3 » écrit après un facteur »             |
| `.binomiale X 10 0,3 P(X ⩽ 3) ; P(X ⩽ 4)`         | les deux probabilités (juste)                       |
| `.binomiale X 10 0,3 E(X)`                        | refus : « écrire P(X ⩽ 4), intervalle 0,95 ou … »   |

## Phase 0 (posée le 2026-12-04)

1. Après `.binomiale X 10 0,3`, `E(X)` répond `E(X) = 3`, `V(X)` répond `V(X) = 2,1`,
   `σ(X)` répond `σ(X) ≈ 1,45` : les nombres de la carte de la loi.
2. `E(X)` sans loi pour X : refus « X n'a pas de loi : tape d'abord une loi, par exemple
   .binomiale X 10 0,3 ». Sauf si l'élève a défini une fonction `E` : la sienne gagne.
3. `.binomiale L 10 0,3` quand L est déjà une liste, une valeur ou une fonction : refus
   « L est déjà une liste : choisis une autre lettre pour la variable aléatoire ». Retaper
   une loi sur X (déjà une loi) la remplace, comme aujourd'hui.
4. `P(X ⩽ 3) ; P(X ⩽ 4)` tapé seul répond les deux lignes, comme la commande ; on peut y
   mêler `E(X)`, `V(X)`, `σ(X)`.

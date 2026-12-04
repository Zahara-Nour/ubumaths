---
title: Lot d'écarts « lois » (V187, V191) — journal
date: 2026-12-04
status: clos (#3642, 2026-12-04)
---

# Lot d'écarts « lois » — journal

## Reprendre ici

_Mis à jour le 2026-12-04, après #3642._

- **État** : lot clos. V187 et V191 corrigés (#3642, mergée), barrés au registre, lot noté
  « fait » dans `ecarts-lots.md`, journal archivé.
- **Prochaine action** : aucune.
- **En attente de David** : rien (code dans `main`, en prod au prochain `deploy:prod`).
- **Pièges** : `X = 5` APRÈS une loi sur X reste permis ; `pnpm math` ne refuse pas une loi sur
  un nom pris (non demandé).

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

## Fait (2026-12-04)

- `law-lines.ts` : `lawMomentOf` (`E(X)`, `V(X)`, `σ(X)`, `\sigma(X)`), `lawQueriesOf` (questions
  séparées par « ; » ; `P(X ⩽ 3 ; X ⩽ 4)` reste une seule probabilité, refusée comme avant).
- `law-commands.ts` : `lawMoment` (la ligne de la carte, même bloc ```loi), `lawQueries`.
- Moteur : `executeLawLine` répond les questions ; une fonction `E` de l'appelant gagne sur
  `E(X)` seul, et un mélange avec elle est refusé (« E est une de tes fonctions : … »).
- Atelier : refus d'une loi sur un nom qui est déjà un objet (`L est déjà une liste : …`).
- Message « sans loi » : celui de `P(X ⩽ 3)`, gardé tel quel (« X n’a pas de loi : définis-la
  avec une commande de loi …, par exemple .normale X 0 1 ») plutôt que la phrase de la phase 0,
  pour que les deux disent la même chose.
- Test changé : `lois-retenues.test.ts` figeait « X = 5 puis .binomiale X » accepté ; il fige
  maintenant le refus (point 3 de la phase 0).

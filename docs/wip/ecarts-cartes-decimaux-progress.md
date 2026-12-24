---
title: Lot d'écarts cartes-decimaux — un décimal dans un calcul, carte d'une valeur
date: 2026-12-24
status: en cours
---

# Lot `cartes-decimaux` (V360)

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : V360 confirmé à la sonde ; rien de codé.
- **Prochaine action** : à la réponse de David, tests rouges au vrai clavier
  (`carte-virgule-decimale.svelte.test.ts`), puis `flush` de `DefinitionField.svelte`.
- **En attente de David** : la phase 0 ci-dessous, avec la question sur `max(1,2)`.
- **Pièges en cours** : `max(1,2)` changerait de valeur sans rien dire (2 → 1,2) si on se
  contente d'appliquer `withDecimalCommas` aux valeurs.
- **Worktree / branche** : `ubumaths-wt-ecarts-cartes-decimaux`, `fix/ecarts-cartes-decimaux`.

## Phase 0 (à valider)

- Nominal : `a = 0,5+1` est accepté ; de même `2,5×10^3`, une fraction, une racine ou un exposant
  qui contient un décimal. Une courbe aussi : `y = 0,5x+1` (même cause, même ligne de code).
- Inchangé : `0,5` seul, `2,5 m`, `(1,5 ; 2)`, `cercle(A ; 2,5)`.
- Erreur : `1,2,3` reste refusé.
- **Question** : que faire de `max(1,2)` dans une carte ? Recommandé : le refuser en demandant
  « ; », comme la console et les constructions.

## Mesures (sonde du 2026-12-24, LaTeX du champ simulé, pas au clavier)

| Saisie                              | Aujourd'hui | Avec `withDecimalCommas` |
| ----------------------------------- | ----------- | ------------------------ |
| valeur `0,5+1`, `2,5\times10^3`     | refusé      | accepté                  |
| valeur `\frac{1,5}{2}`, `\sqrt{…}`  | refusé      | accepté                  |
| courbe `y=0,5x+1`, `x^2+y^2=2,5`    | refusé      | accepté                  |
| grandeurs `2,5\,m`, `2,5\,m+1,5\,m` | accepté     | accepté, même définition |
| point `(1,5;2)`, `cercle(A;2,5)`    | accepté     | accepté                  |
| valeur `\max(1,2)`                  | accepté     | accepté, lu `max(1{,}2)` |

La carte d'une fonction range déjà `\max(1{,}2)`.

---
title: La conduite d'une ligne sort de l'Atelier (module commun pour l'Atelier, pnpm math, la calculatrice) — journal
date: 2026-12-05
status: ouvert ; phase 0 à écrire, rien n'est codé
---

## Reprendre ici

_Mis à jour le 2026-12-05, à l'ouverture (rien n'est codé)._

- **État** : chantier ouvert, worktree et journal seulement. Décision de David (2026-12-05, reco
  de `registre-reference` validée, rapportée par « calc ») : sortir la conduite (`runInput`,
  `src/lib/atelier/calcul.ts`) dans un module commun, **sans changer aucune réponse** ; puis la
  calculatrice s'y branche (chantier `calculatrice`, phase B1, qui attend cette PR).
- **Prochaine action** : lire `calcul.ts` en entier (~3 400 lignes) ; écrire la phase 0 (ce qui
  part, ce qui reste à l'Atelier, nom et place du module, ce que chaque outil fournit) ; la
  présenter à David ; **ne rien coder avant sa validation**.
- **En attente de David** : la phase 0 (pas encore écrite).
- **Pièges** : ⛔ `test:verifs` en ordi-chrome seulement ; les deux besoins de « calc » ci-dessous
  font partie de la forme du module ; prévenir « calc » à chaque étape et au merge.
- **Worktree / branche** : `ubumaths-wt-conduite-commune`, `refactor/conduite-commune`.

## Pourquoi

Sonde du 2026-12-05 (`docs/wip/calculatrice-progress.md`, § « sonde calculatrice face à
l'Atelier ») : sur 54 lignes, la calculatrice diverge de l'Atelier sur 15 sans raison voulue
(`f'(x) = 3x` → « faux », `c(2)` → `2 c`, `A = (0;0)` → « Les listes… », `(1 ; 2)` → « Il manque
« ) » »…). Elle appelle le registre directement ; les contrôles de l'Atelier (dérivée définie,
points, constructions, grandeurs, objets en attente) ne sont écrits que dans la conduite.
`pnpm math` passe déjà par `runInput` depuis `registre-reference` (D1, D2) : la conduite ne
dépend plus de la classe `Atelier` (type `CalcHolder`, `atelier/calc-holder.ts` ; `screen`
facultatif), mais elle vit dans `atelier/calcul.ts`, mêlée à ce qui ne sert qu'à l'Atelier
(étapes, LaTeX, grille, cartes `f⁻¹`).

## Ce que la calculatrice demande au module (message de « calc », 2026-12-05)

1. **Un passage à blanc avant de ranger** : « Remplacer f ? » (décision 32 de la calculatrice)
   et annuler une définition qui attend un nom (Q-K7-4). Aujourd'hui la calculatrice le fait
   elle-même par `planDefinition` / `storeDefinition`, sans `runInput`.
2. **L'approchée brute ou l'arbre du résultat**, pas seulement la chaîne : la calculatrice affiche
   7 chiffres significatifs, la conduite rend « ≈ 0,9167 » (4 décimales).
3. Phrase à revoir peut-être : `.dériver` seul → « Je n'ai pas su lire cette expression » ;
   proposition de « calc » : « Rien à dériver : écris une expression après « dériver », comme
   dériver x^3. » (lié à V216, `.résoudre 2+2`). Changement de réponse : hors de la PR
   d'extraction, ou question de phase 0.

« calc » garde la phase 0 du BRANCHEMENT (refus de préréglage avant la conduite, affichage après,
Q-B1 à Q-B4) ; elle ne touche pas à l'extraction. La prévenir quand la PR est mergée.

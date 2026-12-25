---
title: Lot d'écarts courbe-repere (D63)
date: 2026-12-25
status: codé, revue puis PR
---

# Lot `courbe-repere` : un repère orthonormé dans le bloc courbe

## Reprendre ici

- **État** : David a choisi A (2026-12-25). Codé, tests verts, rendu vu à l'écran et en PDF compilé.
- **Prochaine action** : PR à merger (`pnpm pr:merger`), puis clore D63 et le lot. Revue faite : aucun défaut.
- **En attente de David** : rien.
- **Pièges** : la forme du cadre se décide dans `courbe-frame.ts` seulement ; elle change le pas de
  grille automatique, donc les nœuds où l'élève répond.
- **Worktree** : `../ubumaths-wt-ecarts-courbe-repere`, branche `fix/ecarts-courbe-repere`.

## Constat (2026-12-25)

La fenêtre écrite par l'auteur remplit toujours un cadre 4:3. Les unités ne sont égales que si la
largeur de la fenêtre vaut 4/3 de sa hauteur : l'auteur doit faire ce calcul lui-même.

## Phase 0 : la question posée

Exemple : `x: 0 ; 4` et `y: 0 ; 4`. Aujourd'hui, une unité est plus longue en largeur qu'en hauteur.

- **A. Le cadre change de forme** (recommandé) : une ligne `repere: orthonormé`, la fenêtre reste
  celle qui est écrite, le dessin devient carré. Fenêtre trop allongée : refusée avec un message.
- **B. La fenêtre s'élargit toute seule** : même ligne, cadre 4:3 gardé, l'axe des x va plus loin
  que ce qui est écrit (5,33 au lieu de 4), comme fait à la main pour C06.
- **C. Rien** : on garde l'élargissement à la main et on l'écrit dans la doc du bloc.

Dans tous les cas, les blocs existants ne changent pas.

**Réponse de David (2026-12-25) : A.**

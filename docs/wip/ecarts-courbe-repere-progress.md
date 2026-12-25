---
title: Lot d'écarts courbe-repere (D63)
date: 2026-12-25
status: phase 0, question posée à David
---

# Lot `courbe-repere` : un repère orthonormé dans le bloc courbe

## Reprendre ici

- **État** : D63 vérifié dans le code, toujours vrai. Rien n'est codé.
- **Prochaine action** : lire la réponse de David à la question de phase 0, puis écrire les tests.
- **En attente de David** : quel réglage pour le repère orthonormé (A, B ou C ci-dessous).
- **Pièges** : le rapport 4:3 est écrit à trois endroits (`courbe-scene.ts`, `courbe-point-names.ts`,
  `courbe-typst.ts`) ; `courbeFrame(size)` sert aussi aux gestes (placer, tracer, construire).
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

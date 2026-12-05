---
title: Écarts — lot constructions-2
date: 2026-12-05
status: phase 0 posée, en attente de David
---

# Écarts — lot `constructions-2`

## Reprendre ici

_Mis à jour le 2026-12-05, phase 0 posée._

- **État** : les trois écarts vérifiés, toujours vrais. Phase 0 écrite ci-dessous, rien de codé.
- **Prochaine action** : coder selon les réponses de David (tests rouges d'abord, agent `geometry-expert`), dans l'ordre V139 → D27 → D28, une PR.
- **En attente de David** : réponses aux questions 1 à 3 de la phase 0.
- **Pièges en cours** : V139 a sans doute besoin d'une réécriture du script du carré en prod (écriture en prod = David) si la réponse est « script » plutôt que « moteur ».
- **Worktree / branche** : `../ubumaths-wt-ecarts-constructions-2`, `fix/ecarts-constructions-2`.

## Écarts du lot

V139, D27, D28 (3).

## Vérifié (2026-12-05)

- **V139** : vrai. Le script du carré (sauvegarde `scripts/constructions-prod/avant-v76.json`) nomme ses points de construction `_p0` … `_p11`, et le moteur leur donne une étiquette comme à `A`. Rien dans `geometry-core` ne traite un nom en `_` à part, sauf l'écriture du DSL (`serializer.ts`, qui omet `nom =`). L'option `etiquette="aucune"` existe déjà (`labelHidden`).
- **D27** : vrai. `triangle_equilateral(A, B) @euclide` lève « Le builtin … n'a pas de chorégraphie déclarée » (`registry.ts` : 7 chorégraphies seulement). Le 3ᵉ sommet est pris à gauche de [AB] en allant de A vers B (rotation de +60° autour de A).
- **D28** : vrai. Seuls segments, arcs et cercles se tracent progressivement (`DRAWABLE_TYPES`, `types.ts`) ; un polygone ou un vecteur apparaît après une pause fixe.

## Phase 0

### 1. V139 — les noms `_p0`, `_p14`… affichés dans « Axes de symétrie et construction d'un carré »

Aujourd'hui, les douze points qui servent à tracer les axes (extrémités des traits, centres des arcs) portent leur nom `_p0`, `_p4`… à l'écran.

- **(A, recommandé) Règle du moteur** : un point dont le nom commence par `_` se dessine sans étiquette, partout (constructions, Atelier, figures des exercices). Exemple : `_p4 = point(3, 0)` → un point, pas de texte. Le prof qui veut un nom l'écrit sans `_`. Aucun geste en prod.
- **(B) Le script seul** : on ajoute `etiquette="aucune"` aux douze points du carré ; le moteur ne change pas. Écriture en prod par David.

Et le point lui-même (le petit rond) : reste-t-il visible ? Recommandation : oui, il reste (seul le nom part), comme dans le JSON d'origine.

### 2. D27 — triangle équilatéral animé au compas

`t = triangle_equilateral(A, B) @euclide`, A et B déjà placés :

1. compas pointe en A, écarté jusqu'à B : « On prend l'écartement AB au compas » ;
2. petit arc autour de l'endroit où sera C : « Pointe en A, on trace un arc de rayon AB » ;
3. compas en B, même écartement, second arc : « Pointe en B, même écartement, on trace un arc » ;
4. C apparaît au croisement : « Les deux arcs se coupent en C » ;
5. règle, on trace [AB] (s'il n'est pas déjà tracé), puis [AC], puis [BC], un côté après l'autre.

C est du même côté qu'aujourd'hui sans `@euclide` (à gauche en allant de A vers B), pour que la figure ne change pas quand on ajoute `@euclide`.

À la fin, comme la médiatrice : `@squelette` (par défaut) cache les arcs, `@complet` les laisse en pointillé, `@epure` ne garde que le triangle.

- **Question 2a** : par défaut, les arcs disparaissent-ils à la fin ? Recommandation : **oui, même défaut que la médiatrice et les autres (`@squelette`)**, une seule règle ; le prof qui veut garder les arcs (trace demandée en 6e) écrit `@complet`.
- **Question 2b** : `cercle(O, 3) @euclide` (compas écarté à 3 cm sur la règle, puis tour complet) reste une erreur pour l'instant, comme tranché le 2026-11-24 (« triangle d'abord ») ? Recommandation : oui, on n'y touche pas dans ce lot.

### 3. D28 — polygones et vecteurs tracés à la règle

- `polygone(A, B, C, D)` : la règle se pose sur [AB], le crayon trace AB, puis BC, CD, DA, chacun comme un `segment` aujourd'hui (même vitesse). Le polygone est entier à la fin du pas.
- `vecteur(A, B)` : tracé comme le segment [AB] à la règle, la pointe de flèche apparaît quand le crayon arrive en B.
- Un côté déjà tracé avant (par un `segment(A, B)` du script) est retracé quand même ? Recommandation : **non, on le saute** (pas de double passage).
- Les autres objets qui apparaissent d'un coup (courbes, textes, angles) ne changent pas.

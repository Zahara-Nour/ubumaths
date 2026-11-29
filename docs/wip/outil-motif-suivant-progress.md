---
title: Lot d'outils motif-suivant (n° 72)
date: 2026-11-29
status: PR 1 (jetons, allumettes) mergée, #3354 ; PR 2 (cubes) en cours
---

# Lot `motif-suivant` — construire l'étape suivante d'un motif (outil n° 72)

## Reprendre ici

_Mis à jour le 2026-11-29, PR 2 (cubes) en cours._

- **État** : PR 1 mergée (#3354, jetons et allumettes) ; PR 2 `pieces: cubes` écrite, testée (unitaires, écran, PDF, `bloc-motif.spec.ts` 6/6 ordi + 2/2 iPhone), revue puis PR.
- **Prochaine action** : merger la PR 2 ; puis ligne 72 d'`outils-manquants.md` au § 4 « Livré » et lot `motif-suivant` « fait (#3354, #PR2, 2026-11-29) » dans `outils-lots.md` (commit de doc sur `main`) ; chantier clos → versement (journal archivé).
- **En attente de David** : rien.
- **Pièges en cours** : port 5176 pris par une autre session (serveur de ce worktree : 5178) ; `outils-manquants.md` modifié non commité dans le dépôt principal par une autre session : ne pas le commiter depuis là.
- **Worktree / branche** : `../ubumaths-wt-outil-motif-suivant`, `feat/outil-motif-suivant`.

## Contexte

Outil n° 72 d'`outils-manquants.md` : points 6-143, CM1-066, CM2-069 (motifs évolutifs). Décidé
dans `idees-6e-algebre` (Q1, « je te suis », 2026-11-28). Aujourd'hui les motifs sont des
` ```figure ` (jetons = cercles, allumettes = segments) : rien à poser ; ` ```cubes ` `dessiner:`
colorie une vue, pas un empilement.

## Phase 0 (proposée le 2026-11-29)

Un **bloc neuf ` ```motif `**, qui dessine les étapes données et met à côté une grille vide où
l'élève construit l'étape suivante. Dans une question, le bloc est la case.

Trois sortes de pièces : `jetons`, `allumettes`, `cubes`.

### Syntaxe d'auteur proposée

L'auteur écrit **toutes les étapes, y compris celle à construire** (la dernière, cachée) :

````
```motif
pieces: jetons
etape:
  . o .
  o o o
  . o .
etape:
  . . o . .
  . . o . .
  o o o o o
  . . o . .
  . . o . .
etape:
  …            (étape 3, 9 jetons)
etape:
  …            (étape 4, 17 jetons : celle que l'élève construit)
```
````

- `jetons` : `o` = un jeton, `.` = rien.
- `allumettes` : dessin à la main, `+` = un coin, `-` et `|` = une allumette :
  ```
  +-+-+
  | | |
  +-+-+
  ```
- `cubes` : les hauteurs comme dans ` ```cubes ` (`1 2 / 0 1`).

### Ce que voit l'élève

- **Nominal** (jetons, croix) : il voit « Étape 1 », « Étape 2 », « Étape 3 » dessinées, puis
  « Étape 4 » : un quadrillage vide, un peu plus grand que l'étape attendue (un carreau de plus de
  chaque côté). Il touche un carreau : un jeton y apparaît ; il le retouche : le jeton part. Il
  pose sa croix de 13 jetons, valide : juste **où que soit la croix dans la grille** (comme
  `dessiner:` de ` ```cubes `).
- **Allumettes** : une grille de points ; il touche le trait entre deux points voisins pour poser
  ou retirer une allumette.
- **Cubes** : une vue de dessus vide ; il touche une case et tape le nombre de cubes de la pile
  (comme `retrouver:`), et l'empilement se dessine en perspective à côté, au fur et à mesure.
- **Limite** : il construit la bonne forme **retournée ou tournée** (par exemple une rangée
  verticale au lieu d'horizontale) → voir Q2.
- **Erreur** : il pose 12 jetons au lieu de 13 → faux, message « Il manque 1 jeton. » ; 14 → « 1
  jeton de trop. » ; 13 mais pas la bonne forme → « Le bon nombre de jetons, mais pas la bonne
  forme. » Rien posé → la case est vide (non répondue).
- **Correction** : l'étape attendue dessinée. **Fiche PDF** : la grille vide (quadrillage, grille
  de points pour les allumettes), l'élève dessine au crayon.

### Questions à David

- **Q1** — Un seul bloc ` ```motif ` pour les trois sortes de pièces, l'auteur écrivant toutes les
  étapes, la dernière étant à construire ? (Recommandé : oui. Autre choix : un geste ajouté à
  ` ```figure ` et à ` ```cubes `, mais les motifs ne se dessinent pas bien avec des points
  nommés.)
- **Q2** — La forme tournée ou retournée est-elle juste ? (Recommandé : non, faux avec le message
  « La bonne forme, mais tournée : garde le même sens que les étapes d'avant. » — le motif dit dans
  quel sens il grandit.)
- **Q3** — Les messages « il manque N jetons / N de trop / pas la bonne forme » : d'accord ?
  (Recommandé : oui.)
- **Q4** — Les trois sortes de pièces dans la même PR, ou d'abord `jetons` + `allumettes`, puis
  `cubes` dans une seconde PR ? (Recommandé : deux PR, la seconde réutilise la saisie de
  `retrouver:`.)

**Tranchée par David le 2026-11-29** (« je te suis ») : Q1 oui (un bloc ` ```motif `), Q2 non (forme
tournée ou retournée = faux, avec son message), Q3 oui (messages), Q4 deux PR (jetons + allumettes,
puis cubes).

## PR 1 : jetons et allumettes (2026-11-29)

Bloc ` ```motif ` (`pieces: jetons | allumettes`, 2 à 5 `etape:`, la dernière à construire ;
`pieces: cubes` refusé « arrive bientôt »). Réponse au format de `dessiner:` de ` ```cubes `
(`drawingAnswer`). Évaluation masquée : `etape: ? LxH` (l'élève connaît la boîte, comme `dessiner:`).
Étapes données, grille et correction à la même taille de carreau (34 px), réduites ensemble si un
dessin dépasse. Vu à l'écran : `e2e/verifs/bloc-motif.spec.ts` (4/4), thèmes clair et sombre,
page d'aide sur iPhone ; PDF compilé.

## PR 2 : cubes (2026-11-29)

`pieces: cubes` : chaque étape écrite en hauteurs, vue de dessus, comme ` ```cubes ` (première
rangée au fond, `0`/`.` pour rien, `/` accepté entre rangées ; 6 × 6 piles, 6 de haut). Modèle :
`MotifGrille.hauteurs`. Réponse = les hauteurs de la vue de dessus de l'élève (écriture de
`retrouver:`, case vide = 0), `''` sans cube ; attendu `cubes : 1 2 3`. Juge : piles et hauteurs à
une translation près ; « Il manque N cubes » / « N cubes de trop » comptent les cubes (total des
hauteurs) ; tourné ou retourné dans le plan = `MOTIF_TOURNE`. Écran : étapes en perspective
(`Cubes.svelte`), vue de dessus à cases à chiffre (34 px, « devant »), l'empilement de l'élève en
perspective à côté, redessiné à chaque chiffre ; correction en perspective. PDF : étapes en
perspective à 60 %, vue de dessus vide (0,7 cm), `solution: oui` y écrit les hauteurs. Vu à
l'écran : captures `cubes-*` de `.captures/verifs/bloc-motif/` (ordi clair/sombre, iPhone).

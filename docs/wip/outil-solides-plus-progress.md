---
title: Lot d'outils solides-plus (outils 100 et 107)
date: 2026-11-29
status: phase 0 de l'outil 100 posée, en attente de David
---

# Lot `solides-plus` — outils 100, puis 107

## Reprendre ici

_Mis à jour le 2026-11-29, ouverture du chantier._

- **État** : phase 0 de l'outil 100 écrite ci-dessous, rien codé.
- **Prochaine action** : réponse de David aux questions Q1 à Q4, puis tests rouges dans `solide-parser` et `espace-solides`.
- **En attente de David** : Q1 à Q4 de l'outil 100.
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-outil-solides-plus` · `feat/outil-solides-plus`.

## Outil 100 — prisme et pyramide à base de 5 à 8 côtés, prisme couché

Sert CM2-098 et CM1-109 : « nommer un solide dessiné » (leur 6G8autoA) montre des prismes et des
pyramides à base de 3 à 8 côtés, et des prismes couchés. Notre bloc ` ```solide ` ne dessine
aujourd'hui que le prisme à base triangulaire (toujours couché : le triangle devant, posé sur une
face rectangulaire) et la pyramide à base carrée, rectangulaire ou triangulaire (toujours debout).

### Ce que le prof écrit (proposition)

```solide
forme: prisme hexagone 2 5
```

- Bases nouvelles, **polygones réguliers** : `pentagone`, `hexagone`, `heptagone`, `octogone`.
- Prisme : `prisme hexagone a L` (côté de la base, longueur de l'axe).
- Pyramide : `pyramide hexagone a h` (côté de la base, hauteur), toujours debout.
- Position du prisme : nouvelle clé `pose: debout` (base dessous, axe vertical) ou `pose: couche`
  (base devant, posée sur une face rectangulaire, axe vers le fond, comme le prisme triangulaire
  d'aujourd'hui).

### Comportements

- **Nominal** : `forme: prisme hexagone 2 5` + `pose: couche` → l'hexagone devant, posé sur un
  côté, l'axe qui part vers le fond, arêtes cachées en tirets, figure que l'élève peut tourner
  comme les autres. L'élève voit un « tube à six pans couché » et doit répondre « prisme » (le
  modèle de question n'est pas dans ce lot).
- **Nominal** : `forme: pyramide pentagone 3 4` → base à cinq côtés posée, sommet au-dessus du
  centre ; `cotes: cm` écrit le côté de la base et la hauteur (en tirets, renvoyée hors du
  solide, comme la pyramide carrée).
- **Sommets** : `sommets:` attend le bon nombre de noms (12 pour un prisme hexagonal, 6 pour une
  pyramide pentagonale) ; ordre : prisme = une base puis l'autre, dans le même sens ; pyramide =
  le sommet d'abord, puis la base (comme aujourd'hui).
- **`marquer:`, `points:`** : marchent comme sur les autres polyèdres (`face dessous`, `face
dessus` ou `face devant` selon la pose, `arete AB`, `I milieu AB`, `O centre ABCDEF`).
- **Limite** : `prisme triangle` et les trois pyramides d'aujourd'hui ne changent pas de dessin.
- **Erreur** : `forme: prisme dodecagone 2 5` → « base inconnue (bases possibles : triangle,
  triangle-rectangle, pentagone, hexagone, heptagone, octogone) » ; `forme: pyramide hexagone 2`
  → « une pyramide a 2 dimensions (forme: pyramide hexagone a h) » ; `pose:` sur une pyramide, un
  cube ou un solide rond → refusé (« pose : seulement pour un prisme »).
- `section:` reste réservé au cube, au pavé, au cylindre et à la boule.

### Questions à David

- **Q1** : bases régulières seulement (pentagone, hexagone… réguliers) ? Je le propose : c'est ce
  que montrent les manuels et leur 6G8autoA.
- **Q2** : la position par une clé à part `pose: debout | couche`, ou un mot au bout de la forme
  (`forme: prisme hexagone 2 5 couche`) ?
- **Q3** : sans `pose:`, le prisme à 5-8 côtés est **debout** (le dessin des manuels) ; le
  prisme triangulaire reste couché sans `pose:` (rien ne change en prod) et prend `pose: debout`
  en plus. D'accord ?
- **Q4** : un prisme à base carrée (`prisme carre`) n'entre pas : c'est le pavé. D'accord ?

## Outil 107 — assemblage de solides

Phase 0 après la livraison du 100.

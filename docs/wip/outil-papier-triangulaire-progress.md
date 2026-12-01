---
title: Chantier outil-papier-triangulaire — papier pointé triangulaire et hexagonal (outil 111)
date: 2026-12-01
status: phase 0 tranchée, code en cours
---

# Chantier outil-papier-triangulaire

## Reprendre ici

_Mis à jour le 2026-12-01, avant la première PR._

- **État** : phase 0 tranchée (David suit les 4 recommandations, 2026-12-01), code en cours.
- **Prochaine action** : tests rouges, puis code.
- **En attente de David** : rien.
- **Pièges en cours** : même module que `figure-rendu` (#3485) et `figure-controles` : `merge origin/main` avant la PR.
- **Worktree / branche** : `../ubumaths-wt-outil-papier-triangulaire`, `feat/outil-papier-triangulaire`.

## 111. Papier pointé triangulaire et hexagonal

### Constat dans le code (2026-12-01)

- `papier: pointé` (#3485) ne change que le dessin : nœuds, aimantation (`snapToGrid` de
  `questions/construction/drawing.ts`) et jugement (`isOnGrid`, `gridNodes` de `symmetry.ts`, 17 appels dans
  `questions/construction/`) supposent tous des nœuds en carré, `x = i·pas`, `y = j·pas`.
- Sur quadrillage, le juge refuse rotation, translation et homothétie (`point.ts`, `shapes.grid ? null : …`) et dit
  « l'axe est oblique » quand l'axe n'est ni horizontal ni vertical.
- Un réseau triangulaire a des nœuds à `y = j·√3/2` : coordonnées irrationnelles, le juge compare déjà à une
  tolérance près.
- Idée liée : N4 (c) d'`idees-6e-symetrie` (pavage de 24 triangles, réponse = numéro de pièce, déjà faisable sans
  l'outil).

### Phase 0 proposée (2026-12-01)

Réseau : points à distance 1 de leurs six voisins, rangées horizontales, une rangée sur deux décalée d'un
demi-pas. Hexagonal = le même réseau sans le centre de chaque hexagone (nid d'abeille).

- **Nominal** : `grille: 1` + `papier: triangulaire` → un point à chaque nœud du réseau. Dans la figure à
  compléter, chaque toucher va au point le plus proche ; « sur un nœud » juge sur ces points. Exemple
  d'élève (6-180) : une figure de 4 points et l'axe d ; l'élève touche les 4 symétriques, chacun s'aimante au
  point du réseau ; juste.
- **Symétrie sur ce réseau** : axe le long d'une ligne du réseau (0°, 60°, 120°) ou perpendiculaire (30°, 90°,
  150°), passant par des points ; symétrie centrale autour d'un point ; rotation de 60° ou 120° autour d'un
  point (Q3). Un axe ou un centre qui n'envoie pas les points sur des points → refus à la publication.
- **Limite** : `papier: hexagonal` → un symétrique qui tombe sur un centre d'hexagone (pas de point) est refusé
  à la publication ; pas de dessin au-delà de 40 points par axe (comme le pointé carré).
- **Erreur (élève)** : un sommet à côté → message de la symétrie actuel ; « l'axe est oblique » ne se dit pas
  sur ce papier (les axes obliques y sont normaux), remplacé par « le symétrique n'est pas à la même distance
  de l'axe ». Longueurs : Q4.
- **Erreur (auteur)** : `papier: triangulaire` sans `grille:` → même refus que le pointé ; un contrôle qui n'a
  pas de sens sur ce papier dans cette PR (triangle aux instruments, cercle, mesure, angle…) → refus à la
  publication « pas encore sur papier triangulaire ».

### Questions

- **Q1 — écriture** : `papier: triangulaire` et `papier: hexagonal` (accents facultatifs) ? Recommandé : oui.
- **Q2 — coordonnées de l'auteur** : (a) coordonnées habituelles, `point(1.5, sqrt(3)/2)` (rien de neuf dans le
  langage, refus à la publication qui donne le point le plus proche) ; (b) en rangées, `point(1.5, 1)` = rangée
  1, 1,5 pas (plus simple à écrire, mais tout le langage des figures doit convertir). Recommandé : (a).
- **Q3 — rotation de 60° / 120°** dans ce même outil (le n° 71 la renvoie ici) ou plus tard ? Recommandé : dans
  la même PR, elle se juge comme la symétrie centrale.
- **Q4 — longueurs** : messages « 5 carreaux au lieu de 4 » → « 5 écarts entre deux points au lieu de 4 » ?
  Recommandé : oui (on garde le compte des écarts, pas des points, comme pour le pointé carré).

### Décision (2026-12-01)

David : « je te suis » — les quatre recommandations : `papier: triangulaire` / `hexagonal` (accents
facultatifs) ; coordonnées habituelles (`sqrt(3)/2`) ; rotation de 60° / 120° dans la même PR ; « écarts entre
deux points » pour les longueurs.

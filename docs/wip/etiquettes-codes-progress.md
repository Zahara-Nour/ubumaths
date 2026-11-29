---
title: Noms des sommets qui touchent les codes (figure à coder)
date: 2026-11-29
status: phase 0 écrite, en attente de David
---

# Chantier `etiquettes-codes`

## Reprendre ici

_Mis à jour le 2026-11-29, phase 0 écrite._

- **État** : phase 0 écrite (ci-dessous), rien de codé. · **Prochaine action** : coder selon les
  réponses de David. · **En attente de David** : Q1 à Q3 de la phase 0. · **Pièges en cours** :
  aucun. · **Worktree / branche** : `../ubumaths-wt-etiquettes-codes` · `fix/etiquettes-codes`.

## Phase 0 (2026-11-29)

Constat (lots `codes-angles`, outils 91 et 92) : dans une figure à coder (`verifier: codes`), le
nom d'un sommet touche le petit carré ou les arcs posés par l'élève (B en bas d'un losange, H pied
d'une hauteur).

Cause, lue dans le code : quand l'élève n'a pas l'outil Noms, les noms sont ceux de la figure,
écrits par défaut **en haut à droite** du point (`export-svg.ts`, `label-placement.ts`), sans
regarder où partent les côtés. Si l'angle s'ouvre vers le haut à droite, le nom tombe dedans. Les
noms posés par l'élève (outil Noms, `nameSpot`) partent déjà à l'opposé du centre de la figure.

### Ce que voit l'élève

- **Nominal** : losange ABCD, B en bas. Le nom B s'écrit sous le point, hors de l'angle ; le carré
  ou les arcs que l'élève pose en B restent lisibles.
- **Pied d'une hauteur** : H sur [BC], hauteur vers le haut. Les deux coins droits sont au-dessus ;
  le nom H s'écrit en dessous, là où il n'y a aucun côté.
- **Règle** : le nom va au milieu du plus grand vide entre les côtés qui partent du sommet, un peu
  plus loin que le troisième arc.
- **Limite** : point où se croisent deux segments (quatre coins) : il n'y a pas de vide hors des
  coins ; le nom va dans le plus grand coin, au-delà des arcs.
- **Auteur** : un nom placé par l'auteur (`etiquette=bas`…) garde sa place.

### Questions à David

1. **Écran seul, ou aussi la fiche PDF ?** Sur papier, l'élève code au crayon au même endroit.
   Recommandé : les deux, même règle.
2. **Seulement les figures à coder, ou toutes les figures ?** Toutes changerait le dessin de
   figures déjà publiées. Recommandé : figures à coder seulement.
3. **Un nom placé par l'auteur (`etiquette=`) l'emporte ?** Recommandé : oui.

## Journal

- 2026-11-29 : chantier ouvert après la clôture de `outil-codes-angles` (point resté noté dans son
  journal). Phase 0 écrite.

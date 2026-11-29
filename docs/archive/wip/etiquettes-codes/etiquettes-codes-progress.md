---
title: Noms des sommets qui touchent les codes (figure à coder)
date: 2026-11-29
status: clos le 2026-11-29 (#3426), journal versé
---

# Chantier `etiquettes-codes`

## Reprendre ici

_Mis à jour le 2026-11-29, après #3426 : chantier clos, journal versé._

- **État** : clos ; #3426 mergée ; le durable est dans `docs/systeme/questions.md`,
  `docs/systeme/ubumark.md` et `docs/systeme/geometrie/README.md`. · **Prochaine action** : aucune.
  · **En attente de David** : rien. · **Limite connue** : huit côtés seulement pour un nom ; vide
  étroit (deux segments croisés à 60°) : le nom peut frôler un côté. · **Worktree / branche** :
  aucun (retirés par `pr:merger`).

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
- 2026-11-29 : David : « je te suis » (Q1 écran et PDF ; Q2 figures à coder seulement ; Q3 oui).
- 2026-11-29 : codé. `codesNameHeadings` / `codesNamePositions` (`codes.ts`) : milieu du plus grand
  vide entre les côtés, coin codé par la correction évité s'il reste un autre vide, arrondi aux huit
  côtés d'`etiquette=` ; `withLabelPositions` (`figure-scene.ts`) les pose sur la scène sauf
  `etiquette=` de l'auteur ; écran par la prop `labelPositions` de `FigureBlockView`, PDF par
  `withCodesNames` (`figure-typst.ts`) ; noms de l'élève (`nameSpot`) dans la même direction. Rendu
  vu (captures du navigateur des tests) : triangle (A en haut, B et C en bas, arcs dégagés), losange
  (noms à l'extérieur), hauteur (H sous le pied), croix (O dans le coin non codé). Écart à la phase
  0 : au point où se croisent deux segments, le nom reste à la distance habituelle (le côté
  `etiquette=` ne porte pas de distance), mais dans un coin que la correction ne code pas.
- 2026-11-29 : revue `code-reviewer` (Sonnet) : rien de bloquant. Examiné : l'arrondi aux huit côtés
  peut coller un nom à un côté dans un vide de 60° ; choisir le côté le plus loin des bords revient
  au même (c'est toujours le plus proche du milieu), seul un placement libre (distance et angle,
  aussi au PDF) ferait mieux : laissé, les sommets d'un polygone ont toujours un vide de plus de
  180°. Laissés aussi : polygone concave, deux vides de 180° à égalité (prolongement d'une hauteur),
  cas sans figure réelle.
- 2026-11-29 : #3426 mergée (CI verte). Journal versé.

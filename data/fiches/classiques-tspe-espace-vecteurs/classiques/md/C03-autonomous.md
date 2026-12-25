Quand on coupe un cube par un plan, on peut obtenir un triangle, un carré ou un rectangle. Peut-on obtenir un hexagone régulier ?

Soit $ABCDEFGH$ un cube d'arête $c$ : $ABCD$ est la face du bas, et $E$, $F$, $G$ et $H$ sont au-dessus de $A$, $B$, $C$ et $D$. On se place dans le repère $(A\,;\overrightarrow{AB}\,,\overrightarrow{AD}\,,\overrightarrow{AE})$. On note $I$ le milieu de $[BC]$, $J$ celui de $[CD]$, $K$ celui de $[DH]$, $L$ celui de $[EH]$, $M$ celui de $[EF]$ et $N$ celui de $[BF]$. Les points $I$, $J$ et $K$ sont placés sur la figure.

```figure
fenetre: -2.23 ; 4.55 ; -1.99 ; 4.55
taille: moyenne
description: Le cube ABCDEFGH en perspective, avec ABCD en bas. Les arêtes cachées, issues de A, sont en tirets. Les milieux I de [BC], J de [CD] et K de [DH] sont marqués.
---
segment(point(0, 0, visible=faux), point(-1.68, -1.44, visible=faux), couleur="noir", trait="tirets")
segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="noir", trait="tirets")
segment(point(0, 0, visible=faux), point(0, 4, visible=faux), couleur="noir", trait="tirets")
segment(point(-1.68, -1.44, visible=faux), point(2.32, -1.44, visible=faux), couleur="noir")
segment(point(-1.68, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), couleur="noir")
segment(point(2.32, -1.44, visible=faux), point(4, 0, visible=faux), couleur="noir")
segment(point(2.32, -1.44, visible=faux), point(2.32, 2.56, visible=faux), couleur="noir")
segment(point(4, 0, visible=faux), point(4, 4, visible=faux), couleur="noir")
segment(point(0, 4, visible=faux), point(-1.68, 2.56, visible=faux), couleur="noir")
segment(point(0, 4, visible=faux), point(4, 4, visible=faux), couleur="noir")
segment(point(-1.68, 2.56, visible=faux), point(2.32, 2.56, visible=faux), couleur="noir")
segment(point(2.32, 2.56, visible=faux), point(4, 4, visible=faux), couleur="noir")
A = point(0, 0, couleur="noir", etiquette="haut-gauche")
B = point(-1.68, -1.44, couleur="noir", etiquette="bas-gauche")
C = point(2.32, -1.44, couleur="noir", etiquette="bas-droite")
D = point(4, 0, couleur="noir", etiquette="bas-droite")
E = point(0, 4, couleur="noir", etiquette="haut-gauche")
F = point(-1.68, 2.56, couleur="noir", etiquette="haut-gauche")
G = point(2.32, 2.56, couleur="noir", etiquette="haut-gauche")
H = point(4, 4, couleur="noir", etiquette="haut-droite")
I = point(0.32, -1.44, couleur="orange", etiquette="haut")
J = point(3.16, -0.72, couleur="orange", etiquette="bas-droite")
K = point(4, 2, couleur="orange", etiquette="gauche")
```

**Rappel.** Si $I$, $J$ et $K$ ne sont pas alignés, un point $P$ est dans le plan $(IJK)$ si et seulement si $\overrightarrow{IP}$ est une combinaison linéaire de $\overrightarrow{IJ}$ et $\overrightarrow{IK}$.

1. Démontrer que les points $L$, $M$ et $N$ sont dans le plan $(IJK)$.
2. La section du cube par le plan $(IJK)$.
   a. Déterminer cette section, face par face.
   b. Démontrer que c'est un hexagone régulier. On pourra comparer ses côtés, et les distances de ses sommets au centre $O$ du cube, aux diagonales des faces.
3. Exprimer l'aire de la section en fonction de $c$. La comparer à l'aire d'une face, puis la calculer pour $c=4$ cm (valeur exacte, puis arrondi au dixième).
4. La section d'un cube par un plan peut-elle être un heptagone, c'est-à-dire un polygone à sept côtés ?

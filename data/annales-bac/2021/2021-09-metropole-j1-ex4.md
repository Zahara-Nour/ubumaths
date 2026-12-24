On considère le cube $ABCDEFGH$ donné ci-dessous.

On donne trois points $I$, $J$ et $K$ vérifiant :

$$\overrightarrow{EI}\,=\dfrac{1}{4}\overrightarrow{EH},\quad\overrightarrow{EJ}\,=\dfrac{1}{4}\overrightarrow{EF},$$

$$\overrightarrow{BK}\,=\dfrac{1}{4}\overrightarrow{BF}.$$

Les points $I$, $J$ et $K$ sont représentés sur la figure ci-dessous, à compléter.

```figure
fenetre: -0.2 ; 9.5 ; -0.3 ; 9.5
taille: grande
description: Cube ABCDEFGH en perspective cavalière, la face BCGF devant. Les arêtes cachées [AB], [AD] et [AE] sont en tirets. I est sur [EH] au quart à partir de E, J sur [EF] au quart à partir de E, K sur [BF] au quart à partir de B.
---
A = point(3.2, 3.2, etiquette="bas-droite")
B = point(0.5, 0.5, etiquette="bas")
C = point(6, 0.5, etiquette="bas")
D = point(8.7, 3.2, etiquette="bas-droite")
E = point(3.2, 8.7, etiquette="haut")
F = point(0.5, 6, etiquette="haut-gauche")
G = point(6, 6, etiquette="haut-gauche")
H = point(8.7, 8.7, etiquette="haut-droite")
s1 = segment(B, C)
s2 = segment(C, G)
s3 = segment(G, F)
s4 = segment(F, B)
s5 = segment(C, D)
s6 = segment(D, H)
s7 = segment(H, G)
s8 = segment(H, E)
s9 = segment(E, F)
s10 = segment(B, A, trait="tirets")
s11 = segment(A, D, trait="tirets")
s12 = segment(A, E, trait="tirets")
I = point(4.575, 8.7, etiquette="haut")
J = point(2.525, 8.025, etiquette="haut-gauche")
K = point(0.5, 1.875, etiquette="gauche")
```

On se place dans le repère orthonormé $\left(A\,;\overrightarrow{AB},\,\overrightarrow{AD},\,\overrightarrow{AE}\right)$.

1. Donner sans justification les coordonnées des points $I$, $J$ et $K$.
2. Démontrer que le vecteur $\overrightarrow{AG}$ est normal au plan $(IJK)$.
3. Montrer qu'une équation cartésienne du plan $(IJK)$ est $4x+4y+4z-5=0$.
4. Déterminer une représentation paramétrique de la droite $(BC)$.
5. En déduire les coordonnées du point $L$, point d'intersection de la droite $(BC)$ avec le plan $(IJK)$.
6. Sur la figure, placer le point $L$ et construire l'intersection du plan $(IJK)$ avec la face $(BCGF)$.
7. Soit $M\left(\dfrac{1}{4}\,;\,1\,;\,0\right)$. Montrer que les points $I$, $J$, $L$ et $M$ sont coplanaires.

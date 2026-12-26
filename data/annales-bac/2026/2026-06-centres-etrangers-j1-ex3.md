On considère le cube $ABCDEFGH$ représenté ci-dessous.

```figure
fenetre: -0.7 ; 5.8 ; -1.3 ; 5
taille: moyenne
description: Cube ABCDEFGH en perspective, l'arête [BF] devant. Les arêtes cachées [AD], [DC] et [DH] sont en tirets. I est le milieu de [EF], J celui de [EH] et K celui de [AE], marqués par des croix.
---
A = point(0, 0, etiquette="gauche")
B = point(2.91, -0.73, etiquette="bas")
C = point(5.1, -0.02, etiquette="droite")
D = point(2.19, 0.71, etiquette="haut-droite")
E = point(0, 3.6, etiquette="gauche")
F = point(2.91, 2.87, etiquette="bas-droite")
G = point(5.1, 3.58, etiquette="droite")
H = point(2.19, 4.31, etiquette="haut")
I = point(1.455, 3.235, etiquette="bas", forme="croix")
J = point(1.095, 3.955, etiquette="haut", forme="croix")
K = point(0, 1.8, etiquette="gauche", forme="croix")
s1 = segment(A, B)
s2 = segment(B, C)
s3 = segment(C, G)
s4 = segment(G, H)
s5 = segment(H, E)
s6 = segment(E, A)
s7 = segment(E, F)
s8 = segment(F, B)
s9 = segment(F, G)
s10 = segment(A, D, trait="tirets")
s11 = segment(D, C, trait="tirets")
s12 = segment(D, H, trait="tirets")
```

On munit l'espace du repère orthonormal $\left(A\,;\overrightarrow{AB},\,\overrightarrow{AD},\,\overrightarrow{AE}\right)$.

Soit $I$ le milieu du segment $[EF]$, $J$ le milieu de $[EH]$ et $K$ le milieu de $[AE]$.

1. Donner les coordonnées des points $I$, $J$ et $K$.
2.
   1. Déterminer la valeur du produit scalaire $\overrightarrow{AI}\,\cdot\,\overrightarrow{AJ}$.
   2. En déduire la mesure de l'angle $\widehat{IAJ}$ arrondie au dixième de degré.
3.
   1. Démontrer que le vecteur $\overrightarrow{KC}$ est un vecteur normal au plan $(AIJ)$.
   2. En déduire qu'une équation cartésienne du plan $(AIJ)$ est $x+y-\dfrac{1}{2}z=0$.
4. Soit $L$ le projeté orthogonal du point $C$ sur le plan $(AIJ)$.
   1. Déterminer les coordonnées du point $L$.
   2. En déduire que la distance du point $C$ au plan $(AIJ)$ est égale à $\dfrac{4}{3}$.
5. Soit $M$ un point de la droite $(FG)$.

   On admet que les coordonnées de $M$ sont $(1\,;\,m\,;\,1)$ avec $m$ appartenant à $\mathbb{R}$.

   1. Démontrer qu'une représentation paramétrique de la droite $(IM)$ est

      $$\begin{cases}x=\tfrac{1}{2}s+\tfrac{1}{2}\\
      y=ms\\
      z=1\end{cases}\quad\text{avec }s\in\mathbb{R}$$
   2. Peut-on affirmer que les droites $(IM)$ et $(KC)$ sont coplanaires quelle que soit la valeur de $m$ ?

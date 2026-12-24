On considère le cube $ABCDEFGH$ de côté $1$, le milieu $I$ de $[EF]$ et $J$ le symétrique de $E$ par rapport à $F$.

```figure
fenetre: -0.4 ; 6.5 ; -0.5 ; 4.6
taille: grande
description: Cube ABCDEFGH en perspective, la face ABFE devant. Les arêtes cachées [AD], [DC] et [DH] sont en tirets. I est le milieu de [EF]. Le segment [EF] est prolongé au-delà de F jusqu'au point J, avec FJ = EF.
---
A = point(0, 0, etiquette="bas-gauche")
B = point(3, 0, etiquette="bas-droite")
C = point(4.05, 1.05, etiquette="droite")
D = point(1.05, 1.05, etiquette="haut-gauche")
E = point(0, 3, etiquette="gauche")
F = point(3, 3, etiquette="haut-gauche")
G = point(4.05, 4.05, etiquette="haut-droite")
H = point(1.05, 4.05, etiquette="haut-gauche")
I = point(1.5, 3, etiquette="haut")
J = point(6, 3, etiquette="droite")
s0 = segment(F, J, couleur="gris")
s1 = segment(A, B)
s2 = segment(B, F)
s3 = segment(F, E)
s4 = segment(E, A)
s5 = segment(B, C)
s6 = segment(C, G)
s7 = segment(G, H)
s8 = segment(H, E)
s9 = segment(F, G)
s10 = segment(A, D, trait="tirets")
s11 = segment(D, C, trait="tirets")
s12 = segment(D, H, trait="tirets")
```

Dans tout l'exercice, l'espace est rapporté au repère orthonormé $\left(A\,;\overrightarrow{AB},\,\overrightarrow{AD},\,\overrightarrow{AE}\right)$.

1.
   1. Par lecture graphique, donner les coordonnées des points $I$ et $J$.
   2. En déduire les coordonnées des vecteurs $\overrightarrow{DJ}$, $\overrightarrow{BI}$ et $\overrightarrow{BG}$.
   3. Montrer que $\overrightarrow{DJ}$ est un vecteur normal au plan $(BGI)$.
   4. Montrer qu'une équation cartésienne du plan $(BGI)$ est $2x-y+z-2=0$.
2. On note $d$ la droite passant par $F$ et orthogonale au plan $(BGI)$.
   1. Déterminer une représentation paramétrique de la droite $d$.
   2. On considère le point $L$ de coordonnées $\left(\dfrac{2}{3}\,;\,\dfrac{1}{6}\,;\,\dfrac{5}{6}\right)$.

      Montrer que $L$ est le point d'intersection de la droite $d$ et du plan $(BGI)$.
3. On rappelle que le volume $V$ d'une pyramide est donné par la formule

   $$V=\dfrac{1}{3}\times\mathcal{B}\times h$$

   où $\mathcal{B}$ est l'aire d'une base et $h$ la hauteur associée à cette base.
   1. Calculer le volume de la pyramide $FBGI$.
   2. En déduire l'aire du triangle $BGI$.

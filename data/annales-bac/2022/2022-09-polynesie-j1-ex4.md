On considère le cube $ABCDEFGH$. On note $I$ le milieu du segment $[EH]$ et on considère le triangle $CFI$.

L'espace est muni du repère orthonormé $(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE})$ et on admet que le point $I$ a pour coordonnées $\left(0\,;\,\dfrac{1}{2}\,;\,1\right)$ dans ce repère.

```figure
fenetre: -0.6 ; 8 ; -0.5 ; 8.4
taille: moyenne
description: Cube ABCDEFGH en perspective, la face BCGF devant et la face CDHG à droite. I est le milieu de l'arête [EH] et J celui de l'arête [FG]. Les segments [FI] et [FC] sont en trait plein. Le segment [IC] et les arêtes cachées [AB], [AD] et [AE] sont en tirets.
---
A = point(2.8, 3.2, etiquette="gauche")
B = point(0.2, 0.8, etiquette="gauche")
C = point(4.6, 0.2, etiquette="bas-droite")
D = point(7.2, 2.6, etiquette="droite")
E = point(2.8, 7.6, etiquette="haut")
F = point(0.2, 5.2, etiquette="gauche")
G = point(4.6, 4.6, etiquette="bas-droite")
H = point(7.2, 7, etiquette="haut-droite")
I = point(5, 7.3, etiquette="haut")
J = point(2.4, 4.9, etiquette="haut")
s1 = segment(B, C)
s2 = segment(C, G)
s3 = segment(G, F)
s4 = segment(F, B)
s5 = segment(C, D)
s6 = segment(D, H)
s7 = segment(H, G)
s8 = segment(H, E)
s9 = segment(E, F)
s10 = segment(A, B, trait="tirets")
s11 = segment(A, D, trait="tirets")
s12 = segment(A, E, trait="tirets")
t1 = segment(F, I)
t2 = segment(F, C)
t3 = segment(I, C, trait="tirets")
```

1.
   1. Donner sans justifier les coordonnées des points $C$, $F$ et $G$.
   2. Démontrer que le vecteur $\vec{n}\begin{pmatrix}1\\2\\2\end{pmatrix}$ est normal au plan $(CFI)$.
   3. Vérifier qu'une équation cartésienne du plan $(CFI)$ est : $x+2y+2z-3=0$.
2. On note $d$ la droite passant par $G$ et orthogonale au plan $(CFI)$.
   1. Déterminer une représentation paramétrique de la droite $d$.
   2. Démontrer que le point $K\left(\dfrac{7}{9}\,;\,\dfrac{5}{9}\,;\,\dfrac{5}{9}\right)$ est le projeté orthogonal du point $G$ sur le plan $(CFI)$.
   3. Déduire des questions précédentes que la distance du point $G$ au plan $(CFI)$ est égale à $\dfrac{2}{3}$.
3. On considère la pyramide $GCFI$.

   *On rappelle que le volume* $V$ *d'une pyramide est donné par la formule* $V=\dfrac{1}{3}\times b\times h$, *où* $b$ *est l'aire d'une base et* $h$ *la hauteur associée à cette base.*

   1. Démontrer que le volume de la pyramide $GCFI$ est égal à $\dfrac{1}{6}$, exprimé en unité de volume.
   2. En déduire l'aire du triangle $CFI$, en unité d'aire.

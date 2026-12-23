On considère le cube $ABCDEFGH$.

On place le point $M$ tel que $\overrightarrow{BM}\,=\,\overrightarrow{AB}$.

```figure
fenetre: -0.5 ; 6.7 ; -1.2 ; 4.6
taille: moyenne
description: Cube ABCDEFGH en perspective, la face ABFE devant. Les arêtes cachées [AD], [DC], [BC] et [DH] sont en tirets. Le segment [AB] est prolongé jusqu'au point M, avec B milieu de [AM]. Le segment [FM] est tracé.
---
A = point(0, 0, etiquette="bas-gauche")
B = point(3.06, -0.34, etiquette="bas")
C = point(4.56, 0.36, etiquette="droite")
D = point(1.5, 0.7, etiquette="haut-droite")
E = point(0, 3.34, etiquette="gauche")
F = point(3.06, 3, etiquette="haut")
G = point(4.56, 3.7, etiquette="droite")
H = point(1.5, 4.04, etiquette="haut")
M = point(6.12, -0.68, etiquette="droite")
T = point(4.56, 1.196, visible=faux)
s1 = segment(A, M)
s2 = segment(B, F)
s3 = segment(F, E)
s4 = segment(E, A)
s5 = segment(F, G)
s6 = segment(G, H)
s7 = segment(H, E)
s8 = segment(G, T)
s9 = segment(F, M)
s10 = segment(T, C, trait="tirets")
s11 = segment(A, D, trait="tirets")
s12 = segment(D, C, trait="tirets")
s13 = segment(B, C, trait="tirets")
s14 = segment(D, H, trait="tirets")
```

**Partie A**

1. Montrer que les droites $(FG)$ et $(FM)$ sont perpendiculaires.
2. Montrer que les points $A$, $M$, $G$ et $H$ sont coplanaires.

**Partie B**

On se place dans le repère orthonormé $(A\,;\overrightarrow{AB},\,\overrightarrow{AD},\,\overrightarrow{AE})$.

1. Déterminer les coordonnées des vecteurs $\overrightarrow{GM}$ et $\overrightarrow{AH}$ et montrer qu'ils ne sont pas colinéaires.
2.
   1. Justifier qu'une représentation paramétrique de la droite $(GM)$ est :

      $$\begin{cases}x=1+t\\
      y=1-t\\
      z=1-t\end{cases}\quad\text{avec }t\in\mathbb{R}.$$
   2. On admet qu'une représentation paramétrique de la droite $(AH)$ est :

      $$\begin{cases}x=0\\
      y=k\\
      z=k\end{cases}\quad\text{avec }k\in\mathbb{R}.$$

      Montrer que le point d'intersection de $(GM)$ et $(AH)$, que l'on nommera $N$, a pour coordonnées $(0\,;\,2\,;\,2)$.
3.
   1. Montrer que le triangle $AMN$ est un triangle rectangle en $A$.
   2. Calculer l'aire de ce triangle.
4. Soit $J$ le centre de la face $BCGF$.
   1. Déterminer les coordonnées du point $J$.
   2. Montrer que le vecteur $\overrightarrow{FJ}$ est un vecteur normal au plan $(AMN)$.
   3. Montrer que $J$ appartient au plan $(AMN).$ En déduire qu'il est le projeté orthogonal du point $F$ sur le plan $(AMN)$.
5. On rappelle que le volume $\mathcal{V}$ d'un tétraèdre ou d'une pyramide est donné par la formule :

   $$\mathcal{V}=\dfrac{1}{3}\times\mathcal{B}\times h,$$

   $\mathcal{B}$ étant l'aire d'une base et $h$ la hauteur relative à cette base.

   Montrer que le volume du tétraèdre $AMNF$ est le double du volume de la pyramide $BCGFM$.

```figure
fenetre: -5.3 ; 5 ; -2.8 ; 2.8
taille: grande
description: Repère de l'espace en perspective, d'origine O, avec les vecteurs i, j et k sur les trois axes. Le point A est sur l'axe de i, le point B sur l'axe de j, le point C au bout du vecteur k. Le triangle ABC est tracé. Le point K est sur le segment [AB], plus près de B, et le segment [CK] est tracé.
---
O = point(0, 0, etiquette="bas", forme="point")
A = point(-4.03, -2.02, etiquette="haut-gauche")
B = point(3.73, -0.77, etiquette="haut-droite")
C = point(0, 2, etiquette="haut-gauche")
K = point(1.79, -1.08, etiquette="bas")
P = point(-4.9, -2.456, visible=faux)
Q = point(4.7, -0.97, visible=faux)
R = point(0, 2.6, visible=faux)
a1 = segment(O, P)
a2 = segment(O, Q)
a3 = segment(O, R)
s1 = segment(A, B)
s2 = segment(B, C)
s3 = segment(C, A)
s4 = segment(C, K)
i = vecteur(-1.163, -0.583, ancre=(0, 0), couleur="bleu")
j = vecteur(1.865, -0.385, ancre=(0, 0), couleur="bleu")
k = vecteur(0, 2, ancre=(0, 0), couleur="bleu")
texte(-0.95, 0.05, "i⃗")
texte(0.45, 0.25, "j⃗")
texte(-0.4, 1, "k⃗")
```

L'espace est muni d'un repère orthonormé $(O\,;\vec{i},\vec{j},\vec{k})$.

On considère les points $A\left(2\sqrt{3}\,;\,0\,;\,0\right)$, $B(0\,;\,2\,;\,0)$, $C(0\,;\,0\,;\,1)$ et $K\left(\dfrac{\sqrt{3}}{2}\,;\,\dfrac{3}{2}\,;\,0\right)$.

1. Justifier qu'une représentation paramétrique de la droite $(CK)$ est :

   $$\begin{cases}x=\tfrac{\sqrt{3}}{2}t\\
   y=\tfrac{3}{2}t\\
   z=-t+1\end{cases}\quad(t\in\mathbb{R}).$$
2. Soit $M(t)$ un point de la droite $(CK)$ paramétrée par un réel $t$.

   Établir que $OM(t)=\sqrt{4t^2-2t+1}$.
3. Soit $f$ la fonction définie et dérivable sur $\mathbb{R}$ par $f(t)=OM(t)$.
   1. Étudier les variations de la fonction $f$ sur $\mathbb{R}$.
   2. En déduire la valeur de $t$ pour laquelle $f$ atteint son minimum.
4. En déduire que le point $H\left(\dfrac{\sqrt{3}}{8}\,;\,\dfrac{3}{8}\,;\,\dfrac{3}{4}\right)$ est le projeté orthogonal du point $O$ sur la droite $(CK)$.
5. Démontrer, à l'aide de l'outil produit scalaire, que le point $H$ est l'orthocentre (intersection des hauteurs d'un triangle) du triangle $ABC$.
6.
   1. Démontrer que la droite $(OH)$ est orthogonale au plan $(ABC)$.
   2. En déduire une équation du plan $(ABC)$.
7. Calculer, en unité d'aire, l'aire du triangle $ABC$.

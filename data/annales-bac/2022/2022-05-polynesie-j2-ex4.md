On considère le cube $ABCDEFGH$ d'arête de longueur $1$.

L'espace est muni du repère orthonormé $(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE})$. Le point $I$ est le milieu du segment $[EF]$, $K$ le centre du carré $ADHE$ et $O$ le milieu du segment $[AG]$.

```figure
fenetre: -0.3 ; 8.3 ; -0.7 ; 7.6
taille: moyenne
description: Cube ABCDEFGH en perspective, la face ABFE devant. I est le milieu de l'arête [EF], K le centre de la face de gauche ADHE et O le milieu de [AG]. Les segments [AI] et [IG] sont en trait plein. Le segment [AG] et les arêtes cachées [AD], [DC] et [DH] sont en tirets.
---
A = point(0.5, 0.4, etiquette="bas-gauche")
B = point(5.5, 0, etiquette="bas-droite")
C = point(7.5, 1.4, etiquette="droite")
D = point(2.5, 1.8, etiquette="haut-droite")
E = point(0.5, 5.4, etiquette="haut-gauche")
F = point(5.5, 5, etiquette="haut")
G = point(7.5, 6.4, etiquette="haut-droite")
H = point(2.5, 6.8, etiquette="haut")
I = point(3, 5.2, etiquette="haut")
K = point(1.5, 3.6, etiquette="gauche")
O = point(4, 3.4, etiquette="bas-droite")
s1 = segment(A, B)
s2 = segment(B, F)
s3 = segment(F, E)
s4 = segment(E, A)
s5 = segment(B, C)
s6 = segment(C, G)
s7 = segment(G, F)
s8 = segment(G, H)
s9 = segment(H, E)
s10 = segment(A, D, trait="tirets")
s11 = segment(D, C, trait="tirets")
s12 = segment(D, H, trait="tirets")
t1 = segment(A, I)
t2 = segment(I, G)
t3 = segment(A, G, trait="tirets")
```

*Le but de l'exercice est de calculer de deux manières différentes, la distance du point* $B$ *au plan* $(AIG)$.

**Partie 1. Première méthode**

1. Donner, sans justification, les coordonnées des points $A$, $B$, et $G$.

   On admet que les points $I$ et $K$ ont pour coordonnées $I\left(\dfrac{1}{2}\,;\,0\,;\,1\right)$ et $K\left(0\,;\,\dfrac{1}{2}\,;\,\dfrac{1}{2}\right)$.
2. Démontrer que la droite $(BK)$ est orthogonale au plan $(AIG)$.
3. Vérifier qu'une équation cartésienne du plan $(AIG)$ est : $2x-y-z=0$.
4. Donner une représentation paramétrique de la droite $(BK)$.
5. En déduire que le projeté orthogonal $L$ du point $B$ sur le plan $(AIG)$ a pour coordonnées $L\left(\dfrac{1}{3}\,;\,\dfrac{1}{3}\,;\,\dfrac{1}{3}\right)$.
6. Déterminer la distance du point $B$ au plan $(AIG)$.

**Partie 2. Deuxième méthode**

*On rappelle que le volume* $V$ *d'une pyramide est donné par la formule* $V=\dfrac{1}{3}\times b\times h$, *où* $b$ *est l'aire d'une base et* $h$ *la hauteur associée à cette base.*

1.
   1. Justifier que dans le tétraèdre $ABIG$, $[GF]$ est la hauteur relative à la base $AIB.$
   2. En déduire le volume du tétraèdre $ABIG$.
2. On admet que $AI=IG=\dfrac{\sqrt{5}}{2}$ et que $AG=\sqrt{3}$.

   Démontrer que l'aire du triangle isocèle $AIG$ est égale à $\dfrac{\sqrt{6}}{4}$ unité d'aire.
3. En déduire la distance du point $B$ au plan $(AIG)$.

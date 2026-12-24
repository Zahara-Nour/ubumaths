Dans la figure ci-dessous, $ABCDEFGH$ est un parallélépipède rectangle tel que $AB=5$, $AD=3$ et $AE=2$.

L'espace est muni d'un repère orthonormé d'origine $A$ dans lequel les points $B$, $D$ et $E$ ont respectivement pour coordonnées $(5\,;\,0\,;\,0),$ $(0\,;\,3\,;\,0)$ et $(0\,;\,0\,;\,2)$.

```figure
fenetre: -0.4 ; 9 ; -0.5 ; 5
taille: grande
description: Parallélépipède rectangle ABCDEFGH en perspective, la face ABFE devant : A en bas à gauche, B en bas à droite, E au-dessus de A et F au-dessus de B. La face DCGH est derrière. Les arêtes cachées [AD], [DC] et [DH] sont en tirets. M est un point de l'arête [GH], plus proche de H que de G. Les côtés du triangle AMC sont en tirets rouges.
---
A = point(0.2, 0.2, etiquette="bas-gauche")
B = point(7.2, 0.2, etiquette="bas-droite")
C = point(8.6, 1.6, etiquette="droite")
D = point(1.6, 1.6, etiquette="haut-gauche")
E = point(0.2, 3, etiquette="gauche")
F = point(7.2, 3, etiquette="haut-gauche")
G = point(8.6, 4.4, etiquette="haut-droite")
H = point(1.6, 4.4, etiquette="haut-gauche")
M = point(3, 4.4, etiquette="haut")
s1 = segment(A, B)
s2 = segment(B, C)
s3 = segment(C, G)
s4 = segment(G, H)
s5 = segment(H, E)
s6 = segment(E, F)
s7 = segment(F, G)
s8 = segment(F, B)
s9 = segment(A, E)
s10 = segment(A, D, trait="tirets")
s11 = segment(D, C, trait="tirets")
s12 = segment(D, H, trait="tirets")
t1 = segment(A, M, trait="tirets", couleur="rouge")
t2 = segment(M, C, trait="tirets", couleur="rouge")
t3 = segment(A, C, trait="tirets", couleur="rouge")
```

1.
   1. Donner, dans le repère considéré, les coordonnées des points $H$ et $G$.
   2. Donner une représentation paramétrique de la droite $(GH)$.
2. Soit $M$ un point du segment $[GH]$ tel que $\overrightarrow{HM}\,=k\,\overrightarrow{HG}$ avec $k$ un nombre réel de l'intervalle $[0\,;\,1]$.
   1. Justifier que les coordonnées de $M$ sont $(5k\,;\,3\,;\,2)$.
   2. En déduire que $\overrightarrow{AM}\,\cdot\,\overrightarrow{CM}\,=25k^2-25k+4$.
   3. Déterminer les valeurs de $k$ pour lesquelles $AMC$ est un triangle rectangle en $M$.

Dans toute la suite de l'exercice, on considère que le point $M$ a pour coordonnées $(1\,;\,3\,;\,2)$.

On admet que le triangle $AMC$ est rectangle en $M$.

On rappelle que le volume d'un tétraèdre est donné par la formule $\dfrac{1}{3}\times\;\text{Aire de la base}\;\times\,h$ où $h$ est la hauteur relative à la base.

3. On considère le point $K$ de coordonnées $(1\,;\,3\,;\,0)$.
   1. Déterminer une équation cartésienne du plan $(ACD)$.
   2. Justifier que le point $K$ est le projeté orthogonal du point $M$ sur le plan $(ACD)$.
   3. En déduire le volume du tétraèdre $MACD$.
4. On note $P$ le projeté orthogonal du point $D$ sur le plan $(AMC)$.

   Calculer la distance $DP$ ; en donner une valeur arrondie à $10^{-1}$.

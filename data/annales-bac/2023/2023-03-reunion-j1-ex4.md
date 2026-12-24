On considère le cube $ABCDEFGH$ ci-dessous tel que $AB=1$.

On note $M$ le centre de la face $BCGF$ et $N$ le centre de la face $EFGH$.

```figure
fenetre: -0.5 ; 6.5 ; -0.4 ; 5.8
taille: moyenne
description: Cube ABCDEFGH en perspective. La face EFGH est devant, la face ABCD derrière, la face ABFE au-dessus. A, B, E et F sont en haut ; D, C, H et G sont en bas. Les arêtes cachées [DA], [DC] et [DH] sont en tirets.
---
A = point(2, 5.1, etiquette="haut")
B = point(5.7, 5.1, etiquette="haut")
C = point(5.7, 1.4, etiquette="droite")
D = point(2, 1.4, etiquette="bas-droite")
E = point(0.3, 4, etiquette="gauche")
F = point(4, 4, etiquette="haut")
G = point(4, 0.3, etiquette="bas-droite")
H = point(0.3, 0.3, etiquette="bas-gauche")
s1 = segment(E, F)
s2 = segment(F, G)
s3 = segment(G, H)
s4 = segment(H, E)
s5 = segment(E, A)
s6 = segment(A, B)
s7 = segment(B, F)
s8 = segment(B, C)
s9 = segment(C, G)
s10 = segment(D, A, trait="tirets")
s11 = segment(D, C, trait="tirets")
s12 = segment(D, H, trait="tirets")
```

On se place dans le repère orthonormé $(D\,;\overrightarrow{DH},\overrightarrow{DC},\overrightarrow{DA})$.

1. Donner sans justifier les coordonnées des points $F$ et $C$.
2. Calculer les coordonnées des points $M$ et $N$.
3.
   1. Démontrer que le vecteur $\overrightarrow{AG}$ est normal au plan $(HFC)$.
   2. En déduire une équation cartésienne du plan $(HFC)$.
4. Déterminer une représentation paramétrique de la droite $(AG)$.
5. Démontrer que le point $R$ de coordonnées $\left(\dfrac{2}{3}\,;\,\dfrac{2}{3}\,;\,\dfrac{1}{3}\right)$ est le projeté orthogonal du point $G$ sur le plan $(HFC)$.
6. On admet qu'une représentation paramétrique de la droite $(FG)$ est :

   $$\begin{cases}x=1\\
   y=1\\
   z=t\end{cases}\quad(t\in\mathbb{R}).$$

   Démontrer qu'il existe un unique point $K$ sur la droite $(FG)$ tel que le triangle $KMN$ soit rectangle en $K$.
7. Quelle fraction du volume du cube $ABCDEFGH$ le volume du tétraèdre $FNKM$ représente-t-il ?

Le cube $ABCDEFGH$ a pour arête $1~\text{cm}$.

Le point $I$ est le milieu du segment $[AB]$ et le point $J$ est le milieu du segment $[CG]$.

```figure
fenetre: -0.4 ; 6 ; -0.4 ; 7
taille: moyenne
description: Cube ABCDEFGH en perspective, la face ABFE devant. Les arêtes cachées [AD], [DC] et [DH] sont en tirets. I est le milieu de [AB] et J celui de [CG].
---
A = point(0.3, 0.3, etiquette="bas-gauche")
B = point(4.3, 0.3, etiquette="bas-droite")
C = point(5.3, 2.3, etiquette="droite")
D = point(1.3, 2.3, etiquette="bas-droite")
E = point(0.3, 4.3, etiquette="gauche")
F = point(4.3, 4.3, etiquette="haut-gauche")
G = point(5.3, 6.3, etiquette="haut")
H = point(1.3, 6.3, etiquette="haut")
I = point(2.3, 0.3, etiquette="bas")
J = point(5.3, 4.3, etiquette="droite")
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
```

On se place dans le repère orthonormé $(A\,;\overrightarrow{AB},\,\overrightarrow{AD},\,\overrightarrow{AE})$.

1. Donner les coordonnées des points $I$ et $J$.
2. Montrer que le vecteur $\overrightarrow{EJ}$ est normal au plan $(FHI)$.
3. Montrer qu'une équation cartésienne du plan $(FHI)$ est $-2x-2y+z+1=0$.
4. Déterminer une représentation paramétrique de la droite $(EJ)$.
5.
   1. On note $K$ le projeté orthogonal du point $E$ sur le plan $(FHI)$. Calculer ses coordonnées.
   2. Montrer que le volume de la pyramide $EFHI$ est $\dfrac{1}{6}~\text{cm}^3$.

      *On pourra utiliser le point $L$, milieu du segment $[EF]$. On admet que ce point est le projeté orthogonal du point $I$ sur le plan $(EFH)$.*
   3. Déduire des deux questions précédentes l'aire du triangle $FHI$.

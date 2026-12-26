On considère le cube $ABCDEFGH$ d'arête $1$.

On appelle $I$ le point d'intersection du plan $(GBD)$ avec la droite $(EC)$.

L'espace est rapporté au repère orthonormé $(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE})$.

```figure
fenetre: -1.1 ; 7.1 ; -0.7 ; 5.7
taille: grande
description: Cube ABCDEFGH en perspective, la face ABFE devant. Les arêtes cachées [AD], [DC] et [DH] sont en tirets. Le triangle BDG est tracé, avec [BG] en trait plein, [BD] et [DG] en tirets. La droite (EC) traverse le cube et rencontre le plan (GBD) au point I. Le point J est au milieu de [BD].
---
A = point(0, 0, etiquette="bas")
B = point(4.2, 0, etiquette="bas")
C = point(5.9, 1, etiquette="bas")
D = point(1.7, 1, etiquette="bas")
E = point(0, 4, etiquette="haut")
F = point(4.2, 4, etiquette="haut")
G = point(5.9, 5, etiquette="haut")
H = point(1.7, 5, etiquette="haut")
I = point(3.933, 2, etiquette="bas-gauche")
J = point(2.95, 0.5, etiquette="bas-gauche")
s1 = segment(A, B)
s2 = segment(B, C)
s3 = segment(C, G)
s4 = segment(G, H)
s5 = segment(H, E)
s6 = segment(E, A)
s7 = segment(E, F)
s8 = segment(F, G)
s9 = segment(F, B)
s10 = segment(A, D, trait="tirets")
s11 = segment(D, C, trait="tirets")
s12 = segment(D, H, trait="tirets")
s13 = segment(B, G)
s14 = segment(B, D, trait="tirets")
s15 = segment(D, G, trait="tirets")
s16 = segment(E, C, trait="tirets")
s17 = segment(E, point(-0.9, 4.458, visible=faux))
s18 = segment(C, point(6.9, 0.4915, visible=faux))
```

1. Donner dans ce repère les coordonnées des points $E$, $C$, $G$.
2. Déterminer une représentation paramétrique de la droite $(EC)$.
3. Démontrer que la droite $(EC)$ est orthogonale au plan $(GBD)$.
4.
   1. Justifier qu'une équation cartésienne du plan $(GBD)$ est :

      $$x+y-z-1=0.$$
   2. Montrer que le point $I$ a pour coordonnées $\left(\dfrac{2}{3}\,;\,\dfrac{2}{3}\,;\,\dfrac{1}{3}\right)$.
   3. En déduire que la distance du point $E$ au plan $(GBD)$ est égale à $\dfrac{2\sqrt{3}}{3}$.
5.
   1. Démontrer que le triangle $BDG$ est équilatéral.
   2. Calculer l'aire du triangle $BDG$. On pourra utiliser le point $J$, milieu du segment $[BD]$.
6. Justifier que le volume du tétraèdre $EGBD$ est égal à $\dfrac{1}{3}$.

   *On rappelle que le volume d'un tétraèdre est donné par $V=\dfrac{1}{3}\mathcal{B}h$ où $\mathcal{B}$ est l'aire d'une base du tétraèdre et $h$ est la hauteur relative à cette base.*

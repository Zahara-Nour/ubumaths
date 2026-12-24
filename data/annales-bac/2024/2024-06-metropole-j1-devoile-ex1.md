On considère un repère orthonormé $(A\,;\vec{i},\vec{j},\vec{k})$ de l'espace dans lequel on place les points $B(4\,;\,0\,;\,0)$, $D(0\,;\,4\,;\,0)$, $E(0\,;\,0\,;\,4)$ et les points $C$, $F$, $G$ et $H$ de sorte que le solide $ABCDEFGH$ soit un cube.

```figure
fenetre: -0.4 ; 8.8 ; -0.3 ; 9.1
taille: grande
description: Cube ABCDEFGH en perspective, la face ABFE devant. Les arêtes cachées [AD], [DC] et [DH] sont en tirets. I est le milieu de [EF] et K celui de [AD]. La droite (IC) traverse le cube : elle est en tirets à l'intérieur. Les vecteurs i, j et k partent de A, le long de [AB], [AD] et [AE].
---
A = point(0.5, 0.5, etiquette="bas-gauche")
B = point(6.1, 0.5, etiquette="bas")
C = point(7.9, 2.4, etiquette="haut-droite")
D = point(2.3, 2.4, etiquette="haut-droite")
E = point(0.5, 6.1, etiquette="gauche")
F = point(6.1, 6.1, etiquette="droite")
G = point(7.9, 8, etiquette="haut-droite")
H = point(2.3, 8, etiquette="haut")
I = point(3.3, 6.1, etiquette="haut-droite")
K = point(1.4, 1.45, etiquette="haut-gauche")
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
s13 = segment(E, point(0.5, 8.7, visible=faux))
U = point(1.7, 7.387, visible=faux)
s14 = segment(point(0, 8.754, visible=faux), U)
s15 = segment(U, C, trait="tirets")
s16 = segment(C, point(8.4, 1.998, visible=faux))
i = vecteur(A, point(1.9, 0.5, visible=faux), couleur="noir", epaisseur=2.5)
j = vecteur(A, point(0.95, 0.975, visible=faux), couleur="noir", epaisseur=2.5)
k = vecteur(A, point(0.5, 1.9, visible=faux), couleur="noir", epaisseur=2.5)
texte(1.3, 0.1, "i⃗")
texte(1.15, 0.85, "j⃗")
texte(0.15, 1.4, "k⃗")
```

1. Donner les coordonnées des points $C$, $F$, $G$ et $H$.
2. On considère le point $I$ milieu de l'arête $[EF]$.

   Montrer qu'une représentation paramétrique de la droite $(IC)$ est donnée par :

   $$\begin{cases}x=2+2t\\
   y=4t\\
   z=4-4t\end{cases}\quad\text{où }t\in\mathbb{R}.$$
3. On désigne par $\mathcal{P}$ le plan orthogonal à la droite $(IC)$ passant par le point $G$, et par $J$ l'intersection de $\mathcal{P}$ avec $(IC)$.
   1. Démontrer qu'une équation cartésienne du plan $\mathcal{P}$ est donnée par :

      $$x+2y-2z-4=0.$$
   2. Justifier que $J$ a pour coordonnées $\left(\dfrac{28}{9}\,;\,\dfrac{20}{9}\,;\,\dfrac{16}{9}\right)$.

      Que représente $J$ par rapport à $C$ ?
   3. Vérifier que le point $K(0\,;\,2\,;\,0)$ appartient au plan $\mathcal{P}$.
   4. Justifier que $(BK)$ est l'intersection des plans $\mathcal{P}$ et $(ABC)$.
4. On rappelle que le volume d'une pyramide est donné par la formule $V=\dfrac{B\times h}{3}$, où $B$ est l'aire d'une base et $h$ la longueur de la hauteur relative à cette base.
   1. Déterminer le volume de la pyramide $CBKG$.
   2. En déduire que l'aire du triangle $BKG$ est égale à $12$.
   3. Justifier que la droite $(BG)$ est incluse dans $\mathcal{P}$.
   4. On note $I'$ un point de l'arête $[EF]$, et $P'$ le plan orthogonal à la droite $(I'C)$ passant par $G$.

      Peut-on affirmer que la droite $(BG)$ est incluse dans $P'$ ?

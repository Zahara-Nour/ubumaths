Dans l'espace, on considère le cube $ABCDEFGH$ d'arête de longueur égale à $1.$

On munit l'espace du repère orthonormé $\left(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE}\right).$

On considère le point $M$ tel que $\overrightarrow{BM}\,=\dfrac{1}{3}\overrightarrow{BH}.$

```figure
fenetre: -4.4 ; 5 ; -3.1 ; 5.9
taille: moyenne
description: Cube ABCDEFGH en perspective, le sommet G devant et le sommet A au fond. Les axes x, y et z partent de A et portent les arêtes [AB], [AD] et [AE]. Le segment [BH] est en tirets ; le point M est sur ce segment, au tiers à partir de B.
---
vx = vecteur(-4, -1.94, ancre=(0, 0), couleur="noir")
vy = vecteur(4.5, -1.74, ancre=(0, 0), couleur="noir")
vz = vecteur(0, 5.4, ancre=(0, 0), couleur="noir")
A = point(0, 0, etiquette="bas")
B = point(-2.4, -1.16, etiquette="bas")
C = point(0.5, -2.4, etiquette="bas")
D = point(2.85, -1.1, etiquette="bas")
E = point(0, 3.6, etiquette="haut-droite")
F = point(-2.4, 2.3, etiquette="gauche")
G = point(0.5, 1.06, etiquette="haut")
H = point(2.85, 2.6, etiquette="droite")
s1 = segment(B, C)
s2 = segment(C, D)
s3 = segment(D, H)
s4 = segment(H, E)
s5 = segment(E, F)
s6 = segment(F, B)
s7 = segment(F, G)
s8 = segment(G, H)
s9 = segment(G, C)
s10 = segment(B, H, trait="tirets")
M = point(-0.65, 0.093, etiquette="haut-gauche")
texte(-4.1, -1.6, "x")
texte(4.6, -1.35, "y")
texte(0.35, 5.4, "z")
```

1. Par lecture graphique, donner les coordonnées des points $B$, $D$, $E$, $G$ et $H.$
2.
   1. Quelle est la nature du triangle $EGD$ ? Justifier la réponse.
   2. On admet que l'aire d'un triangle équilatéral de côté $c$ est égale à $\dfrac{\sqrt{3}}{4}c^2.$

      Montrer que l'aire du triangle $EGD$ est égale à $\dfrac{\sqrt{3}}{2}.$
3. Démontrer que les coordonnées de $M$ sont $\left(\dfrac{2}{3}\,;\,\dfrac{1}{3}\,;\,\dfrac{1}{3}\right).$
4.
   1. Justifier que le vecteur $\vec{n}\,(-1\,;\,1\,;\,1)$ est normal au plan $(EGD).$
   2. En déduire qu'une équation cartésienne du plan $(EGD)$ est : $-x+y+z-1=0.$
   3. Soit $\mathcal{D}$ la droite orthogonale au plan $(EGD)$ et passant par le point $M.$

      Montrer qu'une représentation paramétrique de cette droite est :

      $$\mathcal{D}:\begin{cases}x=\tfrac{2}{3}-t\\
      y=\tfrac{1}{3}+t\\
      z=\tfrac{1}{3}+t\end{cases},\ t\in\mathbb{R}$$
5. Le cube $ABCDEFGH$ est représenté ci-dessous selon une vue qui permet de mieux percevoir la pyramide $GEDM$, en gris sur la figure :

   ```figure
   fenetre: -6.9 ; 2.7 ; -0.7 ; 7.2
   taille: moyenne
   description: Le même cube vu d'un autre côté, le sommet A devant et le sommet C au fond. La pyramide GEDM est en gris. Les segments [DE] et [EG] sont en trait plein épais ; les segments [GD], [GM], [DM] et [ME] sont en tirets, ainsi que les arêtes cachées [BC], [CD] et [CG].
   ---
   g1 = polygone(point(-4.2, 0.6, visible=faux), point(-0.5, 2.6, visible=faux), point(0, 4.2, visible=faux), point(-2.9, 6.2, visible=faux), couleur="gris", remplissage="gris", opacite_fond=0.25, epaisseur=0)
   g2 = polygone(point(-2.9, 6.2, visible=faux), point(-4.2, 0.6, visible=faux), point(-0.5, 2.6, visible=faux), couleur="gris", remplissage="gris", opacite_fond=0.4, epaisseur=0)
   vx = vecteur(1.93, 2.3, ancre=(0, 0), couleur="noir")
   vy = vecteur(-6.3, 0.9, ancre=(0, 0), couleur="noir")
   vz = vecteur(0, 6.4, ancre=(0, 0), couleur="noir")
   A = point(0, 0, etiquette="bas")
   B = point(1.3, 1.55, etiquette="droite")
   C = point(-2.9, 2.1, etiquette="haut-gauche")
   D = point(-4.2, 0.6, etiquette="bas")
   E = point(0, 4.2, etiquette="droite")
   F = point(1.3, 5.8, etiquette="droite")
   G = point(-2.9, 6.2, etiquette="haut")
   H = point(-4.2, 4.6, etiquette="gauche")
   M = point(-0.5, 2.6, etiquette="bas")
   s1 = segment(B, F)
   s2 = segment(F, G)
   s3 = segment(G, H)
   s4 = segment(H, D)
   s5 = segment(H, E)
   s6 = segment(E, F)
   s7 = segment(B, C, trait="tirets")
   s8 = segment(C, G, trait="tirets")
   s9 = segment(C, D, trait="tirets")
   t1 = segment(D, E, epaisseur=3)
   t2 = segment(E, G, epaisseur=3)
   t3 = segment(G, D, trait="tirets", epaisseur=3)
   t4 = segment(G, M, trait="tirets", epaisseur=3)
   t5 = segment(D, M, trait="tirets", epaisseur=3)
   t6 = segment(M, E, trait="tirets", epaisseur=3)
   texte(2.25, 2.35, "x")
   texte(-6.4, 1.3, "y")
   texte(0.35, 6.4, "z")
   ```

   Le but de cette question est de calculer le volume de la pyramide $GEDM.$

   1. Soit $K$, le pied de la hauteur de la pyramide $GEDM$ issue du point $M.$

      Démontrer que les coordonnées du point $K$ sont $\left(\dfrac{1}{3}\,;\,\dfrac{2}{3}\,;\,\dfrac{2}{3}\right).$
   2. En déduire le volume de la pyramide $GEDM.$

      *On rappelle que le volume $V$ d'une pyramide est donné par la formule $V=\dfrac{b\times h}{3}$ où $b$ désigne l'aire d'une base et $h$ la hauteur associée.*

L'espace est muni d'un repère orthonormé $(O\,;\vec{i},\vec{j},\vec{k}).$

On considère les trois points $A(3\,;\,0\,;\,0)$, $B(0\,;\,2\,;\,0)$ et $C(0\,;\,0\,;\,2).$

```figure
fenetre: -2.6 ; 3.3 ; -2.3 ; 2.8
description: Repère de l'espace en perspective, d'origine O, avec le vecteur i vers l'avant à gauche, le vecteur j vers la droite et le vecteur k vers le haut. Le point A est sur l'axe de i, le point B sur l'axe de j et le point C sur l'axe de k.
---
O = point(0, 0, etiquette="bas-droite", forme="point")
A = point(-1.8, -1.8, etiquette="haut-gauche", forme="point")
B = point(2, 0, etiquette="haut", forme="point")
C = point(0, 2, etiquette="gauche", forme="point")
P = point(-2, -2, visible=faux)
Q = point(3, 0, visible=faux)
R = point(0, 2.5, visible=faux)
a1 = segment(O, P)
a2 = segment(O, Q)
a3 = segment(O, R)
i = vecteur(-0.6, -0.6, ancre=(0, 0), epaisseur=3)
j = vecteur(1, 0, ancre=(0, 0), epaisseur=3)
k = vecteur(0, 1, ancre=(0, 0), epaisseur=3)
texte(-0.6, -0.1, "i⃗")
texte(0.55, 0.4, "j⃗")
texte(-0.3, 0.65, "k⃗")
```

L'objectif de cet exercice est de démontrer la propriété suivante :

« Le carré de l'aire du triangle $ABC$ est égal à la somme des carrés des aires des trois autres faces du tétraèdre $OABC.$ »

**Partie 1 : Distance du point $O$ au plan $(ABC)$**

1. Démontrer que le vecteur $\vec{n}\,(2\,;\,3\,;\,3)$ est normal au plan $(ABC).$
2. Démontrer qu'une équation cartésienne du plan $(ABC)$ est : $2x+3y+3z-6=0.$
3. Donner une représentation paramétrique de la droite $d$ passant par $O$ et de vecteur directeur $\vec{n}.$
4. On note $H$ le point d'intersection de la droite $d$ et du plan $(ABC).$

   Déterminer les coordonnées du point $H.$
5. En déduire que la distance du point $O$ au plan $(ABC)$ est égale à $\dfrac{3\sqrt{22}}{11}.$

**Partie 2 : Démonstration de la propriété**

1. Démontrer que le volume du tétraèdre $OABC$ est égal à $2.$
2. En déduire que l'aire du triangle $ABC$ est égale à $\sqrt{22}.$
3. Démontrer que pour le tétraèdre $OABC$, « le carré de l'aire du triangle $ABC$ est égal à la somme des carrés des aires des trois autres faces du tétraèdre ».

On rappelle que le volume d'un tétraèdre est donné par $V=\dfrac{1}{3}B\times h$ où $B$ est l'aire d'une base du tétraèdre et $h$ est la hauteur relative à cette base.

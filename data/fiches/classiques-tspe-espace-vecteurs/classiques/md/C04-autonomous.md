Une grande diagonale d'un cube joint deux sommets opposés. Deux plans, qui passent chacun par trois sommets, la coupent. En quels points ?

Soit $ABCDEFGH$ un cube : $ABCD$ est la face du bas, et $E$, $F$, $G$ et $H$ sont au-dessus de $A$, $B$, $C$ et $D$. On s'intéresse à la diagonale $[AG]$ et aux plans $(BDE)$ et $(CFH)$.

```figure
fenetre: -2.23 ; 4.55 ; -1.99 ; 4.55
taille: moyenne
description: Le cube ABCDEFGH en perspective, en gris, avec ABCD en bas. La diagonale [AG] est tracée en tirets noirs, le triangle BDE en tirets bleus, le triangle CFH en trait plein orange.
---
segment(point(0, 0, visible=faux), point(-1.68, -1.44, visible=faux), couleur="gris", trait="tirets")
segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="gris", trait="tirets")
segment(point(0, 0, visible=faux), point(0, 4, visible=faux), couleur="gris", trait="tirets")
segment(point(-1.68, -1.44, visible=faux), point(2.32, -1.44, visible=faux), couleur="gris")
segment(point(-1.68, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), couleur="gris")
segment(point(2.32, -1.44, visible=faux), point(4, 0, visible=faux), couleur="gris")
segment(point(2.32, -1.44, visible=faux), point(2.32, 2.56, visible=faux), couleur="gris")
segment(point(4, 0, visible=faux), point(4, 4, visible=faux), couleur="gris")
segment(point(0, 4, visible=faux), point(-1.68, 2.56, visible=faux), couleur="gris")
segment(point(0, 4, visible=faux), point(4, 4, visible=faux), couleur="gris")
segment(point(-1.68, 2.56, visible=faux), point(2.32, 2.56, visible=faux), couleur="gris")
segment(point(2.32, 2.56, visible=faux), point(4, 4, visible=faux), couleur="gris")
segment(point(-1.68, -1.44, visible=faux), point(4, 0, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
segment(point(4, 0, visible=faux), point(0, 4, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
segment(point(-1.68, -1.44, visible=faux), point(0, 4, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
segment(point(2.32, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), couleur="orange", epaisseur=2)
segment(point(-1.68, 2.56, visible=faux), point(4, 4, visible=faux), couleur="orange", epaisseur=2)
segment(point(2.32, -1.44, visible=faux), point(4, 4, visible=faux), couleur="orange", epaisseur=2)
segment(point(0, 0, visible=faux), point(2.32, 2.56, visible=faux), couleur="noir", epaisseur=2, trait="tirets")
A = point(0, 0, couleur="noir", etiquette="haut-gauche")
B = point(-1.68, -1.44, couleur="noir", etiquette="bas-gauche")
C = point(2.32, -1.44, couleur="noir", etiquette="bas-droite")
D = point(4, 0, couleur="noir", etiquette="bas-droite")
E = point(0, 4, couleur="noir", etiquette="haut-gauche")
F = point(-1.68, 2.56, couleur="noir", etiquette="haut-gauche")
G = point(2.32, 2.56, couleur="noir", etiquette="haut-gauche")
H = point(4, 4, couleur="noir", etiquette="haut-droite")
```

**Rappel.** Le centre de gravité d'un triangle $BDE$ est le seul point $P$ tel que $\overrightarrow{PB}+\overrightarrow{PD}+\overrightarrow{PE}=\vec{0}$.

1. Soit $P$ le centre de gravité du triangle $BDE$. Démontrer que $\overrightarrow{AP}=\dfrac{1}{3}\overrightarrow{AG}$, et que $P$ est le seul point commun à la droite $(AG)$ et au plan $(BDE)$.
2. Soit $Q$ le centre de gravité du triangle $CFH$.
   a. Démontrer que les plans $(BDE)$ et $(CFH)$ coupent la diagonale $[AG]$ en trois segments de même longueur.
   b. Démontrer que ces deux plans sont strictement parallèles.
3. Ces résultats restent-ils vrais dans un pavé droit ? On donne $AB=3$ cm, $AD=4$ cm et $AE=12$ cm : calculer $AG$ et $AP$.
4. On revient au cube, d'arête $a$.
   a. Calculer $AP$ et $BP$ en fonction de $a$. Démontrer que les droites $(AP)$ et $(BP)$ sont perpendiculaires.
   b. Les plans $(BDE)$ et $(CFH)$ découpent le cube en trois morceaux. Calculer le volume de chacun en fonction de $a$.

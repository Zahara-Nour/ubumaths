A space diagonal of a cube joins two opposite vertices. Two planes, each passing through three vertices, cut it. At which points?

Let $ABCDEFGH$ be a cube: $ABCD$ is the bottom face, and $E$, $F$, $G$ and $H$ are above $A$, $B$, $C$ and $D$. We study the diagonal $[AG]$ and the planes $(BDE)$ and $(CFH)$.

```figure
fenetre: -2.23 ; 4.55 ; -1.99 ; 4.55
taille: moyenne
description: The cube ABCDEFGH in perspective, in grey, with ABCD at the bottom. The diagonal [AG] is drawn in black dashes, the triangle BDE in blue dashes, the triangle CFH as an orange solid line.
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

**Reminder.** The centroid of a triangle $BDE$ is the only point $P$ such that $\overrightarrow{PB}+\overrightarrow{PD}+\overrightarrow{PE}=\vec{0}$.

1. Let $P$ be the centroid of the triangle $BDE$. Prove that $\overrightarrow{AP}=\dfrac{1}{3}\overrightarrow{AG}$, and that $P$ is the only point common to the line $(AG)$ and the plane $(BDE)$.
2. Let $Q$ be the centroid of the triangle $CFH$.
   a. Prove that the planes $(BDE)$ and $(CFH)$ cut the diagonal $[AG]$ into three segments of the same length.
   b. Prove that these two planes are strictly parallel.
3. Do these results remain true in a cuboid? Given $AB=3$ cm, $AD=4$ cm and $AE=12$ cm, calculate $AG$ and $AP$.
4. Back to the cube, with edge $a$.
   a. Calculate $AP$ and $BP$ in terms of $a$. Prove that the lines $(AP)$ and $(BP)$ are perpendicular.
   b. The planes $(BDE)$ and $(CFH)$ cut the cube into three pieces. Calculate the volume of each one in terms of $a$.

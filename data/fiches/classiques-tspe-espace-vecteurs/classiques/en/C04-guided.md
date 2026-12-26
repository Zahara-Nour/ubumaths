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

1. Prove that $\overrightarrow{AG}=\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE}$.
2. The plane $(BDE)$. Let $P$ be the point defined by $\overrightarrow{AP}=\dfrac{1}{3}\overrightarrow{AG}$.
   a. Prove that $\overrightarrow{PB}+\overrightarrow{PD}+\overrightarrow{PE}=\vec{0}$. What is $P$ for the triangle $BDE$?
   b. Prove that $\overrightarrow{BP}=\dfrac{1}{3}\left(\overrightarrow{BD}+\overrightarrow{BE}\right)$. Deduce that $P$ lies in the plane $(BDE)$.
   c. Explain why $P$ is the only point common to the line $(AG)$ and the plane $(BDE)$.
3. The plane $(CFH)$. Let $Q$ be the point defined by $\overrightarrow{GQ}=\dfrac{1}{3}\overrightarrow{GA}$.
   a. Express $\overrightarrow{GC}$, $\overrightarrow{GF}$ and $\overrightarrow{GH}$ in terms of $\overrightarrow{AB}$, $\overrightarrow{AD}$ and $\overrightarrow{AE}$. Prove that $\overrightarrow{GC}+\overrightarrow{GF}+\overrightarrow{GH}=\overrightarrow{GA}$.
   b. Deduce that $Q$ is the centroid of the triangle $CFH$ and the only point common to $(AG)$ and $(CFH)$.
   c. Compare the lengths $AP$, $PQ$ and $QG$.
   d. Prove that the planes $(BDE)$ and $(CFH)$ are strictly parallel.
4. What about a cuboid?
   a. In questions 1) to 3), did we use the fact that the edges of the cube have the same length? Conclude.
   b. Let $ABCDEFGH$ be a cuboid such that $AB=3$ cm, $AD=4$ cm and $AE=12$ cm. Calculate $AG$, then $AP$.
5. Back to the cube, with edge $a$.
   a. Prove that $AP=\dfrac{a\sqrt{3}}{3}$.
   b. What kind of triangle is $BDE$? Prove that $BP=\dfrac{a\sqrt{6}}{3}$.
   c. Prove that the lines $(AP)$ and $(BP)$ are perpendicular. What can be said about $(DP)$ and $(EP)$?
6. The planes $(BDE)$ and $(CFH)$ cut the cube with edge $a$ into three pieces. Calculate the volume of each one in terms of $a$.

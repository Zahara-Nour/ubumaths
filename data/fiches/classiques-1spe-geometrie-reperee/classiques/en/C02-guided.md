A ladder of length ~5~ m leans against a vertical wall and slides along the floor. A cat is sitting on one rung and does not move from this rung. What path does it follow?

We choose an orthonormal coordinate system with origin ~O~ at the foot of the wall; the unit is the metre. The foot of the ladder is $A(a\,;0)$ and its top is $B(0\,;b)$, with ~a>=0~ and ~b>=0~.

```figure
fenetre: -0.8 ; 5.6 ; -0.7 ; 5.4
taille: moyenne
description: A vertical wall, the horizontal floor and a ladder in three positions. On the middle position, the foot is A, the top is B and the midpoint is M.
---
O = point(0, 0, etiquette="bas-gauche")
segment(O, point(0, 5.3, visible=faux), couleur="noir", epaisseur=2)
segment(O, point(5.5, 0, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.4, 0, visible=faux), point(0, 4.8, visible=faux), couleur="gris", trait="tirets")
segment(point(4.4, 0, visible=faux), point(0, 2.375, visible=faux), couleur="gris", trait="tirets")
A = point(3.2, 0, etiquette="bas")
B = point(0, 3.842, etiquette="gauche")
segment(A, B, couleur="orange", epaisseur=3)
M = point(1.6, 1.921, etiquette="haut-droite")
texte(-0.5, 5, "wall")
texte(5.1, -0.35, "floor")
```

1. The ladder.
   a. Justify that ~a^2+b^2=25~.
   b. The foot of the ladder moves from ~3~ m to ~4~ m from the wall. By how many metres does the top go down?
   c. Same question when the foot moves from ~4~ m to ~5~ m from the wall.
2. The cat is sitting at the midpoint ~M~ of the ladder.
   a. Express the coordinates of ~M~ in terms of ~a~ and ~b~.
   b. Calculate ~OM~. On which circle does the point ~M~ move?
   c. Find the length ~OM~ again without using coordinates, by considering the triangle ~OAB~ when it is not flat.
   d. Conversely, let $M(x\,;y)$ be a point of this circle with ~x>=0~ and ~y>=0~. Show that the points $A(2x\,;0)$ and $B(0\,;2y)$ are the ends of the ladder in one of its positions, and that ~M~ is then the midpoint of the ladder.
   e. Describe the path followed by the cat when the ladder slides from the vertical position to the horizontal position.
3. The cat is now sitting at the point ~P~ of the ladder which is ~1~ m from the foot ~A~.
   a. Justify that $\overrightarrow{AP}=\dfrac{1}{5}\overrightarrow{AB}$. Deduce that $P\left(\dfrac{4a}{5}\,;\dfrac{b}{5}\right)$.
   b. Show that the coordinates $(x\,;y)$ of ~P~ satisfy $\dfrac{x^2}{16}+y^2=1$.
   c. Conversely, let ~x>=0~ and ~y>=0~ be two numbers such that $\dfrac{x^2}{16}+y^2=1$. For which position of the ladder does the point ~P~ have coordinates $(x\,;y)$?
   d. Where is ~P~ when the ladder is vertical? When it is lying on the floor? Does the point ~P~ move on a circle with centre ~O~?
4. The shape of the path of ~P~. To each point $P(x\,;y)$ of this path, we associate the point $S\left(\dfrac{x}{4}\,;y\right)$.
   a. Show that ~S~ is on the circle with centre ~O~ and radius ~1~.
   b. How can the path of ~P~ be obtained from a quarter of this circle?

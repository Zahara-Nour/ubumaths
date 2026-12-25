This puzzle amused Lewis Carroll, the author of *Alice's Adventures in Wonderland*. A square of side ~8~ is cut into four pieces: two right-angled triangles with sides ~3~ and ~8~, and two right-angled trapeziums with parallel sides ~3~ and ~5~ and height ~5~.

```figure
fenetre: -0.4 ; 8.4 ; -0.4 ; 8.4
taille: petite
grille: 1
description: A square of side 8 units, cut into four pieces. At the top, two right-angled triangles with sides 3 and 8, numbered 1 and 2. At the bottom, two right-angled trapeziums with parallel sides 3 and 5 and height 5, numbered 3 and 4.
---
polygone(point(0, 5, visible=faux), point(8, 5, visible=faux), point(8, 8, visible=faux), couleur="noir", epaisseur=1, remplissage="bleu", opacite_fond=0.35)
polygone(point(0, 5, visible=faux), point(8, 8, visible=faux), point(0, 8, visible=faux), couleur="noir", epaisseur=1, remplissage="orange", opacite_fond=0.35)
polygone(point(0, 0, visible=faux), point(5, 0, visible=faux), point(3, 5, visible=faux), point(0, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="jaune", opacite_fond=0.35)
polygone(point(5, 0, visible=faux), point(8, 0, visible=faux), point(8, 5, visible=faux), point(3, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="vert", opacite_fond=0.35)
texte(5.5, 5.95, "1")
texte(2.5, 7.05, "2")
texte(2, 2.5, "3")
texte(6, 2.5, "4")
```

The same pieces are put together in another way. They seem to form a rectangle of ~13~ by ~5~.

```figure
fenetre: -0.4 ; 13.4 ; -0.4 ; 5.4
taille: moyenne
grille: 1
description: The same four pieces, put together in another way. They seem to form a rectangle of 13 units by 5. At the bottom, triangle 1 then trapezium 3. At the top, trapezium 4 then triangle 2. A thick line follows the diagonal.
---
polygone(point(0, 0, visible=faux), point(8, 0, visible=faux), point(8, 3, visible=faux), couleur="noir", epaisseur=1, remplissage="bleu", opacite_fond=0.35)
polygone(point(5, 2, visible=faux), point(13, 5, visible=faux), point(5, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="orange", opacite_fond=0.35)
polygone(point(8, 0, visible=faux), point(13, 0, visible=faux), point(13, 5, visible=faux), point(8, 3, visible=faux), couleur="noir", epaisseur=1, remplissage="jaune", opacite_fond=0.35)
polygone(point(0, 0, visible=faux), point(5, 2, visible=faux), point(5, 5, visible=faux), point(0, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="vert", opacite_fond=0.35)
segment(point(0, 0, visible=faux), point(13, 5, visible=faux), couleur="noir", epaisseur=3)
texte(5.5, 0.95, "1")
texte(7.5, 4.05, "2")
texte(10.5, 2, "3")
texte(2.5, 3, "4")
```

The unit is the side of one grid square.

1. The areas.
   a. Work out the area of the square, then the area of a rectangle of ~13~ by ~5~.
   b. Work out the area of each of the four pieces, then their total.
   c. Which of the two areas in question a) is the area of the pieces? What can we suspect?
2. Are these points collinear? Choose axes with the origin at the bottom left corner of the rectangle. Let $A(0\,;0)$ and $C(13\,;5)$ be two corners of the rectangle, and $B(5\,;2)$ the vertex shared by pieces 2 and 4.
   a. Work out the coordinates of the vectors $\overrightarrow{AB}$ and $\overrightarrow{BC}$.
   b. Work out their determinant. Are the points $A$, $B$ and $C$ collinear?
3. An almost invisible gap.
   a. Work out the gradients of the lines $(AB)$, $(BC)$ and $(AC)$. Give their decimal values, rounded to three decimal places if needed.
   b. Find the equation of each of these three lines, with ~y~ in terms of ~x~.
   c. Work out the y-coordinate of the point of $(AC)$ with x-coordinate ~5~. Is the point $B$ above or below $(AC)$? By how much?
4. The extra square. Let $D(8\,;3)$ be the vertex shared by pieces 1 and 3.
   a. Is the point $D$ above or below $(AC)$? By how much?
   b. Prove that $ABCD$ is a parallelogram.
   c. What does this parallelogram represent in the puzzle? What is its area? Answer the question in the title.
5. A larger square. A square of side ~13~ is cut in the same way: two right-angled triangles with sides ~5~ and ~13~, and two right-angled trapeziums with parallel sides ~5~ and ~8~ and height ~8~. The pieces seem to form a rectangle of ~21~ by ~8~. The points are now $A(0\,;0)$, $B(8\,;3)$, $C(21\,;8)$ and $D(13\,;5)$.
   a. Compare the area of the square and the area of the rectangle.
   b. Show that $A$, $B$ and $C$ are not collinear. Is the point $B$ above or below $(AC)$? And the point $D$?
   c. What do the pieces do this time? Over what area?
6. An honest puzzle? The square now has side ~c~. It is cut using the lengths ~u~ and ~c-u~, where ~c-u~ is positive and smaller than ~u~. The claimed rectangle measures ~c+u~ by ~u~. For example, the first puzzle corresponds to ~c=8~ and ~u=5~.
   a. Explain why the two areas are equal when ~c^2=u(c+u)~.
   b. Let $r=\dfrac{c}{u}$. Show that this condition can be written ~r^2=r+1~.
   c. Check that the number $\dfrac{1+\sqrt{5}}{2}$, called the golden ratio, works. Give an approximate value to three decimal places, then compare it with the values of ~r~ in the two puzzles.

Can we work out an area by counting points? In 1899, the Austrian mathematician Georg Pick publishes a surprising formula. We will use it, then understand why it is true.

**The words.** On a grid, a **lattice point** is a point whose two coordinates are whole numbers. The unit of length is the side of a grid square, and the unit of area is one grid square. We study polygons whose vertices are all lattice points, which have no hole and whose boundary does not cross itself. We write ~I~ for the number of lattice points strictly inside the polygon, and ~B~ for the number of lattice points on its boundary, vertices included.

**Pick's theorem.** The area $\mathcal{A}$ of such a polygon is given by the formula:

$$\mathcal{A}=I+\dfrac{B}{2}-1$$

*Example.* Here is the triangle with vertices $(0\,;0)$, $(4\,;0)$ and $(2\,;3)$.

```figure
fenetre: -1 ; 5 ; -1 ; 4
taille: moyenne
axes: non
grille: 1
description: On a grid, the triangle with vertices (0 ; 0), (4 ; 0) and (2 ; 3). The interior lattice points are orange, those on the boundary are blue and the others are grey.
---
polygone(point(0, 0, visible=faux), point(4, 0, visible=faux), point(2, 3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
pour i de 0 a 4:
    pour j de 0 a 3:
        point(i, j, couleur="gris", etiquette="aucune")
pour i de 0 a 4:
    point(i, 0, couleur="bleu", etiquette="aucune")
point(2, 3, couleur="bleu", etiquette="aucune")
pour i de 1 a 3:
    point(i, 1, couleur="orange", etiquette="aucune")
point(2, 2, couleur="orange", etiquette="aucune")
```

Inside, in orange, there are ~3~ lattice points on the first row and ~1~ on the second: ~I=4~. On the boundary, in blue, there are the ~5~ lattice points of the base and the top vertex; the two other sides do not pass through any other lattice point. So ~B=6~. The formula gives $\mathcal{A}=4+\dfrac{6}{2}-1=6$. This is indeed the area of the triangle: its base is ~4~ and its height is ~3~, so $\dfrac{4\times3}{2}=6$.

We call the number $I+\dfrac{B}{2}-1$ the **Pick number** of a polygon. The theorem says that it is always equal to the area.

1. Using the formula.
   a. Here is a polygon. Work out its area with Pick's formula.

      ```figure
      fenetre: -1.4 ; 9.6 ; -1 ; 6
      taille: grande
      axes: non
      grille: 1
      description: On a grid with its lattice points marked, the polygon with vertices (0 ; 0), (6 ; 0), (8 ; 4), (4 ; 3) and (1 ; 5).
      ---
      polygone(point(0, 0, visible=faux), point(6, 0, visible=faux), point(8, 4, visible=faux), point(4, 3, visible=faux), point(1, 5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
      pour i de 0 a 8:
          pour j de 0 a 5:
              point(i, j, couleur="gris", etiquette="aucune")
      texte(-0.5, -0.45, "(0 ; 0)")
      texte(6, -0.45, "(6 ; 0)")
      texte(8.7, 4.4, "(8 ; 4)")
      texte(4, 2.5, "(4 ; 3)")
      texte(1, 5.45, "(1 ; 5)")
      ```

   b. Find this area again without the formula, by cutting up.
2. Proving the formula for simple polygons.
   a. A rectangle has its sides along the grid. They have lengths ~m~ and ~n~, two strictly positive whole numbers. Write ~I~ and ~B~ in terms of ~m~ and ~n~, then prove Pick's formula for this rectangle.
   b. We consider the right-angled triangle with vertices $(0\,;0)$, $(12\,;0)$ and $(12\,;8)$. Find by calculation the lattice points on its hypotenuse. Deduce ~B~, then ~I~, without counting the interior lattice points one by one. Check the formula. *Hint.* Complete the triangle to make a rectangle.
   c. Prove Pick's formula for every right-angled triangle whose right-angle sides follow the grid. Write ~m~ and ~n~ for their lengths, and ~k~ for the number of lattice points on the hypotenuse between its endpoints.
3. Moving on to other polygons.

   **A tool: gluing two polygons.** We take two polygons that share one side, and have no other point in common. We **glue** them: we erase the common side, except its endpoints, and we get a single polygon.

   *Example.* We glue the blue rectangle and the orange triangle. The common side goes from $(2\,;0)$ to $(2\,;3)$. Between its endpoints, it carries ~2~ lattice points.

   ```figure
   fenetre: -1 ; 5 ; -1 ; 4
   taille: moyenne
   axes: non
   grille: 1
   description: On a grid, a blue 2 by 3 rectangle and an orange right-angled triangle. They share a vertical side of length 3.
   ---
   polygone(point(0, 0, visible=faux), point(2, 0, visible=faux), point(2, 3, visible=faux), point(0, 3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.2, epaisseur=2)
   polygone(point(2, 0, visible=faux), point(4, 0, visible=faux), point(2, 3, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.2, epaisseur=2)
   pour i de 0 a 4:
       pour j de 0 a 3:
           point(i, j, couleur="gris", etiquette="aucune")
   ```

   | polygon | $I$ | $B$ | Pick number |
   | --- | --- | --- | --- |
   | rectangle | $2$ | $10$ | $6$ |
   | triangle | $1$ | $6$ | $3$ |
   | after gluing | $5$ | $10$ | $9$ |

   The ~2~ lattice points between the endpoints of the common side were on the boundary of both polygons: after gluing, they are inside. The two endpoints were also on both boundaries: they stay on the boundary of the new polygon.

   **Removing** a piece is the opposite operation: if we remove the triangle, we get the rectangle back.

   a. We glue two polygons along a side that carries ~k~ lattice points between its endpoints. We write $I_1$ and $B_1$ for the numbers of the first polygon, $I_2$ and $B_2$ for those of the second. Prove that the Pick numbers add up. Deduce that, if Pick's formula is true for two of the three polygons, it is also true for the third one.
   b. Place the triangle with vertices $(0\,;0)$, $(6\,;2)$ and $(2\,;5)$ in a ~6~ by ~5~ rectangle. Explain, without counting any lattice points, why Pick's formula is true for this triangle. Work out its area, then check by counting ~I~ and ~B~.
   c. **We accept without proof** that every polygon whose vertices are lattice points can be obtained from rectangles and right-angled triangles, whose right-angle sides follow the grid, by gluing or removing pieces. The common side is sometimes replaced by several sides one after another: the calculation in question a) is the same. What can we conclude? In this argument, what have we proved, and what have we accepted without proof?
4. No equilateral triangle. We suppose that there is an equilateral triangle whose three vertices are lattice points. We write ~c~ for the length of its side. **We accept without proof** that $\sqrt{3}$ is an irrational number.
   a. Show that ~c^2~ is a whole number, then write the area of the triangle in terms of ~c~.
   b. Using Pick's formula, find a contradiction. Conclude.

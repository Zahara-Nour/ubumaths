A closed box is a cuboid $ABCDEFGH$, with ~AB=6~ dm, ~BC=4~ dm and ~AE=3~ dm. An ant is at the vertex $A$. It wants to go to the opposite vertex $G$ by walking on the faces, even the bottom one. What is the shortest path?

```figure
fenetre: -1.4 ; 8.4 ; -0.9 ; 5.1
taille: moyenne
description: A cuboid ABCDEFGH in perspective. The front face is ABFE, the bottom face ABCD, the top face EFGH. AB = 6 dm, BC = 4 dm, AE = 3 dm. The edges DA, DC and DH are hidden. An orange path goes from A to a point M on the edge EF, then from M to G. The length EM is marked x.
---
segment(point(1.2, 1.4, visible=faux), point(0, 0, visible=faux), couleur="bleu", trait="tirets")
segment(point(1.2, 1.4, visible=faux), point(7.2, 1.4, visible=faux), couleur="bleu", trait="tirets")
segment(point(1.2, 1.4, visible=faux), point(1.2, 4.4, visible=faux), couleur="bleu", trait="tirets")
segment(point(0, 0, visible=faux), point(6, 0, visible=faux), couleur="bleu", epaisseur=2)
segment(point(6, 0, visible=faux), point(6, 3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(6, 3, visible=faux), point(0, 3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0, 3, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
segment(point(6, 0, visible=faux), point(7.2, 1.4, visible=faux), couleur="bleu", epaisseur=2)
segment(point(7.2, 1.4, visible=faux), point(7.2, 4.4, visible=faux), couleur="bleu", epaisseur=2)
segment(point(7.2, 4.4, visible=faux), point(6, 3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(7.2, 4.4, visible=faux), point(1.2, 4.4, visible=faux), couleur="bleu", epaisseur=2)
segment(point(1.2, 4.4, visible=faux), point(0, 3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0, 0, visible=faux), point(4.4, 3, visible=faux), couleur="orange", epaisseur=2)
segment(point(4.4, 3, visible=faux), point(7.2, 4.4, visible=faux), couleur="orange", epaisseur=2)
B = point(6, 0, etiquette="bas-droite")
C = point(7.2, 1.4, etiquette="droite")
D = point(1.2, 1.4, etiquette="haut-gauche")
E = point(0, 3, etiquette="gauche")
F = point(6, 3, etiquette="bas-droite")
H = point(1.2, 4.4, etiquette="haut-gauche")
M = point(4.4, 3, etiquette="haut-gauche")
A = point(0, 0, etiquette="bas-gauche", couleur="rouge")
G = point(7.2, 4.4, etiquette="haut-droite", couleur="rouge")
texte(3, -0.45, "6 dm")
texte(6.85, 0.55, "4 dm", ancre="gauche")
texte(-0.2, 1.5, "3 dm", ancre="droite")
texte(2.1, 2.68, "x")
```

1. Two lengths to start with.
   a. Work out the length of the path $A$, $B$, $C$, $G$, which follows the edges.
   b. Work out $AC^2$, then the straight-line length $AG$, through the box. Can the ant follow this path? Can it find a path shorter than this length?
2. Across the front face and the top face. The ant goes in a straight line from $A$ to a point $M$ on the edge $[EF]$, then in a straight line from $M$ to $G$. Let ~x=EM~, in dm, and let ~f(x)~ be the length of the path, in dm.
   a. What values can ~x~ take? Show that $f(x)=\sqrt{x^2+9}+\sqrt{(6-x)^2+16}$.
   b. Copy and complete the two tables, rounding to two decimal places.

      | $x$ | $0$ | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- | --- |
      | $f(x)$ | | | | |

      | $x$ | $4$ | $5$ | $6$ |
      | --- | --- | --- | --- |
      | $f(x)$ | | | |

   c. Display the graph of ~f~ on a calculator, with the vertical axis going from ~9~ to ~11~. Where does ~f~ seem to be increasing? Decreasing? Between which consecutive integers does the minimum seem to be reached?
3. In Python. The tools you have at this stage are not enough to prove by calculation where ~f~ increases or decreases. This program works out ~f(x)~ for values of ~x~ that are ~0.01~ apart and keeps the smallest one. We say that it scans the interval $[0\,;6]$.

   ```python
   from math import sqrt

   def f(x):
       am = sqrt(x**2 + 9)
       mg = ......
       return am + mg

   x_min = 0
   m = f(0)
   for k in range(601):
       x = k * 0.01
       if f(x) < ......:
           m = ......
           x_min = ......
   print(x_min, m)
   ```

   a. Fill in the dots. Why is `range(601)` used?
   b. Run the program. What approximate values does it give? Is this result a proof?
4. The proof: unfolding the box. The faces $ABFE$ and $EFGH$ are laid flat, still attached along the edge $[EF]$.
   a. Draw these two faces laid flat, with ~1~ cm for ~1~ dm. Place a point $M$ on $[EF]$ and draw the path of the ant.
   b. On this flat drawing, let ~d~ be the length of the segment joining $A$ to $G$, in dm. Explain why ~f(x)>=d~. Work out the exact value of ~d~.
   c. Where should $M$ be placed so that ~f(x)=d~? Work out the exact value of ~x~ using similar triangles. Compare with question 3).
5. The other ways across. We accept without proof that the shortest path between two opposite vertices crosses only two faces.
   a. The ant can cross the front face, then the right-hand face $BCGF$. Draw these two faces laid flat and work out the length of the shortest path.
   b. Do the same with the left-hand face $ADHE$, then the top face.
   c. Three ways are left: bottom then back, bottom then right, left then back. Explain why they give the same lengths. What is the length of the shortest path from $A$ to $G$?
6. Any box. The lengths of its edges are ~a~, ~b~ and ~c~.
   a. Two faces are unfolded around an edge of length ~a~. Show that the square of the length of the shortest path is ~a^2+b^2+c^2+2bc~.
   b. Deduce which edges must be added together to get the shortest path. Check this rule with the three lengths of the ~6~, ~4~, ~3~ box.
   c. The ant walks on a cube with edges of ~10~ cm. Work out the length of the shortest path between two opposite vertices. Through which point of the edge does it pass? Compare with the path along the edges.

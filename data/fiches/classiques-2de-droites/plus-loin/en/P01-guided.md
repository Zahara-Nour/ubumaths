A workshop makes large bags and small bags out of leather. It is short of leather, time and clasps. How many bags of each kind should it make to earn the most money?

| | large bag | small bag | available |
| --- | --- | --- | --- |
| leather (sheets) | $2$ | $1$ | $60$ |
| work (hours) | $1$ | $1$ | $40$ |
| clasps | $1$ | $0$ | $25$ |
| profit (€) | $50$ | $30$ | |

We write ~x~ for the number of large bags and ~y~ for the number of small bags. A production plan is represented by the point $(x\,;y)$.

1. The possible plans.

   **A first tool: a line splits the plane into two parts.** We want all the points whose coordinates satisfy $x+2y\leqslant8$.

   *Example.* We isolate ~y~: $2y\leqslant-x+8$, so $y\leqslant-0.5x+4$. We draw the line with equation $y=-0.5x+4$. For a given ~x~-coordinate, the point on the line has ~y~-coordinate ~-0.5x+4~. The points we want have a smaller ~y~-coordinate, or the same one: **they are the points on the line and those below it.** They form a **half-plane**, in blue on the figure. It continues beyond the frame.

   ```figure
   fenetre: -1.5 ; 9.5 ; -1.5 ; 5.5
   taille: moyenne
   axes: oui
   grille: 1
   description: A line sloping down passes through the points (0 ; 4) and (8 ; 0). The part of the plane below it is shaded blue.
   ---
   zone(point(-1.5, -1.5, visible=faux), point(9.5, -1.5, visible=faux), point(9.5, -0.75, visible=faux), point(-1.5, 4.75, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
   droite(point(0, 4, visible=faux), point(8, 0, visible=faux), couleur="bleu", epaisseur=3)
   texte(7.2, 2, "x + 2y = 8", couleur="bleu")
   ```

   *Check.* For the point $(0\,;0)$, we have $0+2\times0=0$ and $0\leqslant8$: it is on the correct side. For the point $(6\,;3)$, we have $6+2\times3=12$ and ~12>8~: it is on the other side.

   *Vertical line.* The points such that $x\leqslant5$ are those on the vertical line with equation ~x=5~ and those to its left.

   *Several inequalities.* The points that satisfy several inequalities are in all the half-planes at once. With $x\geqslant0$, $y\geqslant0$ and $x+2y\leqslant8$, we get the triangle with vertices $(0\,;0)$, $(8\,;0)$ and $(0\,;4)$.

   a. Are the plans $(10\,;20)$, $(20\,;25)$ and $(25\,;12)$ possible?
   b. Explain why ~x~ and ~y~ must satisfy the five inequalities: $x\geqslant0$, $y\geqslant0$, $x+y\leqslant40$, $2x+y\leqslant60$ and $x\leqslant25$.
   c. On a coordinate grid, with ~1~ cm for ~5~ bags on each axis, draw the lines with equations ~x+y=40~, ~2x+y=60~ and ~x=25~. Shade the region of the points that satisfy the five inequalities.
   d. This region is a polygon. Read off its vertices, then justify their coordinates by calculation.
2. The best profit.

   **A second tool: lines of equal profit.**

   *Example.* Another workshop makes ~x~ bracelets and ~y~ belts. A bracelet takes ~1~ h of work and brings in ~3~ €. A belt takes ~2~ h and brings in ~4~ €. There are ~8~ h available. The possible points satisfy $x\geqslant0$, $y\geqslant0$ and $x+2y\leqslant8$: they form a triangle with vertices $(0\,;0)$, $(8\,;0)$ and $(0\,;4)$. The profit, in euros, is ~3x+4y~.

   The profit is ~12~ € when ~3x+4y=12~, that is $y=-0.75x+3$. It is ~24~ € when $y=-0.75x+6$. These two lines have the same gradient, ~-0.75~: they are parallel. **The larger the profit, the higher the line.**

   ```figure
   fenetre: -1.5 ; 9.5 ; -1.5 ; 7
   taille: moyenne
   axes: oui
   grille: 1
   description: The triangle with vertices (0 ; 0), (8 ; 0) and (0 ; 4) is shaded. Two parallel lines, marked 12 € and 24 €, slope down; the higher one touches the triangle at the point (8 ; 0) only.
   ---
   polygone(point(0, 0, visible=faux), point(8, 0, visible=faux), point(0, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
   droite(point(0, 3, visible=faux), point(4, 0, visible=faux), couleur="orange", trait="tirets", epaisseur=2)
   droite(point(0, 6, visible=faux), point(8, 0, visible=faux), couleur="orange", epaisseur=3)
   point(8, 0, couleur="noir", etiquette="aucune")
   texte(1, 0.7, "12 €", couleur="orange")
   texte(4.8, 3.6, "24 €", couleur="orange")
   ```

   So we slide the line upwards, without changing its gradient, as long as it touches the triangle. Here the last contact is the vertex $(8\,;0)$, with a profit of ~24~ €.

   *Why a vertex?* At the last contact, no point of the region is above the line, so the contact is on the boundary. Suppose that the line touches a side between its two endpoints. It cannot cross this side, because one endpoint would then be above the line. So the whole side is on the line, with its two vertices. In every case, **the largest profit is reached at a vertex**, and sometimes along a whole side.

   So it is enough to work out the profit at the vertices:

   | vertex | $(0\,;0)$ | $(8\,;0)$ | $(0\,;4)$ |
   | --- | --- | --- | --- |
   | profit (€) | $0$ | $24$ | $16$ |

   *Watch out for whole numbers.* Nobody sells half a belt. The answer is valid if the coordinates of the vertex are whole numbers. This is the case here: ~8~ bracelets and no belts.

   a. Go back to the bags. Write the profit, in euros, in terms of ~x~ and ~y~. For the points with a profit of ~600~ €, then for those with a profit of ~900~ €, give the equation of the line with ~y~ in terms of ~x~. Why are these lines parallel?
   b. Draw these two lines on the graph. Slide a ruler without changing its direction. Which vertex seems to be the last one touched?
   c. Work out the profit at each vertex of the region. What is the best plan?
3. A proof without a graph. Let $(x\,;y)$ be a possible plan.
   a. Show that $50x+30y=10(x+y)+20(2x+y)$.
   b. Deduce that the profit is never more than ~1600~ €.
   c. For which values of ~x~ and ~y~ is the profit equal to ~1600~ €?
4. The price of the large bag changes. A small bag still brings in ~30~ €.
   a. A large bag now brings in ~70~ €. Work out the profit at each vertex. What is the best plan?
   b. A large bag now brings in ~60~ €. Show that the profit is equal to $30(2x+y)$. What is the largest profit? Give all the plans that reach it, remembering that ~x~ and ~y~ are whole numbers.
5. One more unit of a resource. A large bag brings in ~50~ € again, and a small bag ~30~ €.
   a. The workshop has one more hour of work, that is ~41~ h. Nothing else changes. Using question 3), show that the profit is not more than ~1610~ €. Find a plan that reaches this profit.
   b. The workshop has ~40~ h, but one more sheet of leather, that is ~61~ sheets. What is the largest profit? For which plan?
   c. How much does one more hour bring in? And one more sheet of leather? Where have we already seen these two numbers? What would one more clasp bring in?

The idea is to prove the formula for simple pieces, rectangles and right-angled triangles, then to show that it stays true when we glue or remove pieces.

1.
   a. *The rectangle.* Inside, there are ~2~ rows of ~3~ lattice points: ~I=6~. On the boundary, there are ~5~ lattice points at the bottom, ~5~ at the top and ~2~ others on each vertical side: ~B=14~. The formula gives $6+\dfrac{14}{2}-1=12$. **This is indeed the area $4\times3=12$.**

      *The right-angled triangle.* Inside, there are the lattice points $(1\,;1)$, $(2\,;1)$ and $(1\,;2)$: ~I=3~. On the boundary, there are ~5~ lattice points at the bottom and ~3~ others on the vertical side; the hypotenuse does not pass through any other lattice point. So ~B=8~. The formula gives $3+\dfrac{8}{2}-1=6$. **This is indeed the area $\dfrac{4\times3}{2}=6$.**

   b. We count the interior lattice points row by row, in orange on the figure in question c).

      | $y$-coordinate | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- |
      | interior lattice points | $6$ | $6$ | $6$ | $2$ |

      So ~I=20~. On the boundary, in blue, there are the ~7~ lattice points of the base, the three other vertices and the lattice point $(7\,;2)$, in the middle of a side: ~B=11~. We work out:

      $$\mathcal{A}=20+\dfrac{11}{2}-1=24.5$$

      **The area of the polygon is ~24.5~.**

   c. The ~8~ by ~5~ rectangle has area ~40~. We remove the five numbered pieces.

      ```figure
      fenetre: -1 ; 9 ; -1 ; 6
      taille: grande
      axes: non
      grille: 1
      description: The same polygon inside an 8 by 5 rectangle. The interior lattice points are orange and those on the boundary are blue. Dashed lines split the rest of the rectangle into four right-angled triangles and one rectangle, numbered 1 to 5.
      ---
      polygone(point(0, 0, visible=faux), point(6, 0, visible=faux), point(8, 4, visible=faux), point(4, 3, visible=faux), point(1, 5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
      polygone(point(0, 0, visible=faux), point(8, 0, visible=faux), point(8, 5, visible=faux), point(0, 5, visible=faux), couleur="gris", trait="tirets", epaisseur=2, opacite_fond=0)
      segment(point(4, 3, visible=faux), point(4, 5, visible=faux), couleur="gris", trait="tirets", epaisseur=2)
      segment(point(4, 4, visible=faux), point(8, 4, visible=faux), couleur="gris", trait="tirets", epaisseur=2)
      pour i de 0 a 8:
          pour j de 0 a 5:
              point(i, j, couleur="gris", etiquette="aucune")
      pour i de 1 a 6:
          point(i, 1, couleur="orange", etiquette="aucune")
      pour i de 1 a 6:
          point(i, 2, couleur="orange", etiquette="aucune")
      pour i de 1 a 3:
          point(i, 3, couleur="orange", etiquette="aucune")
      pour i de 5 a 7:
          point(i, 3, couleur="orange", etiquette="aucune")
      pour i de 1 a 2:
          point(i, 4, couleur="orange", etiquette="aucune")
      pour i de 0 a 6:
          point(i, 0, couleur="bleu", etiquette="aucune")
      point(7, 2, couleur="bleu", etiquette="aucune")
      point(4, 3, couleur="bleu", etiquette="aucune")
      point(8, 4, couleur="bleu", etiquette="aucune")
      point(1, 5, couleur="bleu", etiquette="aucune")
      texte(7.35, 0.65, "1")
      texte(0.35, 3.5, "2")
      texte(3.35, 4.45, "3")
      texte(6.5, 4.5, "4")
      texte(5.3, 3.65, "5")
      ```

      | piece | sides | area |
      | --- | --- | --- |
      | triangle 1 | $2$ and $4$ | $4$ |
      | triangle 2 | $1$ and $5$ | $2.5$ |
      | triangle 3 | $3$ and $2$ | $3$ |
      | rectangle 4 | $4$ and $1$ | $4$ |
      | triangle 5 | $4$ and $1$ | $2$ |

      The total is $4+2.5+3+4+2=15.5$, and $40-15.5=24.5$. **We find ~24.5~ again.**

2.
   a. We place the rectangle with one vertex at $(0\,;0)$ and the opposite vertex at $(m\,;n)$. A lattice point is strictly inside if its ~x~-coordinate is one of the whole numbers from ~1~ to ~m-1~, and its ~y~-coordinate one of the whole numbers from ~1~ to ~n-1~. There are ~m-1~ choices for the first and ~n-1~ choices for the second. **So $I=(m-1)(n-1)$.**

   b. We go round the rectangle, starting from a vertex. The whole way round has length $2(m+n)$, and we meet a new lattice point at every unit of length, until we are back at the start. **So $B=2(m+n)$.**

   c. We substitute into $I+\dfrac{B}{2}-1$:

      $$\begin{align*} &(m-1)(n-1)+(m+n)-1 \\ &= mn-m-n+1+m+n-1 \\ &= mn \end{align*}$$

      **This is the area of the rectangle: Pick's formula is true for all these rectangles.**

3.
   a. The line passes through $(0\,;0)$ and $(12\,;8)$. Its gradient is $\dfrac{8}{12}=\dfrac{2}{3}$. **Its equation is $y=\dfrac{2}{3}x$.**

      If ~x~ is a whole number, $\dfrac{2x}{3}$ is a whole number only when ~x~ is a multiple of ~3~. Between ~0~ and ~12~, we find ~x=3~, ~x=6~ and ~x=9~. **The hypotenuse carries ~3~ lattice points between its endpoints: $(3\,;2)$, $(6\,;4)$ and $(9\,;6)$.**

      On the boundary, there are ~13~ lattice points on the horizontal side, then ~8~ others on the vertical side, then these ~3~ lattice points. **So $B=13+8+3=24$.**

   b. The ~12~ by ~8~ rectangle has $11\times7=77$ interior lattice points.

      ```figure
      fenetre: -1 ; 13 ; -1 ; 9
      taille: grande
      axes: non
      grille: 1
      description: A 12 by 8 rectangle and its diagonal, which passes through three blue lattice points between its endpoints. The interior lattice points of the triangle below the diagonal are orange and the others are grey.
      ---
      polygone(point(0, 0, visible=faux), point(12, 0, visible=faux), point(12, 8, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
      polygone(point(0, 0, visible=faux), point(12, 0, visible=faux), point(12, 8, visible=faux), point(0, 8, visible=faux), couleur="gris", trait="tirets", epaisseur=2, opacite_fond=0)
      pour i de 0 a 12:
          pour j de 0 a 8:
              point(i, j, couleur="gris", etiquette="aucune")
      point(3, 2, couleur="bleu", etiquette="aucune")
      point(6, 4, couleur="bleu", etiquette="aucune")
      point(9, 6, couleur="bleu", etiquette="aucune")
      pour i de 2 a 11:
          point(i, 1, couleur="orange", etiquette="aucune")
      pour i de 4 a 11:
          point(i, 2, couleur="orange", etiquette="aucune")
      pour i de 5 a 11:
          point(i, 3, couleur="orange", etiquette="aucune")
      pour i de 7 a 11:
          point(i, 4, couleur="orange", etiquette="aucune")
      pour i de 8 a 11:
          point(i, 5, couleur="orange", etiquette="aucune")
      pour i de 10 a 11:
          point(i, 6, couleur="orange", etiquette="aucune")
      point(11, 7, couleur="orange", etiquette="aucune")
      ```

      Among them, ~3~ are on the diagonal. That leaves ~74~. The symmetry with centre $(6\,;4)$ sends the lattice point $(x\,;y)$ to $(12-x\,;8-y)$, which is also a lattice point. It swaps the two triangles. So they contain the same number of lattice points: **$I=\dfrac{77-3}{2}=37$.**

      Pick's formula gives $37+\dfrac{24}{2}-1=48$. **This is indeed the area $\dfrac{12\times8}{2}=48$.**

   c. We use the same argument. The rectangle with sides ~m~ and ~n~ has $(m-1)(n-1)$ interior lattice points, by question 2) a). Among them, ~k~ are on the diagonal. The others are split into two equal halves, by symmetry. **So $I=\dfrac{(m-1)(n-1)-k}{2}$.**

      On the boundary, there are ~m+1~ lattice points on one side of the right angle, ~n~ others on the second, and ~k~ lattice points on the hypotenuse. **So ~B=m+n+1+k~.**

      To make things simpler, we first work out ~2I+B~:

      $$\begin{align*} 2I+B &= (m-1)(n-1)-k+m+n+1+k \\ &= mn-m-n+1+m+n+1 \\ &= mn+2 \end{align*}$$

      We divide by ~2~, then subtract ~1~:

      $$I+\dfrac{B}{2}-1=\dfrac{mn}{2}+1-1=\dfrac{mn}{2}$$

      **This is the area of the triangle: Pick's formula is true for all these right-angled triangles.**

4.
   a. *Inside.* The interior lattice points of the two polygons stay inside. The ~k~ lattice points between the endpoints of the common side also end up inside. **So $I=I_1+I_2+k$.**

      *On the boundary.* In the sum $B_1+B_2$, these ~k~ lattice points are counted twice, although they are no longer on the boundary: we subtract ~2k~. The two endpoints are counted twice, although they should be counted only once: we subtract ~2~. **So $B=B_1+B_2-2k-2$.**

   b. We divide ~B~ by ~2~:

      $$\dfrac{B}{2}=\dfrac{B_1}{2}+\dfrac{B_2}{2}-k-1$$

      We substitute, and the two numbers ~k~ cancel out:

      $$\begin{align*} &I+\dfrac{B}{2}-1 \\ &= I_1+I_2+\dfrac{B_1}{2}+\dfrac{B_2}{2}-2 \\ &= \left(I_1+\dfrac{B_1}{2}-1\right)+\left(I_2+\dfrac{B_2}{2}-1\right) \end{align*}$$

      **The Pick numbers add up.** The areas add up too.

      If, for two of the three polygons, the Pick number is equal to the area, then this is true for the third one: we add, or subtract, the two equalities. **So the formula is also true for the third one.**

   c. We remove the three numbered right-angled triangles from the rectangle.

      ```figure
      fenetre: -1.2 ; 7.2 ; -1 ; 6
      taille: moyenne
      axes: non
      grille: 1
      description: The triangle with vertices (0 ; 0), (6 ; 2) and (2 ; 5) inside a 6 by 5 rectangle. The rest of the rectangle is made up of three right-angled triangles, numbered 1 to 3. The interior lattice points of the blue triangle are orange.
      ---
      polygone(point(0, 0, visible=faux), point(6, 2, visible=faux), point(2, 5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
      polygone(point(0, 0, visible=faux), point(6, 0, visible=faux), point(6, 5, visible=faux), point(0, 5, visible=faux), couleur="gris", trait="tirets", epaisseur=2, opacite_fond=0)
      pour i de 0 a 6:
          pour j de 0 a 5:
              point(i, j, couleur="gris", etiquette="aucune")
      pour i de 1 a 2:
          point(i, 1, couleur="orange", etiquette="aucune")
      pour i de 1 a 5:
          point(i, 2, couleur="orange", etiquette="aucune")
      pour i de 2 a 4:
          point(i, 3, couleur="orange", etiquette="aucune")
      pour i de 2 a 3:
          point(i, 4, couleur="orange", etiquette="aucune")
      point(0, 0, couleur="bleu", etiquette="aucune")
      point(3, 1, couleur="bleu", etiquette="aucune")
      point(6, 2, couleur="bleu", etiquette="aucune")
      point(2, 5, couleur="bleu", etiquette="aucune")
      texte(4.5, 0.55, "1")
      texte(4.6, 4.45, "2")
      texte(0.45, 3.5, "3")
      ```

      The formula is true for the rectangle and for these three right-angled triangles, by questions 2) and 3). We remove the triangles one by one. At each step, the formula stays true by question b). **So it is true for the blue triangle.**

      The rectangle has area ~30~. Triangles 1, 2 and 3 have areas $\dfrac{6\times2}{2}=6$, $\dfrac{4\times3}{2}=6$ and $\dfrac{2\times5}{2}=5$. **The area of the blue triangle is $30-6-6-5=13$.**

      Check: we count ~I=12~. On the boundary, there are the three vertices and the lattice point $(3\,;1)$, so ~B=4~. We do have $12+\dfrac{4}{2}-1=13$.

   d. We start from rectangles and right-angled triangles, for which the formula is true. Each time we glue or remove a piece, it stays true. **So Pick's formula is true for all the polygons described at the start.**

      **We have proved** the formula for rectangles and right-angled triangles, and the fact that it stays true when we glue or remove pieces. **We have accepted without proof** that every polygon can be obtained in this way. Without this point, the proof would not be complete.

5.
   a. The number ~I~ is positive or zero. The three vertices are lattice points on the boundary, so $B\geqslant3$. Then:

      $$I+\dfrac{B}{2}-1\geqslant0+\dfrac{3}{2}-1=\dfrac{1}{2}$$

      **The area is at least $\dfrac{1}{2}$.** If ~I>0~ or ~B>3~, it is strictly larger. **So it is equal to $\dfrac{1}{2}$ only when ~I=0~ and ~B=3~**: the triangle has no lattice points other than its three vertices.

   b. The line through $(0\,;0)$ and $(13\,;5)$ has equation $y=\dfrac{5}{13}x$. For ~x=5~, we get $y=\dfrac{25}{13}$, and $\dfrac{25}{13}<\dfrac{26}{13}=2$. **So the point $(5\,;2)$ is just above the line.** On the figure, the triangle is so thin that it looks like a segment.

      ```figure
      fenetre: -1 ; 14.5 ; -1 ; 6
      taille: grande
      axes: non
      grille: 1
      description: A very thin blue triangle with vertices (0 ; 0), (5 ; 2) and (13 ; 5). Dashed lines go down from (5 ; 2) and (13 ; 5) to the horizontal axis; another dashed line starts at (5 ; 2) and is horizontal.
      ---
      polygone(point(0, 0, visible=faux), point(5, 2, visible=faux), point(13, 5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.5, epaisseur=1)
      segment(point(0, 0, visible=faux), point(13, 0, visible=faux), couleur="gris", trait="tirets", epaisseur=2)
      segment(point(5, 0, visible=faux), point(5, 2, visible=faux), couleur="gris", trait="tirets", epaisseur=2)
      segment(point(13, 0, visible=faux), point(13, 5, visible=faux), couleur="gris", trait="tirets", epaisseur=2)
      segment(point(5, 2, visible=faux), point(13, 2, visible=faux), couleur="gris", trait="tirets", epaisseur=2)
      pour i de 0 a 13:
          pour j de 0 a 5:
              point(i, j, couleur="gris", etiquette="aucune")
      texte(3.6, 2.5, "(5 ; 2)")
      texte(13, 5.5, "(13 ; 5)")
      texte(5, -0.5, "H")
      texte(13, -0.5, "K")
      texte(13.5, 2, "L")
      ```

      First we work out the area between the ~x~-axis and the two upper sides. It is made up of three pieces:

      - the right-angled triangle with vertices $(0\,;0)$, ~H~ and $(5\,;2)$, with area $\dfrac{5\times2}{2}=5$;
      - the rectangle with vertices ~H~, ~K~, ~L~ and $(5\,;2)$, with area $8\times2=16$;
      - the right-angled triangle with vertices $(5\,;2)$, ~L~ and $(13\,;5)$, with area $\dfrac{8\times3}{2}=12$.

      The total is ~33~. We remove the right-angled triangle with vertices $(0\,;0)$, ~K~ and $(13\,;5)$, which lies under the long side, with area $\dfrac{13\times5}{2}=32.5$. **The area we want is $33-32.5=\dfrac{1}{2}$.**

   c. The area is equal to $\dfrac{1}{2}$, so ~I=0~ and ~B=3~ by question a). **The triangle has only ~3~ lattice points: its vertices.** Yet its longest side has length $\sqrt{13^2+5^2}=\sqrt{194}\approx13.9$. It slips between all the other lattice points.

6.
   a. A side joins two lattice points. The differences between their ~x~-coordinates and between their ~y~-coordinates are whole numbers. By Pythagoras' theorem, ~c^2~ is the sum of the squares of these two differences. **So ~c^2~ is a whole number.**

   b. A height splits the equilateral triangle into two right-angled triangles, with hypotenuse ~c~ and one side of length $\dfrac{c}{2}$. The square of the height is:

      $$c^2-\left(\dfrac{c}{2}\right)^2=\dfrac{3c^2}{4}$$

      So the height is $\dfrac{c\sqrt{3}}{2}$. **The area is**:

      $$\dfrac{1}{2}\times c\times\dfrac{c\sqrt{3}}{2}=\dfrac{c^2\sqrt{3}}{4}$$

   c. By Pick's formula, twice the area is ~2I+B-2~. **This is a whole number**, because ~I~ and ~B~ are whole numbers. We write ~N~ for it.

      By question b), $N=\dfrac{c^2\sqrt{3}}{2}$. Since ~c^2~ is not zero, we get:

      $$\sqrt{3}=\dfrac{2N}{c^2}$$

      Now ~2N~ and ~c^2~ are whole numbers: $\sqrt{3}$ would be a rational number. This is impossible, since we accepted that $\sqrt{3}$ is irrational. **So there is no equilateral triangle whose three vertices are lattice points of the grid.**

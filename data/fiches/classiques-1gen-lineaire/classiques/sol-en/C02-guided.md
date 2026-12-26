The idea: the slabs can be counted in several ways. Algebra shows that the correct formulae all give the same result.

1.
   a. Counting on the figure, we find **~8~ slabs for ~n=1~, ~12~ slabs for ~n=2~ and ~16~ slabs for ~n=3~**.
   b. The pool and its border make a square with sides of ~6~ m. Counting the slabs around the edge, **we find ~20~ slabs**.

2.
   a. The first pupil counts two sides of ~n+2~ slabs and two sides of ~n~ slabs: ~2(n+2)+2n~, **this is Bruna**. The second works out the area of the large square, with side ~n+2~, minus the area of the pool: ~(n+2)^2-n^2~, **this is Chloé**. The third counts four strips of ~n+1~ slabs: ~4(n+1)~, **this is Ali**.

      Here is how Ali (on the left) and Bruna (on the right) cut up the border for ~n=3~.

      ```figure
      fenetre: -0.2 ; 12.2 ; -1.2 ; 5.2
      taille: moyenne
      description: The border of the pool with sides of 3 metres, cut up in two ways. On the left, four strips of 4 slabs that follow one another round the pool. On the right, two whole sides of 5 slabs, at the top and bottom, and two sides of 3 slabs without the corners.
      ---
      polygone(point(1, 1, visible=faux), point(4, 1, visible=faux), point(4, 4, visible=faux), point(1, 4, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
      polygone(point(0, 0, visible=faux), point(4, 0, visible=faux), point(4, 1, visible=faux), point(0, 1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6, epaisseur=2)
      polygone(point(4, 0, visible=faux), point(5, 0, visible=faux), point(5, 4, visible=faux), point(4, 4, visible=faux), couleur="noir", remplissage="violet", opacite_fond=0.6, epaisseur=2)
      polygone(point(1, 4, visible=faux), point(5, 4, visible=faux), point(5, 5, visible=faux), point(1, 5, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6, epaisseur=2)
      polygone(point(0, 1, visible=faux), point(1, 1, visible=faux), point(1, 5, visible=faux), point(0, 5, visible=faux), couleur="noir", remplissage="violet", opacite_fond=0.6, epaisseur=2)
      segment(point(1, 0, visible=faux), point(1, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(1, 4, visible=faux), point(1, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(0, 1, visible=faux), point(1, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(4, 1, visible=faux), point(5, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(2, 0, visible=faux), point(2, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(2, 4, visible=faux), point(2, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(0, 2, visible=faux), point(1, 2, visible=faux), couleur="noir", epaisseur=1)
      segment(point(4, 2, visible=faux), point(5, 2, visible=faux), couleur="noir", epaisseur=1)
      segment(point(3, 0, visible=faux), point(3, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(3, 4, visible=faux), point(3, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(0, 3, visible=faux), point(1, 3, visible=faux), couleur="noir", epaisseur=1)
      segment(point(4, 3, visible=faux), point(5, 3, visible=faux), couleur="noir", epaisseur=1)
      segment(point(4, 0, visible=faux), point(4, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(4, 4, visible=faux), point(4, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(0, 4, visible=faux), point(1, 4, visible=faux), couleur="noir", epaisseur=1)
      segment(point(4, 4, visible=faux), point(5, 4, visible=faux), couleur="noir", epaisseur=1)
      polygone(point(8, 1, visible=faux), point(11, 1, visible=faux), point(11, 4, visible=faux), point(8, 4, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
      polygone(point(7, 0, visible=faux), point(12, 0, visible=faux), point(12, 1, visible=faux), point(7, 1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6, epaisseur=2)
      polygone(point(7, 4, visible=faux), point(12, 4, visible=faux), point(12, 5, visible=faux), point(7, 5, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6, epaisseur=2)
      polygone(point(7, 1, visible=faux), point(8, 1, visible=faux), point(8, 4, visible=faux), point(7, 4, visible=faux), couleur="noir", remplissage="violet", opacite_fond=0.6, epaisseur=2)
      polygone(point(11, 1, visible=faux), point(12, 1, visible=faux), point(12, 4, visible=faux), point(11, 4, visible=faux), couleur="noir", remplissage="violet", opacite_fond=0.6, epaisseur=2)
      segment(point(8, 0, visible=faux), point(8, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(8, 4, visible=faux), point(8, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(7, 1, visible=faux), point(8, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(11, 1, visible=faux), point(12, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(9, 0, visible=faux), point(9, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(9, 4, visible=faux), point(9, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(7, 2, visible=faux), point(8, 2, visible=faux), couleur="noir", epaisseur=1)
      segment(point(11, 2, visible=faux), point(12, 2, visible=faux), couleur="noir", epaisseur=1)
      segment(point(10, 0, visible=faux), point(10, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(10, 4, visible=faux), point(10, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(7, 3, visible=faux), point(8, 3, visible=faux), couleur="noir", epaisseur=1)
      segment(point(11, 3, visible=faux), point(12, 3, visible=faux), couleur="noir", epaisseur=1)
      segment(point(11, 0, visible=faux), point(11, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(11, 4, visible=faux), point(11, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(7, 4, visible=faux), point(8, 4, visible=faux), couleur="noir", epaisseur=1)
      segment(point(11, 4, visible=faux), point(12, 4, visible=faux), couleur="noir", epaisseur=1)
      texte(2.5, -0.7, "Ali")
      texte(9.5, -0.7, "Bruna")
      ```

   b. We expand and simplify. For Ali: ~4(n+1)=4n+4~. For Bruna:

      $$\begin{align*} 2(n+2)+2n &= 2n+4+2n \\ &= 4n+4 \end{align*}$$

      For Chloé, we use the identity for the square of a sum:

      $$\begin{align*} (n+2)^2-n^2 &= n^2+4n+4-n^2 \\ &= 4n+4 \end{align*}$$

      **All three formulae are equal to ~4n+4~.**

   c. Each corner belongs to two sides. **So Driss counts each of the ~4~ corners twice.** We must take ~4~ slabs away from his result:

      $$\begin{align*} 4(n+2)-4 &= 4n+8-4 \\ &= 4n+4 \end{align*}$$

      This is the same formula as the others.

3.
   a. For every whole number ~n>=1~:

      $$\begin{align*} u(n+1)-u(n) &= 4(n+1)+4-(4n+4) \\ &= 4n+8-4n-4 \\ &= 4 \end{align*}$$

      The difference is constant. **The sequence ~u~ is arithmetic, with common difference ~4~.**

      On the figure, when the side of the pool increases by ~1~ m, each of the four sides of the border gets one slab longer. There are still ~4~ corners. That does make ~4~ extra slabs.

   b. ~u(25)=4*25+4=104~. **We need ~104~ slabs.**
   c. We work out the first six terms.

      | $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | $u(n)$ | $8$ | $12$ | $16$ | $20$ | $24$ | $28$ |

      ```courbe
      x: 0 ; 7
      y: 0 ; 30
      grille: 1 ; 4
      u(n) = 4*n+4 pour n de 1 à 6   bleu
      taille: moyenne
      description: Six points on a straight line, with coordinates (1 ; 8), (2 ; 12), (3 ; 16), (4 ; 20), (5 ; 24) and (6 ; 28).
      ```

      **The points lie on a straight line.** This is always true for an arithmetic sequence: with each step to the right, we go up by the same amount, here ~4~.

4.
   a. We look for the whole numbers ~n~ such that the number of slabs is at most ~150~:

      $$\begin{align*} 4n+4 &\leqslant 150 \\ 4n &\leqslant 146 \\ n &\leqslant 36.5 \end{align*}$$

      The largest whole number that works is ~36~. **The largest pool has sides of ~36~ m.**

   b. This pool needs ~u(36)=4*36+4=148~ slabs, and ~150-148=2~. **There are ~2~ slabs left over.** The next pool would need ~4~ more, that is ~152~: we do not have enough.
   c. We solve the equation:

      $$\begin{align*} 4n+4 &= 202 \\ 4n &= 198 \\ n &= 49.5 \end{align*}$$

      This is not a whole number. **It is not possible to use exactly ~202~ slabs.**

5.
   a. Here are the areas, in square metres.

      | $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
      | --- | --- | --- | --- | --- | --- |
      | $n^2$ | $1$ | $4$ | $9$ | $16$ | $25$ |

      The differences are ~4-1=3~, ~9-4=5~, ~16-9=7~ and ~25-16=9~. They are not equal. **The sequence of areas is not arithmetic.**

   b. For ~n=4~, the area is ~16~ m² and there are ~20~ slabs: ~16<20~. For ~n=5~, the area is ~25~ m² and there are ~24~ slabs: ~25>24~. **For ~n=5~, the number that measures the area is greater than the number of slabs for the first time.**

      After that, when the side goes from ~n~ to ~n+1~, the area increases by:

      $$\begin{align*} (n+1)^2-n^2 &= n^2+2n+1-n^2 \\ &= 2n+1 \end{align*}$$

      For ~n>=5~, this increase is at least ~2*5+1=11~, whereas the number of slabs increases by only ~4~. So the gap grows at every step. **From ~n=5~ onwards, the area is always greater than the number of slabs.**

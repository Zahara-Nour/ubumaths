A square of side ~a+b~ can be cut into four pieces, and we can read ~(a+b)^2~ from them. What happens with a cube of edge ~a+b~?

1. Cutting up the cube.
   a. For ~a=3~ and ~b=1~, work out ~(a+b)^3~ and ~a^3+b^3~. What do you notice?
   b. A cube of edge ~a+b~, with ~a>0~ and ~b>0~, is cut by three planes parallel to its faces.

      ```figure
      fenetre: -0.65 ; 5.18 ; -0.65 ; 5.13
      taille: moyenne
      description: A cube in perspective. On each of the three visible faces, two cutting lines split the edges into two lengths, a and b. The slabs are blue, the bars are orange and the small cube, at the front top right-hand corner, is green.
      ---
      polygone(point(0, 0, visible=faux), point(2.4, 0, visible=faux), point(2.4, 2.4, visible=faux), point(0, 2.4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.4, 0, visible=faux), point(3.5, 0, visible=faux), point(3.5, 2.4, visible=faux), point(2.4, 2.4, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=2)
      polygone(point(0, 2.4, visible=faux), point(2.4, 2.4, visible=faux), point(2.4, 3.5, visible=faux), point(0, 3.5, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=2)
      polygone(point(2.4, 2.4, visible=faux), point(3.5, 2.4, visible=faux), point(3.5, 3.5, visible=faux), point(2.4, 3.5, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.45, epaisseur=2)
      polygone(point(0, 3.5, visible=faux), point(2.4, 3.5, visible=faux), point(2.818, 3.918, visible=faux), point(0.418, 3.918, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=2)
      polygone(point(2.4, 3.5, visible=faux), point(3.5, 3.5, visible=faux), point(3.918, 3.918, visible=faux), point(2.818, 3.918, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.45, epaisseur=2)
      polygone(point(0.418, 3.918, visible=faux), point(2.818, 3.918, visible=faux), point(3.73, 4.83, visible=faux), point(1.33, 4.83, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.818, 3.918, visible=faux), point(3.918, 3.918, visible=faux), point(4.83, 4.83, visible=faux), point(3.73, 4.83, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=2)
      polygone(point(3.5, 0, visible=faux), point(3.918, 0.418, visible=faux), point(3.918, 2.818, visible=faux), point(3.5, 2.4, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=2)
      polygone(point(3.5, 2.4, visible=faux), point(3.918, 2.818, visible=faux), point(3.918, 3.918, visible=faux), point(3.5, 3.5, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.45, epaisseur=2)
      polygone(point(3.918, 0.418, visible=faux), point(4.83, 1.33, visible=faux), point(4.83, 3.73, visible=faux), point(3.918, 2.818, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(3.918, 2.818, visible=faux), point(4.83, 3.73, visible=faux), point(4.83, 4.83, visible=faux), point(3.918, 3.918, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=2)
      texte(1.2, -0.3, "a")
      texte(2.95, -0.3, "b")
      texte(-0.3, 1.2, "a")
      texte(-0.3, 2.95, "b")
      texte(3.949, 0.009, "b")
      texte(4.614, 0.674, "a")
      ```

      How many pieces are there? Which one cannot be seen in the picture?

   c. Copy and complete the table.

      | Piece | Number | Dimensions | Volume |
      | --- | --- | --- | --- |
      | Large cube | $1$ | $a\times a\times a$ | $a^3$ |
      | Slab | … | … | … |
      | Bar | … | … | … |
      | Small cube | … | … | … |

2. The formula.
   a. Deduce an expanded expression for ~(a+b)^3~.
   b. Check this formula for ~a=3~ and ~b=1~.
3. Proof by calculation. Let ~a~ and ~b~ be any two real numbers.
   a. Find the formula again by expanding ~(a+b)(a^2+2ab+b^2)~.
   b. By replacing ~b~ with ~-b~, expand ~(a-b)^3~.
4. Quick calculations.
   a. Work out ~11^3~ and ~101^3~ using the formula.
   b. Work out ~99^3~.
   c. The edge of a cube is increased by $10\,\%$: an edge of ~1~ becomes ~1+0.1~. By what percentage does the volume increase? How much of this comes from the three slabs?
5. A common mistake. A student writes: "~(a+b)^3=a^3+b^3~".
   a. Show that ~(a+b)^3-(a^3+b^3)=3ab(a+b)~.
   b. Reminder: a product is zero when one of its factors is zero. In which cases is the student's equality true?
6. The painted cube. Identical small cubes are put together to form a large cube with ~n~ small cubes along each edge, where $n\geqslant3$. The six faces of the large cube are painted, and then it is taken apart.
   a. For ~n=3~, how many small cubes have ~3~ painted faces? ~2~ faces? ~1~ face? none?
   b. Write these four numbers in terms of ~n~. Work them out for ~n=10~ and check the total.
   c. By expanding ~((n-2)+2)^3~, show that the total of the four numbers is always ~n^3~.

A square of side ~a+b~ can be cut into four pieces, and we can read ~(a+b)^2~ from them. What happens with a cube of edge ~a+b~?

1. The formula. A cube of edge ~a+b~, with ~a>0~ and ~b>0~, is cut by three planes parallel to its faces.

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

   a. Describe all the pieces, including the one that cannot be seen: how many there are, their dimensions, their volume. Deduce an expanded expression for ~(a+b)^3~.
   b. Prove this formula by calculation, for all real numbers ~a~ and ~b~.
2. A student writes: "~(a+b)^3=a^3+b^3~". Find all the cases in which the student is right.
3. The painted cube. Identical small cubes are put together to form a large cube with ~n~ small cubes along each edge, where $n\geqslant3$. The six faces of the large cube are painted, and then it is taken apart.
   a. How many small cubes have three painted faces? two faces? one face? none? Answer in terms of ~n~.
   b. Check by calculation that the total is ~n^3~.
4. A sum.
   a. Expand ~(n+1)^3-n^3~.
   b. Work out ~3n^2+3n+1~ for ~n=0~, ~n=1~, ~n=2~ and ~n=3~, then add the four results. What do you notice?
   c. Without working out the ten numbers, find the sum of the numbers ~3n^2+3n+1~ for ~n~ from ~0~ to ~9~. Justify.

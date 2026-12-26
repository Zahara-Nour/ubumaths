The idea: the slabs can be counted in several ways. Algebra shows that the correct formulae all give the same result.

1. Here are two possible ways of cutting up the border, drawn for ~n=3~.

   ```figure
   fenetre: -0.2 ; 12.2 ; -0.2 ; 5.2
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
   ```

   **First way (on the left).** We go round the pool and cut the border into four strips of the same length. Each strip contains just one corner, so it has ~n+1~ slabs. There are ~4(n+1)=4n+4~ slabs.

   **Second way (on the right).** We count two whole sides, with ~n+2~ slabs each, then the other two sides without the corners, with ~n~ slabs each:

   $$\begin{align*} 2(n+2)+2n &= 2n+4+2n \\ &= 4n+4 \end{align*}$$

   **Both ways of counting give ~u(n)=4n+4~.** We check with the first three pools: ~u(1)=8~, ~u(2)=12~ and ~u(3)=16~.

   We could also take the large square, with side ~n+2~, and remove the pool:

   $$\begin{align*} (n+2)^2-n^2 &= n^2+4n+4-n^2 \\ &= 4n+4 \end{align*}$$

2.
   a. For every whole number ~n>=1~:

      $$\begin{align*} u(n+1)-u(n) &= 4(n+1)+4-(4n+4) \\ &= 4n+8-4n-4 \\ &= 4 \end{align*}$$

      The difference is constant. **The sequence ~u~ is arithmetic, with common difference ~4~.**

      When the side of the pool increases by ~1~ m, each of the four sides of the border gets one slab longer. There are still ~4~ corners. That does make ~4~ extra slabs.

   b. ~u(25)=4*25+4=104~. **We need ~104~ slabs.**

3. We look for the whole numbers ~n~ such that the number of slabs is at most ~150~:

   $$\begin{align*} 4n+4 &\leqslant 150 \\ 4n &\leqslant 146 \\ n &\leqslant 36.5 \end{align*}$$

   The largest whole number that works is ~36~. This pool needs ~u(36)=4*36+4=148~ slabs, and ~150-148=2~. **The largest pool has sides of ~36~ m, and there are ~2~ slabs left over.** The next pool would need ~152~ slabs: we do not have enough.

4.
   a. The first border surrounds the grey slab, a square with sides of ~1~ m. Each border adds one slab on the left and one slab on the right: the side of the square increases by ~2~ m. Before border number ~k~ is laid, ~k-1~ borders are already there. So the square to be surrounded has sides of ~1+2(k-1)=2k-1~ metres.

      We use the formula from question 1) with a square of side ~2k-1~:

      $$\begin{align*} v(k) &= 4(2k-1)+4 \\ &= 8k-4+4 \\ &= 8k \end{align*}$$

      Then ~v(k+1)-v(k)=8(k+1)-8k=8~. The difference is constant. **We have ~v(k)=8k~: the sequence ~v~ is arithmetic, with common difference ~8~.** Each border has ~8~ more slabs than the one before.

   b. The side was ~1~ m at the start. It increased by ~2~ m with each border: ~1+2*10=21~. The large square contains ~21^2=441~ slabs. **The large square has sides of ~21~ m and contains ~441~ slabs in all.** There was no need to add up the slabs of the ten borders.

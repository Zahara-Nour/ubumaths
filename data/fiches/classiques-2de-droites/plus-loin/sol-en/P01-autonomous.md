The idea is to represent all the possible plans by a region of the plane, then to look in this region for the point that gives the largest profit.

1.
   a. We cannot make a negative number of bags: $x\geqslant0$ and $y\geqslant0$. The work gives $x+y\leqslant40$, the leather gives $2x+y\leqslant60$ and the clasps give $x\leqslant25$.

      We isolate ~y~: $y\leqslant-x+40$ and $y\leqslant-2x+60$. **So the points we want are below two lines, or on them**, to the left of the vertical line with equation ~x=25~, or on it, and they are neither to the left of the ~y~-axis nor below the ~x~-axis.

      ```figure
      fenetre: -6 ; 50 ; -6 ; 66
      taille: grande
      axes: oui
      grille: 5
      graduations: 10
      description: The lines with equations x + y = 40, 2x + y = 60 and x = 25. The possible region is the shaded polygon with vertices (0 ; 0), (25 ; 0), (25 ; 10), (20 ; 20) and (0 ; 40).
      ---
      polygone(point(0, 0, visible=faux), point(25, 0, visible=faux), point(25, 10, visible=faux), point(20, 20, visible=faux), point(0, 40, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      droite(point(0, 40, visible=faux), point(40, 0, visible=faux), couleur="orange", epaisseur=2)
      droite(point(0, 60, visible=faux), point(30, 0, visible=faux), couleur="vert", epaisseur=2)
      droite(point(25, 0, visible=faux), point(25, 10, visible=faux), couleur="gris", trait="tirets", epaisseur=2)
      point(0, 0, couleur="noir", etiquette="aucune")
      point(25, 0, couleur="noir", etiquette="aucune")
      point(25, 10, couleur="noir", etiquette="aucune")
      point(20, 20, couleur="noir", etiquette="aucune")
      point(0, 40, couleur="noir", etiquette="aucune")
      texte(16.3, 47, "2x + y = 60", couleur="vert")
      texte(41, 11, "x + y = 40", couleur="orange")
      texte(30.5, 62, "x = 25", couleur="gris")
      texte(18.5, 8.5, "(25 ; 10)")
      texte(13.5, 18, "(20 ; 20)")
      ```

      The possible plans are the points of this region whose two coordinates are whole numbers. **The region has five vertices.**

      - $(0\,;0)$ is the origin.
      - $(25\,;0)$ is on the line with equation ~x=25~ and on the ~x~-axis.
      - $(25\,;10)$: on the line with equation $y=-2x+60$, if ~x=25~, then $y=-50+60=10$.
      - $(20\,;20)$: where the lines with equations $y=-x+40$ and $y=-2x+60$ intersect, we have $-x+40=-2x+60$, so ~x=20~, then $y=-20+40=20$.
      - $(0\,;40)$: on the line with equation $y=-x+40$, if ~x=0~, then ~y=40~.

   b. The profit, in euros, is ~50x+30y~. The lines of equal profit have gradient $-\dfrac{5}{3}$. For example, for ~600~ €, we get $y=-\dfrac{5}{3}x+20$, and for ~900~ €, $y=-\dfrac{5}{3}x+30$.

      ```figure
      fenetre: -6 ; 50 ; -6 ; 66
      taille: grande
      axes: oui
      grille: 5
      graduations: 10
      description: The possible region and three parallel lines, marked 600 €, 900 € and 1600 €. The highest one touches the region at the point (20 ; 20) only.
      ---
      polygone(point(0, 0, visible=faux), point(25, 0, visible=faux), point(25, 10, visible=faux), point(20, 20, visible=faux), point(0, 40, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      droite(point(0, 20, visible=faux), point(12, 0, visible=faux), couleur="orange", trait="tirets", epaisseur=2)
      droite(point(0, 30, visible=faux), point(18, 0, visible=faux), couleur="orange", trait="tirets", epaisseur=2)
      droite(point(20, 20, visible=faux), point(32, 0, visible=faux), couleur="orange", epaisseur=3)
      point(20, 20, couleur="noir", etiquette="aucune")
      texte(4.9, 4, "600 €", couleur="orange")
      texte(20.5, 4, "900 €", couleur="orange")
      texte(17, 37, "1600 €", couleur="orange")
      texte(26.5, 21, "(20 ; 20)")
      ```

      The largest profit is reached at a vertex. So we work out the profit at each vertex.

      | vertex | profit (€) |
      | --- | --- |
      | $(0\,;0)$ | $0$ |
      | $(25\,;0)$ | $1250$ |
      | $(25\,;10)$ | $1550$ |
      | $(20\,;20)$ | $1600$ |
      | $(0\,;40)$ | $1200$ |

      **The best plan is ~20~ large bags and ~20~ small bags, for ~1600~ €.** These are whole numbers: this plan can be carried out.

2.
   a. We expand the right-hand side and collect like terms:

      $$\begin{align*} &m(x+y)+n(2x+y) \\ &= (m+2n)x+(m+n)y \end{align*}$$

      It is enough to have ~m+2n=50~ and ~m+n=30~. The first sum is ~n~ more than the second, so ~n=50-30=20~, then ~m=30-20=10~. **We get $50x+30y=10(x+y)+20(2x+y)$.**

   b. Let $(x\,;y)$ be a possible plan. Then $x+y\leqslant40$ and $2x+y\leqslant60$. We multiply these inequalities by ~10~ and by ~20~, which are positive, then we add:

      $$\begin{align*} 50x+30y &\leqslant 10\times40+20\times60 \\ 50x+30y &\leqslant 1600 \end{align*}$$

      **The profit is never more than ~1600~ €.** The plan $(20\,;20)$ is possible and brings in $50\times20+30\times20=1600$: it is indeed the best one.

      If ~x+y~ were less than ~40~, or ~2x+y~ less than ~60~, the profit would be strictly less than ~1600~ €. So to reach it, we need ~x+y=40~ and ~2x+y=60~, which gives ~x=20~ and ~y=20~ by question 1) a). **No other plan brings in as much.**

3.
   a. The profit is now ~70x+30y~. The possible plans do not change.

      | vertex | profit (€) |
      | --- | --- |
      | $(0\,;0)$ | $0$ |
      | $(25\,;0)$ | $1750$ |
      | $(25\,;10)$ | $2050$ |
      | $(20\,;20)$ | $2000$ |
      | $(0\,;40)$ | $1200$ |

      **The best plan is now ~25~ large bags and ~10~ small bags, for ~2050~ €.** The vertex has changed: the lines of equal profit have gradient $-\dfrac{7}{3}$, and they are steeper than the side with gradient ~-2~.

   b. The profit is $60x+30y=30(2x+y)$. Since $2x+y\leqslant60$, it is not more than $30\times60=1800$. It is equal to ~1800~ € when ~2x+y=60~, that is $y=60-2x$.

      The other constraints must also hold. We have $x+y=60-x$, so $x+y\leqslant40$ is equivalent to $x\geqslant20$. Moreover, $x\leqslant25$. Since ~x~ is a whole number, it is ~20~, ~21~, ~22~, ~23~, ~24~ or ~25~.

      **The largest profit is ~1800~ €. It is reached by six plans: $(20\,;20)$, $(21\,;18)$, $(22\,;16)$, $(23\,;14)$, $(24\,;12)$ and $(25\,;10)$.**

      ```figure
      fenetre: 14 ; 31 ; 6 ; 24
      taille: moyenne
      axes: non
      grille: 1
      description: A close-up of the possible region around the side joining (20 ; 20) to (25 ; 10). Six points with whole-number coordinates are marked on this side.
      ---
      zone(point(14, 6, visible=faux), point(25, 6, visible=faux), point(25, 10, visible=faux), point(20, 20, visible=faux), point(16, 24, visible=faux), point(14, 24, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
      segment(point(25, 6, visible=faux), point(25, 10, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(20, 20, visible=faux), point(16, 24, visible=faux), couleur="bleu", epaisseur=2)
      droite(point(20, 20, visible=faux), point(25, 10, visible=faux), couleur="orange", epaisseur=3)
      point(20, 20, couleur="noir", etiquette="aucune")
      point(21, 18, couleur="noir", etiquette="aucune")
      point(22, 16, couleur="noir", etiquette="aucune")
      point(23, 14, couleur="noir", etiquette="aucune")
      point(24, 12, couleur="noir", etiquette="aucune")
      point(25, 10, couleur="noir", etiquette="aucune")
      texte(22.2, 20.3, "(20 ; 20)")
      texte(23.2, 18.3, "(21 ; 18)")
      texte(24.2, 16.3, "(22 ; 16)")
      texte(25.2, 14.3, "(23 ; 14)")
      texte(26.2, 12.3, "(24 ; 12)")
      texte(27.2, 10.3, "(25 ; 10)")
      ```

      Here the lines of equal profit have the same gradient as the side joining $(20\,;20)$ to $(25\,;10)$. The last contact is this whole side.

4.
   a. We use the equality of question 2) a), which is still true.

      *One more hour.* Now $x+y\leqslant41$, so the profit is not more than $10\times41+20\times60=1610$. To reach it, we need $-x+41=-2x+60$, so ~x=19~, then ~y=22~. This plan takes ~41~ h, ~60~ sheets and ~19~ clasps: it is possible. **The profit increases by ~10~ €.**

      *One more sheet.* Now $2x+y\leqslant61$, so the profit is not more than $10\times40+20\times61=1620$. To reach it, we need $-x+40=-2x+61$, so ~x=21~, then ~y=19~. This plan takes ~40~ h, ~61~ sheets and ~21~ clasps: it is possible. **The profit increases by ~20~ €.**

      *One more clasp.* The proof in question 2) does not use the clasps: the profit is still never more than ~1600~ €. **The profit does not increase.** The best plan already leaves ~5~ clasps unused.

   b. **The gains ~10~ and ~20~ are the numbers ~m~ and ~n~ of question 2).** They tell us what one unit of each resource is worth to the workshop.

      This method is called **linear programming**. It is used to organise factories, transport or timetables, sometimes with thousands of unknowns: a computer then replaces the drawing.

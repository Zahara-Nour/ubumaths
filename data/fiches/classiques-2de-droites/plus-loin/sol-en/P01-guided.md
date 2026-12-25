The idea is to represent all the possible plans by a region of the plane, then to look in this region for the point that gives the largest profit.

1.
   a. We work out the work, the leather and the clasps needed.

      | $(x\,;y)$ | work (h) | leather | clasps |
      | --- | --- | --- | --- |
      | $(10\,;20)$ | $30$ | $40$ | $10$ |
      | $(20\,;25)$ | $45$ | $65$ | $20$ |
      | $(25\,;12)$ | $37$ | $62$ | $25$ |

      **$(10\,;20)$ is possible.** **$(20\,;25)$ is not**: it would take ~45~ h and ~65~ sheets. **$(25\,;12)$ is not**: it would take ~62~ sheets.

   b. We cannot make a negative number of bags: $x\geqslant0$ and $y\geqslant0$. Each bag takes ~1~ h, and there are ~40~ h available: $x+y\leqslant40$. A large bag takes ~2~ sheets, a small bag ~1~ sheet, and there are ~60~ sheets available: $2x+y\leqslant60$. Each large bag needs a clasp, and there are ~25~ of them: $x\leqslant25$.

   c. We isolate ~y~ in the inequalities: $y\leqslant-x+40$ and $y\leqslant-2x+60$. **So the points we want are below the first two lines, or on them.** They are also to the left of the vertical line with equation ~x=25~, or on it, and they are neither to the left of the ~y~-axis nor below the ~x~-axis. Check with $(10\,;20)$, which is possible: it is indeed in the shaded region.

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

      The possible plans are the points of this region whose two coordinates are whole numbers.

   d. We read off five vertices. We justify their coordinates.

      - $(0\,;0)$ is the origin.
      - $(25\,;0)$ is on the line with equation ~x=25~ and on the ~x~-axis.
      - $(25\,;10)$: on the line with equation $y=-2x+60$, if ~x=25~, then $y=-50+60=10$.
      - $(20\,;20)$: where the lines with equations $y=-x+40$ and $y=-2x+60$ intersect, we have $-x+40=-2x+60$, so ~x=20~, then $y=-20+40=20$.
      - $(0\,;40)$: on the line with equation $y=-x+40$, if ~x=0~, then ~y=40~.

2.
   a. **The profit is ~50x+30y~.** For ~600~ €, we isolate ~y~ in ~50x+30y=600~:

      $$\begin{align*} 30y &= -50x+600 \\ y &= -\dfrac{5}{3}x+20 \end{align*}$$

      In the same way, for ~900~ €: $y=-\dfrac{5}{3}x+30$. **The two lines have the same gradient, $-\dfrac{5}{3}$, and different ~y~-intercepts: they are parallel.**

   b. When the ruler slides upwards, the profit increases. **The last vertex touched seems to be $(20\,;20)$.**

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

      The gradients explain this. The line with gradient $-\dfrac{5}{3}$ is steeper than the side with gradient ~-1~, but less steep than the side with gradient ~-2~. So it leaves the region at the vertex where these two sides meet.

   c. We substitute ~x~ and ~y~ into ~50x+30y~.

      | vertex | profit (€) |
      | --- | --- |
      | $(0\,;0)$ | $0$ |
      | $(25\,;0)$ | $1250$ |
      | $(25\,;10)$ | $1550$ |
      | $(20\,;20)$ | $1600$ |
      | $(0\,;40)$ | $1200$ |

      The largest profit is reached at a vertex. **So the best plan is ~20~ large bags and ~20~ small bags, for ~1600~ €.** These are whole numbers: this plan can be carried out.

3.
   a. We expand the right-hand side:

      $$\begin{align*} &10(x+y)+20(2x+y) \\ &= 10x+10y+40x+20y \\ &= 50x+30y \end{align*}$$

   b. The plan is possible, so $x+y\leqslant40$ and $2x+y\leqslant60$. We multiply these inequalities by ~10~ and by ~20~, which are positive, then we add:

      $$\begin{align*} 50x+30y &\leqslant 10\times40+20\times60 \\ 50x+30y &\leqslant 1600 \end{align*}$$

      **The profit is never more than ~1600~ €.**

   c. If ~x+y~ were less than ~40~, or ~2x+y~ less than ~60~, the profit would be strictly less than ~1600~ €. So we need ~x+y=40~ and ~2x+y=60~. By question 1) d), this gives ~x=20~ and ~y=20~. Conversely, this plan is possible and brings in $50\times20+30\times20=1600$. **The profit of ~1600~ € is reached only for ~20~ large bags and ~20~ small bags.** This time, the proof uses no graph.

4.
   a. The profit is now ~70x+30y~. The possible plans do not change.

      | vertex | profit (€) |
      | --- | --- |
      | $(0\,;0)$ | $0$ |
      | $(25\,;0)$ | $1750$ |
      | $(25\,;10)$ | $2050$ |
      | $(20\,;20)$ | $2000$ |
      | $(0\,;40)$ | $1200$ |

      **The best plan is now ~25~ large bags and ~10~ small bags, for ~2050~ €.** The vertex has changed: the lines of equal profit have gradient $-\dfrac{7}{3}$, and they are steeper than the side with gradient ~-2~.

   b. The profit is ~60x+30y~, and $30(2x+y)=60x+30y$. Since $2x+y\leqslant60$, it is not more than $30\times60=1800$. It is equal to ~1800~ € when ~2x+y=60~, that is $y=60-2x$.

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

5.
   a. The equality in question 3) a) is still true. Now $x+y\leqslant41$, so:

      $$\begin{align*} 50x+30y &\leqslant 10\times41+20\times60 \\ 50x+30y &\leqslant 1610 \end{align*}$$

      To reach ~1610~ €, we need ~x+y=41~ and ~2x+y=60~. Then $-x+41=-2x+60$, so ~x=19~, then $y=-19+41=22$. This plan takes ~41~ h, ~60~ sheets and ~19~ clasps: it is possible. **The largest profit is ~1610~ €, with ~19~ large bags and ~22~ small bags.**

   b. This time, $x+y\leqslant40$ and $2x+y\leqslant61$:

      $$\begin{align*} 50x+30y &\leqslant 10\times40+20\times61 \\ 50x+30y &\leqslant 1620 \end{align*}$$

      To reach ~1620~ €, we need $-x+40=-2x+61$, so ~x=21~, then $y=-21+40=19$. This plan takes ~40~ h, ~61~ sheets and ~21~ clasps: it is possible. **The largest profit is ~1620~ €, with ~21~ large bags and ~19~ small bags.**

   c. **One more hour brings in ~10~ €, and one more sheet of leather brings in ~20~ €.** These are the numbers ~10~ and ~20~ in the equality of question 3) a). They tell us what one unit of each resource is worth to the workshop.

      **One more clasp brings in nothing.** The best plan uses ~20~ clasps out of ~25~: there are already ~5~ left over.

      This method is called **linear programming**. It is used to organise factories, transport or timetables, sometimes with thousands of unknowns: a computer then replaces the drawing.

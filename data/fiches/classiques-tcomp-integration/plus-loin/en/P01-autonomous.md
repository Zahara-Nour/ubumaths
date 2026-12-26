In 1613, for his wedding, the astronomer Johannes Kepler buys some wine. The merchant measures each barrel by simply dipping a ruler through the bung hole, the opening at the top of the barrel. Intrigued, Kepler publishes a book on the volume of barrels in 1615.

**First tool: volume by slices.** We place a solid along an axis, between the ~x~-values ~a~ and ~b~. We cut it into very thin slices, perpendicular to the axis. The cut through the solid at the point ~x~ of the axis is called a **cross-section**; its area is written ~S(x)~. A slice of thickness $\Delta x$ is almost a very flat cylinder: its volume is roughly $S(x)\times\Delta x$.

But $S(x)\times\Delta x$ is also the area of a rectangle of width $\Delta x$ and height ~S(x)~. So adding up the slices means adding up rectangles under the graph of the function ~S~. The thinner the slices, the closer the total is to an integral. We accept that, if ~S~ is continuous, the volume ~V~ of the solid is exactly:

$$V=\displaystyle\int_a^b S(x)\,\mathrm{d}x$$

**Second tool: the three-section rule.** Often, we do not know ~S(x)~ for every ~x~. We then measure only three cross-sections: the two ends, and the middle one, at $m=\dfrac{a+b}{2}$. We calculate the number:

$$K=\dfrac{b-a}{6}\times\left(S(a)+4S(m)+S(b)\right)$$

It is the length ~b-a~ multiplied by an average of the three areas, in which the middle one counts four times. Today this rule is named after Thomas Simpson (18th century). We are going to see when ~K~ is equal to ~V~, and when it is only close to it.

1. **Testing the first tool.** Use an integral to find the formula for the volume of a cone of height ~H~ and base radius ~R~. Place the apex at ~0~ and the centre of the base at ~H~.
2. **Why does the rule work?**
   a. Take an interval centred at zero, $[-c\,;c]$, with ~c>0~. Prove that ~K=V~ if ~S(x)=kx^3+px^2+qx+u~, where ~k~, ~p~, ~q~ and ~u~ are real numbers.
   b. By translating the figure, extend this result to any interval $[a\,;b]$. Is it still true for degree ~4~? You may study $x\mapsto x^4$ on $[-1\,;1]$.
3. **The barrel.** A barrel lying on its side is ~9~ dm long. Its radius is ~2.5~ dm at both ends and ~3~ dm in the middle. We place its axis on the interval $[-4.5\,;4.5]$, in decimetres. Remember that 1 dm³ = 1 L.

   ```figure
   fenetre: -6.6 ; 6.6 ; -4.9 ; 3.4
   taille: grande
   description: Cut through a barrel lying on its side, along its length. It is wider in the middle than at the two ends. The axis is dashed. Three cross-sections are drawn, at -4.5, 0 and 4.5. Their radii are 2.5 dm, 3 dm and 2.5 dm. The length of the barrel is 9 dm.
   ---
   polygone(point(-4.5, 2.5, visible=faux), point(-4, 2.605, visible=faux), point(-3.5, 2.698, visible=faux), point(-3, 2.778, visible=faux), point(-2.5, 2.846, visible=faux), point(-2, 2.901, visible=faux), point(-1.5, 2.944, visible=faux), point(-1, 2.975, visible=faux), point(-0.5, 2.994, visible=faux), point(0, 3, visible=faux), point(0.5, 2.994, visible=faux), point(1, 2.975, visible=faux), point(1.5, 2.944, visible=faux), point(2, 2.901, visible=faux), point(2.5, 2.846, visible=faux), point(3, 2.778, visible=faux), point(3.5, 2.698, visible=faux), point(4, 2.605, visible=faux), point(4.5, 2.5, visible=faux), point(4.5, -2.5, visible=faux), point(4, -2.605, visible=faux), point(3.5, -2.698, visible=faux), point(3, -2.778, visible=faux), point(2.5, -2.846, visible=faux), point(2, -2.901, visible=faux), point(1.5, -2.944, visible=faux), point(1, -2.975, visible=faux), point(0.5, -2.994, visible=faux), point(0, -3, visible=faux), point(-0.5, -2.994, visible=faux), point(-1, -2.975, visible=faux), point(-1.5, -2.944, visible=faux), point(-2, -2.901, visible=faux), point(-2.5, -2.846, visible=faux), point(-3, -2.778, visible=faux), point(-3.5, -2.698, visible=faux), point(-4, -2.605, visible=faux), point(-4.5, -2.5, visible=faux), couleur="marron", remplissage="marron", opacite_fond=0.12)
   segment(point(-6.3, 0, visible=faux), point(6.3, 0, visible=faux), couleur="gris", trait="tirets")
   segment(point(-4.5, -2.5, visible=faux), point(-4.5, 2.5, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0, -3, visible=faux), point(0, 3, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(4.5, -2.5, visible=faux), point(4.5, 2.5, visible=faux), couleur="bleu", epaisseur=2)
   texte(-5.65, 1.3, "2.5 dm", couleur="bleu")
   texte(0.95, 1.3, "3 dm", couleur="bleu")
   texte(5.65, 1.3, "2.5 dm", couleur="bleu")
   texte(-5.35, -0.5, "−4.5", couleur="noir")
   texte(0.45, -0.5, "0", couleur="noir")
   texte(5.2, -0.5, "4.5", couleur="noir")
   vecteur(point(-4.5, -3.7, visible=faux), point(4.5, -3.7, visible=faux), couleur="gris")
   vecteur(point(4.5, -3.7, visible=faux), point(-4.5, -3.7, visible=faux), couleur="gris")
   texte(0, -4.3, "9 dm", couleur="noir")
   ```

   a. Find a lower and an upper bound for the volume of the barrel using two cylinders, then estimate it with the three-section rule. Round to the nearest tenth of a litre.
   b. Suppose that the outline is an arc of a parabola: the radius at ~x~ is $3-\dfrac{2x^2}{81}$. Calculate the exact volume. By what percentage is the rule wrong?
   c. Now suppose that the outline is an arc of an ellipse. We accept that $S(x)=\pi\left(9-\dfrac{11x^2}{81}\right)$. What is the exact volume?
4. **From the barrel to any integral.** Let ~f~ be a continuous function on $[a\,;b]$. We cut $[a\,;b]$ into ~n~ intervals of equal length. On each one, we approximate the integral of ~f~ in three ways: by the rectangle whose height is the value of ~f~ at the midpoint, by the trapezium, and by the three-section rule, where ~f~ replaces ~S~. We add up the ~n~ results: we get $M_n$, $T_n$ and $K_n$.
   a. Prove that $K_n=\dfrac{2M_n+T_n}{3}$.
   b. Write a Python program that returns $T_n$, $M_n$ and $K_n$. Test it with $\displaystyle\int_1^2\dfrac{1}{x}\,\mathrm{d}x$, and give the exact value of this integral. When we go from ~n=5~ to ~n=10~, by roughly how much is the error of $T_n$ divided? And the error of $K_n$?
   c. We accept that no antiderivative of $x\mapsto\mathrm{e}^{-x^2}$ can be written with the usual functions. Give an approximate value of $\displaystyle\int_0^1\mathrm{e}^{-x^2}\,\mathrm{d}x$.
5. **Was the merchant right?** He takes a single measurement. He dips his ruler into the full barrel, from the bung hole to the furthest point, at the bottom of one end. He reads the wet length ~w~, and his price depends only on ~w~. We replace the barrel by a cylinder lying on its side, of length ~h~ and radius ~r~, with the hole in the middle.

   ```figure
   fenetre: -5.8 ; 5 ; -1.6 ; 5.8
   taille: moyenne
   description: Cut through an almost cylindrical barrel lying on its side: a rectangle of length h and height 2r. The ruler starts from the bung hole, in the middle of the top side, and goes to the bottom right-hand corner. Its wet length is w.
   ---
   polygone(point(-4, 0, visible=faux), point(4, 0, visible=faux), point(4, 4.4, visible=faux), point(-4, 4.4, visible=faux), couleur="marron", remplissage="marron", opacite_fond=0.12)
   segment(point(0, 4.4, visible=faux), point(4, 0, visible=faux), couleur="bleu", epaisseur=3)
   texte(0, 5.1, "bung hole", couleur="noir")
   texte(2.5, 2.6, "w", couleur="bleu")
   vecteur(point(-4, -0.6, visible=faux), point(4, -0.6, visible=faux), couleur="gris")
   vecteur(point(4, -0.6, visible=faux), point(-4, -0.6, visible=faux), couleur="gris")
   texte(0, -1.15, "h", couleur="noir")
   vecteur(point(-4.6, 0, visible=faux), point(-4.6, 4.4, visible=faux), couleur="gris")
   vecteur(point(-4.6, 4.4, visible=faux), point(-4.6, 0, visible=faux), couleur="gris")
   texte(-5.2, 2.2, "2r", couleur="noir")
   ```

   a. The number ~w~ is fixed. Express the volume in terms of ~h~. For which length ~h~ is it greatest? What is then the ratio of the length of the barrel to its diameter?
   b. The length of a barrel differs from this ideal length by ~10~ %, above or below, for the same value of ~w~. What percentage of the greatest volume is lost? Was the merchant right to be satisfied with a single measurement?

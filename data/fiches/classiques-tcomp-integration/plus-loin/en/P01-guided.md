In 1613, for his wedding, the astronomer Johannes Kepler buys some wine. The merchant measures each barrel by simply dipping a ruler through the bung hole, the opening at the top of the barrel. Intrigued, Kepler publishes a book on the volume of barrels in 1615.

**First tool: volume by slices.** We place a solid along an axis, between the ~x~-values ~a~ and ~b~. We cut it into very thin slices, perpendicular to the axis. The cut through the solid at the point ~x~ of the axis is called a **cross-section**; its area is written ~S(x)~. A slice of thickness $\Delta x$ is almost a very flat cylinder: its volume is roughly $S(x)\times\Delta x$.

But $S(x)\times\Delta x$ is also the area of a rectangle of width $\Delta x$ and height ~S(x)~. So adding up the slices means adding up rectangles under the graph of the function ~S~. The thinner the slices, the closer the total is to an integral. We accept that, if ~S~ is continuous, the volume ~V~ of the solid is exactly:

$$V=\displaystyle\int_a^b S(x)\,\mathrm{d}x$$

**Second tool: the three-section rule.** Often, we do not know ~S(x)~ for every ~x~. We then measure only three cross-sections: the two ends, and the middle one, at $m=\dfrac{a+b}{2}$. We calculate the number:

$$K=\dfrac{b-a}{6}\times\left(S(a)+4S(m)+S(b)\right)$$

It is the length ~b-a~ multiplied by an average of the three areas, in which the middle one counts four times. Today this rule is named after Thomas Simpson (18th century). We are going to see when ~K~ is equal to ~V~, and when it is only close to it.

1. **Testing the first tool.** A cone has height ~H~ and base radius ~R~. We place its apex at ~0~ and the centre of its base at ~H~.
   a. Let ~x~ be in $[0\,;H]$. The cross-section at ~x~ is a disc. Using similar triangles, show that its radius is $\dfrac{Rx}{H}$. Deduce ~S(x)~.
   b. Calculate the volume of the cone with an integral. Which well-known formula do we find?
2. **Why does the rule work?** We start with an interval centred at zero, $[-c\,;c]$, with ~c>0~. Its midpoint is ~0~ and its length is ~2c~.
   a. Suppose that ~S(x)=px^2+qx+u~, where ~p~, ~q~ and ~u~ are real numbers. Calculate $V=\displaystyle\int_{-c}^{c}S(x)\,\mathrm{d}x$, then ~K~. Show that ~V~ and ~K~ are both equal to $\dfrac{2pc^3}{3}+2uc$.
   b. We add a term of degree ~3~: ~S(x)=kx^3+px^2+qx+u~. Show that neither ~V~ nor ~K~ changes.
   c. Now take any interval $[a\,;b]$, with midpoint ~m~. We translate the figure to bring ~m~ to ~0~: the function becomes $x\mapsto S(x+m)$. Explain why the rule is still exact for all polynomials of degree less than or equal to ~3~.
   d. Compare the integral and the number ~K~ for the function $x\mapsto x^4$ on $[-1\,;1]$. Conclude.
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

   a. Which cylinder of the same length is contained in the barrel? Which cylinder contains it? Deduce a lower and an upper bound for the volume, in litres, to one decimal place.
   b. Calculate ~K~ with the three cross-sections. Give the exact value, then round to the nearest tenth of a litre.
   c. Suppose that the outline of the barrel is an arc of a parabola: the radius at ~x~ is $3-\dfrac{2x^2}{81}$. Check this radius in the middle and at both ends. Write ~S(x)~ in expanded form, then calculate ~V~. By what percentage of ~V~ is the rule wrong?
   d. Now suppose that the outline is an arc of an ellipse. We accept that $S(x)=\pi\left(9-\dfrac{11x^2}{81}\right)$. Check the three cross-sections. Why do we know the volume without calculating an integral?
4. **From the barrel to any integral.** Let ~f~ be a continuous function on $[a\,;b]$, and $m=\dfrac{a+b}{2}$. We replace ~S~ by ~f~ in the rule: ~K~ is then an approximate value of $\displaystyle\int_a^b f(x)\,\mathrm{d}x$. Let $M=(b-a)\times f(m)$ be the value given by the midpoint rectangle, and $T=(b-a)\times\dfrac{f(a)+f(b)}{2}$ the value given by the trapezium.
   a. Prove that $K=\dfrac{2M+T}{3}$.
   b. Take $f(x)=\dfrac{1}{x}$ on $[1\,;2]$. Calculate the exact value of the integral, then ~T~, ~M~ and ~K~. Which of the three is closest to the integral?
   c. To be more accurate, we cut $[a\,;b]$ into ~n~ intervals of equal length. We calculate ~M~ and ~T~ on each one, and add up: we get $M_n$ and $T_n$. Let $K_n=\dfrac{2M_n+T_n}{3}$. Complete the program, which returns $T_n$, $M_n$ and $K_n$. Run it for ~n=2~ and ~n=10~.

      ```python
      from math import exp

      def f(x):
          return 1 / x

      def approche(a, b, n):
          pas = (b - a) / n
          M = 0
          T = 0
          for i in range(n):
              x = a + i * pas
              y = x + pas
              M = M + pas * f(.........)
              T = T + pas * (.........) / 2
          K = .........
          return T, M, K
      ```

   d. Calculate the difference between $T_n$ and $\ln(2)$ for ~n=5~, then for ~n=10~. Do the same with $K_n$. When ~n~ doubles, by roughly how much is each difference divided?
   e. We accept that no antiderivative of $x\mapsto\mathrm{e}^{-x^2}$ can be written with the usual functions. Give an approximate value of $\displaystyle\int_0^1\mathrm{e}^{-x^2}\,\mathrm{d}x$ using $K_{10}$.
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

   a. Show that $w^2=\left(\dfrac{h}{2}\right)^2+(2r)^2$. Deduce that ~0<h<2w~ and that the volume is:

      $$V(h)=\dfrac{\pi}{4}\left(w^2h-\dfrac{h^3}{4}\right)$$
   b. The number ~w~ is fixed. Study the variations of ~V~ on $]0\,;2w[$. Show that the volume is greatest when ~h~ is $\dfrac{2w}{\sqrt{3}}$.
   c. Show that, for this ideal length, $h=\sqrt{2}\times2r$. Interpret.
   d. The length of a barrel is ~t~ times the ideal length, with $0<t<\sqrt{3}$. Show that its volume, divided by the greatest volume, is $\dfrac{3t-t^3}{2}$. Calculate this quotient for ~t=0.9~ and ~t=1.1~.
   e. What is the value of the derivative of ~V~ at the maximum? Explain why a single measurement can be enough for the merchant.

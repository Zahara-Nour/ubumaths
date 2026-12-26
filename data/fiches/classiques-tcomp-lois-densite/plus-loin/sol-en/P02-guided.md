In all three draws, everything depends on a single quantity: the distance from the centre to the chord. But this distance does not have the same distribution from one draw to another.

1.
   a. The triangle is equilateral, so its three vertices divide the full turn around the centre into three equal angles. So the angle formed by $[OB]$ and $[OC]$ measures ~120~°. Let ~H~ be the midpoint of $[BC]$. The triangle ~OBC~ is isosceles at ~O~, so $(OH)$ is perpendicular to $(BC)$ and divides this angle into two angles of ~60~°. In the triangle ~OHB~, right-angled at ~H~, with ~OB=1~:

      $$\begin{align*} OH &= \cos(60°)=\dfrac{1}{2} \\ HB &= \sin(60°)=\dfrac{\sqrt{3}}{2} \end{align*}$$

      **The centre is at distance $\dfrac{1}{2}$ from the side, and $BC=2HB=\sqrt{3}$.**

   b. Let ~I~ be the midpoint of $[MN]$. If ~d=0~, the chord is a diameter and the formula does give ~2~. Otherwise, the triangle ~OIM~ is right-angled at ~I~, with ~OI=d~ and ~OM=1~. By Pythagoras' theorem, $IM^2=1-d^2$. So:

      $$MN=2IM=2\sqrt{1-d^2}$$

   c. The chord is long when $2\sqrt{1-d^2}>\sqrt{3}$. Both sides are positive, so we can compare their squares:

      $$\begin{align*} 4(1-d^2) &> 3 \\ 1-d^2 &> \dfrac{3}{4} \\ d^2 &< \dfrac{1}{4} \end{align*}$$

      Each inequality is equivalent to the previous one. As $d\geqslant0$, **the chord is long if and only if $d<\dfrac{1}{2}$**.

2.
   a. The circle has length $2\pi$. The three arcs are equal: **each one measures $\dfrac{2\pi}{3}$**.

      We let ~N~ start from the point ~M~, which is also the vertex ~A~, and move along the circle. The chord $[MN]$ gets longer up to the point opposite ~M~, then it gets shorter. It has exactly the length of the side when ~N~ passes through ~B~ and when it passes through ~C~. **So the chord is long when ~N~ is on the arc from ~B~ to ~C~ that does not contain ~A~**, end points excluded.

      ```figure
      fenetre: -1.35 ; 1.35 ; -1.25 ; 1.3
      taille: petite
      description: The circle and the equilateral triangle with vertices M, B and C. The arc from B to C that does not contain M is in orange. The chord MN, in blue, ends on this arc.
      ---
      O = point(0, 0, etiquette="gauche")
      M = point(0, 1, etiquette="haut")
      B = point(-0.866, -0.5, etiquette="bas-gauche")
      C = point(0.866, -0.5, etiquette="bas-droite")
      N = point(0.342, -0.940, etiquette="bas-droite")
      cercle(O, rayon=1, couleur="noir")
      polygone(M, B, C, couleur="gris")
      arc(O, rayon=1, debut=210, fin=330, couleur="orange", epaisseur=4)
      segment(M, N, couleur="bleu", epaisseur=2)
      ```

   b. The point ~N~ is chosen at random on the circle, whatever the position of ~M~. So the required probability is the length of this arc divided by that of the circle:

      $$\dfrac{2\pi}{3}\div(2\pi)=\dfrac{1}{3}$$

      **In the first draw, the chord is long with probability $\dfrac{1}{3}$.** The end points of the arc change nothing: falling exactly on ~B~ or on ~C~ has probability zero.

3.
   a. The point ~I~ is chosen at random on a segment of length ~1~, one end of which is ~O~. **~D~ follows the uniform distribution on $[0\,;1]$**, whatever the radius chosen. By question 1) c), the chord is long if ~D~ is less than $\dfrac{1}{2}$:

      $$P\left(D<\dfrac{1}{2}\right)=\dfrac{1}{2}$$

      **In the second draw, the chord is long with probability $\dfrac{1}{2}$.** On the diagram, the point ~I~ must fall on the orange half of the radius.

      ```figure
      fenetre: -1.35 ; 1.35 ; -1.25 ; 1.3
      taille: petite
      description: The circle and a radius OR. The first half of the radius, on the side of O, is in orange. The point I is in this half and the blue chord has midpoint I; the grey dashed chord cuts it further away.
      ---
      O = point(0, 0, etiquette="gauche")
      R = point(1, 0, etiquette="droite")
      H = point(0.5, 0, visible=faux)
      I = point(0.25, 0, etiquette="bas-droite")
      cercle(O, rayon=1, couleur="noir")
      segment(H, R, couleur="noir")
      segment(O, H, couleur="orange", epaisseur=4)
      segment(point(0.25, 0.968, visible=faux), point(0.25, -0.968, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.8, 0.6, visible=faux), point(0.8, -0.6, visible=faux), couleur="gris", trait="tirets")
      ```

   b. For ~x~ in $[0\,;1]$, the equality $y=\sqrt{1-x^2}$ means that $y\geqslant0$ and ~x^2+y^2=1~. **It is a quarter of the circle with centre ~O~ and radius ~1~.** The area under this curve is that of a quarter of a disc:

      $$\int_0^1\sqrt{1-x^2}\,\mathrm{d}x=\dfrac{\pi}{4}$$

      The interval $[0\,;1]$ has length ~1~, so the mean value is equal to the integral:

      $$\int_0^1 2\sqrt{1-x^2}\,\mathrm{d}x=2\times\dfrac{\pi}{4}=\dfrac{\pi}{2}\approx1.5708$$

      **On average, the chord measures $\dfrac{\pi}{2}$, that is, about ~1.57~.** This is a little less than the side of the triangle, because $\sqrt{3}\approx1.73$.

4.
   a. The event $\{D\leqslant x\}$ means that ~I~ is in the disc with centre ~O~ and radius ~x~. We divide the area of this disc by that of the whole disc:

      $$P(D\leqslant x)=\dfrac{\pi x^2}{\pi\times1^2}=x^2$$

      A single value of ~D~ has probability zero: in the disc, the circle with radius $\dfrac{1}{2}$ has zero area. So:

      $$P\left(D<\dfrac{1}{2}\right)=\left(\dfrac{1}{2}\right)^2=\dfrac{1}{4}$$

      **In the third draw, the chord is long with probability $\dfrac{1}{4}$.** On the diagram, the point ~I~ must fall in the small orange disc.

      ```figure
      fenetre: -1.35 ; 1.35 ; -1.25 ; 1.3
      taille: petite
      description: The circle, the equilateral triangle in grey and, in orange, the disc with centre O and radius 0.5, which touches the sides of the triangle. The point I is in this disc and the chord with midpoint I is in blue.
      ---
      O = point(0, 0, etiquette="bas")
      I = point(-0.2, 0.25, etiquette="haut")
      cercle(O, rayon=1, couleur="noir")
      cercle(O, rayon=0.5, couleur="orange", remplissage="orange", opacite_fond=0.35)
      polygone(point(0, 1, visible=faux), point(-0.866, -0.5, visible=faux), point(0.866, -0.5, visible=faux), couleur="gris")
      segment(point(-0.9396, -0.3417, visible=faux), point(0.5396, 0.8417, visible=faux), couleur="bleu", epaisseur=2)
      ```

   b. The probability density function is the derivative of the cumulative distribution function $x\mapsto x^2$: **~f(x)=2x~ on $[0\,;1]$**. So:

      $$E(D)=\int_0^1 x\times2x\,\mathrm{d}x$$

      An antiderivative of $x\mapsto2x^2$ is $x\mapsto\dfrac{2x^3}{3}$, so:

      $$E(D)=\left[\dfrac{2x^3}{3}\right]_0^1=\dfrac{2}{3}$$

      In the second draw, ~D~ follows the uniform distribution on $[0\,;1]$, and its mean is $\dfrac{1}{2}$. **In the third draw, the chord is on average further from the centre.** Indeed, a disc has much more room near its edge than near its centre: so a point chosen at random in the disc is more often far from the centre. The chords are shorter.

5.
   a. **All three calculations are correct.** They are three different experiments, and the distance ~D~ does not follow the same distribution in each. The phrase “draw a chord at random” does not say how it is drawn. **So Bertrand's question has no answer until we have chosen the draw**: the probability is $\dfrac{1}{3}$, $\dfrac{1}{2}$ or $\dfrac{1}{4}$ depending on the model.

   b. In `draw1`, ~x~ and ~y~ are **the coordinates of the midpoint of the chord**: they are the means of the coordinates of ~M~ and ~N~. The function returns the distance from this midpoint to the origin.

      In `draw3`, we choose a point at random in the square made up of the points whose two coordinates are between ~-1~ and ~1~. This point is not always in the disc. **The `while` loop starts again until it is.** The starting point ~x=1~, ~y=1~ is outside the disc, so the loop is carried out at least once.

      In the second draw, the distance follows the uniform distribution on $[0\,;1]$: this is what `random()` imitates. After the functions given in the question, we write:

      ```python
      def draw2():
          return random()

      n = 100000
      c1 = 0
      c2 = 0
      c3 = 0
      for i in range(n):
          if draw1() < 0.5:
              c1 = c1 + 1
          if draw2() < 0.5:
              c2 = c2 + 1
          if draw3() < 0.5:
              c3 = c3 + 1
      print(c1 / n, c2 / n, c3 / n)
      ```

      One run displays three numbers close to ~0.333~, ~0.5~ and ~0.25~. The results change each time the program is run but, with ~100000~ trials, the difference is rarely more than ~0.005~. **The simulation confirms the three calculations**: three different programs, three different relative frequencies.

6.
   a. First reading: we divide the lengths of the intervals.

      $$P(X\leqslant1)=\dfrac{1}{2}$$

      Second reading:

      $$P(Y\leqslant1)=\dfrac{1}{4}$$

      A side is less than or equal to ~1~ cm exactly when the area is less than or equal to ~1~ cm². **It is the same event, and yet we find two probabilities**: the two readings are two different models.

   b. The side ~X~ is positive, so $X^2\leqslant s$ is equivalent to $X\leqslant\sqrt{s}$. As $0\leqslant s\leqslant4$, the number $\sqrt{s}$ is between ~0~ and ~2~:

      $$P(Y\leqslant s)=P(X\leqslant\sqrt{s})=\dfrac{\sqrt{s}}{2}$$

      If ~Y~ followed the uniform distribution on $[0\,;4]$, we would have $P(Y\leqslant s)=\dfrac{s}{4}$. For ~s=1~, the formula we found gives $\dfrac{1}{2}$ and not $\dfrac{1}{4}$. **So the area does not follow a uniform distribution**: if the side is chosen uniformly, small areas are favoured.

      **The side and the area cannot both be uniformly “at random”.** As with the chord, we must say which quantity is drawn, and with which distribution.

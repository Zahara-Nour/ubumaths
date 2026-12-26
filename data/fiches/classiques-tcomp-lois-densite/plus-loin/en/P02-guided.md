In 1889, the mathematician Joseph Bertrand asked this question. We draw a chord “at random” in a circle. What is the probability that it is longer than the side of the equilateral triangle inscribed in this circle? We take a circle with centre ~O~ and radius ~1~, and an equilateral triangle ~ABC~ whose vertices are on this circle.

```figure
fenetre: -1.35 ; 1.35 ; -1.25 ; 1.3
taille: petite
description: A circle with centre O and an equilateral triangle ABC, in blue, whose vertices are on the circle. Two other chords are drawn as orange dashed lines: one longer than the side of the triangle, one shorter.
---
O = point(0, 0, etiquette="bas")
A = point(0, 1, etiquette="haut")
B = point(-0.866, -0.5, etiquette="bas-gauche")
C = point(0.866, -0.5, etiquette="bas-droite")
cercle(O, rayon=1, couleur="noir")
polygone(A, B, C, couleur="bleu", epaisseur=2)
segment(point(-0.966, 0.259, visible=faux), point(0.5, -0.866, visible=faux), couleur="orange", trait="tirets")
segment(point(0.985, 0.174, visible=faux), point(0.5, 0.866, visible=faux), couleur="orange", trait="tirets")
```

We will say that a chord is **long** if it is strictly longer than the side of triangle ~ABC~.

**A random point on a circle.** No place on the circle is favoured: the probability that the point falls on an arc is equal to the length of this arc, divided by the length of the whole circle. For example, it falls on a given quarter of the circle with probability $\dfrac{1}{4}$.

**A random point in a disc.** No place in the disc is favoured: the probability that the point falls in a part of the disc is equal to the area of this part, divided by the area of the whole disc. For example, it falls in a given half of the disc with probability $\dfrac{1}{2}$.

**A random point on a line segment.** It is the same idea with lengths: if the segment has length ~1~, the distance between one end and the point follows the uniform distribution on $[0\,;1]$.

**A chord and its midpoint.** Let $[MN]$ be a chord that is not a diameter, and let ~I~ be its midpoint. The triangle ~OMN~ is isosceles at ~O~, so the line $(OI)$ is perpendicular to the chord: ~OI~ is the distance from the centre to the chord. Conversely, if we choose a point ~I~ inside the circle, different from ~O~, only one chord has ~I~ as its midpoint: it is perpendicular to $(OI)$. The case ~I=O~ has probability zero in the draws of this exercise.

```figure
fenetre: -1.35 ; 1.35 ; -1.25 ; 1.3
taille: petite
description: A circle with centre O and a chord MN, in blue. I is the midpoint of the chord. The segment OI, in orange, is perpendicular to the chord.
---
O = point(0, 0, etiquette="bas")
M = point(-0.9165, 0.4, etiquette="gauche")
N = point(0.9165, 0.4, etiquette="droite")
I = point(0, 0.4, etiquette="haut")
cercle(O, rayon=1, couleur="noir")
segment(M, N, couleur="bleu", epaisseur=2)
segment(O, I, couleur="orange", epaisseur=2)
angle(O, I, N, marque="carre", couleur="orange")
```

1. **Recognising a long chord.**
   a. Calculate the distance from the centre ~O~ to the side $[BC]$, then show that $BC=\sqrt{3}$. You may use the angle $\widehat{BOC}$ and the midpoint ~H~ of $[BC]$.
   b. Let $[MN]$ be a chord at distance ~d~ from the centre, with $0\leqslant d<1$. Show that:

      $$MN=2\sqrt{1-d^2}$$

   c. Deduce that the chord $[MN]$ is long if and only if $d<\dfrac{1}{2}$.
2. **First draw: the two ends.** We choose two points ~M~ and ~N~ at random on the circle, independently, then we draw the chord $[MN]$. Once the point ~M~ is placed, we turn the triangle until ~A~ is at ~M~.
   a. The points ~A~, ~B~ and ~C~ divide the circle into three arcs. Give their length. On which one must ~N~ fall for the chord to be long?
   b. Deduce the probability that the chord is long.
3. **Second draw: a radius, then a point.** We choose at random a radius $[OR]$ of the circle, then a point ~I~ at random on this radius. We draw the chord with midpoint ~I~. Let ~D~ be the distance from the centre to the chord: ~D=OI~.
   a. What is the distribution of ~D~? Deduce the probability that the chord is long.
   b. The mean length of the chord is the mean value, on $[0\,;1]$, of the function $x\mapsto2\sqrt{1-x^2}$. We do not know an antiderivative of this function. Recognise the curve with equation $y=\sqrt{1-x^2}$, for ~x~ in $[0\,;1]$, and deduce this mean length. Compare it with the side of the triangle.
4. **Third draw: the midpoint in the disc.** We choose a point ~I~ at random in the disc, then we draw the chord with midpoint ~I~. Again, let ~D=OI~.
   a. Let ~x~ be a real number in $[0\,;1]$. Show that $P(D\leqslant x)=x^2$. Deduce the probability that the chord is long.
   b. Find the probability density function ~f~ of ~D~ on $[0\,;1]$, then calculate $E(D)$. Compare with the mean distance to the centre in the second draw and explain the difference.
5. **Who is right?**
   a. The three draws give three different probabilities. Is one of the calculations wrong? What answer can we give to Bertrand's question?
   b. The Python functions `draw1` and `draw3` simulate the first and the third draw. Each one returns the distance from the centre to the chord. The centre is the origin of the coordinate system; in `draw1`, the point ~M~ has coordinates $(1\,;0)$ and the point ~N~ has coordinates $(\cos t\,;\sin t)$.

      ```python
      from random import random
      from math import pi, cos, sin, sqrt

      def draw1():
          t = 2 * pi * random()
          x = (1 + cos(t)) / 2
          y = sin(t) / 2
          return sqrt(x**2 + y**2)

      def draw3():
          x = 1
          y = 1
          while x**2 + y**2 > 1:
              x = 2 * random() - 1
              y = 2 * random() - 1
          return sqrt(x**2 + y**2)
      ```

      What do ~x~ and ~y~ represent in `draw1`? What is the `while` loop for in `draw3`? Write a function `draw2` that simulates the second draw. Then write a program that carries out each draw ~100000~ times and displays, for each one, the relative frequency of long chords.
6. **The same trap with squares.** A machine cuts out squares whose side, in cm, is “at random” between ~0~ and ~2~. Let ~X~ be the side of the square and ~Y~ its area, in cm²: ~Y=X^2~.
   a. First reading: ~X~ follows the uniform distribution on $[0\,;2]$. Calculate $P(X\leqslant1)$. Second reading: ~Y~ follows the uniform distribution on $[0\,;4]$. Calculate $P(Y\leqslant1)$. Why is this surprising?
   b. We keep the first reading. Show that, for every real number ~s~ in $[0\,;4]$, $P(Y\leqslant s)=\dfrac{\sqrt{s}}{2}$. Does the area ~Y~ follow a uniform distribution? Conclude.

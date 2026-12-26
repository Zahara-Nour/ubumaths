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

1. **Recognising a long chord.** Show that the side of triangle ~ABC~ measures $\sqrt{3}$. Express the length of a chord in terms of its distance ~d~ from the centre, then show that a chord is long if and only if $d<\dfrac{1}{2}$.
2. **Three draws.** Calculate the probability that the chord is long in each of the following cases.
   a. **The two ends.** We choose two points ~M~ and ~N~ at random on the circle, independently, then we draw the chord $[MN]$. You may turn the triangle until ~A~ is at ~M~.
   b. **A radius, then a point.** We choose at random a radius of the circle, then a point ~I~ at random on this radius, and we draw the chord with midpoint ~I~.
   c. **The midpoint in the disc.** We choose a point ~I~ at random in the disc, then we draw the chord with midpoint ~I~.
3. **Who is right?** Let ~D~ be the distance from the centre to the chord.
   a. Is one of the three calculations wrong? What answer can we give to Bertrand's question?
   b. Find the probability density function of ~D~, then its expected value, in the second draw and in the third. Compare and explain the difference.
   c. In the second draw, the mean length of the chord is the mean value, on $[0\,;1]$, of the function $x\mapsto2\sqrt{1-x^2}$. We do not know an antiderivative of this function: calculate this mean length by recognising an area.
4. **The same trap with squares.** A machine cuts out squares whose side, in cm, is “at random” between ~0~ and ~2~. Let ~X~ be the side of the square and ~Y~ its area, in cm². One person assumes that ~X~ follows the uniform distribution on $[0\,;2]$; another, that ~Y~ follows the uniform distribution on $[0\,;4]$. Calculate, in each case, the probability that the side measures at most ~1~ cm. If ~X~ follows the uniform distribution on $[0\,;2]$, what is the cumulative distribution function of ~Y~? Conclude.

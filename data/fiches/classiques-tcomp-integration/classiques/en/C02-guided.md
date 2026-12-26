How can we calculate $\pi$ using only additions, multiplications and square roots? We find the area of a quarter of a disc, with rectangles, then with something better than rectangles.

Let $f$ be the function defined on $[0\,;1]$ by $f(x)=\sqrt{1-x^2}$. Let $I=\displaystyle\int_0^1 f(x)\,\mathrm{d}x$. We accept that $f$ is continuous. The axes are orthonormal, with origin $O$.

1. The quarter disc.
   a. A point with coordinates $(x\,;y)$, where $x\geqslant0$ and $y\geqslant0$, lies on the circle with centre $O$ and radius $1$. Show that $y=f(x)$. Deduce that $I=\dfrac{\pi}{4}$.
   b. Without calculating a derivative, explain why $f$ is decreasing on $[0\,;1]$.
2. Five rectangles. We cut $[0\,;1]$ into $5$ intervals of equal width. Let $s_5$ be the total area of the rectangles under the curve and $S_5$ that of the rectangles that go above it.

   ```figure
   fenetre: -0.7 ; 5.8 ; -0.65 ; 5.8
   taille: moyenne
   description: A quarter circle with centre O, from the point with coordinates 0 and 1 to the point with coordinates 1 and 0. The interval from 0 to 1 is cut into five equal parts. On each part, a blue rectangle goes above the curve and an orange rectangle stays below it. The last orange rectangle has height zero.
   ---
   pour i de 0 a 4:
     a = i/5
     b = a + 1/5
     polygone(point(5*a, 0, visible=faux), point(5*b, 0, visible=faux), point(5*b, 5*(sqrt(1 - a^2)), visible=faux), point(5*a, 5*(sqrt(1 - a^2)), visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
   pour i de 0 a 3:
     a = i/5
     b = a + 1/5
     polygone(point(5*a, 0, visible=faux), point(5*b, 0, visible=faux), point(5*b, 5*(sqrt(1 - b^2)), visible=faux), point(5*a, 5*(sqrt(1 - b^2)), visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
   arc(point(0, 0, visible=faux), rayon=5, debut=0, fin=90, couleur="noir", epaisseur=2)
   vecteur(point(0, 0, visible=faux), point(5.7, 0, visible=faux), couleur="gris")
   vecteur(point(0, 0, visible=faux), point(0, 5.7, visible=faux), couleur="gris")
   texte(5, -0.35, "1")
   texte(-0.35, 5, "1")
   texte(-0.35, -0.35, "O")
   ```

   a. Express $s_5$ and $S_5$ using values of $f$.
   b. Deduce that $2.63<\pi<3.44$.
3. More rectangles. We now cut $[0\,;1]$ into $n$ intervals of equal width. Let $s_n$ and $S_n$ be the two sums.
   a. Show that $S_n-s_n=\dfrac{1}{n}$. Deduce the gap between the two bounds in $4s_n\leqslant\pi\leqslant4S_n$.
   b. Which value of $n$ is needed for this gap to be $0.01$? And $10^{-6}$?
   c. Complete the function `bounds(n)`, which returns $4s_n$ and $4S_n$. Run it for $n=10$, $n=100$ and $n=1\,000$.

      ```python
      from math import sqrt

      def f(x):
          return sqrt(1 - x**2)

      def bounds(n):
          low = 0
          high = 0
          for i in range(n):
              high = high + f(i / n) / n
              low = low + .........
          return 4 * low, 4 * high
      ```
4. Trapezia. On each interval, we replace the arc with its chord, that is, the segment joining its two ends. We obtain $n$ trapezia (the last one is a triangle), with total area $T_n$.
   a. Show that the area of each trapezium is the mean of the areas of the two rectangles. Deduce that $T_n=\dfrac{s_n+S_n}{2}$.
   b. Why is $4T_n\leqslant\pi$? Calculate $4T_n$ for $n=10$, $n=100$ and $n=1\,000$, using question 3). Compare with the rectangles.
   c. In the figure of question 2), in which of the five intervals is the chord furthest from the arc?
5. Newton's idea: avoiding the right-hand edge. Let $J=\displaystyle\int_0^{\frac{1}{2}} f(x)\,\mathrm{d}x$. The point $H$ has coordinates $\left(\dfrac{1}{2}\,;0\right)$ and $P$ is the point of the arc with $x$-coordinate $\dfrac{1}{2}$.

   ```figure
   fenetre: -0.7 ; 5.8 ; -0.65 ; 5.8
   taille: moyenne
   description: A quarter circle with centre O. The point H is on the x-axis, with x-coordinate 1/2. The point P is on the arc, directly above H. The triangle OHP is blue. The sector of the disc between the y-axis and the segment OP is orange.
   ---
   C = point(0, 0, visible=faux)
   H = point(2.5, 0, visible=faux)
   P = point(2.5, 4.3301, visible=faux)
   B = point(0, 5, visible=faux)
   c = arc(C, rayon=5, debut=0, fin=90, couleur="noir", epaisseur=2)
   zone(C, P, c, B, remplissage="orange", opacite_fond=0.4)
   polygone(C, H, P, couleur="bleu", remplissage="bleu", opacite_fond=0.25)
   vecteur(C, point(5.7, 0, visible=faux), couleur="gris")
   vecteur(C, point(0, 5.7, visible=faux), couleur="gris")
   texte(2.5, -0.35, "H")
   texte(2.75, 4.65, "P")
   texte(5, -0.35, "1")
   texte(-0.35, 5, "1")
   texte(-0.35, -0.35, "O")
   ```

   a. Calculate the area of the triangle $OHP$. Calculate the angle $\widehat{HOP}$, then the angle of the sector shaded in orange.
   b. Deduce that $J=\dfrac{\pi}{12}+\dfrac{\sqrt{3}}{8}$, then that $\pi=12J-\dfrac{3\sqrt{3}}{2}$.
   c. We find bounds for $J$ with $n$ rectangles on $\left[0\,;\dfrac{1}{2}\right]$. Show that the gap between the two bounds obtained for $\pi$ is $\dfrac{6-3\sqrt{3}}{n}$. Compare with question 3).
6. Chords and tangents. We cut $\left[0\,;\dfrac{1}{2}\right]$ into $n$ intervals of equal width. With the chords, we obtain trapezia, with total area $U_n$. With the tangents, we do this: on each interval, we replace the arc with the tangent to the curve at the point whose $x$-coordinate $m$ is the midpoint of the interval. Let $M_n$ be the total area under these tangents. We accept that the arc lies below its tangents.
   a. Show that, on an interval with midpoint $m$, the area under the tangent is $\dfrac{1}{2n}\times f(m)$.
   b. Explain why $12\,U_n-\dfrac{3\sqrt{3}}{2}\leqslant\pi\leqslant12M_n-\dfrac{3\sqrt{3}}{2}$.
   c. Complete the function `newton(n)`, which returns these two bounds. Run it for $n=100$. What is the value of $\pi$ rounded to four decimal places? How many rectangles would be needed in question 3) to obtain the same gap?

      ```python
      def newton(n):
          d = 1 / (2 * n)
          U = 0
          M = 0
          for i in range(n):
              a = i * d
              b = a + d
              m = (a + b) / 2
              U = U + .........
              M = M + .........
          c = 3 * sqrt(3) / 2
          return 12 * U - c, 12 * M - c
      ```

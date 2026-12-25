The idea is to replace the curve with short line segments, whose lengths we work out using Pythagoras' theorem.

1. For each segment, we draw a right-angled triangle with one horizontal side and one vertical side. The segment is the hypotenuse.
   a. From ~A~ to ~B~, we go ~1~ across and ~1~ up. So ~AB^2=1^2+1^2=2~ and **$AB=\sqrt{2}\approx1.414$ m**.
   b. The ~y~-coordinate of ~C~ is ~0.5^2=0.25~.

      From ~A~ to ~C~, we go ~0.5~ across and ~0.25~ up:

      $$\begin{align*} AC &= \sqrt{0.5^2+0.25^2} \\ &= \sqrt{0.3125} \\ &\approx 0.5590 \end{align*}$$

      From ~C~ to ~B~, we go ~0.5~ across and ~0.75~ up:

      $$\begin{align*} CB &= \sqrt{0.5^2+0.75^2} \\ &= \sqrt{0.8125} \\ &\approx 0.9014 \end{align*}$$

      **The length of the broken line ~ACB~ is about ~1.460~ m.**

   c. The ~y~-coordinates are ~0~, ~0.0625~, ~0.25~, ~0.5625~ and ~1~. We go ~0.25~ across each time.

      | segment | distance up | length |
      | --- | --- | --- |
      | $1$ | $0.0625$ | $0.2577$ |
      | $2$ | $0.1875$ | $0.3125$ |
      | $3$ | $0.3125$ | $0.4002$ |
      | $4$ | $0.4375$ | $0.5039$ |

      For example, the first length is $\sqrt{0.25^2+0.0625^2}\approx0.2577$. Adding the four lengths, we find **about ~1.474~ m**.

2.
   a. Let ~M~ and ~N~ be two neighbouring points of the broken line, and ~P~ the added point. The segment $[MN]$ is replaced by the segments $[MP]$ and $[PN]$. By the triangle inequality, $MN\leqslant MP+PN$. The other segments do not change. **So the total length cannot decrease.**
   b. The three lengths we found, ~1.414~, ~1.460~ and ~1.474~, are smaller than the length of the ramp. **So the ramp is more than ~1.47~ m long**, and we must take more segments to get closer to its length.

3.
   a. The coordinates of the two points are $(x\,;f(x))$ and $(x+p\,;f(x+p))$. We draw the right-angled triangle whose hypotenuse is the segment. The length of the horizontal side is ~p~. If the curve goes up between the two points, the length of the vertical side is ~f(x+p)-f(x)~. By Pythagoras' theorem, the square of the length we want is ~p^2+(f(x+p)-f(x))^2~. **So the length is $\sqrt{p^2+(f(x+p)-f(x))^2}$.**
   b. **Yes.** If the curve goes down, ~f(x+p)-f(x)~ is negative and the length of the vertical side is ~f(x)-f(x+p)~. These two numbers are opposites, so they have the same square: the formula does not change.

4.
   a. The variable `p` is the gap between the ~x~-coordinates of two neighbouring points. The first time round, `k` is `0` and `x` is `a`. The last time, `k` is `n - 1` and `x` is `b - p`: this is the ~x~-coordinate of the last point but one.
   b. The variable `d` is the difference between the ~y~-coordinates of two neighbouring points.

      ```python
      from math import sqrt

      def f(x):
          return x**2

      def longueur(a, b, n):
          p = (b - a) / n
          total = 0
          for k in range(n):
              x = a + k * p
              d = f(x + p) - f(x)
              total = total + sqrt(p**2 + d**2)
          return total
      ```

   c. Rounding to six decimal places, we get:

      | `n` | length |
      | --- | --- |
      | $1$ | $1.414214$ |
      | $10$ | $1.478197$ |
      | $100$ | $1.478935$ |
      | $1000$ | $1.478943$ |
      | $10000$ | $1.478943$ |

      To the nearest millimetre, **the ramp seems to be ~1.479~ m long**. The decimals no longer change between ~1000~ and ~10000~ segments. This is a good sign, but it is not a proof.

5.
   a. The coordinates of ~M~ are $(x\,;g(x))$. If ~x=0~, then ~g(0)=1~, so ~OM=1~. Otherwise, in the right-angled triangle whose hypotenuse is $[OM]$, the lengths of the other sides are ~x~ and ~g(x)~:

      $$\begin{align*} OM^2 &= x^2+g(x)^2 \\ &= x^2+(1-x^2) \\ &= 1 \end{align*}$$

      So ~OM=1~. **The graph of ~g~ is on the circle with centre ~O~ and radius ~1~: it is an arc of a circle.**

   b. The coordinates of ~J~ are $(0\,;1)$: it is on the ~y~-axis. Let ~L~ be the point of this axis with the same ~y~-coordinate as ~K~. The triangle ~OLK~ is right-angled at ~L~, with ~LK=0.5~ and ~OK=1~. So:

      $$\sin(\widehat{LOK})=\dfrac{LK}{OK}=0.5$$

      The calculator gives ~30~°. The angle $\widehat{JOK}$ is the same angle: **it is ~30~°**.

      A full turn is ~360~°, and ~360/30=12~. So the graph of ~g~ is one twelfth of the circle. The length of the circle with radius ~1~ is $2\pi$, so **the length of the graph of ~g~ is $\dfrac{2\pi}{12}=\dfrac{\pi}{6}$**.

   c. If the program is correct, six times the result must be close to $\pi\approx3.141593$. We replace the function `f` with the function `g`.

      ```python
      from math import sqrt

      def g(x):
          return sqrt(1 - x**2)

      def longueur(a, b, n):
          p = (b - a) / n
          total = 0
          for k in range(n):
              x = a + k * p
              d = g(x + p) - g(x)
              total = total + sqrt(p**2 + d**2)
          return total
      ```

      Rounding to six decimal places, we get:

      | `n` | `6 * longueur(0, 0.5, n)` |
      | --- | --- |
      | $1$ | $3.105829$ |
      | $10$ | $3.141232$ |
      | $100$ | $3.141589$ |
      | $1000$ | $3.141593$ |

      **The results get closer and closer to $\pi$: the program seems to be correct.** Archimedes already used this idea: he found bounds for $\pi$ using polygons with ~96~ sides.

6.
   a. Each step is $\dfrac{1}{4}$ m wide and $\dfrac{1}{4}$ m high. The ~4~ widths add up to ~1~ m, and so do the ~4~ heights: **the length of the staircase with ~4~ steps is ~2~ m**.

      With ~n~ steps, we still find $n\times\dfrac{1}{n}+n\times\dfrac{1}{n}=2$. **All these staircases have a length of ~2~ m.**

   b. **No.** The staircase with a million steps still has a length of ~2~ m, whereas the length of the segment $[AB]$ is $\sqrt{2}\approx1.414$ m.
   c. The segments of the broken lines join points of the curve: they follow its direction. The segments of the staircase, however, are always horizontal or vertical, never in the direction of $[AB]$. **To measure a curve, being very close to it is not enough: we must join points of the curve with segments.**

The idea is to replace the curve with short line segments, whose lengths we work out using Pythagoras' theorem.

1. For each segment, we draw a right-angled triangle with one horizontal side and one vertical side. The segment is the hypotenuse.

   From ~A~ to ~B~, we go ~1~ across and ~1~ up: **$AB=\sqrt{2}\approx1.414$ m**.

   The ~y~-coordinate of ~C~ is ~0.5^2=0.25~. From ~A~ to ~C~, we go ~0.5~ across and ~0.25~ up; from ~C~ to ~B~, we go ~0.5~ across and ~0.75~ up:

   $$\begin{align*} AC+CB &= \sqrt{0.5^2+0.25^2}+\sqrt{0.5^2+0.75^2} \\ &= \sqrt{0.3125}+\sqrt{0.8125} \\ &\approx 1.460 \end{align*}$$

   **The length of the broken line ~ACB~ is about ~1.460~ m.**

   For four segments, the ~y~-coordinates are ~0~, ~0.0625~, ~0.25~, ~0.5625~ and ~1~. We go ~0.25~ across each time.

   | segment | distance up | length |
   | --- | --- | --- |
   | $1$ | $0.0625$ | $0.2577$ |
   | $2$ | $0.1875$ | $0.3125$ |
   | $3$ | $0.3125$ | $0.4002$ |
   | $4$ | $0.4375$ | $0.5039$ |

   **The length of the broken line with four segments is about ~1.474~ m.**

   Let ~M~ and ~N~ be two neighbouring points of the broken line, and ~P~ the added point. The segment $[MN]$ is replaced by $[MP]$ and $[PN]$. By the triangle inequality, $MN\leqslant MP+PN$. **So the total length cannot decrease.**

2. The coordinates of the two points are $(x\,;f(x))$ and $(x+p\,;f(x+p))$. In the right-angled triangle whose hypotenuse is the segment, the length of the horizontal side is ~p~. The length of the vertical side is ~f(x+p)-f(x)~ if the curve goes up, and the opposite of this number if it goes down. Two opposite numbers have the same square. By Pythagoras' theorem, **the length of the segment is $\sqrt{p^2+(f(x+p)-f(x))^2}$**.

   In the program, `p` is the gap between two neighbouring ~x~-coordinates and `d` is the difference between the ~y~-coordinates.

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

   We run `longueur(0, 1, n)`. Rounding to six decimal places:

   | `n` | length |
   | --- | --- |
   | $10$ | $1.478197$ |
   | $100$ | $1.478935$ |
   | $1000$ | $1.478943$ |
   | $10000$ | $1.478943$ |

   To the nearest millimetre, **the ramp seems to be ~1.479~ m long**. Decimals that no longer change are a good sign, but not a proof.

3. Let ~O~ be the origin and ~M~ the point on the graph of ~g~ with ~x~-coordinate ~x~. If ~x=0~, then ~g(0)=1~, so ~OM=1~. Otherwise, by Pythagoras' theorem:

   $$\begin{align*} OM^2 &= x^2+g(x)^2 \\ &= x^2+(1-x^2) \\ &= 1 \end{align*}$$

   So ~OM=1~: the graph of ~g~ is an arc of the circle with centre ~O~ and radius ~1~.

   Let ~J~ and ~K~ be the points of the graph with ~x~-coordinates ~0~ and ~0.5~. The point ~J~ is on the ~y~-axis. Let ~L~ be the point of this axis with the same ~y~-coordinate as ~K~. The triangle ~OLK~ is right-angled at ~L~, with ~LK=0.5~ and ~OK=1~. So:

   $$\sin(\widehat{LOK})=\dfrac{LK}{OK}=0.5$$

   So the angle $\widehat{JOK}$ is ~30~°. Since ~360/30=12~, **the graph of ~g~ is one twelfth of the circle**.

   The length of the circle is $2\pi$, so the length of the graph of ~g~ is $\dfrac{2\pi}{12}=\dfrac{\pi}{6}$. **When we multiply by ~6~, we should find a result close to $\pi\approx3.141593$.** We replace the function `f` with the function `g`.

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

   | `n` | `6 * longueur(0, 0.5, n)` |
   | --- | --- |
   | $1$ | $3.105829$ |
   | $10$ | $3.141232$ |
   | $100$ | $3.141589$ |
   | $1000$ | $3.141593$ |

   **The program seems to be correct.** Archimedes already used this idea: he found bounds for $\pi$ using polygons with ~96~ sides.

4. In a staircase with ~n~ steps, the width and the height of each step are both $\dfrac{1}{n}$ m. The total length is $n\times\dfrac{1}{n}+n\times\dfrac{1}{n}=2$. **The length of the staircase is always ~2~ m, even with a million steps, whereas the length of the segment $[AB]$ is $\sqrt{2}\approx1.414$ m.**

   The segments of the broken lines join points of the curve: they follow its direction. The segments of the staircase, however, are always horizontal or vertical, never in the direction of $[AB]$. **To measure a curve, being very close to it is not enough: we must join points of the curve with segments.**

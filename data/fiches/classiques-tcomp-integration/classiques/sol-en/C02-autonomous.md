We know the area of a quarter of a disc: it contains $\pi$. Any method that gives bounds for this area therefore gives bounds for $\pi$.

1.
   a. A point with coordinates $(x\,;y)$, where $x\geqslant0$ and $y\geqslant0$, lies on the circle with centre $O$ and radius $1$ when $x^2+y^2=1$, that is, $y=\sqrt{1-x^2}=f(x)$. The curve of $f$ is therefore a quarter circle. The function $f$ is continuous and positive: the integral is the area of a quarter of the disc of radius $1$. **So $\displaystyle\int_0^1 f(x)\,\mathrm{d}x=\dfrac{\pi}{4}$.**

      When $x$ increases from $0$ to $1$, $x^2$ increases, so $1-x^2$ decreases, while staying positive. The square root function is increasing: it preserves order. **The function $f$ is therefore decreasing on $[0\,;1]$.**

   b. As $f$ is decreasing, we have:

      $$\begin{align*} s_n &= \dfrac{1}{n}\left(f\left(\dfrac{1}{n}\right)+f\left(\dfrac{2}{n}\right)+\ldots+f(1)\right) \\ S_n &= \dfrac{1}{n}\left(f(0)+f\left(\dfrac{1}{n}\right)+\ldots+f\left(\dfrac{n-1}{n}\right)\right) \end{align*}$$

      and $s_n\leqslant\dfrac{\pi}{4}\leqslant S_n$. **So $4s_n\leqslant\pi\leqslant4S_n$.** The two sums have the same terms, except $f(0)$ and $f(1)$. The gap is:

      $$4\times\dfrac{1}{n}\left(f(0)-f(1)\right)=\dfrac{4}{n}$$

      **For a gap of $10^{-6}$, we need $n=4\,000\,000$**: the method is very slow.

   c. Here is a possible program:

      ```python
      from math import sqrt

      def f(x):
          return sqrt(1 - x**2)

      def bounds(n):
          low = 0
          high = 0
          for i in range(n):
              high = high + f(i / n) / n
              low = low + f((i + 1) / n) / n
          return 4 * low, 4 * high
      ```

      Rounding to four decimal places, we obtain:

      | $n$ | $4s_n$ | $4S_n$ |
      | --- | --- | --- |
      | $10$ | $2.9045$ | $3.3045$ |
      | $100$ | $3.1204$ | $3.1604$ |
      | $1\,000$ | $3.1396$ | $3.1436$ |

2. On an interval $[a\,;b]$, the area of the trapezium is the width multiplied by the mean of the two heights:

   $$(b-a)\times\dfrac{f(a)+f(b)}{2}$$

   This is the mean of the areas of the two rectangles. Adding them up, we obtain **$T_n=\dfrac{s_n+S_n}{2}$**.

   A chord joins two points of the circle: it stays inside the disc, so below the arc. So $T_n\leqslant\dfrac{\pi}{4}$. **The number $4T_n$ is therefore smaller than $\pi$.** For $n=1\,000$, the mean of the two bounds gives **$4T_{1000}\approx3.14156$**: the error is less than $0.0001$.

   **The chords are furthest from the arc near the right-hand edge**, at the $x$-coordinate $1$, where the circle drops vertically. This is where most of the error is made.

3. The $y$-coordinate of $P$ is $\sqrt{1-\dfrac{1}{4}}=\dfrac{\sqrt{3}}{2}$. The region under the curve between $0$ and $\dfrac{1}{2}$ is made up of two pieces.

   The triangle $OHP$ is right-angled at $H$. Its area is $\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{\sqrt{3}}{2}=\dfrac{\sqrt{3}}{8}$.

   The orange sector lies between $[OP]$ and the $y$-axis. In the triangle $OHP$, the cosine of the angle at $O$ is $\dfrac{OH}{OP}=\dfrac{1}{2}$: this angle is $60°$. The sector has angle $90°-60°=30°$: it is $\dfrac{1}{12}$ of the disc, with area $\dfrac{\pi}{12}$.

   So $J=\dfrac{\pi}{12}+\dfrac{\sqrt{3}}{8}$. We multiply by $12$, then isolate $\pi$: **$\pi=12J-\dfrac{3\sqrt{3}}{2}$**.

   With $n$ rectangles of width $\dfrac{1}{2n}$, the gap between the two sums on either side of $J$ is $\dfrac{1}{2n}\left(f(0)-f\left(\dfrac{1}{2}\right)\right)$. For $\pi$, we multiply by $12$:

   $$\dfrac{6}{n}\left(1-\dfrac{\sqrt{3}}{2}\right)=\dfrac{6-3\sqrt{3}}{n}\approx\dfrac{0.804}{n}$$

   **The gap is $\dfrac{6-3\sqrt{3}}{n}$ instead of $\dfrac{4}{n}$: the bounds are about five times closer.**

4.
   a. Under the tangent, we have a trapezium of width $\dfrac{1}{2n}$. The tangent is a straight line: the mean of its heights at the two edges is its height in the middle, that is, $f(m)$. **The area under the tangent is therefore $\dfrac{1}{2n}\times f(m)$.**

      The chords are below the arc and the tangents above it: $U_n\leqslant J\leqslant M_n$. By question 3):

      $$12\,U_n-\dfrac{3\sqrt{3}}{2}\leqslant\pi\leqslant12M_n-\dfrac{3\sqrt{3}}{2}$$

   b. Here is a possible program, to be added after the first one:

      ```python
      def newton(n):
          d = 1 / (2 * n)
          U = 0
          M = 0
          for i in range(n):
              a = i * d
              b = a + d
              m = (a + b) / 2
              U = U + d * (f(a) + f(b)) / 2
              M = M + d * f(m)
          c = 3 * sqrt(3) / 2
          return 12 * U - c, 12 * M - c
      ```

      For $n=100$, we obtain:

      $$3.141578<\pi<3.141600$$

      All the numbers between these two bounds have the same value when rounded to four decimal places. **So $\pi\approx3.1416$, rounded to four decimal places.**

      The gap between the two bounds is about $2.165\times10^{-5}$. In question 1), we would need $\dfrac{4}{n}=2.165\times10^{-5}$, that is, **about $185\,000$ rectangles**. Here, $100$ intervals are enough.

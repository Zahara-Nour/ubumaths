We know the area of a quarter of a disc: it contains $\pi$. Any method that gives bounds for this area therefore gives bounds for $\pi$.

1.
   a. The point is at distance $1$ from $O$, so $x^2+y^2=1$ and $y^2=1-x^2$. As $y\geqslant0$, we obtain **$y=\sqrt{1-x^2}=f(x)$**.

      The curve of $f$ is therefore a quarter circle of radius $1$. The function $f$ is continuous and positive: $I$ is the area under this curve, that is, a quarter of the area of the disc, which is $\pi\times1^2$. **So $I=\dfrac{\pi}{4}$.**

   b. When $x$ increases from $0$ to $1$, $x^2$ increases, so $1-x^2$ decreases, while staying positive. The square root function is increasing: it preserves order, so $\sqrt{1-x^2}$ also decreases. **The function $f$ is decreasing on $[0\,;1]$.**

2.
   a. The width is $\dfrac{1}{5}=0.2$. As $f$ is decreasing, the rectangles under the curve have as their height the value of $f$ at the right-hand edge, and the others have the value at the left-hand edge:

      $$\begin{align*} s_5 &= 0.2\left(f(0.2)+f(0.4)+\ldots+f(1)\right) \\ S_5 &= 0.2\left(f(0)+f(0.2)+\ldots+f(0.8)\right) \end{align*}$$

   b. We have $s_5\leqslant I\leqslant S_5$, so $4s_5\leqslant\pi\leqslant4S_5$. The calculator gives $4s_5\approx2.637$ and $4S_5\approx3.437$. **So $2.63<\pi<3.44$.** This is disappointing: we are not even sure of the first digit.

3.
   a. The two sums have the same terms, except $f(0)=1$, which is only in $S_n$, and $f(1)=0$, which is only in $s_n$. The width is $\dfrac{1}{n}$. So:

      $$S_n-s_n=\dfrac{1}{n}\left(f(0)-f(1)\right)=\dfrac{1}{n}$$

      **The gap between $4s_n$ and $4S_n$ is therefore $\dfrac{4}{n}$.**

   b. We solve $\dfrac{4}{n}=0.01$: **$n=400$**. We solve $\dfrac{4}{n}=10^{-6}$: **$n=4\,000\,000$**. Four million rectangles are needed: the method is very slow.

   c. The rectangle under the curve has as its height the value of $f$ at the right-hand edge, whose $x$-coordinate is $\dfrac{i+1}{n}$. The line to complete is:

      ```python
      low = low + f((i + 1) / n) / n
      ```

      Rounding to four decimal places, we obtain:

      | $n$ | $4s_n$ | $4S_n$ |
      | --- | --- | --- |
      | $10$ | $2.9045$ | $3.3045$ |
      | $100$ | $3.1204$ | $3.1604$ |
      | $1\,000$ | $3.1396$ | $3.1436$ |

4.
   a. Let $[a\,;b]$ be one of the intervals, of width $b-a$. The area of the trapezium is the width multiplied by the mean of the two heights:

      $$(b-a)\times\dfrac{f(a)+f(b)}{2}=\dfrac{(b-a)f(a)+(b-a)f(b)}{2}$$

      **This is the mean of the areas of the two rectangles.** The triangle follows the same formula, with $f(b)=0$. Adding over the $n$ intervals, we obtain **$T_n=\dfrac{s_n+S_n}{2}$**.

   b. A chord joins two points of the circle: it stays inside the disc, so below the arc. The area of the trapezia is less than that of the quarter disc: $T_n\leqslant\dfrac{\pi}{4}$. **So $4T_n\leqslant\pi$.**

      The number $4T_n$ is the mean of $4s_n$ and $4S_n$:

      | $n$ | $4T_n$ |
      | --- | --- |
      | $10$ | $3.1045$ |
      | $100$ | $3.1404$ |
      | $1\,000$ | $3.14156$ |

      **For the same number of intervals, the trapezia are much more accurate**: with $n=1\,000$, the error is less than $0.0001$.

   c. **It is in the last interval, between $0.8$ and $1$.** Near the $x$-coordinate $1$, the circle drops vertically: the arc moves far away from its chord. This is where most of the error is made.

5.
   a. The $y$-coordinate of $P$ is $f\left(\dfrac{1}{2}\right)=\sqrt{1-\dfrac{1}{4}}=\dfrac{\sqrt{3}}{2}$. The triangle $OHP$ is right-angled at $H$. **Its area is**:

      $$\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{\sqrt{3}}{2}=\dfrac{\sqrt{3}}{8}$$

      In this triangle, the cosine of the angle at $O$ is $\dfrac{OH}{OP}=\dfrac{1}{2}$, because $OP=1$. **So the angle asked for is $60°$.** The two axes make an angle of $90°$. **The orange sector therefore has angle $90°-60°=30°$.**

   b. The region under the curve between $0$ and $\dfrac{1}{2}$ is made up of the triangle and the sector. The sector is $\dfrac{30}{360}=\dfrac{1}{12}$ of the disc: its area is $\dfrac{\pi}{12}$. **So $J=\dfrac{\pi}{12}+\dfrac{\sqrt{3}}{8}$.** We isolate $\pi$:

      $$\dfrac{\pi}{12}=J-\dfrac{\sqrt{3}}{8}$$

      We multiply by $12$: **$\pi=12J-\dfrac{3\sqrt{3}}{2}$**.

   c. The width of the rectangles is $\dfrac{1}{2n}$. As in question 3), the gap between the two sums on either side of $J$ is:

      $$\dfrac{1}{2n}\left(f(0)-f\left(\dfrac{1}{2}\right)\right)=\dfrac{1}{2n}\left(1-\dfrac{\sqrt{3}}{2}\right)$$

      For $\pi$, we multiply by $12$ (subtracting $\dfrac{3\sqrt{3}}{2}$ from both bounds does not change the gap):

      $$\dfrac{6}{n}\left(1-\dfrac{\sqrt{3}}{2}\right)=\dfrac{6-3\sqrt{3}}{n}\approx\dfrac{0.804}{n}$$

      **The gap is indeed $\dfrac{6-3\sqrt{3}}{n}$.** In question 3), it was $\dfrac{4}{n}$. **With the same number of rectangles, the bounds are about five times closer.**

6.
   a. Under the tangent, we have a trapezium of width $\dfrac{1}{2n}$. Its area is the width multiplied by the mean of the two heights. But the tangent is a straight line: the mean of its heights at the two edges is its height in the middle. In the middle, the tangent touches the curve: this height is $f(m)$. **The area is therefore $\dfrac{1}{2n}\times f(m)$**, the area of a simple rectangle.

   b. The chords are below the arc and the tangents above it, so $U_n\leqslant J\leqslant M_n$. We multiply by $12$, then subtract $\dfrac{3\sqrt{3}}{2}$. By question 5), **$12\,U_n-\dfrac{3\sqrt{3}}{2}\leqslant\pi\leqslant12M_n-\dfrac{3\sqrt{3}}{2}$**.

   c. The two lines to complete are:

      ```python
      U = U + d * (f(a) + f(b)) / 2
      M = M + d * f(m)
      ```

      For $n=100$, we obtain:

      $$3.141578<\pi<3.141600$$

      All the numbers between these two bounds have the same value when rounded to four decimal places. **So $\pi\approx3.1416$, rounded to four decimal places.**

      The gap between the two bounds is about $2.165\times10^{-5}$. In question 3), we would need $\dfrac{4}{n}=2.165\times10^{-5}$, that is, **about $185\,000$ rectangles**. Here, $100$ intervals are enough: one good idea replaces a lot of calculation.

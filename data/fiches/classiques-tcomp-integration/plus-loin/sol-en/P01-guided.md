The idea: a volume is the area under the graph of the cross-sections. Three well-chosen cross-sections then give almost everything, and sometimes exactly everything.

1.
   a. Consider a cut through the cone that contains the axis. The radius of the cross-section at ~x~ is parallel to the radius of the base. The two triangles are similar so, for ~x~ in $]0\,;H]$:

      $$\dfrac{\text{radius of the cross-section}}{R}=\dfrac{x}{H}$$

      **So the radius of the cross-section is $\dfrac{Rx}{H}$.** This is also true at the apex, where it is ~0~. The area of the disc is $S(x)=\pi\left(\dfrac{Rx}{H}\right)^2$, that is **$S(x)=\dfrac{\pi R^2}{H^2}\,x^2$**.

   b. The function ~S~ is continuous on $[0\,;H]$. An antiderivative of ~S~ is $x\mapsto\dfrac{\pi R^2}{H^2}\times\dfrac{x^3}{3}$. So:

      $$\begin{align*} V &= \left[\dfrac{\pi R^2}{H^2}\times\dfrac{x^3}{3}\right]_0^H \\ &= \dfrac{\pi R^2}{H^2}\times\dfrac{H^3}{3} \\ &= \dfrac{\pi R^2H}{3} \end{align*}$$

      **We find the usual formula: one third of the product of the base area and the height.** The first tool gives the right result.

2.
   a. An antiderivative of ~S~ is $x\mapsto\dfrac{px^3}{3}+\dfrac{qx^2}{2}+ux$. So:

      $$\begin{align*} V &= \left(\dfrac{pc^3}{3}+\dfrac{qc^2}{2}+uc\right) \\ &\;-\left(-\dfrac{pc^3}{3}+\dfrac{qc^2}{2}-uc\right) \\ &= \dfrac{2pc^3}{3}+2uc \end{align*}$$

      For the rule, we have ~S(-c)=pc^2-qc+u~, ~S(0)=u~ and ~S(c)=pc^2+qc+u~. The length is ~2c~. So:

      $$\begin{align*} K &= \dfrac{2c}{6}\left(S(-c)+4S(0)+S(c)\right) \\ &= \dfrac{c}{3}\left(2pc^2+6u\right) \\ &= \dfrac{2pc^3}{3}+2uc \end{align*}$$

      **We do have ~K=V~: the rule is exact for degree ~2~.**

   b. The antiderivative gains the term $\dfrac{kx^4}{4}$. It has the same value, $\dfrac{kc^4}{4}$, at ~-c~ and at ~c~: it disappears in the subtraction. **~V~ does not change.**

      In the rule, ~S(-c)~ gains ~-kc^3~, ~S(c)~ gains ~kc^3~ and ~S(0)~ gains nothing. The sum of these terms is zero. **~K~ does not change.** So the rule is still exact for degree ~3~.

   c. Let $c=\dfrac{b-a}{2}$. After the translation, the interval $[a\,;b]$ becomes $[-c\,;c]$.

      - The graph is only shifted: the areas, and so the integral, do not change.
      - The length and the values at both ends and in the middle are the same: ~K~ does not change.
      - If ~S~ is a polynomial of degree less than or equal to ~3~, we expand ~S(x+m)~: it is still a polynomial of degree less than or equal to ~3~.

      Questions 2) a) and 2) b) apply to this new function. **So ~K=V~ on any interval $[a\,;b]$.**

   d. On the one hand:

      $$\begin{align*} \displaystyle\int_{-1}^{1}x^4\,\mathrm{d}x &= \left[\dfrac{x^5}{5}\right]_{-1}^{1} \\ &= \dfrac{1}{5}+\dfrac{1}{5}=\dfrac{2}{5} \end{align*}$$

      On the other hand, the length is ~2~ and the three values are ~1~, ~0~ and ~1~:

      $$K=\dfrac{2}{6}\times(1+4\times0+1)=\dfrac{2}{3}$$

      These two numbers are different. **The rule is exact up to degree ~3~, but no longer always for degree ~4~.**

3.
   a. The radius of the barrel is always between ~2.5~ dm and ~3~ dm. **So the barrel contains the cylinder of radius ~2.5~ dm, and it is contained in the cylinder of radius ~3~ dm**, both of length ~9~ dm. Their volumes are:

      $$\pi\times2.5^2\times9=56.25\pi\approx176.7$$

      $$\pi\times3^2\times9=81\pi\approx254.5$$

      **The volume of the barrel is between ~176.7~ L and ~254.5~ L.** These bounds are very far apart.

   b. The cross-sections are discs. We have $S(-4.5)=S(4.5)=\pi\times2.5^2=6.25\pi$ and $S(0)=\pi\times3^2=9\pi$. So:

      $$\begin{align*} K &= \dfrac{9}{6}\left(6.25\pi+4\times9\pi+6.25\pi\right) \\ &= 1.5\times48.5\pi \\ &= 72.75\pi \end{align*}$$

      **The rule gives $72.75\pi$ dm³, or about ~228.6~ L.** This is very close to the ~228~ litres held by a "pièce", the barrel used in Burgundy.

   c. In the middle, ~x=0~ and the radius is ~3~. At both ends, $x^2=4.5^2=20.25$ and the radius is $3-\dfrac{40.5}{81}=3-0.5=2.5$. **These are indeed the measured radii.** The area of the cross-section is:

      $$\begin{align*} S(x) &= \pi\left(3-\dfrac{2x^2}{81}\right)^2 \\ &= \pi\left(9-\dfrac{4x^2}{27}+\dfrac{4x^4}{6\,561}\right) \end{align*}$$

      An antiderivative of ~S~ is the function ~G~ defined by:

      $$G(x)=\pi\left(9x-\dfrac{4x^3}{81}+\dfrac{4x^5}{32\,805}\right)$$

      We calculate $G(4.5)=\pi(40.5-4.5+0.225)=36.225\pi$. In the same way, $G(-4.5)=-36.225\pi$. So:

      $$V=G(4.5)-G(-4.5)=72.45\pi$$

      **The exact volume is $72.45\pi$ dm³, or about ~227.6~ L.** The relative error of the rule is:

      $$\dfrac{72.75\pi-72.45\pi}{72.45\pi}=\dfrac{0.3}{72.45}\approx0.004$$

      **The rule is wrong by about ~0.4~ %, with only three measurements.** It is not exact, because ~S~ has degree ~4~.

   d. We have $S(0)=9\pi$. At both ends, $\dfrac{11\times20.25}{81}=2.75$, so $S(-4.5)=S(4.5)=\pi(9-2.75)=6.25\pi$. **These are the three measured cross-sections.**

      Here, ~S~ is a quadratic polynomial. By question 2), the rule is exact. **So the volume is exactly $72.75\pi$ dm³, or about ~228.6~ L**, without calculating an integral.

4.
   a. We start from the right-hand side:

      $$\begin{align*} \dfrac{2M+T}{3} &= \dfrac{b-a}{3}\left(2f(m)+\dfrac{f(a)+f(b)}{2}\right) \\ &= \dfrac{b-a}{3}\times\dfrac{4f(m)+f(a)+f(b)}{2} \\ &= \dfrac{b-a}{6}\left(f(a)+4f(m)+f(b)\right) \end{align*}$$

      **This is indeed ~K~.**

   b. On $[1\,;2]$, an antiderivative of $x\mapsto\dfrac{1}{x}$ is $\ln$. So:

      $$\displaystyle\int_1^2\dfrac{1}{x}\,\mathrm{d}x=\ln(2)-\ln(1)=\ln(2)$$

      **The exact value is $\ln(2)\approx0.693147$.** Here ~b-a=1~ and ~m=1.5~. So:

      $$\begin{align*} T &= \dfrac{1}{2}\left(1+\dfrac{1}{2}\right)=0.75 \\ M &= \dfrac{1}{1.5}=\dfrac{2}{3}\approx0.6667 \\ K &= \dfrac{1}{3}\left(\dfrac{4}{3}+\dfrac{3}{4}\right)=\dfrac{25}{36}\approx0.6944 \end{align*}$$

      **The closest is ~K~**: its difference is about ~0.0013~, compared with ~0.0265~ for ~M~ and ~0.0569~ for ~T~.

   c. On each interval, `x` is the left-hand end and `y` the right-hand end.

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
              M = M + pas * f((x + y) / 2)
              T = T + pas * (f(x) + f(y)) / 2
          K = (2 * M + T) / 3
          return T, M, K
      ```

      The calls `approche(1, 2, 2)` and `approche(1, 2, 10)` give, rounding to $10^{-6}$:

      | $n$ | $T_n$ | $M_n$ | $K_n$ |
      | --- | --- | --- | --- |
      | $2$ | $0.708333$ | $0.685714$ | $0.693254$ |
      | $10$ | $0.693771$ | $0.692835$ | $0.693147$ |

      With more decimal places, $K_{10}\approx0.69314737$ and $\ln(2)\approx0.69314718$.

   d. We calculate the distance between each result and $\ln(2)$:

      | $n$ | Difference for $T_n$ | Difference for $K_n$ |
      | --- | --- | --- |
      | $5$ | $2.5\times10^{-3}$ | $3.1\times10^{-6}$ |
      | $10$ | $6.2\times10^{-4}$ | $1.9\times10^{-7}$ |

      **When ~n~ doubles, the difference is divided by about ~4~ for the trapeziums, and by about ~16~ for the three-section rule.** So the rule very quickly becomes accurate.

   e. In the program, we replace `1 / x` by `exp(-x ** 2)`, then we call `approche(0, 1, 10)`. We read $K_{10}\approx0.746824$. With ~n=20~, the first six decimal places are the same.

      **We get $\displaystyle\int_0^1\mathrm{e}^{-x^2}\,\mathrm{d}x\approx0.746824$**, without knowing an antiderivative.

5.
   a. We look at a cut through the barrel. The ruler is the hypotenuse of a right-angled triangle. The other two sides are half of the length, $\dfrac{h}{2}$, and the diameter, ~2r~. Pythagoras' theorem gives **$w^2=\left(\dfrac{h}{2}\right)^2+(2r)^2$**.

      So $4r^2=w^2-\dfrac{h^2}{4}$, then $r^2=\dfrac{1}{4}\left(w^2-\dfrac{h^2}{4}\right)$. The volume of the cylinder is:

      $$\begin{align*} V(h) &= \pi r^2h \\ &= \dfrac{\pi}{4}\left(w^2-\dfrac{h^2}{4}\right)h \\ &= \dfrac{\pi}{4}\left(w^2h-\dfrac{h^3}{4}\right) \end{align*}$$

      A length is strictly positive, and $\dfrac{h}{2}$ is less than the hypotenuse ~w~. **So ~0<h<2w~.**

   b. The function ~V~ is differentiable and:

      $$V'(h)=\dfrac{\pi}{4}\left(w^2-\dfrac{3h^2}{4}\right)$$

      Since ~h>0~ and ~w>0~:

      $$\begin{align*} V'(h)>0 &\iff h^2<\dfrac{4w^2}{3} \\ &\iff h<\dfrac{2w}{\sqrt{3}} \end{align*}$$

      This number does lie in $]0\,;2w[$. The function ~V~ is strictly increasing on $\left]0\,;\dfrac{2w}{\sqrt{3}}\right]$, then strictly decreasing on $\left[\dfrac{2w}{\sqrt{3}}\,;2w\right[$. **The volume is greatest for $h=\dfrac{2w}{\sqrt{3}}$.**

   c. For this length, $h^2=\dfrac{4w^2}{3}$. So:

      $$(2r)^2=w^2-\dfrac{h^2}{4}=w^2-\dfrac{w^2}{3}=\dfrac{2w^2}{3}$$

      Hence $h^2=2\times(2r)^2$. Lengths are positive: **$h=\sqrt{2}\times2r$**. **The length of the ideal barrel is $\sqrt{2}$ times its diameter, or about ~1.4~ times.**

   d. We replace ~h~ by $\dfrac{2wt}{\sqrt{3}}$. We have $h^3=\dfrac{8w^3t^3}{3\sqrt{3}}$, so:

      $$\begin{align*} V(h) &= \dfrac{\pi}{4}\left(\dfrac{2w^3t}{\sqrt{3}}-\dfrac{2w^3t^3}{3\sqrt{3}}\right) \\ &= \dfrac{\pi w^3}{6\sqrt{3}}\left(3t-t^3\right) \end{align*}$$

      The greatest volume is obtained for ~t=1~: it is $\dfrac{\pi w^3}{6\sqrt{3}}\times2$. **So the quotient of the two volumes is $\dfrac{3t-t^3}{2}$.**

      We calculate:

      - For ~t=0.9~: $\dfrac{2.7-0.729}{2}=0.9855$.
      - For ~t=1.1~: $\dfrac{3.3-1.331}{2}=0.9845$.

      **With a length that is ~10~ % too short or too long, we lose less than ~2~ % of the volume.**

   e. **At the maximum, the derivative is zero.** Near the maximum, the derivative is close to ~0~: the graph of ~V~ is almost horizontal, and the volume varies very little.

      **So, if the barrels have roughly the ideal shape, the length ~w~ is enough to estimate their volume well: the merchant was right.** For a barrel of a very different shape, a single measurement would no longer be enough.

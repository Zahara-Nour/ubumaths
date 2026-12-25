A Riemann sum is an area of rectangles, close to the area under the curve: its limit is an integral, which we calculate with an antiderivative.

1.
   a. For $n=4$:

      $$\begin{align*} R(4) &= \dfrac{1}{4}\left(\dfrac{1}{16}+\dfrac{4}{16}+\dfrac{9}{16}+\dfrac{16}{16}\right) \\ &= \dfrac{1}{4}\times\dfrac{30}{16} \\ &= \dfrac{15}{32} \end{align*}$$

      For $n=10$, the sum $1^2+2^2+\ldots+10^2$ is $385$, so:

      $$R(10)=\dfrac{1}{10}\times\dfrac{385}{100}=0.385$$

      **$R(4)=\dfrac{15}{32}\approx0.469$ and $R(10)=0.385$.**

   b. An antiderivative of $x\mapsto x^2$ is $x\mapsto\dfrac{x^3}{3}$, so:

      $$\int_0^1 x^2\,\mathrm{d}x=\left[\dfrac{x^3}{3}\right]_0^1=\dfrac{1}{3}$$

      Both sums are greater than **the integral, which is equal to $\dfrac{1}{3}$**: the rectangles stick out above the curve. The second sum is closer.

2.
   a. The function $f$ is increasing. So, for every $x$ in $\left[\dfrac{k-1}{n}\,;\dfrac{k}{n}\right]$:

      $$f\left(\dfrac{k-1}{n}\right)\leqslant f(x)\leqslant f\left(\dfrac{k}{n}\right)$$

      The limits of integration are in increasing order and the functions are continuous: we integrate these inequalities over the interval. On the left and on the right, we integrate a constant over an interval of length $\dfrac{1}{n}$: we obtain this constant multiplied by $\dfrac{1}{n}$. **This is the required double inequality.**

   b. We add up the double inequalities obtained for $k=1$, $k=2$, …, $k=n$.

      In the middle, by additivity over intervals, we obtain $\displaystyle\int_0^1 f(x)\,\mathrm{d}x$.

      On the right, we obtain $R(n)$.

      On the left, the values of $f$ go from $f(0)$ to $f\left(\dfrac{n-1}{n}\right)$. Compared with $R(n)$, there is an extra $f(0)$ and $f\left(\dfrac{n}{n}\right)=f(1)$ is missing: we obtain $R(n)-\dfrac{f(1)-f(0)}{n}$.

      Thus:

      $$R(n)-\dfrac{f(1)-f(0)}{n}\leqslant\int_0^1 f(x)\,\mathrm{d}x\leqslant R(n)$$

      The right-hand inequality gives $R(n)-\displaystyle\int_0^1 f(x)\,\mathrm{d}x\geqslant0$. The left-hand one gives $R(n)-\displaystyle\int_0^1 f(x)\,\mathrm{d}x\leqslant\dfrac{f(1)-f(0)}{n}$. **The double inequality is proved.**

      The number $f(1)-f(0)$ does not depend on $n$, so $\dfrac{f(1)-f(0)}{n}$ tends to $0$. By the squeeze theorem, the difference tends to $0$:

      $$\lim\limits_{n \to +\infty} R(n)=\int_0^1 f(x)\,\mathrm{d}x$$

   c. The function $-f$ is continuous and increasing. Its Riemann sums are the numbers $-R(n)$. By question b), $-R(n)$ tends to $\displaystyle\int_0^1 (-f(x))\,\mathrm{d}x$, which is equal to $-\displaystyle\int_0^1 f(x)\,\mathrm{d}x$ by linearity. **So $R(n)$ still tends to $\displaystyle\int_0^1 f(x)\,\mathrm{d}x$.**

3.
   a. We factor out $\dfrac{1}{n}$:

      $$\begin{align*} & \dfrac{1^2+2^2+\ldots+n^2}{n^3} \\ &= \dfrac{1}{n}\left(\left(\dfrac{1}{n}\right)^2+\left(\dfrac{2}{n}\right)^2+\ldots+\left(\dfrac{n}{n}\right)^2\right) \end{align*}$$

      This is the Riemann sum of the function $x\mapsto x^2$, continuous and increasing on $[0\,;1]$. By question 2) b), **the limit is $\displaystyle\int_0^1 x^2\,\mathrm{d}x=\dfrac{1}{3}$**.

   b. Similarly, $n^{p+1}=n\times n^p$, so:

      $$\begin{align*} & \dfrac{1^p+2^p+\ldots+n^p}{n^{p+1}} \\ &= \dfrac{1}{n}\left(\left(\dfrac{1}{n}\right)^p+\left(\dfrac{2}{n}\right)^p+\ldots+\left(\dfrac{n}{n}\right)^p\right) \end{align*}$$

      This is the Riemann sum of the function $x\mapsto x^p$, continuous and increasing on $[0\,;1]$. Its limit is:

      $$\int_0^1 x^p\,\mathrm{d}x=\left[\dfrac{x^{p+1}}{p+1}\right]_0^1=\dfrac{1}{p+1}$$

      **The limit is $\dfrac{1}{p+1}$.** For $p=2$, we find $\dfrac{1}{3}$ again.

4.
   a. On $]0\,;1]$, the square root function is differentiable. We differentiate a product:

      $$\begin{align*} F'(x) &= \dfrac{2}{3}\left(\sqrt{x}+x\times\dfrac{1}{2\sqrt{x}}\right) \\ &= \dfrac{2}{3}\left(\sqrt{x}+\dfrac{\sqrt{x}}{2}\right) \\ &= \dfrac{2}{3}\times\dfrac{3}{2}\sqrt{x} \\ &= \sqrt{x} \end{align*}$$

      Accepting the equality at $0$, $F$ is an antiderivative of the square root function on $[0\,;1]$, so:

      $$\int_0^1 \sqrt{x}\,\mathrm{d}x=F(1)-F(0)=\dfrac{2}{3}$$

   b. We have $\dfrac{\sqrt{k}}{\sqrt{n}}=\sqrt{\dfrac{k}{n}}$ for each integer $k$ from $1$ to $n$. So:

      $$\begin{align*} \dfrac{S(n)}{n\sqrt{n}} &= \dfrac{1}{n}\left(\dfrac{\sqrt{1}}{\sqrt{n}}+\ldots+\dfrac{\sqrt{n}}{\sqrt{n}}\right) \\ &= \dfrac{1}{n}\left(\sqrt{\dfrac{1}{n}}+\ldots+\sqrt{\dfrac{n}{n}}\right) \end{align*}$$

      This is the Riemann sum of the square root function, continuous and increasing on $[0\,;1]$. **It tends to $\dfrac{2}{3}$.**

   c. For the square root function, $f(1)-f(0)=1$. Question 2) b) gives:

      $$0\leqslant\dfrac{S(n)}{n\sqrt{n}}-\dfrac{2}{3}\leqslant\dfrac{1}{n}$$

      We multiply by $n\sqrt{n}$, which is positive:

      $$0\leqslant S(n)-\dfrac{2}{3}n\sqrt{n}\leqslant\sqrt{n}$$

      **This is the required double inequality.** For $n=100$, $n\sqrt{n}=1000$ and $\sqrt{n}=10$, so $\dfrac{2000}{3}\leqslant S(100)\leqslant\dfrac{2030}{3}$. Thus **$666.6\leqslant S(100)\leqslant676.7$**. The calculator gives $S(100)\approx671.46$.

5.
   a. The logarithm of $P(n)$ is $\dfrac{\ln(a)}{n}$, where $a$ is the product of the $n$ factors, all strictly positive. The logarithm of a product is the sum of the logarithms:

      $$\begin{align*} & \ln(P(n)) \\ &= \dfrac{1}{n}\left(\ln\left(1+\dfrac{1}{n}\right)+\ldots+\ln\left(1+\dfrac{n}{n}\right)\right) \end{align*}$$

      **This is the Riemann sum of the function $x\mapsto\ln(1+x)$**, continuous on $[0\,;1]$ because $1+x>0$.

   b. The function $G$ is differentiable on $[0\,;1]$, because $1+x>0$. We differentiate a product:

      $$\begin{align*} G'(x) &= \ln(1+x)+(1+x)\times\dfrac{1}{1+x}-1 \\ &= \ln(1+x) \end{align*}$$

      So $G$ is an antiderivative of $x\mapsto\ln(1+x)$:

      $$\begin{align*} \int_0^1 \ln(1+x)\,\mathrm{d}x &= G(1)-G(0) \\ &= 2\ln(2)-1 \end{align*}$$

   c. The function $x\mapsto\ln(1+x)$ is increasing on $[0\,;1]$. By question 2) b), $\ln(P(n))$ tends to $2\ln(2)-1$. The exponential function is continuous, so $P(n)=\mathrm{e}^{\ln(P(n))}$ tends to:

      $$\mathrm{e}^{2\ln(2)-1}=\dfrac{\left(\mathrm{e}^{\ln(2)}\right)^2}{\mathrm{e}}=\dfrac{4}{\mathrm{e}}$$

      **$P(n)$ tends to $\dfrac{4}{\mathrm{e}}\approx1.4715$.**

6.
   a. When `c` is $1$, we calculate $f\left(\dfrac{k}{n}\right)$: it is the value **at the right-hand end**, and the program returns $R(n)$. When `c` is $0.5$, we calculate $f\left(\dfrac{k-0.5}{n}\right)$: it is the value **at the midpoint** of the interval.

   b. The program gives the following gaps, in absolute value.

      | $n$ | Right-hand end | Midpoint |
      | --- | --- | --- |
      | $10$ | $5.2\times10^{-2}$ | $8.3\times10^{-4}$ |
      | $100$ | $5.0\times10^{-3}$ | $8.3\times10^{-6}$ |
      | $1000$ | $5.0\times10^{-4}$ | $8.3\times10^{-8}$ |

      For example, `somme(100, 1)` is about $0.33835$ and `somme(100, 0.5)` about $0.333325$. When $n$ is multiplied by $10$, the gap is divided **by about $10$ for the right-hand end, and by about $100$ for the midpoint**. With the same number of calculations, **the midpoints give a much more accurate result**.

A Riemann sum is an area of rectangles, close to the area under the curve: its limit is an integral, which we calculate with an antiderivative.

1. **On one interval.** Let $k$ be an integer between $1$ and $n$. The function $f$ is increasing, so, for every $x$ in $\left[\dfrac{k-1}{n}\,;\dfrac{k}{n}\right]$:

   $$f\left(\dfrac{k-1}{n}\right)\leqslant f(x)\leqslant f\left(\dfrac{k}{n}\right)$$

   The limits of integration are in increasing order and the functions are continuous: we integrate over this interval, of length $\dfrac{1}{n}$. On the left and on the right, we integrate a constant:

   $$\dfrac{1}{n}f\left(\dfrac{k-1}{n}\right)\leqslant\int_{\frac{k-1}{n}}^{\frac{k}{n}} f(x)\,\mathrm{d}x\leqslant\dfrac{1}{n}f\left(\dfrac{k}{n}\right)$$

   **We add up** these double inequalities for $k=1$, $k=2$, …, $k=n$. In the middle, by additivity over intervals, we obtain $\displaystyle\int_0^1 f(x)\,\mathrm{d}x$. On the right, we obtain $R(n)$. On the left, there is an extra $f(0)$ and $f(1)$ is missing: we obtain $R(n)-\dfrac{f(1)-f(0)}{n}$. Thus:

   $$R(n)-\dfrac{f(1)-f(0)}{n}\leqslant\int_0^1 f(x)\,\mathrm{d}x\leqslant R(n)$$

   These two inequalities give **the required double inequality**.

   **The limit.** The number $f(1)-f(0)$ does not depend on $n$, so $\dfrac{f(1)-f(0)}{n}$ tends to $0$. By the squeeze theorem:

   $$\lim\limits_{n \to +\infty} R(n)=\int_0^1 f(x)\,\mathrm{d}x$$

2. **An antiderivative.** For every $x$ in $]0\,;1]$, the derivative of $x\sqrt{x}$ is:

   $$\sqrt{x}+x\times\dfrac{1}{2\sqrt{x}}=\sqrt{x}+\dfrac{\sqrt{x}}{2}=\dfrac{3}{2}\sqrt{x}$$

   So the function $x\mapsto\dfrac{2}{3}x\sqrt{x}$ is an antiderivative of the square root function (we accept that this is also true at $0$), and:

   $$\int_0^1 \sqrt{x}\,\mathrm{d}x=\left[\dfrac{2}{3}x\sqrt{x}\right]_0^1=\dfrac{2}{3}$$

   **The limit.** We have $\dfrac{\sqrt{k}}{\sqrt{n}}=\sqrt{\dfrac{k}{n}}$ for each integer $k$ from $1$ to $n$, so:

   $$\dfrac{S(n)}{n\sqrt{n}}=\dfrac{1}{n}\left(\sqrt{\dfrac{1}{n}}+\ldots+\sqrt{\dfrac{n}{n}}\right)$$

   This is the Riemann sum of the square root function, continuous and increasing on $[0\,;1]$. By question 1), **$\dfrac{S(n)}{n\sqrt{n}}$ tends to $\dfrac{2}{3}$**.

   **For $n=100$.** Here $f(1)-f(0)=1$ and $n\sqrt{n}=1000$. Question 1) gives:

   $$0\leqslant\dfrac{S(100)}{1000}-\dfrac{2}{3}\leqslant\dfrac{1}{100}$$

   So $\dfrac{2000}{3}\leqslant S(100)\leqslant\dfrac{2000}{3}+10$, and **$666.6\leqslant S(100)\leqslant676.7$**. The calculator gives $S(100)\approx671.46$.

3. **The logarithm.** All the factors are strictly positive, and the logarithm of a product is the sum of the logarithms:

   $$\begin{align*} & \ln(P(n)) \\ &= \dfrac{1}{n}\left(\ln\left(1+\dfrac{1}{n}\right)+\ldots+\ln\left(1+\dfrac{n}{n}\right)\right) \end{align*}$$

   This is the Riemann sum of the function $x\mapsto\ln(1+x)$, continuous and increasing on $[0\,;1]$. By question 1), $\ln(P(n))$ tends to $\displaystyle\int_0^1 \ln(1+x)\,\mathrm{d}x$.

   **The integral.** On $[0\,;1]$, $1+x>0$. The derivative of $(1+x)\ln(1+x)$ is:

   $$\ln(1+x)+(1+x)\times\dfrac{1}{1+x}=\ln(1+x)+1$$

   So the function $x\mapsto(1+x)\ln(1+x)-x$ is an antiderivative of $x\mapsto\ln(1+x)$, and:

   $$\begin{align*} & \int_0^1 \ln(1+x)\,\mathrm{d}x \\ &= \left[(1+x)\ln(1+x)-x\right]_0^1 \\ &= 2\ln(2)-1 \end{align*}$$

   **The limit.** The exponential function is continuous, so $P(n)=\mathrm{e}^{\ln(P(n))}$ tends to:

   $$\mathrm{e}^{2\ln(2)-1}=\dfrac{\left(\mathrm{e}^{\ln(2)}\right)^2}{\mathrm{e}}=\dfrac{4}{\mathrm{e}}$$

   **$P(n)$ tends to $\dfrac{4}{\mathrm{e}}\approx1.4715$.**

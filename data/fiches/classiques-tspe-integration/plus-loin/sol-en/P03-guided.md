We calculate the same integral in two ways: an antiderivative gives $\dfrac{22}{7}-\pi$, and the sign of the function shows that this difference is positive.

1.
   a. On $\left[0\,;\dfrac{\pi}{4}\right]$, the sine and cosine functions are differentiable and $\cos(t)>0$. So the quotient $q$ is differentiable, and:

      $$\begin{align*} q'(t) &= \dfrac{\cos(t)\cos(t)-\sin(t)(-\sin(t))}{\cos^2(t)} \\ &= \dfrac{\cos^2(t)+\sin^2(t)}{\cos^2(t)} \\ &= 1+\left(\dfrac{\sin(t)}{\cos(t)}\right)^2 \end{align*}$$

      **We do have $q'(t)=1+q(t)^2$.**

   b. The function $A$ is differentiable on $\mathbb{R}$ and $q$ is differentiable on $\left[0\,;\dfrac{\pi}{4}\right]$, so the composite function $g$ is differentiable on this interval, and:

      $$\begin{align*} g'(t) &= q'(t)\times A'(q(t)) \\ &= (1+q(t)^2)\times\dfrac{1}{1+q(t)^2} \\ &= 1 \end{align*}$$

      The functions $g$ and $t\mapsto t$ have the same derivative on this interval: their difference is constant. Since $q(0)=0$, we have $g(0)=A(0)=0$, so this constant is zero. **For every $t$ in $\left[0\,;\dfrac{\pi}{4}\right]$, $A(q(t))=t$.**

   c. Since $\sin\left(\dfrac{\pi}{4}\right)=\cos\left(\dfrac{\pi}{4}\right)$, we have $q\left(\dfrac{\pi}{4}\right)=1$. Question b), with $t=\dfrac{\pi}{4}$, gives **$A(1)=\dfrac{\pi}{4}$**.

      The function $4A$ is an antiderivative of $x\mapsto\dfrac{4}{1+x^2}$, so:

      $$\int_0^1 \dfrac{4}{1+x^2}\,\mathrm{d}x=4A(1)-4A(0)=\pi$$

2. We first expand the left-hand side. Since $(1-x)^2=1-2x+x^2$:

   $$\begin{align*} (1-x)^4 &= (1-2x+x^2)^2 \\ &= 1-4x+6x^2-4x^3+x^4 \end{align*}$$

   So $x^4(1-x)^4=x^8-4x^7+6x^6-4x^5+x^4$.

   We then expand the product on the right-hand side, multiplying the second bracket by $1$, then by $x^2$:

   $$\begin{align*} & x^6-4x^5+5x^4-4x^2+4 \\ & +x^8-4x^7+5x^6-4x^4+4x^2 \\ &= x^8-4x^7+6x^6-4x^5+x^4+4 \end{align*}$$

   Subtracting $4$, we obtain the left-hand side: **the identity is proved**.

3.
   a. We divide the identity by $1+x^2$, which is never zero:

      $$\begin{align*} & \dfrac{x^4(1-x)^4}{1+x^2} \\ &= x^6-4x^5+5x^4-4x^2+4-\dfrac{4}{1+x^2} \end{align*}$$

      We integrate from $0$ to $1$, by linearity. The integral of the polynomial is:

      $$\begin{align*} & \left[\dfrac{x^7}{7}-\dfrac{2x^6}{3}+x^5-\dfrac{4x^3}{3}+4x\right]_0^1 \\ &= \dfrac{1}{7}-\dfrac{2}{3}+1-\dfrac{4}{3}+4 \\ &= \dfrac{1}{7}+3 \\ &= \dfrac{22}{7} \end{align*}$$

      The integral of $x\mapsto\dfrac{4}{1+x^2}$ is $\pi$, by question 1) c). **So $J=\dfrac{22}{7}-\pi$.**

   b. The function $x\mapsto\dfrac{x^4(1-x)^4}{1+x^2}$ is continuous and positive or zero on $[0\,;1]$, because the exponents are even and $1+x^2>0$. It is not zero everywhere: at $\dfrac{1}{2}$, it is strictly positive. So $J>0$, that is **$\pi<\dfrac{22}{7}$: the fraction $\dfrac{22}{7}$ is too large**.

4.
   a. Using the expansion in question 2):

      $$\begin{align*} & \int_0^1 (x^8-4x^7+6x^6-4x^5+x^4)\,\mathrm{d}x \\ &= \left[\dfrac{x^9}{9}-\dfrac{x^8}{2}+\dfrac{6x^7}{7}-\dfrac{2x^6}{3}+\dfrac{x^5}{5}\right]_0^1 \\ &= \dfrac{1}{9}-\dfrac{1}{2}+\dfrac{6}{7}-\dfrac{2}{3}+\dfrac{1}{5} \\ &= \dfrac{70-315+540-420+126}{630} \end{align*}$$

      **The integral is equal to $\dfrac{1}{630}$.**

   b. For every $x$ in $[0\,;1]$, we have $1\leqslant1+x^2\leqslant2$. The reciprocal function is decreasing on $]0\,;+\infty[$, so $\dfrac{1}{2}\leqslant\dfrac{1}{1+x^2}\leqslant1$. We multiply by $x^4(1-x)^4$, which is positive or zero:

      $$\dfrac{x^4(1-x)^4}{2}\leqslant\dfrac{x^4(1-x)^4}{1+x^2}\leqslant x^4(1-x)^4$$

      These functions are continuous and $0\leqslant1$: we integrate from $0$ to $1$, using the result of question a). **We obtain $\dfrac{1}{1260}\leqslant J\leqslant\dfrac{1}{630}$.**

   c. Since $J=\dfrac{22}{7}-\pi$, we have $\pi=\dfrac{22}{7}-J$, so:

      $$\dfrac{22}{7}-\dfrac{1}{630}\leqslant\pi\leqslant\dfrac{22}{7}-\dfrac{1}{1260}$$

      That is, $\dfrac{1979}{630}\leqslant\pi\leqslant\dfrac{3959}{1260}$. But $\dfrac{1979}{630}\approx3.14127$ and $\dfrac{3959}{1260}\approx3.14206$. **So $3.1412<\pi<3.1421$.**

5.
   a. The number $-x^2$ is negative or zero, so it is different from $1$. The sum of the first $n+1$ terms of the geometric sequence with first term $1$ and common ratio $-x^2$ is:

      $$\begin{align*} & 1-x^2+x^4-\ldots+(-1)^nx^{2n} \\ &= \dfrac{1-(-x^2)^{n+1}}{1-(-x^2)} \\ &= \dfrac{1}{1+x^2}-\dfrac{(-1)^{n+1}x^{2n+2}}{1+x^2} \end{align*}$$

      Adding $\dfrac{(-1)^{n+1}x^{2n+2}}{1+x^2}$ to both sides, **we obtain the required equality**.

   b. We integrate this equality from $0$ to $1$. On the left, we obtain $A(1)=\dfrac{\pi}{4}$. The integrals of $1$, $x^2$, $x^4$, …, $x^{2n}$ are $1$, $\dfrac{1}{3}$, $\dfrac{1}{5}$, …, $\dfrac{1}{2n+1}$. So:

      $$\dfrac{\pi}{4}=L_n+(-1)^{n+1}\int_0^1 \dfrac{x^{2n+2}}{1+x^2}\,\mathrm{d}x$$

      For every $x$ in $[0\,;1]$, $1+x^2\geqslant1$, so $0\leqslant\dfrac{x^{2n+2}}{1+x^2}\leqslant x^{2n+2}$. We integrate these continuous functions from $0$ to $1$:

      $$\begin{align*} \left|\dfrac{\pi}{4}-L_n\right| &= \int_0^1 \dfrac{x^{2n+2}}{1+x^2}\,\mathrm{d}x \\ &\leqslant \int_0^1 x^{2n+2}\,\mathrm{d}x \\ &= \dfrac{1}{2n+3} \end{align*}$$

      As $n$ tends to $+\infty$, $\dfrac{1}{2n+3}$ tends to $0$. By the squeeze theorem, **$L_n$ tends to $\dfrac{\pi}{4}$**.

   c. Multiplying by $4$, we obtain $|\pi-4L_n|\leqslant\dfrac{4}{2n+3}$. We have $\dfrac{4}{2n+3}\leqslant0.001$ when $2n+3\geqslant4000$, that is $n\geqslant1998.5$. **The upper bound guarantees it from $n=1999$ onwards**, which means a sum of $2000$ terms. The formula is beautiful, but slow: in question 4), a single integral gives a lower and an upper bound that are $\dfrac{1}{1260}$ apart, which is less than $0.001$.

6. Let $K$ be the first integral. For every $x$ in $[0\,;1]$, $x^8(1-x)^8$ is positive or zero and $\dfrac{1}{2}\leqslant\dfrac{1}{1+x^2}\leqslant1$. As in question 4) b), we multiply, then integrate from $0$ to $1$:

   $$\dfrac{1}{437580}\leqslant K\leqslant\dfrac{1}{218790}$$

   But $K=4\pi-\dfrac{188684}{15015}$, so $\pi=\dfrac{47171}{15015}+\dfrac{K}{4}$. Thus:

   $$\begin{align*} \pi &\geqslant \dfrac{47171}{15015}+\dfrac{1}{1750320} \\ \pi &\leqslant \dfrac{47171}{15015}+\dfrac{1}{875160} \end{align*}$$

   The first number is about $3.14159231$, the second about $3.14159288$. **So $3.141592<\pi<3.141593$**: we have proved the first six decimal places of $\pi$.

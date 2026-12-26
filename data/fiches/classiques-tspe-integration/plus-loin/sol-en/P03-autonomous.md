We calculate the same integral in two ways: an antiderivative gives $\dfrac{22}{7}-\pi$, and the sign of the function shows that this difference is positive.

1. **The derivative of $q$.** On $\left[0\,;\dfrac{\pi}{4}\right]$, the sine and cosine functions are differentiable and $\cos(t)>0$. So the quotient $q$ is differentiable, and:

   $$\begin{align*} q'(t) &= \dfrac{\cos^2(t)+\sin^2(t)}{\cos^2(t)} \\ &= 1+\left(\dfrac{\sin(t)}{\cos(t)}\right)^2 \\ &= 1+q(t)^2 \end{align*}$$

   **The composite function.** The function $A$ is differentiable on $\mathbb{R}$, so $t\mapsto A(q(t))$ is differentiable on $\left[0\,;\dfrac{\pi}{4}\right]$. Its derivative is:

   $$q'(t)\times A'(q(t))=\dfrac{1+q(t)^2}{1+q(t)^2}=1$$

   This is also the derivative of $t\mapsto t$: the difference between these two functions is constant. It is zero at $0$, because $A(q(0))=A(0)=0$. So $A(q(t))=t$ for every $t$ in $\left[0\,;\dfrac{\pi}{4}\right]$.

   Since $\sin\left(\dfrac{\pi}{4}\right)=\cos\left(\dfrac{\pi}{4}\right)$, we have $q\left(\dfrac{\pi}{4}\right)=1$, so **$A(1)=\dfrac{\pi}{4}$**.

   **The integral.** The function $4A$ is an antiderivative of $x\mapsto\dfrac{4}{1+x^2}$, so:

   $$\int_0^1 \dfrac{4}{1+x^2}\,\mathrm{d}x=4A(1)-4A(0)=\pi$$

2. **The identity.** Since $(1-x)^4=(1-2x+x^2)^2=1-4x+6x^2-4x^3+x^4$:

   $$x^4(1-x)^4=x^8-4x^7+6x^6-4x^5+x^4$$

   We expand the product on the right-hand side, multiplying the second bracket by $1$, then by $x^2$:

   $$\begin{align*} & x^6-4x^5+5x^4-4x^2+4 \\ & +x^8-4x^7+5x^6-4x^4+4x^2 \\ &= x^8-4x^7+6x^6-4x^5+x^4+4 \end{align*}$$

   Subtracting $4$, we obtain $x^4(1-x)^4$: **the identity is proved**.

   **Calculating $J$.** We divide by $1+x^2$, which is never zero:

   $$\begin{align*} & \dfrac{x^4(1-x)^4}{1+x^2} \\ &= x^6-4x^5+5x^4-4x^2+4-\dfrac{4}{1+x^2} \end{align*}$$

   We integrate from $0$ to $1$, by linearity. The integral of the polynomial is:

   $$\begin{align*} & \left[\dfrac{x^7}{7}-\dfrac{2x^6}{3}+x^5-\dfrac{4x^3}{3}+4x\right]_0^1 \\ &= \dfrac{1}{7}-\dfrac{2}{3}+1-\dfrac{4}{3}+4 \\ &= \dfrac{22}{7} \end{align*}$$

   By question 1), the integral of the last term is $\pi$. **So $J=\dfrac{22}{7}-\pi$.**

   **The sign.** The function $x\mapsto\dfrac{x^4(1-x)^4}{1+x^2}$ is continuous and positive or zero on $[0\,;1]$. It is not zero everywhere: at $\dfrac{1}{2}$, it is strictly positive. So $J>0$, that is **$\pi<\dfrac{22}{7}$**.

3. **The integral.** Using the expansion in question 2):

   $$\begin{align*} & \int_0^1 x^4(1-x)^4\,\mathrm{d}x \\ &= \left[\dfrac{x^9}{9}-\dfrac{x^8}{2}+\dfrac{6x^7}{7}-\dfrac{2x^6}{3}+\dfrac{x^5}{5}\right]_0^1 \\ &= \dfrac{70-315+540-420+126}{630} \\ &= \dfrac{1}{630} \end{align*}$$

   **Bounds for $J$.** For every $x$ in $[0\,;1]$, we have $1\leqslant1+x^2\leqslant2$, so $\dfrac{1}{2}\leqslant\dfrac{1}{1+x^2}\leqslant1$. We multiply by $x^4(1-x)^4$, which is positive or zero:

   $$\dfrac{x^4(1-x)^4}{2}\leqslant\dfrac{x^4(1-x)^4}{1+x^2}\leqslant x^4(1-x)^4$$

   These functions are continuous and $0\leqslant1$: integrating from $0$ to $1$, we obtain $\dfrac{1}{1260}\leqslant J\leqslant\dfrac{1}{630}$.

   **Bounds for $\pi$.** Since $\pi=\dfrac{22}{7}-J$:

   $$\dfrac{22}{7}-\dfrac{1}{630}\leqslant\pi\leqslant\dfrac{22}{7}-\dfrac{1}{1260}$$

   That is, $\dfrac{1979}{630}\leqslant\pi\leqslant\dfrac{3959}{1260}$. But $\dfrac{1979}{630}\approx3.14127$ and $\dfrac{3959}{1260}\approx3.14206$. **So $3.1412<\pi<3.1421$.**

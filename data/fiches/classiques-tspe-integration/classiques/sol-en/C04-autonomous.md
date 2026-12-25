Integration by parts links $W_{n+2}$ to $W_n$; a double inequality then gives the limit of the quotient of two neighbouring terms.

1. Let $u(x)=\sin^{n+1}x$ and $v(x)=-\cos x$. These functions are differentiable, with continuous derivatives: $u'(x)=(n+1)\cos x\sin^nx$ and $v'(x)=\sin x$. So:

   $$W_{n+2}=\left[-\cos x\sin^{n+1}x\right]_0^{\pi/2}+(n+1)J$$

   with:

   $$J=\displaystyle\int_0^{\pi/2}\cos^2x\sin^nx\,\mathrm{d}x$$

   The bracket is zero, because $\cos\dfrac{\pi}{2}=0$ and $\sin0=0$, with $n+1\geqslant1$. Since $\cos^2x=1-\sin^2x$, linearity gives $J=W_n-W_{n+2}$. So:

   $$W_{n+2}=(n+1)(W_n-W_{n+2})$$

   Hence $(n+2)W_{n+2}=(n+1)W_n$. **We divide by $n+2$: $W_{n+2}=\dfrac{n+1}{n+2}W_n$.**

2. For every ~x~ in $\left[0\,;\dfrac{\pi}{2}\right]$, $0\leqslant\sin x\leqslant1$, so $\sin^{n+1}x\leqslant\sin^nx$. These functions are continuous and $0\leqslant\dfrac{\pi}{2}$: we integrate, and $W_{n+1}\leqslant W_n$. **The sequence $(W_n)$ is decreasing.**

   We have $W_0=\dfrac{\pi}{2}$ and $W_1=\left[-\cos x\right]_0^{\pi/2}=1$: these two terms are strictly positive. By question 1), if $W_n>0$, then $W_{n+2}>0$. Step by step, starting from $W_0$ for even indices and from $W_1$ for odd indices, **all the terms are strictly positive**.

   We divide $W_{n+2}\leqslant W_{n+1}\leqslant W_n$ by $W_n$, which is strictly positive:

   $$\dfrac{n+1}{n+2}\leqslant\dfrac{W_{n+1}}{W_n}\leqslant1$$

   Now $\dfrac{n+1}{n+2}=1-\dfrac{1}{n+2}$ tends to ~1~. By the squeeze theorem, **$\dfrac{W_{n+1}}{W_n}$ tends to ~1~**.

3.
   a. Let $q_n=\dfrac{W_{2n+1}}{W_{2n}}$. We have $q_0=\dfrac{W_1}{W_0}=\dfrac{2}{\pi}$. For every $n\geqslant1$, question 1), applied to $2n-1$ then to $2n-2$, gives:

      $$\begin{align*} W_{2n+1} &= \dfrac{2n}{2n+1}W_{2n-1} \\ W_{2n} &= \dfrac{2n-1}{2n}W_{2n-2} \end{align*}$$

      We divide the first equality by the second:

      $$q_n=\dfrac{2n\times2n}{(2n-1)(2n+1)}\times q_{n-1}$$

      So, to go from $q_{n-1}$ to $q_n$, we multiply by the last factor of $P_n$. Starting from $q_0$, we obtain $q_n=P_n\times q_0=\dfrac{2}{\pi}P_n$. **So $P_n=\dfrac{\pi}{2}\times\dfrac{W_{2n+1}}{W_{2n}}$.**

      By question 2), applied to $2n$, this quotient tends to ~1~. **The sequence $(P_n)$ tends to $\dfrac{\pi}{2}$**: this is the Wallis product.
   b. The double inequality of question 2), applied to $2n$, gives:

      $$1-\dfrac{1}{2n+2}\leqslant\dfrac{2P_n}{\pi}\leqslant1$$

      We multiply by $\pi$, which is strictly positive, and obtain $0\leqslant\pi-2P_n\leqslant\dfrac{\pi}{2n+2}$. So it is enough that $\dfrac{\pi}{2n+2}<0.001$, that is $2n+2>1\,000\pi$, or $n>500\pi-1\approx1\,569.8$. **The integer $n=1\,570$ is suitable.**

      **The method is slow**: this double inequality requires more than $1\,500$ factors for an error less than ~0.001~.

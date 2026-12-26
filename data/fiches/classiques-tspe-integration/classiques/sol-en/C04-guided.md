Integration by parts links $W_{n+2}$ to $W_n$: starting from $W_0$ and $W_1$, we know the whole sequence.

1.
   a. We have $W_0=\displaystyle\int_0^{\pi/2}1\,\mathrm{d}x$, so **$W_0=\dfrac{\pi}{2}$**. Moreover, $W_1=\left[-\cos x\right]_0^{\pi/2}=0-(-1)$, so **$W_1=1$**.
   b. For every ~x~ in $\left[0\,;\dfrac{\pi}{2}\right]$, $0\leqslant\sin x\leqslant1$. We multiply $\sin x\leqslant1$ by $\sin^nx$, which is positive or zero: $\sin^{n+1}x\leqslant\sin^nx$. These functions are continuous and $0\leqslant\dfrac{\pi}{2}$: we integrate this inequality, and $W_{n+1}\leqslant W_n$. **The sequence $(W_n)$ is decreasing.**
   c. The sine function is increasing on $\left[0\,;\dfrac{\pi}{2}\right]$ and $\sin\dfrac{\pi}{6}=\dfrac{1}{2}$: **for $x\geqslant\dfrac{\pi}{6}$, we have $\sin x\geqslant\dfrac{1}{2}$**, so $\sin^nx\geqslant\dfrac{1}{2^n}$.

      We split the integral: $W_n$ is the sum of the integral from ~0~ to $\dfrac{\pi}{6}$, which is positive or zero, and of the integral from $\dfrac{\pi}{6}$ to $\dfrac{\pi}{2}$. We integrate the previous inequality on this interval, of length $\dfrac{\pi}{3}$:

      $$W_n\geqslant\displaystyle\int_{\pi/6}^{\pi/2}\sin^nx\,\mathrm{d}x\geqslant\dfrac{\pi}{3}\times\dfrac{1}{2^n}$$

      The last number is strictly positive: **$W_n>0$**.

2.
   a. Let $u(x)=\sin^{n+1}x$ and $v(x)=-\cos x$. These functions are differentiable, with continuous derivatives: $u'(x)=(n+1)\cos x\sin^nx$ and $v'(x)=\sin x$. So:

      $$W_{n+2}=\left[-\cos x\sin^{n+1}x\right]_0^{\pi/2}+(n+1)J$$

      with:

      $$J=\displaystyle\int_0^{\pi/2}\cos^2x\sin^nx\,\mathrm{d}x$$

      The bracket is zero, because $\cos\dfrac{\pi}{2}=0$ and $\sin0=0$, with $n+1\geqslant1$. Since $\cos^2x=1-\sin^2x$, linearity gives $J=W_n-W_{n+2}$. So:

      $$W_{n+2}=(n+1)(W_n-W_{n+2})$$

      Hence $(n+2)W_{n+2}=(n+1)W_n$. We divide by $n+2$, which is not zero: **$W_{n+2}=\dfrac{n+1}{n+2}W_n$**.
   b. We take ~n=0~, ~n=1~, ~n=2~, then ~n=3~:

      $$\begin{align*} W_2 &= \dfrac{1}{2}W_0=\dfrac{\pi}{4} \\ W_3 &= \dfrac{2}{3}W_1=\dfrac{2}{3} \\ W_4 &= \dfrac{3}{4}W_2=\dfrac{3\pi}{16} \\ W_5 &= \dfrac{4}{5}W_3=\dfrac{8}{15} \end{align*}$$

      The mean value of $\sin^2$ is $\dfrac{W_2}{\pi/2}=\dfrac{\pi}{4}\times\dfrac{2}{\pi}$. **It is equal to $\dfrac{1}{2}$.**

3.
   a. Let $a_n=(n+1)\times W_n\times W_{n+1}$. By question 2) a), $(n+2)W_{n+2}=(n+1)W_n$. So:

      $$\begin{align*} a_{n+1} &= (n+2)\times W_{n+1}\times W_{n+2} \\ &= (n+1)\times W_n\times W_{n+1}=a_n \end{align*}$$

      The sequence $(a_n)$ is constant, and $a_0=W_0\times W_1=\dfrac{\pi}{2}$. **So $(n+1)\times W_n\times W_{n+1}=\dfrac{\pi}{2}$ for every ~n~.**
   b. The sequence $(W_n)$ is decreasing: $W_{n+2}\leqslant W_{n+1}\leqslant W_n$. We divide by $W_n$, which is strictly positive. Since $\dfrac{W_{n+2}}{W_n}=\dfrac{n+1}{n+2}$, **$\dfrac{n+1}{n+2}\leqslant\dfrac{W_{n+1}}{W_n}\leqslant1$**.

      Now $\dfrac{n+1}{n+2}=1-\dfrac{1}{n+2}$ tends to ~1~. By the squeeze theorem, **$\dfrac{W_{n+1}}{W_n}$ tends to ~1~**.
   c. By question 3) a), $W_n=\dfrac{\pi}{2}\times\dfrac{1}{(n+1)W_{n+1}}$. We multiply by $n\times W_n$:

      $$n\times W_n^2=\dfrac{\pi}{2}\times\dfrac{n}{n+1}\times\dfrac{W_n}{W_{n+1}}$$

      The last two factors tend to ~1~: $\dfrac{n}{n+1}=1-\dfrac{1}{n+1}$, and $\dfrac{W_n}{W_{n+1}}$ is the reciprocal of a sequence with limit ~1~. **So $n\times W_n^2$ tends to $\dfrac{\pi}{2}$.**

      Since $W_n>0$, $\sqrt{n}\times W_n$ is the square root of $n\times W_n^2$. The square root function is continuous at $\dfrac{\pi}{2}$: **$\sqrt{n}\times W_n$ tends to $\sqrt{\dfrac{\pi}{2}}\approx1.2533$**.

      Finally, $W_n=\dfrac{1}{\sqrt{n}}\times(\sqrt{n}\times W_n)$ and $\dfrac{1}{\sqrt{n}}$ tends to ~0~. **So $W_n$ tends to ~0~.**

4.
   a. **Base case.** For ~n=1~, the formulas give $\dfrac{\pi}{2}\times\dfrac{1}{2}=\dfrac{\pi}{4}=W_2$ and $\dfrac{2}{3}=W_3$: they are true.

      **Inductive step.** We assume that both formulas are true for an integer $n\geqslant1$. Question 2) a), applied to $2n$ then to $2n+1$, gives:

      $$\begin{align*} W_{2n+2} &= \dfrac{2n+1}{2n+2}W_{2n} \\ W_{2n+3} &= \dfrac{2n+2}{2n+3}W_{2n+1} \end{align*}$$

      In the first formula, we add the factor $2n+1$ to the numerator and $2n+2$ to the denominator. In the second one, we add $2n+2$ to the numerator and $2n+3$ to the denominator. These are the formulas for $n+1$.

      **Conclusion.** Both formulas are true for every $n\geqslant1$.
   b. We divide the second formula by the first:

      $$\begin{align*} \dfrac{W_{2n+1}}{W_{2n}} &= \dfrac{2}{\pi}\times\dfrac{2\times4\times\ldots\times2n}{1\times3\times\ldots\times(2n-1)} \\ &\times\dfrac{2\times4\times\ldots\times2n}{3\times5\times\ldots\times(2n+1)} \end{align*}$$

      We group the factors of the same rank: $\dfrac{2\times2}{1\times3}$, then $\dfrac{4\times4}{3\times5}$, and so on. We obtain $\dfrac{2}{\pi}P_n$. **So $P_n=\dfrac{\pi}{2}\times\dfrac{W_{2n+1}}{W_{2n}}$.**

      By question 3) b), applied to $2n$, this quotient tends to ~1~. **The sequence $(P_n)$ tends to $\dfrac{\pi}{2}$**: this is the Wallis product.

5.
   a. The factor of rank ~k~ is $\dfrac{2k\times2k}{(2k-1)(2k+1)}=\dfrac{4k^2}{4k^2-1}$:

      ```python
      def wallis(n):
          P = 1
          for k in range(1, n + 1):
              P = P * 4*k**2 / (4*k**2 - 1)
          return 2 * P
      ```

      **We obtain about ~3.0677~, then ~3.1338~, then ~3.1408~.**
   b. By question 4) b), $\dfrac{2P_n}{\pi}=\dfrac{W_{2n+1}}{W_{2n}}$. Question 3) b), applied to $2n$, gives:

      $$1-\dfrac{1}{2n+2}\leqslant\dfrac{2P_n}{\pi}\leqslant1$$

      We multiply by $\pi$, which is strictly positive: $\pi-\dfrac{\pi}{2n+2}\leqslant2P_n\leqslant\pi$. **So $0\leqslant\pi-2P_n\leqslant\dfrac{\pi}{2n+2}$.**

      **The method is beautiful, but slow.** With $1\,000$ factors, only two decimal places are correct. The error is divided by about ~10~ when ~n~ is multiplied by ~10~: ten times as many calculations are needed to gain one decimal place.

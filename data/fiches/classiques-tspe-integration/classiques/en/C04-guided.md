In the 17th century, John Wallis writes $\pi$ as the limit of a product of very simple fractions. Here we recover his result with a sequence of integrals. For every natural number ~n~, we define:

$$W_n=\displaystyle\int_0^{\pi/2}\sin^n x\,\mathrm{d}x$$

We agree that $\sin^0x=1$ for every ~x~.

1. First properties.
   a. Calculate $W_0$ and $W_1$.
   b. Show that the sequence $(W_n)$ is decreasing.
   c. Show that $\sin x\geqslant\dfrac{1}{2}$ for every ~x~ in $\left[\dfrac{\pi}{6}\,;\dfrac{\pi}{2}\right]$. Deduce that $W_n>0$ for every ~n~.
2. A recurrence relation.
   a. Using integration by parts, with $u(x)=\sin^{n+1}x$ and $v'(x)=\sin x$, show that, for every natural number ~n~:

      $$W_{n+2}=\dfrac{n+1}{n+2}W_n$$

   b. Calculate $W_2$, $W_3$, $W_4$ and $W_5$. What is the mean value of the function $\sin^2$ on $\left[0\,;\dfrac{\pi}{2}\right]$?
3. The behaviour of $W_n$ when ~n~ is large.
   a. Show that, for every natural number ~n~, $(n+1)\times W_n\times W_{n+1}=\dfrac{\pi}{2}$.
   b. Show that $\dfrac{n+1}{n+2}\leqslant\dfrac{W_{n+1}}{W_n}\leqslant1$. Deduce the limit of $\dfrac{W_{n+1}}{W_n}$.
   c. Deduce that $n\times W_n^2$ tends to $\dfrac{\pi}{2}$. Give the limits of $\sqrt{n}\times W_n$ and of $W_n$.
4. The Wallis product. For every integer $n\geqslant1$, we define:

   $$P_n=\dfrac{2\times2}{1\times3}\times\dfrac{4\times4}{3\times5}\times\ldots\times\dfrac{2n\times2n}{(2n-1)(2n+1)}$$

   a. Prove by induction that, for every $n\geqslant1$:

      $$\begin{align*} W_{2n} &= \dfrac{\pi}{2}\times\dfrac{1\times3\times\ldots\times(2n-1)}{2\times4\times\ldots\times2n} \\ W_{2n+1} &= \dfrac{2\times4\times\ldots\times2n}{3\times5\times\ldots\times(2n+1)} \end{align*}$$

   b. Deduce that $P_n=\dfrac{\pi}{2}\times\dfrac{W_{2n+1}}{W_{2n}}$, then the limit of $P_n$.
5. An approximation of $\pi$.
   a. Complete the following function, which returns $2P_n$. Run it for ~n=10~, ~n=100~ and $n=1\,000$.

      ```python
      def wallis(n):
          P = 1
          for k in range(1, n + 1):
              P = P * .........
          return 2 * P
      ```

   b. Show that $0\leqslant\pi-2P_n\leqslant\dfrac{\pi}{2n+2}$. Is this a good method for calculating $\pi$?

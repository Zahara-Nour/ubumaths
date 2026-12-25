In the 17th century, John Wallis writes $\pi$ as the limit of a product of very simple fractions. Here we recover his result with a sequence of integrals. For every natural number ~n~, we define:

$$W_n=\displaystyle\int_0^{\pi/2}\sin^n x\,\mathrm{d}x$$

We agree that $\sin^0x=1$ for every ~x~.

1. Prove that, for every natural number ~n~, $W_{n+2}=\dfrac{n+1}{n+2}W_n$. You may write $\sin^{n+2}x=\sin^{n+1}x\times\sin x$ and integrate by parts.
2. Show that the sequence $(W_n)$ is decreasing and that all its terms are strictly positive. Deduce the limit of $\dfrac{W_{n+1}}{W_n}$.
3. For every integer $n\geqslant1$, we define:

   $$P_n=\dfrac{2\times2}{1\times3}\times\dfrac{4\times4}{3\times5}\times\ldots\times\dfrac{2n\times2n}{(2n-1)(2n+1)}$$

   a. Prove that $P_n=\dfrac{\pi}{2}\times\dfrac{W_{2n+1}}{W_{2n}}$. Deduce the limit of $P_n$.
   b. The number $2P_n$ is an approximation of $\pi$. Find an integer ~n~ for which the error is certain to be less than ~0.001~. Is the method fast?

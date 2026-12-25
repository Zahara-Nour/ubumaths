The idea is to bring out a difference of two squares, which can be factorised, where we could only see a sum.

1.
   a. We find ~5~, ~20~, ~85~, ~260~ and ~629~. Only ~5~ is prime: ~20~ and ~260~ are even, ~85=5*17~ and ~629=17*37~.
   b. We expand: ~(n^2+2)^2=n^4+4n^2+4~. There is an extra ~4n^2~, we subtract it:

      $$\begin{align*} n^4+4 &= (n^2+2)^2-4n^2 \\ &= (n^2+2)^2-(2n)^2 \\ &= (n^2-2n+2)(n^2+2n+2) \end{align*}$$

   c. We notice that ~n^2-2n+2=(n-1)^2+1~ and ~n^2+2n+2=(n+1)^2+1~.

      If $n\geqslant2$, then $(n-1)^2+1\geqslant2$ and $(n+1)^2+1\geqslant2$. The number ~n^4+4~ is the product of two integers greater than ~1~: it is not prime.

      If ~n=1~, we get ~5~, which is prime. So the only integer that works is ~n=1~.

2. We expand: ~(a^2+2b^2)^2=a^4+4a^2b^2+4b^4~. There is an extra ~4a^2b^2~, that is ~(2ab)^2~:

   $$\begin{align*} a^4+4b^4 &= (a^2+2b^2)^2-(2ab)^2 \\ &= (a^2-2ab+2b^2) \\ &\ \ \ \times(a^2+2ab+2b^2) \end{align*}$$

   Since ~64=4*2^4~, we take ~a=n~ and ~b=2~:

   $$n^4+64=(n^2-4n+8)(n^2+4n+8)$$

3.
   a. We have $4^7=4\times4^6$, and $4^6=(2^2)^6=2^{12}=(2^3)^4=8^4$. So $4^7=4\times8^4$. We use question 2) with ~a=7~ and ~b=8~. The factors are ~49-112+128=65~ and ~49+112+128=289~. So $7^4+4^7=65\times289$ is not prime.
   b. **Even case.** If ~n~ is even, $n^4$ and $4^n$ are even. Their sum is even and greater than ~2~: it is not a prime number.

      **Odd case.** We write ~n=2p+1~, with $p\geqslant1$ since $n\geqslant2$. Then $4^n=4\times4^{2p}=4\times(2^p)^4$, because $4^{2p}=2^{4p}$. We use question 2) with ~a=n~ and $b=2^p$: the number is the product of two integers.

      The smaller factor is ~a^2-2ab+2b^2=(a-b)^2+b^2~. It is greater than or equal to ~b^2~. Since $b\geqslant2$, it is greater than ~1~. The other factor is even larger. So the number $n^4+4^n$ is never prime.

4.
   a. We write the two fractions over a common denominator. By question 1), the product of the denominators is ~n^4+4~:

      $$\begin{align*} &\dfrac{1}{(n-1)^2+1}-\dfrac{1}{(n+1)^2+1} \\ &= \dfrac{(n+1)^2+1-(n-1)^2-1}{n^4+4} \\ &= \dfrac{4n}{n^4+4} \end{align*}$$

      Indeed, ~(n+1)^2-(n-1)^2=4n~.

   b. The three fractions are the values of $\dfrac{4n}{n^4+4}$ for ~n=1~, ~n=2~ and ~n=3~. So the sum is:

      $$\begin{align*} &\left(1-\dfrac{1}{5}\right)+\left(\dfrac{1}{2}-\dfrac{1}{10}\right) \\ &\ \ \ +\left(\dfrac{1}{5}-\dfrac{1}{17}\right) \\ &= 1+\dfrac{1}{2}-\dfrac{1}{10}-\dfrac{1}{17} \\ &= \dfrac{170+85-17-10}{170} \\ &= \dfrac{228}{170} \\ &= \dfrac{114}{85} \end{align*}$$

      **Direct calculation.** We simplify $\dfrac{8}{20}=\dfrac{2}{5}$, then we write everything over ~85~:

      $$\begin{align*} \dfrac{4}{5}+\dfrac{2}{5}+\dfrac{12}{85} &= \dfrac{102}{85}+\dfrac{12}{85} \\ &= \dfrac{114}{85} \end{align*}$$

      Both calculations give $\dfrac{114}{85}$.

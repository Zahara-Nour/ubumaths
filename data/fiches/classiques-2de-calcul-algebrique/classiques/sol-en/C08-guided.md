The idea is to bring out a difference of two squares, which can be factorised, where we could only see a sum.

1.
   a. We calculate:

      | $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
      | --- | --- | --- | --- | --- | --- |
      | $n^4+4$ | $5$ | $20$ | $85$ | $260$ | $629$ |

      ~5~ is prime. ~20~ and ~260~ are even and greater than ~2~, so they are not prime. ~85=5*17~ and ~629=17*37~ are not prime either. Only ~5~ is prime.

   b. We conjecture that ~n^4+4~ is never prime when $n\geqslant2$.

2.
   a. We expand: ~(n^2+2)^2=n^4+4n^2+4~. There is an extra ~4n^2~. We subtract it:

      $$\begin{align*} n^4+4 &= n^4+4n^2+4-4n^2 \\ &= (n^2+2)^2-(2n)^2 \end{align*}$$

   b. This is a difference of two squares, of the form $x^2-y^2=(x-y)(x+y)$:

      $$n^4+4=(n^2-2n+2)(n^2+2n+2)$$

   c. For ~n=3~, the factors are ~9-6+2=5~ and ~9+6+2=17~. We find ~5*17=85~ again.

3.
   a. We expand: ~(n+1)^2+1=n^2+2n+1+1=n^2+2n+2~. In the same way, ~(n-1)^2+1=n^2-2n+1+1=n^2-2n+2~.
   b. Since $n\geqslant2$, we have $n-1\geqslant1$, so $(n-1)^2+1\geqslant2$. In the same way, $(n+1)^2+1\geqslant2$. So the number ~n^4+4~ is the product of two integers greater than ~1~. **It is not prime.**

      For ~n=1~, the first factor is ~1~: we get ~5=1*5~, and the argument no longer works.

   c. $10\,004=10^4+4$. For ~n=10~, the factors are ~100+20+2=122~ and ~100-20+2=82~. So $10\,004=122\times82$.

4.
   a. We expand the right-hand side:

      $$\begin{align*} &(a^2+2b^2)^2-(2ab)^2 \\ &= a^4+4a^2b^2+4b^4-4a^2b^2 \\ &= a^4+4b^4 \end{align*}$$

   b. This is a difference of two squares again:

      $$\begin{align*} a^4+4b^4 &= (a^2-2ab+2b^2) \\ &\ \ \ \times(a^2+2ab+2b^2) \end{align*}$$

   c. We write ~64=4*16=4*2^4~. With ~a=n~ and ~b=2~:

      $$n^4+64=(n^2-4n+8)(n^2+4n+8)$$

5.
   a. We have ~4^7=4*4^6~, and $4^6=(2^2)^6=2^{12}=(2^3)^4=8^4$. So ~4^7=4*8^4~.

      We use question 4) with ~a=7~ and ~b=8~.

      - First factor: ~49-112+128=65~.
      - Second factor: ~49+112+128=289~.

      So $7^4+4^7=65\times289=18\,785$, which is not prime.

   b. Since ~545=4*136+1~, we have $4^{545}=4\times4^{4\times136}=4\times(4^{136})^4$. We use question 4) with ~a=545~ and $b=4^{136}$. The number is the product of two integers.

      The smaller factor is ~a^2-2ab+2b^2=(a-b)^2+b^2~. It is greater than or equal to ~b^2~, so it is greater than ~1~. The other factor, ~a^2+2ab+2b^2~, is even larger. **So the number is not prime.** A pocket calculator cannot even display it.

   c. There are two cases.

      - If ~n~ is even, $n^4$ and $4^n$ are even. Their sum is even and greater than ~2~: it is not a prime number.
      - If ~n~ is odd, we write ~n=2p+1~. Since $n\geqslant2$, we have $p\geqslant1$. Also, $4^n=4\times4^{2p}=4\times(2^p)^4$, because $4^{2p}=2^{4p}$. We use question 4) with ~a=n~ and $b=2^p$. As in question 5) b), both factors are greater than or equal to ~b^2~, and $b\geqslant2$: they are greater than ~1~. The number is not prime.

      In both cases, $n^4+4^n$ is not prime.

6.
   a. We expand: ~(n^2+1)^2-n^2=n^4+2n^2+1-n^2=n^4+n^2+1~. This is a difference of two squares, so:

      $$n^4+n^2+1=(n^2-n+1)(n^2+n+1)$$

   b. $10\,101=10^4+10^2+1$. For ~n=10~, the factors are ~100-10+1=91~ and ~100+10+1=111~. So $10\,101=91\times111$.

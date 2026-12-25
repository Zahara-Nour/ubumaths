The idea: for a fraction, the denominators decrease, so the process stops. For $\sqrt{2}$, the same number keeps coming back: the process never stops.

1.
   a. We apply the process:

      $$\begin{align*} \dfrac{43}{19} &= 2+\dfrac{5}{19} \\ \dfrac{19}{5} &= 3+\dfrac{4}{5} \\ \dfrac{5}{4} &= 1+\dfrac{1}{4} \\ 4 &= 4+0 \end{align*}$$

      The continued fraction of $\dfrac{43}{19}$ is **$(2\,;3\,;1\,;4)$**. Written level by level:

      $$\begin{align*} \dfrac{43}{19} &= 2+\dfrac{1}{u} \\ u &= 3+\dfrac{1}{v} \\ v &= 1+\dfrac{1}{4} \end{align*}$$

   b. We begin at the end: $2+\dfrac{1}{2}=\dfrac{5}{2}$, and finally $1+\dfrac{2}{5}=\dfrac{7}{5}$. The number is **$\dfrac{7}{5}$**.

   c. We divide ~a=bn+r~ by ~b~:

      $$\dfrac{a}{b}=n+\dfrac{r}{b}$$

      Since ~0<=r<b~, we have $0\leqslant\dfrac{r}{b}<1$. So ~n~ is the integer part of $\dfrac{a}{b}$, and the remainder of the process is **$\dfrac{r}{b}$**.

      If this remainder is not zero, we start again with its reciprocal $\dfrac{b}{r}$. The new denominator is ~r~, and **~r<b~**: it is strictly smaller than the previous one.

   d. As long as the process continues, we obtain a new fraction of strictly positive integers. By question c), its denominator is strictly smaller than the previous one.

      Now, starting from ~b~, we cannot find more than ~b~ strictly positive integers that get smaller and smaller: at worst, they are ~b~, ~b-1~, and so on down to ~1~. **So the process always stops**, after at most ~b~ steps.

2.
   a. We have ~1<2<4~, so $\sqrt{1}<\sqrt{2}<\sqrt{4}$, that is, $1<\sqrt{2}<2$. The integer part of $\sqrt{2}$ is **~1~** and its remainder is **$\sqrt{2}-1$**. This remainder is not zero, because $\sqrt{2}>1$.

   b. Using the identity ~(x-y)(x+y)=x^2-y^2~:

      $$(\sqrt{2}-1)(\sqrt{2}+1)=2-1=1$$

      So the reciprocal of $\sqrt{2}-1$ is **$1+\sqrt{2}$**.

   c. Since $1<\sqrt{2}<2$, we have $2<1+\sqrt{2}<3$. The integer part of $1+\sqrt{2}$ is **~2~**, and its remainder is $1+\sqrt{2}-2$, that is, **$\sqrt{2}-1$**.

      This is the same remainder as in question a). Its reciprocal is again $1+\sqrt{2}$, which gives the integer part ~2~ and the remainder $\sqrt{2}-1$ again, and so on. The number $1+\sqrt{2}$ keeps coming back and the remainder is never zero: **the process never stops**.

      The continued fraction of $\sqrt{2}$ is **$(1\,;2\,;2\,;2\,;\ldots)$**, with endless ~2~s.

   d. We use proof by contradiction. If $\sqrt{2}$ were rational, since it is strictly positive, we could write it as $\dfrac{a}{b}$, with ~a~ and ~b~ strictly positive integers. By question 1) d), the process applied to this number would stop.

      But, by question c), the process applied to $\sqrt{2}$ never stops. This is a contradiction, because the integer parts and the remainders depend only on the number, not on the way it is written. So **$\sqrt{2}$ is irrational**.

3.
   a. We keep $(1\,;2)$, then $(1\,;2\,;2)$. The second fraction is $1+\dfrac{1}{2}=$ **$\dfrac{3}{2}$**. The third one was worked out in question 1) b): it is **$\dfrac{7}{5}$**.

   b. For $\dfrac{1}{1}$, the next one is $1+\dfrac{1}{2}$, and ~2=1+1~: this is true. The other fractions $\dfrac{p}{q}$ in the list have the form $(1\,;2\,;2\,;\ldots\,;2)$. If we add ~1~ to such a fraction, only the first integer changes: we obtain $(2\,;2\,;2\,;\ldots\,;2)$.

      Taking the reciprocal of this number, then adding ~1~, amounts to placing a ~1~ in front: we obtain $(1\,;2\,;2\,;2\,;\ldots\,;2)$. There is one more ~2~ than in the fraction we started from: this is indeed the next one.

   c. We have $1+\dfrac{p}{q}=\dfrac{p+q}{q}$, whose reciprocal is $\dfrac{q}{p+q}$. So the next fraction is:

      $$1+\dfrac{q}{p+q}=\dfrac{p+q+q}{p+q}=\dfrac{p+2q}{p+q}$$

      Starting from $\dfrac{1}{1}$, we obtain:

      $$\dfrac{1}{1}\,;\ \dfrac{3}{2}\,;\ \dfrac{7}{5}\,;\ \dfrac{17}{12}\,;\ \dfrac{41}{29}\,;\ \dfrac{99}{70}$$

      For example, after $\dfrac{41}{29}$: ~41+2*29=99~ and ~41+29=70~.

4.
   a. We work out:

      $$\begin{align*} 1^2-2\times1^2 &= -1 \\ 3^2-2\times2^2 &= 9-8=1 \\ 7^2-2\times5^2 &= 49-50=-1 \\ 17^2-2\times12^2 &= 289-288=1 \end{align*}$$

      We find **~-1~ and ~1~** alternately.

   b. We expand ~(p+2q)^2~ and ~2(p+q)^2~:

      $$\begin{align*} (p+2q)^2 &= p^2+4pq+4q^2 \\ 2(p+q)^2 &= 2p^2+4pq+2q^2 \end{align*}$$

      Subtracting, we obtain ~-p^2+2q^2~, that is, **~-(p^2-2q^2)~**: this is the opposite of ~p^2-2q^2~.

   c. When we go from one fraction to the next, the number ~p^2-2q^2~ is replaced with its opposite. It is ~-1~ for the first fraction, so ~1~ for the second, ~-1~ for the third, and so on: throughout the list, it is **alternately ~-1~ and ~1~**.

      If it is ~-1~, then ~p^2<2q^2~, so $\left(\dfrac{p}{q}\right)^2<2$. Since $\dfrac{p}{q}$ is positive, $\dfrac{p}{q}<\sqrt{2}$. If it is ~1~, we obtain $\dfrac{p}{q}>\sqrt{2}$ in the same way.

      **The first fraction is too small, the second too large, the third too small, and so on.**

5.
   a. Using the identity ~(x-y)(x+y)=x^2-y^2~:

      $$\begin{align*} \left(\dfrac{p}{q}-\sqrt{2}\right)\left(\dfrac{p}{q}+\sqrt{2}\right) &= \dfrac{p^2}{q^2}-2 \\ &= \dfrac{p^2-2q^2}{q^2} \end{align*}$$

   b. The first fraction is ~1~. All the others have the form $1+\dfrac{q}{p+q}$, so they are greater than ~1~. Hence $\dfrac{p}{q}\geqslant1$. Since $\sqrt{2}>1$, we do have $\dfrac{p}{q}+\sqrt{2}>2$.

      By question 4) c), ~p^2-2q^2~ is ~1~ or ~-1~. Let ~s~ be the sum $\dfrac{p}{q}+\sqrt{2}$. We divide the equality in question a) by ~s~. So the distance between $\dfrac{p}{q}$ and $\sqrt{2}$ is:

      $$\left|\dfrac{p}{q}-\sqrt{2}\right|=\dfrac{1}{q^2 s}$$

      Since ~s>2~, the denominator is strictly greater than ~2q^2~. So **the error is strictly less than $\dfrac{1}{2q^2}$**.

   c. For $\dfrac{99}{70}$, we have ~2*70^2=9800~: the error is **less than $\dfrac{1}{9800}$**, that is, about ~0.0001~. With a calculator:

      $$\dfrac{99}{70}-\sqrt{2}\approx0.00007$$

      $$\sqrt{2}-\dfrac{141}{100}\approx0.0042$$

      The error of $\dfrac{99}{70}$ is **about ~58~ times smaller**, and yet its denominator is smaller.

   d. We divide the numerator and the denominator by ~3~:

      $$\dfrac{297}{210}=\dfrac{3\times99}{3\times70}=\dfrac{99}{70}$$

      This fraction is in its lowest terms, because ~70=2*5*7~ and ~99~ is not divisible by ~2~, ~5~ or ~7~. **It is the sixth fraction in the list**: the length of a sheet of A4 paper divided by its width is very close to $\sqrt{2}$.

6.
   a. We continue as long as $\dfrac{1}{2q^2}$ is greater than or equal to the limit, and we use the rule from question 3) c).

      ```python
      def approximate(limit):
          p = 1
          q = 1
          while 1/(2*q**2) >= limit:
              new_p = p + 2*q
              new_q = p + q
              p = new_p
              q = new_q
          return p, q
      ```

      Both new values are worked out before `p` and `q` are changed: otherwise, `q` would be worked out with the new value of `p`.

   b. The program returns `(1393, 985)`. The fraction is **$\dfrac{1393}{985}$**, and its error is less than $10^{-6}$.

   c. The previous fraction is $\dfrac{577}{408}$: indeed ~577+2*408=1393~ and ~577+408=985~. With a calculator:

      $$\dfrac{577}{408}-\sqrt{2}\approx2.1\times10^{-6}$$

      **No**, its error is greater than $10^{-6}$: this fraction is not accurate enough.

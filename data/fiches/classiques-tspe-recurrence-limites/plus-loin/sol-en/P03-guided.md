The rule is very simple. Yet, depending on the value of ~r~, the sequence settles down, alternates between several values or becomes impossible to predict.

1.
   a. For every real number ~x~:

      $$\begin{align*} \left(x-\dfrac{1}{2}\right)^2 &= x^2-x+\dfrac{1}{4} \\ &= \dfrac{1}{4}-x(1-x) \end{align*}$$

      A square is positive or zero, so $\dfrac{1}{4}-x(1-x)\geqslant0$, that is, **$x(1-x)\leqslant\dfrac{1}{4}$**.

   b. For every natural number ~n~, let ~P(n)~ be the statement "$0\leqslant u_n\leqslant1$".

      **Base case.** ~u_0~ is chosen in $[0\,;1]$: ~P(0)~ is true.

      **Inductive step.** Let ~n~ be a natural number such that ~P(n)~ is true. Then $u_n\geqslant0$ and $1-u_n\geqslant0$, so $u_n(1-u_n)\geqslant0$. By question 1) a):

      $$0\leqslant u_n(1-u_n)\leqslant\dfrac{1}{4}$$

      We multiply by ~r~, which is positive or zero:

      $$0\leqslant u_{n+1}\leqslant\dfrac{r}{4}$$

      Since $r\leqslant4$, we have $\dfrac{r}{4}\leqslant1$, so $0\leqslant u_{n+1}\leqslant1$: ~P(n+1)~ is true.

      **Conclusion.** The statement is true for ~n=0~ and passes from each integer to the next: **$0\leqslant u_n\leqslant1$ for every natural number ~n~**.

   c. For every natural number ~n~, let ~Q(n)~ be the statement "$u_n\leqslant r^n\times u_0$".

      **Base case.** ~r^0*u_0=u_0~: ~Q(0)~ is true.

      **Inductive step.** Let ~n~ be a natural number such that ~Q(n)~ is true. By question 1) b), $1-u_n\leqslant1$ and $r\,u_n\geqslant0$. So $r\,u_n(1-u_n)\leqslant r\,u_n$, that is, $u_{n+1}\leqslant r\,u_n$. We multiply ~Q(n)~ by ~r>=0~:

      $$\begin{align*} u_{n+1} &\leqslant r\,u_n \\ u_{n+1} &\leqslant r\times r^n\times u_0 \\ u_{n+1} &\leqslant r^{n+1}\times u_0 \end{align*}$$

      ~Q(n+1)~ is true.

      **Conclusion.** The statement is true for ~n=0~ and passes from each integer to the next: it is true for every natural number ~n~.

      So $0\leqslant u_n\leqslant r^n\times u_0$. Since $0\leqslant r<1$, $\lim\limits_{n \to +\infty} r^n=0$. By the squeeze theorem, **the sequence ~(u_n)~ has limit ~0~**: fertility is too low and the species dies out.

   d. The number ~c~ is a fixed point if and only if:

      $$\begin{align*} rc(1-c) &= c \\ rc-rc^2-c &= 0 \\ c(r-1-rc) &= 0 \end{align*}$$

      A product is zero if and only if one of its factors is zero: ~c=0~ or ~rc=r-1~. Since ~r>0~, the second equation gives $c=\dfrac{r-1}{r}=1-\dfrac{1}{r}$. The fixed points are **~0~ and $1-\dfrac{1}{r}$**. The second one makes sense for the population only if ~r>=1~; otherwise, it is negative.

2. We apply the recurrence relation:

   ```python
   def logistique(r, u, n):
       termes = [u]
       for k in range(n):
           u = r * u * (1 - u)
           termes.append(u)
       return termes
   ```

   - For ~r=2.5~, all the terms displayed are very close to ~0.6~. This is the fixed point $1-\dfrac{1}{2.5}=0.6$: the population seems to settle down.
   - For ~r=3.2~, **two values** alternate, about ~0.7995~ and ~0.5130~.
   - For ~r=3.5~, **four values** keep coming back in the same order, about ~0.3828~, ~0.8269~, ~0.5009~ and ~0.8750~.
   - For ~r=3.9~, we see **no regularity**.

   These are observations on a few terms, not proofs.

3.
   a. In the sum, the square roots cancel out:

      $$\alpha+\beta=\dfrac{8.4}{6.4}=\dfrac{84}{64}=\dfrac{21}{16}$$

      In the numerator of the product, we recognise ~(a-b)(a+b)=a^2-b^2~:

      $$\begin{align*} \alpha\times\beta &= \dfrac{4.2^2-0.84}{6.4^2} \\ &= \dfrac{17.64-0.84}{40.96} \\ &= \dfrac{16.8}{40.96} \\ &= \dfrac{1680}{4096}=\dfrac{105}{256} \end{align*}$$

   b. By question 3) a), $\alpha$ is a solution of the equation $x^2-\dfrac{21}{16}x+\dfrac{105}{256}=0$. Replacing ~x~ by $\alpha$, then isolating $\alpha^2$:

      $$\alpha^2=\dfrac{21}{16}\alpha-\dfrac{105}{256}$$

   c. We use this equality to replace $\alpha^2$:

      $$\begin{align*} \alpha(1-\alpha) &= \alpha-\alpha^2 \\ &= \alpha-\dfrac{21}{16}\alpha+\dfrac{105}{256} \\ &= -\dfrac{5}{16}\alpha+\dfrac{105}{256} \end{align*}$$

      We multiply by $3.2=\dfrac{16}{5}$:

      $$\begin{align*} 3.2\alpha(1-\alpha) &= -\alpha+\dfrac{16}{5}\times\dfrac{105}{256} \\ &= -\alpha+\dfrac{21}{16} \end{align*}$$

      Now $\alpha+\beta=\dfrac{21}{16}$, so **$3.2\alpha(1-\alpha)=\beta$**.

      If $u_0=\alpha$, then $u_1=\beta$, then $u_2=\alpha$, then $u_3=\beta$, and so on: since each term depends only on the previous one, **the even-index terms are all equal to $\alpha$ and the odd-index terms are all equal to $\beta$**. We have $\alpha\approx0.5130$ and $\beta\approx0.7995$: these are the values observed in question 2).

4.
   a. On the one hand, $\sin\left(2\times\dfrac{\pi}{6}\right)=\sin\left(\dfrac{\pi}{3}\right)=\dfrac{\sqrt{3}}{2}$. On the other hand:

      $$\begin{align*} 2\sin\left(\dfrac{\pi}{6}\right)\cos\left(\dfrac{\pi}{6}\right) &= 2\times\dfrac{1}{2}\times\dfrac{\sqrt{3}}{2} \\ &= \dfrac{\sqrt{3}}{2} \end{align*}$$

      The two results are equal.

   b. We know that $\cos^2(x)+\sin^2(x)=1$, so $1-\sin^2(x)=\cos^2(x)$. Hence:

      $$\begin{align*} & 4\sin^2(x)\left(1-\sin^2(x)\right) \\ &= 4\sin^2(x)\cos^2(x) \\ &= \left(2\sin(x)\cos(x)\right)^2 \\ &= \sin^2(2x) \end{align*}$$

   c. For every natural number ~n~, let ~R(n)~ be the statement "$u_n=\sin^2(2^nt)$".

      **Base case.** Since ~2^0=1~, ~R(0)~ says that $u_0=\sin^2(t)$: it is true by hypothesis.

      **Inductive step.** Let ~n~ be a natural number such that ~R(n)~ is true. We apply question 4) b) with $x=2^nt$:

      $$\begin{align*} u_{n+1} &= 4u_n(1-u_n) \\ &= 4\sin^2(2^nt)\left(1-\sin^2(2^nt)\right) \\ &= \sin^2(2\times2^nt) \\ &= \sin^2(2^{n+1}t) \end{align*}$$

      ~R(n+1)~ is true.

      **Conclusion.** The statement is true for ~n=0~ and passes from each integer to the next: **$u_n=\sin^2(2^nt)$ for every natural number ~n~**.

   d. For a given ~n~, we take the sine of $2^nt$ and of $2^n(t+h)$. The difference between these two numbers is **$2^n\times h$**: it doubles at each step.

      For $h=10^{-6}$, we look for ~n~ such that $2^n>10^6$. Now $2^{19}=524\,288$ and $2^{20}=1\,048\,576$: the difference exceeds ~1~ **from ~n=20~ onwards**.

      For $h=10^{-9}$, we look for ~n~ such that $2^n>10^9$. Now $2^{29}=536\,870\,912$ and $2^{30}=1\,073\,741\,824$: the difference exceeds ~1~ **from ~n=30~ onwards**.

5. We apply the same rule to `b` as to `a`:

   ```python
   def premier_ecart(h):
       a = 0.3
       b = 0.3 + h
       n = 0
       while abs(a - b) <= 0.1:
           a = 4 * a * (1 - a)
           b = 4 * b * (1 - b)
           n = n + 1
       return n
   ```

   We obtain **~18~** for $h=10^{-6}$, **~28~** for $h=10^{-9}$ and **~37~** for $h=10^{-12}$.

   Measuring ~u_0~ a thousand times more accurately gains only **about ten steps**. This is consistent with question 4) d): a difference that doubles at each step is multiplied by $2^{10}=1\,024$, or about a thousand, in ten steps.

6.
   a. Expanding, $4x(1-x)=4x-4x^2$: the two expressions give the same number for every real number ~x~. With exact calculation, `a` and `b` would therefore stay equal.

      On an ordinary machine, `deux_ecritures()` returns about `(52, 0.1202, 0.0035)`: for ~n=52~, the two results no longer have anything in common. The two calculations do not round at the same moment, which creates a difference of about $10^{-16}$ in the very first terms. This difference then grows, as in question 5). Neither of the two values is right: a calculation carried out with many more digits gives $u_{52}\approx0.2887$.

   b. **No**, not for ~r=4~. The model fixes each term without any randomness, but we would need to know ~u_0~ with an accuracy that is impossible to reach. The smallest measuring or rounding error grows until it makes the prediction completely wrong. This extreme sensitivity to the starting conditions is called **chaos**: a simple rule, with nothing random, and yet unpredictable in the long run.

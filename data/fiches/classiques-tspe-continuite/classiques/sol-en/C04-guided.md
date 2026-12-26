A polynomial of odd degree tends to $-\infty$ on one side and to $+\infty$ on the other: it takes negative values and positive values. Since it is continuous, it is zero somewhere in between.

1.
   a. For $x\neq0$:

      $$P(x)=x^3\left(1+\dfrac{a}{x}+\dfrac{b}{x^2}+\dfrac{c}{x^3}\right)$$

      When ~x~ tends to $+\infty$ or to $-\infty$, the three quotients tend to ~0~, so the bracket tends to ~1~. Now ~x^3~ tends to $+\infty$ at $+\infty$ and to $-\infty$ at $-\infty$. Taking the product:

      $$\begin{align*} \lim\limits_{x \to +\infty} P(x) &= +\infty \\ \lim\limits_{x \to -\infty} P(x) &= -\infty \end{align*}$$

   b. We apply the definition to the real number ~0~: ~P(x)~ exceeds ~0~ as soon as ~x~ is large enough. So there is a real number ~v>0~ such that ~P(v)>0~. Similarly, since ~P(x)~ tends to $-\infty$ at $-\infty$, there is a real number ~u<0~ such that ~P(u)<0~. **So ~u<0<v~ and $P(u)<0<P(v)$.**
   c. The function ~P~ is continuous on $[u\,;v]$, because it is a polynomial, and ~0~ lies between ~P(u)~ and ~P(v)~. By the intermediate value theorem, there is a real number in $[u\,;v]$ at which ~P~ is zero. **~P~ has at least one root.**

2.
   a. The coefficient of ~x^n~ is not zero, since ~P~ has degree ~n~. We divide ~P(x)~ by this coefficient: we obtain a polynomial of the same degree, which is zero for the same values of ~x~. **It has the same roots as ~P~, and its coefficient of ~x^n~ is ~1~.**
   b. For $x\neq0$:

      $$P(x)=x^n\left(1+\dfrac{a_{n-1}}{x}+\cdots+\dfrac{a_0}{x^n}\right)$$

      When ~x~ tends to $+\infty$ or to $-\infty$, the bracket tends to ~1~, so ~P(x)~ has the same limit as ~x^n~. Since ~n~ is odd, ~x^n~ tends to $+\infty$ at $+\infty$ and to $-\infty$ at $-\infty$. So ~P(x)~ does too.

      We reason as in question 1): there is ~u<0~ such that ~P(u)<0~ and ~v>0~ such that ~P(v)>0~. The function ~P~ is continuous on $[u\,;v]$, because it is a polynomial, and ~0~ lies between ~P(u)~ and ~P(v)~. By the intermediate value theorem, there is a real number in $[u\,;v]$ at which ~P~ is zero. **~P~ has at least one root.**

   c. We use the fact that ~n~ is odd for the limit at $-\infty$: an odd power of a negative number is negative, so ~x^n~ tends to $-\infty$. If ~n~ were even, ~x^n~ would tend to $+\infty$ on both sides, and we could no longer be sure that ~P~ takes negative values.

3.
   a. The polynomial ~x^2+1~ is suitable: for every real number ~x~, $x^2+1\geqslant1$, so **it has no real root**.
   b. As in question 2) b), ~P(x)~ has the same limit as ~x^n~ at $+\infty$ and at $-\infty$. Since ~n~ is even, these two limits are equal to $+\infty$. So there is a real number ~u<0~ such that ~P(u)>0~ and a real number ~v>0~ such that ~P(v)>0~.

      The function ~P~ is continuous on $[u\,;0]$ and on $[0\,;v]$, because it is a polynomial.

      On $[u\,;0]$: ~P(u)>0~ and ~P(0)<0~, so ~0~ is an intermediate value. By the intermediate value theorem, ~P~ has a root in this interval.

      On $[0\,;v]$: ~P(0)<0~ and ~P(v)>0~. Similarly, ~P~ has a root in this interval.

      Since $P(0)\neq0$, neither of these roots is ~0~. **~P~ has at least two roots, one strictly negative and one strictly positive.**

4.
   a. We calculate:

      $$\begin{align*} P(-1) &= -1-3+1=-3 \\ P(0) &= 1 \\ P(1) &= 1-3+1=-1 \\ P(2) &= 32-12+1=21 \end{align*}$$

      The function ~P~ is continuous on $\mathbb{R}$ and changes sign between ~-1~ and ~0~, between ~0~ and ~1~, then between ~1~ and ~2~. By the intermediate value theorem, applied on each of these three intervals, it is zero somewhere in $]-1\,;0[$, in $]0\,;1[$ and in $]1\,;2[$. These intervals have no point in common: **~P~ has at least three roots**.

   b. For every real number ~x~:

      $$P'(x)=5x^4-6x=x(5x^3-6)$$

      The function $x\mapsto5x^3$ is continuous and strictly increasing on $\mathbb{R}$. It is equal to ~5~ for ~x=1~ and to ~40~ for ~x=2~, and ~6~ lies between ~5~ and ~40~. By the intermediate value theorem, in the strictly monotonic case, the equation $5x^3=6$ has a unique solution $\beta$ in $[1\,;2]$. Since the function is strictly increasing on $\mathbb{R}$, there is no other solution elsewhere. **So $\beta$ is the only real solution, and $1<\beta<2$.**

   c. The sign of $P'(x)$ is that of the product $x(5x^3-6)$. The factor $5x^3-6$ is negative before $\beta$ and positive after it.

      ```variation
      variable: x
      domain: -inf, 0, \beta, +inf

      sign: x
        -inf,0: -
        0: z
        0,\beta: +
        \beta,+inf: +

      sign: 5x^3-6
        -inf,0: -
        0,\beta: -
        \beta: z
        \beta,+inf: +

      sign: P'(x)
        -inf,0: +
        0: z
        0,\beta: -
        \beta: z
        \beta,+inf: +

      variation: P(x)
        -inf: -inf, bottom
        0: 1, top
        \beta: P(\beta), bottom
        +inf: +inf, top
      ```

      The function ~P~ is strictly decreasing on $[0\,;\beta]$ and $0<1<\beta$, so $P(\beta)<P(1)=-1$. So $P(\beta)<0$.

      The function ~P~ is continuous. We apply the intermediate value theorem, in the strictly monotonic case, on three intervals.

      On $]-\infty\,;0]$, ~P~ is strictly increasing. Its limit at $-\infty$ is $-\infty$ and ~P(0)=1~: it is zero exactly once.

      On $[0\,;\beta]$, ~P~ is strictly decreasing, from ~1~ to $P(\beta)<0$: it is zero exactly once.

      On $[\beta\,;+\infty[$, ~P~ is strictly increasing. $P(\beta)<0$ and its limit at $+\infty$ is $+\infty$: it is zero exactly once.

      None of these roots is ~0~ or $\beta$, so they are distinct. **~P~ has exactly three roots.**

5.
   a. By the fact recalled above, and since ~|x|=M~:

      $$\begin{align*} |ax^2+bx+c| &\leqslant |ax^2|+|bx|+|c| \\ &\leqslant |a|M^2+|b|M+|c| \end{align*}$$

      Since $M\geqslant1$, we have $M\leqslant M^2$ and $1\leqslant M^2$. So:

      $$\begin{align*} |ax^2+bx+c| &\leqslant |a|M^2+|b|M^2+|c|M^2 \\ &\leqslant (|a|+|b|+|c|)M^2 \end{align*}$$

      Now ~|a|+|b|+|c|=M-1~, hence **$|ax^2+bx+c|\leqslant(M-1)M^2$**.

   b. We have $(M-1)M^2=M^3-M^2$, which is strictly less than ~M^3~. So, if ~|x|=M~, the number ~ax^2+bx+c~ lies strictly between ~-M^3~ and ~M^3~.

      For ~x=M~, ~P(M)=M^3+aM^2+bM+c~ and ~aM^2+bM+c>-M^3~, so **~P(M)>0~**.

      For ~x=-M~, ~P(-M)=-M^3+aM^2-bM+c~ and ~aM^2-bM+c<M^3~, so **~P(-M)<0~**.

      The function ~P~ is continuous on $[-M\,;M]$. By the intermediate value theorem, **we are sure to find a root in $[-M\,;M]$**.

   c. The coefficients of ~x^5-3x^2+1~, apart from that of ~x^5~, are ~0~, ~0~, ~-3~, ~0~ and ~1~. So **~M=1+3+1=5~**. We check:

      $$\begin{align*} P(-5) &= -3125-75+1=-3199 \\ P(5) &= 3125-75+1=3051 \end{align*}$$

      We do have ~P(-5)<0~ and ~P(5)>0~.

6.
   a. The number `m` is the midpoint of the interval. If the product `p(u) * p(m)` is negative or zero, ~P~ changes sign or is zero between `u` and `m`: there is a root in the left half, and we keep it. Otherwise, ~P~ has the same sign at `u` and at `m`, so the change of sign happens in the right half, and we keep that one.

      The function ~P~ is continuous, so, by the intermediate value theorem, the interval we keep always contains a root. **The function returns the two endpoints of an interval that contains a root of ~P~ and whose width is less than or equal to `e`.**

   b. The starting interval has width ~10~. After ~k~ steps, the width is $\dfrac{10}{2^k}$. The program stops as soon as $\dfrac{10}{2^k}\leqslant0.001$, that is, $2^k\geqslant10000$. Now $2^{13}=8192$ and $2^{14}=16384$. **The interval is cut in half ~14~ times.**
   c. The program returns `(-0.5615234375, -0.5609130859375)`. **We obtain the negative root.** At the first step, the midpoint of $[-5\,;5]$ is ~0~. Since ~P(-5)<0~ and ~P(0)=1>0~, the program keeps $[-5\,;0]$ and drops $[0\,;5]$, which contains the other two roots. Bisection gives only one root at a time.
   d. The other two roots are in $]0\,;1[$ and in $]1\,;2[$, and ~P~ changes sign on each of these intervals. The call `dichotomie(0, 1, 0.001)` returns `(0.5986328125, 0.599609375)`. The call `dichotomie(1, 2, 0.001)` returns `(1.34765625, 1.3486328125)`.

      **The three roots are approximately ~-0.561~, ~0.599~ and ~1.348~.**

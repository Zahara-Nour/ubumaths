A polynomial of odd degree tends to $-\infty$ on one side and to $+\infty$ on the other: it takes negative values and positive values. Since it is continuous, it is zero somewhere in between.

1. Let ~n~ be an odd integer and ~P~ a polynomial of degree ~n~. The coefficient of ~x^n~ is not zero, since ~P~ has degree ~n~. We divide ~P(x)~ by this coefficient: we obtain a polynomial of the same degree, which is zero for the same values of ~x~. **It has the same roots as ~P~, and its coefficient of ~x^n~ is ~1~.**

   So we assume that:

   $$P(x)=x^n+a_{n-1}x^{n-1}+\cdots+a_1x+a_0$$

   For $x\neq0$:

   $$P(x)=x^n\left(1+\dfrac{a_{n-1}}{x}+\cdots+\dfrac{a_0}{x^n}\right)$$

   When ~x~ tends to $+\infty$ or to $-\infty$, the bracket tends to ~1~, so ~P(x)~ has the same limit as ~x^n~. Since ~n~ is odd, ~x^n~ tends to $+\infty$ at $+\infty$ and to $-\infty$ at $-\infty$. So ~P(x)~ does too.

   In particular, ~P(x)~ is strictly positive as soon as ~x~ is large enough: there is a real number ~v>0~ such that ~P(v)>0~. Similarly, there is a real number ~u<0~ such that ~P(u)<0~. The function ~P~ is continuous on $[u\,;v]$, because it is a polynomial, and ~0~ lies between ~P(u)~ and ~P(v)~. By the intermediate value theorem, there is a real number in $[u\,;v]$ at which ~P~ is zero.

   **So every polynomial of odd degree has at least one real root.**

   **Where is the word “odd” used?** We use the fact that ~n~ is odd for the limit at $-\infty$: an odd power of a negative number is negative, so ~x^n~ tends to $-\infty$. If ~n~ were even, ~x^n~ would tend to $+\infty$ on both sides, and we could no longer be sure that ~P~ takes negative values.

2. **Yes**, a polynomial of even degree can have no real root. The polynomial ~x^2+1~ is suitable: for every real number ~x~, $x^2+1\geqslant1$, so **it has no real root**.

   Now let ~P~ be a polynomial of even degree ~n~, in which the coefficient of ~x^n~ is ~1~, such that ~P(0)<0~. As in question 1), ~P(x)~ has the same limit as ~x^n~ at $+\infty$ and at $-\infty$. Since ~n~ is even, these two limits are equal to $+\infty$. So there is a real number ~u<0~ such that ~P(u)>0~ and a real number ~v>0~ such that ~P(v)>0~.

   The function ~P~ is continuous on $[u\,;0]$ and on $[0\,;v]$, because it is a polynomial.

   - On $[u\,;0]$: ~P(u)>0~ and ~P(0)<0~, so ~0~ is an intermediate value. By the intermediate value theorem, ~P~ has a root in this interval.
   - On $[0\,;v]$: ~P(0)<0~ and ~P(v)>0~. Similarly, ~P~ has a root in this interval.

   Since $P(0)\neq0$, neither of these roots is ~0~. **~P~ has at least two roots, one strictly negative and one strictly positive.**

3. We calculate:

   $$\begin{align*} P(-1) &= -1-3+1=-3 \\ P(0) &= 1 \\ P(1) &= 1-3+1=-1 \\ P(2) &= 32-12+1=21 \end{align*}$$

   **The variations.** For every real number ~x~:

   $$P'(x)=5x^4-6x=x(5x^3-6)$$

   The function $x\mapsto5x^3$ is continuous and strictly increasing on $\mathbb{R}$. It is equal to ~5~ for ~x=1~ and to ~40~ for ~x=2~, and ~6~ lies between ~5~ and ~40~. By the intermediate value theorem, in the strictly monotonic case, the equation $5x^3=6$ has a unique solution $\beta$ in $[1\,;2]$. Since the function is strictly increasing on $\mathbb{R}$, there is no other solution elsewhere. **So $\beta$ is the only real solution, and $1<\beta<2$.**

   The sign of $P'(x)$ is that of the product $x(5x^3-6)$. The factor $5x^3-6$ is negative before $\beta$ and positive after it.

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

   - On $]-\infty\,;0]$, ~P~ is strictly increasing. Its limit at $-\infty$ is $-\infty$ and ~P(0)=1~: it is zero exactly once.
   - On $[0\,;\beta]$, ~P~ is strictly decreasing, from ~1~ to $P(\beta)<0$: it is zero exactly once.
   - On $[\beta\,;+\infty[$, ~P~ is strictly increasing. $P(\beta)<0$ and its limit at $+\infty$ is $+\infty$: it is zero exactly once.

   None of these roots is ~0~ or $\beta$, so they are distinct. **~P~ has exactly three roots.**

4.
   a. Let ~x~ be a real number such that ~|x|=M~. We have $M\geqslant1$, so, for every integer ~k~ between ~0~ and ~n-1~, $|x|^k=M^k\leqslant M^{n-1}$. By the fact recalled above:

      $$\begin{align*} |P(x)-x^n| &\leqslant |a_{n-1}|M^{n-1}+\cdots+|a_0| \\ &\leqslant \left(|a_{n-1}|+\cdots+|a_0|\right)M^{n-1} \\ &\leqslant (M-1)M^{n-1} \end{align*}$$

      Now $(M-1)M^{n-1}=M^n-M^{n-1}$, which is strictly less than $M^n$. So $P(x)-x^n$ lies strictly between $-M^n$ and $M^n$.

      - For ~x=M~: $P(M)-M^n>-M^n$, so **~P(M)>0~**.
      - For ~x=-M~: since ~n~ is odd, $(-M)^n=-M^n$. So $P(-M)+M^n<M^n$, hence **~P(-M)<0~**.

   b. For ~P(x)=x^5-3x^2+1~, we have ~M=1+3+1=5~: we start from the interval $[-5\,;5]$. We check that ~P(-5)=-3199~ and that ~P(5)=3051~.

      ```python
      def p(x):
          return x**5 - 3*x**2 + 1

      def dichotomie(u, v, e):
          while v - u > e:
              m = (u+v) / 2
              if p(u) * p(m) <= 0:
                  v = m
              else:
                  u = m
          return u, v
      ```

      The number `m` is the midpoint of the interval. If the product `p(u) * p(m)` is negative or zero, ~P~ changes sign or is zero between `u` and `m`: there is a root in the left half, and we keep it. Otherwise, ~P~ has the same sign at `u` and at `m`, so the change of sign happens in the right half, and we keep that one. The function ~P~ is continuous, so, by the intermediate value theorem, the interval we keep always contains a root. **The function returns the two endpoints of an interval that contains a root of ~P~ and whose width is less than or equal to `e`.**

      We run `dichotomie(-5, 5, 0.001)`. The program returns `(-0.5615234375, -0.5609130859375)`. **We obtain the negative root.** At the first step, the midpoint of $[-5\,;5]$ is ~0~. Since ~P(-5)<0~ and ~P(0)=1>0~, the program keeps $[-5\,;0]$ and drops $[0\,;5]$, which contains the other two roots. Bisection gives only one root at a time.

      By the values calculated in question 3), ~P(0)>0~, ~P(1)<0~ and ~P(2)>0~. The other two roots are in $]0\,;1[$ and in $]1\,;2[$, and ~P~ changes sign on each of these intervals. The call `dichotomie(0, 1, 0.001)` returns `(0.5986328125, 0.599609375)`. The call `dichotomie(1, 2, 0.001)` returns `(1.34765625, 1.3486328125)`.

      **The three roots are approximately ~-0.561~, ~0.599~ and ~1.348~.**

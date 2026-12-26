A square and twice a square can end in the same digit only if this digit is ~0~: this is what makes the equality $\sqrt{2}=\dfrac{p}{q}$ impossible.

1. The units digit of ~n^2~ depends only on that of ~n~. We try the ten possible digits. The columns $n$, $n^2$ and $2n^2$ give the units digits of these numbers:

   | $n$ | square of the digit | $n^2$ | $2n^2$ |
   | :---: | :---: | :---: | :---: |
   | $0$ | $0$ | $0$ | $0$ |
   | $1$ or $9$ | $1$ or $81$ | $1$ | $2$ |
   | $2$ or $8$ | $4$ or $64$ | $4$ | $8$ |
   | $3$ or $7$ | $9$ or $49$ | $9$ | $8$ |
   | $4$ or $6$ | $16$ or $36$ | $6$ | $2$ |
   | $5$ | $25$ | $5$ | $0$ |

   The square of a natural number ends in **~0~, ~1~, ~4~, ~5~, ~6~ or ~9~**. Twice a square ends in **~0~, ~2~ or ~8~**.

2. We square the equality $\sqrt{2}=\dfrac{p}{q}$: we obtain $2=\dfrac{p^2}{q^2}$, so ~p^2=2q^2~. This number is both a square and twice a square. According to question 1), its units digit is ~0~: this is the only digit which is in both lists.

   We then read in the table that ~p~ ends in ~0~, and that ~q~ ends in ~0~ or ~5~. So ~p~ and ~q~ are both multiples of ~5~: the numerator and the denominator of $\dfrac{p}{q}$ can both be divided by ~5~. But this fraction is in its lowest terms: this is a contradiction. The initial assumption is false: **$\sqrt{2}$ is irrational**.

3.
   a. We use a proof by contradiction: suppose that $b\neq0$. Then $b\sqrt{2}=-a$, so $\sqrt{2}=-\dfrac{a}{b}$. This number is the quotient of two rational numbers, so it is rational. But $\sqrt{2}$ is irrational: this is a contradiction. So **~b=0~**. The equality becomes ~a+0=0~, so **~a=0~**.
   b. We collect everything on the left-hand side:

      $$\begin{align*} a+b\sqrt{2} &= 5-3\sqrt{2} \\ (a-5)+(b+3)\sqrt{2} &= 0 \end{align*}$$

      The numbers ~a-5~ and ~b+3~ are rational. According to question 3) a), ~a-5=0~ and ~b+3=0~, that is, ~a=5~ and ~b=-3~. Conversely, these two numbers are suitable. **The only solution is ~a=5~ and ~b=-3~.**

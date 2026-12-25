We write that the debt is zero after the last instalment. We prove that the equation obtained has at most one solution, then we approximate it by bisection: the same program works for all loans.

1. Each month, the debt is multiplied by ~1+t=q~, then it decreases by ~m~. So:

   $$\begin{align*} D_1 &= Mq-m \\ D_2 &= q(Mq-m)-m \\ &= Mq^2-mq-m \\ D_3 &= q(Mq^2-mq-m)-m \\ &= Mq^3-mq^2-mq-m \end{align*}$$

   The calculations go on in the same way until:

   $$D_n=Mq^n-m(q^{n-1}+\ldots+q+1)$$

   The number ~t~ is the monthly rate if and only if $D_n=0$, that is:

   $$Mq^n=m(q^{n-1}+\ldots+q+1)$$

   Since $q\neq0$, dividing by $q^n$ gives an equivalent equality. Now $\dfrac{q^{n-1}}{q^n}=\dfrac{1}{q}=v$, $\dfrac{q^{n-2}}{q^n}=v^2$, and so on until $\dfrac{1}{q^n}=v^n$. So:

   $$M=m(v+v^2+\ldots+v^n)$$

   We divide by ~m~, which is not zero: **~t~ is the monthly rate if and only if $v+v^2+\ldots+v^n=\dfrac{M}{m}$**.

2. For every ~v~ in $[0\,;1]$, let $S(v)=v+v^2+\ldots+v^n$. The function ~S~ is a polynomial, so it is differentiable on $[0\,;1]$, and:

   $$S'(v)=1+2v+\ldots+nv^{n-1}$$

   All the terms are positive or zero and the first one is ~1~, so $S'(v)>0$. The function ~S~ is continuous, because it is differentiable, and strictly increasing on $[0\,;1]$. Moreover, ~S(0)=0~ and ~S(1)=n~.

   - **If ~nm>M~**, then $0<\dfrac{M}{m}<n$: the number $\dfrac{M}{m}$ lies strictly between ~S(0)~ and ~S(1)~. By the intermediate value theorem, in the strictly monotonic case, the equation has **a unique solution in $]0\,;1[$**.
   - **If $nm\leqslant M$**, then $\dfrac{M}{m}\geqslant n$. For every ~v~ in $]0\,;1[$, we have $S(v)<S(1)=n$, so $S(v)<\dfrac{M}{m}$: the equation has **no solution in $]0\,;1[$**.

   **So the equation has a solution in $]0\,;1[$ if and only if ~nm>M~, and this solution is then unique.**

   A number ~v~ in $]0\,;1[$ corresponds to a strictly positive rate $t=\dfrac{1}{v}-1$. The number ~nm~ is the total of the payments. **The loan has a strictly positive rate exactly when more is paid back than the sum borrowed.**

3. We look for ~v~ by bisection in $[0\,;1]$. The variable `c` is the midpoint of the interval. If $S(c)<\dfrac{M}{m}$, the solution is to the right of `c`, because ~S~ is strictly increasing. Then we calculate $t=\dfrac{1}{v}-1$.

   In ~12~ months, a debt on which nothing is paid is multiplied ~12~ times by ~q~, so $T=q^{12}-1=(1+t)^{12}-1$.

   ```python
   def S(v, n):
       somme = 0
       for k in range(1, n+1):
           somme = somme + v**k
       return somme

   def taux(M, n, m):
       a = 0
       b = 1
       while b - a > 10**(-9):
           c = (a + b) / 2
           if S(c, n) < M/m:
               a = c
           else:
               b = c
       t = 1/b - 1
       return t, (1+t)**12 - 1

   print(taux(1200, 6, 220))
   print(taux(1200, 12, 110))
   print(taux(1200, 24, 55))
   ```

   In all three cases, €~1320~ is paid back, so ~nm>M~ and the rate exists. We obtain:

   | Instalments | $6$ | $12$ | $24$ |
   | --- | --- | --- | --- |
   | Monthly rate | $2.79\,\%$ | $1.50\,\%$ | $0.78\,\%$ |
   | Annual rate | $39.2\,\%$ | $19.5\,\%$ | $9.7\,\%$ |

   **Paying “~10~% extra” corresponds to very different annual rates: the shorter the loan, the higher the rate.** The extra sum paid is the same, but the money is available for less time.

4. The purchase costs €~400~ and €~108~ is paid straight away. So the sum borrowed is ~400-108=292~ euros, paid back in ~3~ instalments of €~100~. The instruction `taux(292, 3, 100)` gives $t\approx0.01364$ and $T\approx0.17649$.

   **The annual rate of this loan is about ~17.6~%**, although the fee is only ~2~% of the price.

   **So the percentage of the fee does not allow us to compare two loans.** With a ~2~% fee, the payment in four parts has a higher annual rate than the loan with ~24~ instalments, which nevertheless costs “~10~% extra”. We must compare the annual rates, which take the duration and the repayments into account.

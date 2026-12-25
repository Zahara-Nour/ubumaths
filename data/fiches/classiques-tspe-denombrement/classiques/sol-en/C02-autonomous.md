We count the derangements step by step, then we compare their proportion with a fixed number: $\dfrac{1}{\mathrm{e}}$.

1.
   a. A single guest necessarily takes back their own hat: **$D(1)=0$**. Two guests must swap their hats: **$D(2)=1$**. For ~n=3~, we write in order the hats of guests ~1~, ~2~ and ~3~. The derangements are 231 and 312: **$D(3)=2$**.
   b. Let $n\geqslant3$. Guest ~n~ takes a hat ~k~ other than their own: there are ~n-1~ choices for ~k~. We fix ~k~.

      **First case: guest ~k~ takes hat ~n~.** The ~n-2~ other guests share their ~n-2~ hats, and none of them may have their own: there are $D(n-2)$ derangements.

      **Second case: guest ~k~ does not take hat ~n~.** We set aside guest ~n~ and hat ~k~. There remain ~n-1~ guests and ~n-1~ hats. Each guest has exactly one forbidden hat: their own for the guests other than ~k~, and hat ~n~ for guest ~k~. If we change the number ~n~ of this hat into ~k~, we get exactly a derangement of ~n-1~ guests, and each one is obtained only once: there are $D(n-1)$ of them.

      The two cases are disjoint, so there are $D(n-1)+D(n-2)$ derangements for each ~k~ (addition principle). This number does not depend on ~k~. By the multiplication principle:

      $$D(n)=(n-1)\left(D(n-1)+D(n-2)\right)$$

   c. We apply the relation step by step:

      | $n$ | $D(n)$ |
      | --- | --- |
      | $4$ | $3\times(2+1)=9$ |
      | $5$ | $4\times(9+2)=44$ |
      | $6$ | $5\times(44+9)=265$ |
      | $7$ | $6\times(265+44)=1\,854$ |
      | $8$ | $7\times(1\,854+265)=14\,833$ |
      | $9$ | $8\times(14\,833+1\,854)=133\,496$ |
      | $10$ | $9\times(133\,496+14\,833)=1\,334\,961$ |

      **We find $D(10)=1\,334\,961$.** There are $10!=3\,628\,800$ equally likely permutations, so:

      $$p(10)=\dfrac{1\,334\,961}{3\,628\,800}\approx0.3679$$

2. We use a proof by induction.

   **Base case.** For ~n=2~: $2D(1)+(-1)^2=1=D(2)$. The equality is true.

   **Inductive step.** Let $n\geqslant2$ be an integer such that $D(n)=nD(n-1)+(-1)^n$. Then $nD(n-1)=D(n)-(-1)^n$. We apply the relation of question 1) b) at rank ~n+1~:

   $$\begin{align*} D(n+1) &= n\left(D(n)+D(n-1)\right) \\ &= nD(n)+D(n)-(-1)^n \\ &= (n+1)D(n)+(-1)^{n+1} \end{align*}$$

   The equality is true at rank ~n+1~.

   **Conclusion.** By induction, **the equality is true for every integer $n\geqslant2$**.

   The $n!$ distributions are equally likely, so $p(n)=\dfrac{D(n)}{n!}$. We divide the equality by $n!=n\times(n-1)!$:

   $$p(n)=p(n-1)+\dfrac{(-1)^n}{n!}$$

3.
   a. For $n\geqslant1$, we integrate by parts: we differentiate $x\mapsto x^n$ and as an antiderivative of $x\mapsto\mathrm{e}^x$ we take the function itself. These functions are differentiable, with continuous derivatives, on $[0\,;1]$:

      $$\begin{align*} I(n) &= \left[x^n\mathrm{e}^x\right]_0^1-\int_0^1 nx^{n-1}\mathrm{e}^x\,\mathrm{d}x \\ &= \mathrm{e}-nI(n-1) \end{align*}$$

      We prove the formula by induction.

      **Base case.** We have $I(0)=\mathrm{e}-1$, so $I(1)=\mathrm{e}-(\mathrm{e}-1)=1$. For ~n=1~, the right-hand side equals $\dfrac{1}{\mathrm{e}}-\dfrac{1}{\mathrm{e}}=0=p(1)$. The formula is true.

      **Inductive step.** Let $n\geqslant1$ be an integer for which the formula is true. We have $I(n+1)=\mathrm{e}-(n+1)I(n)$, so $I(n)=\dfrac{\mathrm{e}-I(n+1)}{n+1}$. We substitute:

      $$p(n)=\dfrac{1}{\mathrm{e}}+\dfrac{(-1)^n}{(n+1)!}+\dfrac{(-1)^{n+1}I(n+1)}{\mathrm{e}\times(n+1)!}$$

      Now $p(n+1)=p(n)+\dfrac{(-1)^{n+1}}{(n+1)!}$ from question 2). The second term cancels out:

      $$p(n+1)=\dfrac{1}{\mathrm{e}}+\dfrac{(-1)^{n+1}I(n+1)}{\mathrm{e}\times(n+1)!}$$

      The formula is true at rank ~n+1~.

      **Conclusion.** By induction, **the formula is true for every integer $n\geqslant1$**.
   b. For every ~x~ in $[0\,;1]$, $0\leqslant x^n\mathrm{e}^x\leqslant\mathrm{e}x^n$. Integration preserves the order, so $0\leqslant I(n)\leqslant\dfrac{\mathrm{e}}{n+1}$. We deduce:

      $$\left|p(n)-\dfrac{1}{\mathrm{e}}\right|=\dfrac{I(n)}{\mathrm{e}\times n!}\leqslant\dfrac{1}{(n+1)!}$$

      This upper bound tends to ~0~. By the squeeze theorem, **$p(n)$ tends to $\dfrac{1}{\mathrm{e}}\approx0.3679$**.

      From ~10~ guests on, the difference is at most $\dfrac{1}{11!}$, which is less than $3\times10^{-8}$. **With ~10~ or $10\,000$ guests, the probability is practically the same.**

4. Let ~X~ be the number of guests who have their own hat. For each guest ~i~, let $X_i$ be the random variable equal to ~1~ if they have their own hat and ~0~ otherwise. Then $X=X_1+X_2+\ldots+X_n$.

   If guest ~i~ has their own hat, the ~n-1~ others share the ~n-1~ remaining hats with no constraint: there are $(n-1)!$ distributions. So:

   $$E(X_i)=P(X_i=1)=\dfrac{(n-1)!}{n!}=\dfrac{1}{n}$$

   By linearity of expectation, $E(X)=n\times\dfrac{1}{n}=1$. **On average, only one guest takes back their own hat, whatever the number of guests.**

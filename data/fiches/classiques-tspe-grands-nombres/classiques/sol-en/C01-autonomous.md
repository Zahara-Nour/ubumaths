We write ~X~ as the sum of the variables $X_i$. The expected value can be calculated term by term; the variance needs more care.

1. If letter number ~i~ is correctly placed, the other ~n-1~ are left to arrange: there are $(n-1)!$ arrangements of this kind, out of $n!$ equally likely arrangements. So:

   $$E(X_i)=P(X_i=1)=\dfrac{(n-1)!}{n!}=\dfrac{1}{n}$$

   Now $X=X_1+X_2+\ldots+X_n$. By linearity of expectation, which needs no independence:

   $$E(X)=n\times\dfrac{1}{n}=1$$

   **On average, only one letter is correctly placed, whether there are ~2~ of them or $1\,000$.**

2. With three letters, there are six equally likely arrangements. Only one places all three letters correctly. Three place exactly one correctly: we choose this letter and swap the other two. The last two place none correctly. It is impossible to place exactly two correctly, because the third would be too.

   | $k$ | $0$ | $1$ | $3$ |
   | --- | --- | --- | --- |
   | $P(X=k)$ | $\dfrac{1}{3}$ | $\dfrac{1}{2}$ | $\dfrac{1}{6}$ |

   We have $E(X)=1$ and $E(X^2)=1\times\dfrac{1}{2}+9\times\dfrac{1}{6}=2$. By the König-Huygens formula, $V(X)=2-1^2=1$.

   On the other hand, $X_i$ only takes the values ~0~ and ~1~, so $X_i^2=X_i$ and:

   $$V(X_i)=\dfrac{1}{3}-\left(\dfrac{1}{3}\right)^2=\dfrac{2}{9}$$

   The sum of the three variances is $\dfrac{2}{3}$, not ~1~. If the variables were independent, the variance of their sum would be the sum of their variances. **So $X_1$, $X_2$ and $X_3$ are not independent.**

3. We cannot add the variances. So we calculate $E(X^2)$. The expansion of $(X_1+X_2+\ldots+X_n)^2$ contains the ~n~ squares $X_i^2$, and the products $X_i\times X_j$ where $i\neq j$: there are ~n~ choices for ~i~, then ~n-1~ choices for ~j~, that is, ~n(n-1)~ products.

   For the squares, $X_i^2=X_i$, so $E(X_i^2)=\dfrac{1}{n}$.

   For $i\neq j$, the product $X_i\times X_j$ is equal to ~1~ if letters ~i~ and ~j~ are both correctly placed, and to ~0~ otherwise. There are then ~n-2~ letters left to arrange:

   $$E(X_i\times X_j)=\dfrac{(n-2)!}{n!}=\dfrac{1}{n(n-1)}$$

   By linearity of expectation:

   $$\begin{align*} E(X^2) &= n\times\dfrac{1}{n}+n(n-1)\times\dfrac{1}{n(n-1)} \\ &= 2 \end{align*}$$

   So $V(X)=E(X^2)-E(X)^2=2-1=1$. **The variance is ~1~ for every $n\geqslant 2$.**

4. ~X~ is positive or zero, so ~X-1~ is greater than or equal to ~-1~. Hence $|X-1|\geqslant 4$ is equivalent to $X-1\geqslant 4$, that is, to $X\geqslant 5$. We apply the Bienaymé-Chebyshev inequality to ~X~, with expected value ~1~ and variance ~1~, and $\delta=4$:

   $$P(X\geqslant 5)=P(|X-1|\geqslant 4)\leqslant\dfrac{1}{4^2}=\dfrac{1}{16}$$

   **The probability that at least five letters are correctly placed is at most $\dfrac{1}{16}=0.0625$.** So even with $1\,000$ letters, it is rare to place five or more of them correctly.

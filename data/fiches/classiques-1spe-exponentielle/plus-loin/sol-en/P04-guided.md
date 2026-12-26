The idea: if $\mathrm{e}$ were a fraction, we could build an integer strictly between ~0~ and ~1~. But there is none.

1.
   a. We add up, then multiply by $4!=24$:

      $$\begin{align*} S_4 &= 1+1+\dfrac{1}{2}+\dfrac{1}{6}+\dfrac{1}{24}=\dfrac{65}{24} \\ 4!\times S_4 &= 24\times\dfrac{65}{24}=65 \end{align*}$$

   b. For example, $\dfrac{6!}{4!}=\dfrac{1\times2\times3\times4\times5\times6}{1\times2\times3\times4}=5\times6=30$.

      Similarly, if ~k<n~, all the factors of ~k!~ cancel with the first factors of ~n!~. The product of the integers from ~k+1~ to ~n~ is left, which is an **integer**. If ~k=n~, the quotient is ~1~. For ~k=0~, it is ~n!~, because $0!=1$.

   c. We multiply each term of $S_n$ by ~n!~ (the first term, ~1~, is also $\dfrac{1}{0!}$):

      $$n!\times S_n=\dfrac{n!}{0!}+\dfrac{n!}{1!}+\dfrac{n!}{2!}+\ldots+\dfrac{n!}{n!}$$

      By b), each term is an integer. A sum of integers is an integer: **$n!\times S_n$ is an integer**.

2.
   a. For ~n=4~, the bounds assumed above are $0<\mathrm{e}-S_4\leqslant\dfrac{3}{5!}$. We multiply by ~24~, which is strictly positive. Since $24\times S_4=65$ and $\dfrac{24\times3}{120}=\dfrac{3}{5}$:

      $$0<24\,\mathrm{e}-65\leqslant\dfrac{3}{5}$$

   b. So $65<24\,\mathrm{e}\leqslant65.6$. There is no integer strictly between ~65~ and ~66~: **$24\,\mathrm{e}$ is not an integer**.

   c. If $\mathrm{e}=\dfrac{p}{6}$ with ~p~ an integer, then $24\,\mathrm{e}=\dfrac{24p}{6}=4p$ would be an integer, which is impossible by b).

      The same calculation works for every denominator ~q~ that divides ~24~, because $\dfrac{24}{q}$ is then an integer: we rule out **~1~, ~2~, ~3~, ~4~, ~6~, ~8~, ~12~ and ~24~**.

3.
   a. We have $n!\times\mathrm{e}=\dfrac{n!}{q}\times p$. Since $1\leqslant q\leqslant n$, the integer ~q~ is one of the factors of the product $n!=1\times2\times\ldots\times n$. So $\dfrac{n!}{q}$ is an integer, and **$n!\times\mathrm{e}$ is an integer**.

   b. We multiply the bounds assumed above by ~n!~, which is strictly positive:

      $$0<n!\times\mathrm{e}-n!\times S_n\leqslant\dfrac{3\times n!}{(n+1)!}$$

      Now $(n+1)!=(n+1)\times n!$, so the right-hand side is equal to $\dfrac{3}{n+1}$. Finally ~n>=3~, so ~n+1>=4~ and:

      $$\dfrac{3}{n+1}\leqslant\dfrac{3}{4}<1$$

   c. The number $n!\times\mathrm{e}$ is an integer by a), and $n!\times S_n$ is an integer by question 1) c). So their difference is an integer. By b), this integer is strictly between ~0~ and ~1~: this is a contradiction, because there is no integer strictly between ~0~ and ~1~.

      So the supposition "$\mathrm{e}$ is rational" is false: **the number $\mathrm{e}$ is irrational**.

4. In each case, we suppose that the number is rational, equal to $\dfrac{p}{q}$, where ~p~ and ~q~ are integers and ~q>=1~.

   **For $1+\mathrm{e}$.** If $1+\mathrm{e}=\dfrac{p}{q}$, then $\mathrm{e}=\dfrac{p}{q}-1=\dfrac{p-q}{q}$ would be rational: contradiction.

   **For $\dfrac{\mathrm{e}}{2}$.** If $\dfrac{\mathrm{e}}{2}=\dfrac{p}{q}$, then $\mathrm{e}=\dfrac{2p}{q}$ would be rational: contradiction.

   **For $\dfrac{1}{\mathrm{e}}$.** If $\dfrac{1}{\mathrm{e}}=\dfrac{p}{q}$, then ~p~ is not zero, and in fact ~p>=1~, because $\dfrac{1}{\mathrm{e}}>0$. We would have $\mathrm{e}=\dfrac{q}{p}$, which is rational: contradiction.

   So **$1+\mathrm{e}$, $\dfrac{\mathrm{e}}{2}$ and $\dfrac{1}{\mathrm{e}}$ are irrational**.

5. We get:

   $$\dfrac{193}{71}\approx2.71831$$

   $$\mathrm{e}\approx2.71828$$

   The difference is about $2.8\times10^{-5}$. With four decimal places, both numbers are displayed as ~2.7183~: such a calculator **cannot** tell them apart. Question 3), on the other hand, answers without any calculation: $\mathrm{e}$ is irrational, so it is not equal to **any fraction**, neither $\dfrac{193}{71}$ nor another one, however close.

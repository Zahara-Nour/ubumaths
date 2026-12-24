How can we work out many decimal places of the number $\mathrm{e}$ using only additions and divisions?

**Factorial.** For an integer ~n>=1~, the number ~n!~ (read "~n~ factorial") is the product of all the integers from ~1~ to ~n~. By convention, $0!=1$. *Example.* $4!=1\times2\times3\times4=24$. To get to the next factorial, we multiply by the next integer: $(n+1)!=(n+1)\times n!$.

For every natural number ~n~ and every real number ~x~, let:

$$\begin{align*} S_n &= 1+\dfrac{1}{1!}+\dfrac{1}{2!}+\ldots+\dfrac{1}{n!} \\ P_n(x) &= 1+x+\dfrac{x^2}{2!}+\ldots+\dfrac{x^n}{n!} \end{align*}$$

Thus $S_0=1$, $P_0(x)=1$, $P_1(x)=1+x$ and $S_n=P_n(1)$.

**Proving step by step.** To prove that a property is true for all natural numbers ~n~, we proceed in two stages: we check that it is true for ~n=0~; then we prove that, if it is true for one integer, it is true for the next integer. It then passes from ~0~ to ~1~, from ~1~ to ~2~, and so on.

*Example.* Let us prove that ~2^n>n~. For ~n=0~: ~2^0=1>0~. If ~2^n>n~ for some ~n~, then ~2^n>=n+1~ because these are integers, so $2^{n+1}=2^n+2^n\geqslant(n+1)+1>n+1$: it is true for the next integer. So ~2^n>n~ for every ~n~.

1. Work out $S_4$ and $S_5$ as fractions. Prove that $P_n'(x)=P_{n-1}(x)$ for every integer ~n>=1~.
2. By studying where $x\mapsto\mathrm{e}^x-P_n(x)$ is increasing or decreasing, prove step by step that $\mathrm{e}^x\geqslant P_n(x)$ for every ~x>=0~ and every natural number ~n~.
3. We assume that $2<\mathrm{e}<3$. Prove, by the same method, that for every ~x~ in $[0\,;1]$ and every natural number ~n~:

   $$\mathrm{e}^x\leqslant P_n(x)+\dfrac{3x^{n+1}}{(n+1)!}$$

4. Deduce that $0<\mathrm{e}-S_n\leqslant\dfrac{3}{(n+1)!}$. For which integer ~n~, as small as possible, do these bounds guarantee that $S_n$ is within ~10^{-6}~ of $\mathrm{e}$? Write a Python function `somme(n)` (*somme* means sum) that returns $S_n$, then compare with the accuracy of $\left(1+\dfrac{1}{n}\right)^n$ for ~n=10^6~.

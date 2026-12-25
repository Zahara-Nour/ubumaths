How can we work out many decimal places of the number $\mathrm{e}$ using only additions and divisions?

**Factorial.** For an integer ~n>=1~, the number ~n!~ (read "~n~ factorial") is the product of all the integers from ~1~ to ~n~. By convention, $0!=1$. *Example.* $4!=1\times2\times3\times4=24$. To get to the next factorial, we multiply by the next integer: $(n+1)!=(n+1)\times n!$.

For every natural number ~n~ and every real number ~x~, let:

$$\begin{align*} S_n &= 1+\dfrac{1}{1!}+\dfrac{1}{2!}+\ldots+\dfrac{1}{n!} \\ P_n(x) &= 1+x+\dfrac{x^2}{2!}+\ldots+\dfrac{x^n}{n!} \end{align*}$$

Thus $S_0=1$, $P_0(x)=1$, $P_1(x)=1+x$ and $S_n=P_n(1)$.

**Proving step by step.** To prove that a property is true for all natural numbers ~n~, we proceed in two stages: we check that it is true for ~n=0~; then we prove that, if it is true for one integer, it is true for the next integer. It then passes from ~0~ to ~1~, from ~1~ to ~2~, and so on.

*Example.* Let us prove that ~2^n>n~. For ~n=0~: ~2^0=1>0~. If ~2^n>n~ for some ~n~, then ~2^n>=n+1~ because these are integers, so $2^{n+1}=2^n+2^n\geqslant(n+1)+1>n+1$: it is true for the next integer. So ~2^n>n~ for every ~n~.

1. First calculations.
   a. Work out ~5!~, then $S_4$ and $S_5$ as fractions in their simplest form.
   b. Write down $P_4(x)$, differentiate it and check that $P_4'(x)=P_3(x)$.
   c. Explain why $\dfrac{n}{n!}=\dfrac{1}{(n-1)!}$ for every integer ~n>=1~. Deduce that $P_n'(x)=P_{n-1}(x)$.
2. A lower bound. We want to prove that, for every ~x>=0~ and every natural number ~n~:

   $$\mathrm{e}^x\geqslant P_n(x)$$

   a. Check the inequality for ~n=0~.
   b. Let ~n>=1~. We suppose that $\mathrm{e}^x\geqslant P_{n-1}(x)$ for every ~x>=0~. Study where $D_n(x)=\mathrm{e}^x-P_n(x)$ is increasing or decreasing on $[0\,;+\infty[$, work out $D_n(0)$ and deduce that $\mathrm{e}^x\geqslant P_n(x)$. Conclude.
3. An upper bound. We assume that $2<\mathrm{e}<3$. We want to prove that, for every ~x~ in $[0\,;1]$ and every natural number ~n~:

   $$\mathrm{e}^x\leqslant P_n(x)+\dfrac{3x^{n+1}}{(n+1)!}$$

   a. What does the inequality say for ~n=0~? Prove it by studying where $g(x)=\mathrm{e}^x-1-3x$ is increasing or decreasing on $[0\,;1]$.
   b. Let $Q_n(x)$ be the right-hand side. Prove that $Q_n'(x)=Q_{n-1}(x)$ for ~n>=1~. Deduce the upper bound, step by step.
4. Decimal places of $\mathrm{e}$.
   a. By taking ~x=1~, prove that, for every natural number ~n~:

      $$0<\mathrm{e}-S_n\leqslant\dfrac{3}{(n+1)!}$$

   b. Find the smallest integer ~n~ for which these bounds guarantee that $S_n$ is within ~10^{-6}~ of $\mathrm{e}$.
   c. The Python function `somme(n)` (*somme* means sum) must return $S_n$. The variable `t` contains the reciprocal of the factorial of `k`. Fill in the dotted gaps, then run `somme(10)`.

      ```python
      def somme(n):
          s = 1
          t = 1
          for k in range(1, n + 1):
              t = ............
              s = ............
          return s
      ```

   d. We can also approximate $\mathrm{e}$ by $\left(1+\dfrac{1}{n}\right)^n$. For ~n=10^6~, work out the difference from $\mathrm{e}$ with a calculator or in Python. Compare the two methods.

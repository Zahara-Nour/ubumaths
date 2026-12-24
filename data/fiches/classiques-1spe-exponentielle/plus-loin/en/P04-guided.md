The calculator displays $\mathrm{e}\approx2.718281828$. Are these the decimal places of a fraction?

**Rational, irrational.** A positive number is **rational** if it can be written $\dfrac{p}{q}$, where ~p~ and ~q~ are integers and ~q>=1~. *Examples.* $0.75=\dfrac{3}{4}$ and $0.333\ldots=\dfrac{1}{3}$ are rational. A number that cannot be written in this form for any choice of ~p~ and ~q~ is **irrational**: this is the case for $\sqrt{2}$.

**Factorial.** For an integer ~n>=1~, the number ~n!~ (read "~n~ factorial") is the product of all the integers from ~1~ to ~n~. By convention, $0!=1$. *Example.* $4!=1\times2\times3\times4=24$.

Let $S_n=1+\dfrac{1}{1!}+\dfrac{1}{2!}+\ldots+\dfrac{1}{n!}$. We **assume** that $S_n$ is very close to $\mathrm{e}$: for every integer ~n>=1~,

$$0<\mathrm{e}-S_n\leqslant\dfrac{3}{(n+1)!}$$

1. A hidden integer.
   a. Work out $S_4$ as a fraction, then check that $4!\times S_4=65$.
   b. Let ~k~ be an integer between ~0~ and ~n~ inclusive. Explain why $\dfrac{n!}{k!}$ is an integer. You may start with $\dfrac{6!}{4!}$.
   c. Deduce that $n!\times S_n$ is an integer for every ~n>=1~.
2. With ~n=4~.
   a. By multiplying the bounds assumed above by ~4!~, prove that:

      $$0<24\,\mathrm{e}-65\leqslant\dfrac{3}{5}$$

   b. Deduce that $24\,\mathrm{e}$ is not an integer.
   c. Explain why $\mathrm{e}$ cannot be a fraction with denominator ~6~. Which other denominators can be ruled out in the same way?
3. All denominators at once.

   **Proof by contradiction.** To prove that a statement is false, we suppose that it is true and draw consequences from it, until we reach a contradiction, that is something impossible. So the initial supposition was false.

   *Example.* Let us prove that there is no integer greater than all the others. Suppose that there is one, called ~N~. Then ~N+1~ is an integer greater than ~N~: this is a contradiction. So no such integer exists.

   We suppose that $\mathrm{e}$ is rational: $\mathrm{e}=\dfrac{p}{q}$, where ~p~ and ~q~ are integers and ~q>=1~. We choose an integer ~n~ such that ~n>=3~ and ~n>=q~.

   a. Explain why $n!\times\mathrm{e}$ is then an integer.
   b. Prove that:

      $$0<n!\times\mathrm{e}-n!\times S_n\leqslant\dfrac{3}{n+1}<1$$

   c. Find the contradiction and conclude.
4. Use proof by contradiction to show that $1+\mathrm{e}$, $\dfrac{\mathrm{e}}{2}$ and $\dfrac{1}{\mathrm{e}}$ are irrational.
5. Compare $\dfrac{193}{71}$ and $\mathrm{e}$ with a calculator. Can a calculator that displays only four decimal places tell us whether these two numbers are equal? And can question 3)?

We add up the reciprocals of the positive integers: ~1~, then $\dfrac{1}{2}$, then $\dfrac{1}{3}$, and so on. The numbers we add get smaller and smaller: does the sum eventually settle down? By comparing it with the logarithm, we will answer this question and meet a number studied by Leonhard Euler in the 18th century.

**Definition.** For every integer $n\geqslant1$, let ~H(n)~ be the sum of the reciprocals of the integers from ~1~ to ~n~:

$$H(n)=1+\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n}$$

For example, $H(1)=1$, $H(2)=1+\dfrac{1}{2}=\dfrac{3}{2}$ and $H(3)=\dfrac{3}{2}+\dfrac{1}{3}=\dfrac{11}{6}$. To go from ~H(n)~ to ~H(n+1)~, we add $\dfrac{1}{n+1}$. These sums form the **harmonic series**.

**Reminders.** A decreasing sequence that is bounded below converges, and all its terms are greater than or equal to its limit. An increasing sequence that is bounded above converges, and all its terms are less than or equal to its limit.

1. **An inequality.** Let ~f~ be the function defined on $]-1\,;+\infty[$ by $f(x)=\ln(1+x)-x$.
   a. Show that, for every ~x>-1~:

      $$f'(x)=\dfrac{-x}{1+x}$$

   b. Study the variations of ~f~ and calculate its maximum. Deduce that, for every ~x>-1~:

      $$\ln(1+x)\leqslant x$$

2. **A double inequality.** Let ~n~ be an integer, $n\geqslant1$.
   a. By choosing $x=\dfrac{1}{n}$ in the inequality of question 1) b), show that $\ln(n+1)-\ln(n)\leqslant\dfrac{1}{n}$.
   b. Now choose $x=-\dfrac{1}{n+1}$. Check that ~x>-1~ and that $1+x=\dfrac{n}{n+1}$. Deduce that:

      $$\dfrac{1}{n+1}\leqslant\ln(n+1)-\ln(n)$$

3. **Two sequences.** For every integer $n\geqslant1$, let:

   $$\begin{align*} u_n &= H(n)-\ln(n) \\ v_n &= H(n)-\ln(n+1) \end{align*}$$

   a. Calculate ~u_1~ and ~v_1~.
   b. Express $u_{n+1}-u_n$ and $v_{n+1}-v_n$ using fractions and logarithms. Using question 2), show that the sequence ~(u_n)~ is decreasing and that the sequence ~(v_n)~ is increasing. For ~(v_n)~, write the inequality of question 2) a) with ~n+1~ in place of ~n~.
   c. Show that $u_n-v_n=\ln\left(1+\dfrac{1}{n}\right)$. Deduce that $v_n\leqslant u_n$, then find the limit of $u_n-v_n$.
   d. Prove that both sequences converge, and that they have the same limit. This common limit is written $\gamma$ ("gamma"): it is **Euler's constant**.
   e. Explain why, for every integer $n\geqslant1$, $v_n\leqslant\gamma\leqslant u_n$.
4. **Does the sum settle down?**
   a. Using ~v_1~, ~u_1~ and the direction of variation of the two sequences, show that, for every integer $n\geqslant1$:

      $$\ln(n+1)\leqslant H(n)\leqslant1+\ln(n)$$

   b. Deduce the limit of ~H(n)~ as ~n~ tends to $+\infty$. Answer the question asked at the beginning.
   c. Show that, for every integer $n\geqslant2$, $1\leqslant\dfrac{H(n)}{\ln(n)}\leqslant1+\dfrac{1}{\ln(n)}$. Deduce the limit of $\dfrac{H(n)}{\ln(n)}$.
5. **An approximate value.** As of December 2026, nobody knows whether $\gamma$ is the quotient of two integers. We do know how to approximate it.
   a. Copy and complete the function `encadrer(n)`, which returns approximate values of ~v_n~ and ~u_n~. In Python, `log` means the natural logarithm.

      ```python
      from math import log

      def encadrer(n):
          H = 0
          for k in range(1, n + 1):
              H = H + ......
          v = H - log(n + 1)
          u = ............
          return v, u
      ```

   b. Run `encadrer(1000)`. Deduce an approximate value of $\gamma$ to within $10^{-3}$.
6. **Going past ~100~.** We want to know how many terms must be added for the sum to reach ~100~.
   a. Using question 4) a), show that, if $H(n)\geqslant100$, then $n\geqslant e^{99}$. Give an approximate value of $e^{99}$ in standard form.
   b. A computer performs one billion additions per second. How many seconds would it need, at least? Compare with the age of the Universe, about $4.4\times10^{17}$ seconds.
   c. Show that the sum nevertheless goes past ~100~: it is enough that $n\geqslant e^{100}-1$.

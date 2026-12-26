Two sequences move towards each other, one going up, the other going down. Must they have a common limit? The answer lets us study sums in which terms are added and subtracted in turn.

**Definition.** Two sequences ~(u_n)~ and ~(v_n)~ are **adjacent** when these three conditions all hold:

- the sequence ~(u_n)~ is increasing;
- the sequence ~(v_n)~ is decreasing;
- $\lim\limits_{n \to +\infty} (v_n-u_n)=0$.

1. **A first example.** For every integer ~n>=1~, let $a_n=1-\dfrac{1}{n}$ and $b_n=1+\dfrac{1}{n^2}$.
   a. Determine whether the sequence ~(a_n)~ is increasing or decreasing, then do the same for the sequence ~(b_n)~.
   b. Prove that the sequences ~(a_n)~ and ~(b_n)~ are adjacent. What is the limit of each one?
2. **The adjacent sequences theorem.** Consider two adjacent sequences ~(u_n)~ and ~(v_n)~, defined from ~n=0~ onwards. We do not know their formulae. Let ~d_n=v_n-u_n~.
   a. Prove that the sequence ~(d_n)~ is decreasing.
   b. Suppose that there is an integer ~p~ such that ~d_p<0~. Compare ~d_n~ and ~d_p~ for ~n>=p~, then take limits to obtain a contradiction. Deduce that $u_n\leqslant v_n$ for every natural number ~n~.
   c. Prove that, for every natural number ~n~:

      $$u_0\leqslant u_n\leqslant v_n\leqslant v_0$$

      Deduce that each of the two sequences converges.
   d. Prove that the two sequences have the same limit. We call it $\ell$.
   e. Fix a natural number ~n~. For every integer ~p>=n~, we have $u_n\leqslant u_p$. Let ~p~ tend to $+\infty$, then argue in the same way with ~(v_n)~, to prove that $u_n\leqslant\ell\leqslant v_n$.

   We have now proved the **adjacent sequences theorem**: two adjacent sequences converge to the same limit $\ell$, and $u_n\leqslant\ell\leqslant v_n$ for every ~n~.
3. **An alternating sum.** Let ~S_0=0~ and, for every integer ~n>=1~:

   $$S_n=1-\dfrac{1}{2}+\dfrac{1}{3}-\ldots+\dfrac{(-1)^{n+1}}{n}$$

   The reciprocals of the odd integers are added, those of the even integers are subtracted.
   a. Work out ~S_1~, ~S_2~, ~S_3~ and ~S_4~ as fractions in their simplest form.
   b. Express ~S_{2n+2}-S_{2n}~ in terms of ~n~. Deduce that the sequence ~(S_{2n})~, made up of the terms with an even index, is increasing.
   c. Prove that the sequence ~(S_{2n+1})~, made up of the terms with an odd index, is decreasing.
   d. Prove that the sequences ~(S_{2n})~ and ~(S_{2n+1})~ are adjacent.
   e. We **assume** that, if the even-index terms and the odd-index terms of a sequence have the same limit, then the whole sequence converges to that limit. What can we deduce about the sequence ~(S_n)~?
4. **An approximate value of the limit.** Let ~s~ be the limit of the sequence ~(S_n)~.
   a. By treating separately the case where ~n~ is even and the case where ~n~ is odd, prove that, for every natural number ~n~:

      $$|S_n-s|\leqslant\dfrac{1}{n+1}$$

   b. Complete the Python function `somme(n)` (*somme* means sum, *signe* means sign), which returns an approximate value of ~S_n~. Work out ~S_{10}~ and ~S_{11}~ and deduce a lower and an upper bound for ~s~.

      ```python
      def somme(n):
          s = 0
          signe = 1
          for k in range(1, n + 1):
              s = s + ............
              signe = -signe
          return s
      ```

   We assume that $s=\ln(2)\approx0.6931$, where $\ln$ is a function studied later in the year.
5. **The general case.** Let ~(w_n)~ be a decreasing sequence with limit ~0~, whose terms are all strictly positive. For every natural number ~n~, let:

   $$T_n=w_0-w_1+w_2-\ldots+(-1)^nw_n$$

   a. Prove that the sequence ~(T_{2n})~ is decreasing and that the sequence ~(T_{2n+1})~ is increasing.
   b. Prove that the sequence ~(T_n)~ converges. Let ~t~ be its limit.
   c. Prove that, for every natural number ~n~:

      $$|T_n-t|\leqslant w_{n+1}$$

6. **A sum for $\pi$.** We choose $w_n=\dfrac{1}{2n+1}$. We assume that the limit is then $t=\dfrac{\pi}{4}$:

   $$1-\dfrac{1}{3}+\dfrac{1}{5}-\dfrac{1}{7}+\ldots$$

   a. Check that the sequence ~(w_n)~ satisfies the conditions of question 5). Then prove that:

      $$|4T_n-\pi|\leqslant\dfrac{4}{2n+3}$$

   b. From which integer ~n~ onwards does this inequality guarantee an approximate value of $\pi$ to within ~0.01~? How many terms does the sum ~T_n~ then contain?
   c. Write a Python function `approche_pi(n)` (*approche* means approximates) which returns an approximate value of ~4T_n~, and check.

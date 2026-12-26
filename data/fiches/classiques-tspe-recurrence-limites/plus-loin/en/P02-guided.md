Day after day, we record a measurement that settles down around some value. Does the average of all the measurements settle down around the same value, in spite of the first few days? The answer is named after Ernesto Cesàro.

Starting from a sequence ~(u_n)~ defined for ~n>=1~, we build the sequence ~(c_n)~ of the **means** of its first terms. For every integer ~n>=1~:

$$c_n=\dfrac{u_1+u_2+\ldots+u_n}{n}$$

1. **Two examples.**
   a. Let $u_n=\dfrac{1}{n}$. Work out ~c_1~, ~c_2~, ~c_3~ and ~c_4~ as fractions in their simplest form.
   b. Let ~u_n=(-1)^n~. Work out ~c_1~, ~c_2~, ~c_3~ and ~c_4~. Then express ~c_n~ according to whether ~n~ is even or odd, and prove that ~(c_n)~ converges to ~0~.
   c. If the sequence of means ~(c_n)~ converges, must the sequence ~(u_n)~ converge?
2. **Two tools.** The proof uses two ideas.

   **First tool: limit ~0~ with an absolute value.** Let $\epsilon$ (the Greek letter "epsilon") be a strictly positive number, as small as we like. Saying that ~u_n~ belongs to the open interval $]-\epsilon\,;\epsilon[$ is the same as saying that $|u_n|<\epsilon$. So ~(u_n)~ has limit ~0~ when, for every number $\epsilon>0$, we have $|u_n|<\epsilon$ from some value of ~n~ onwards.

   **Second tool: the triangle inequality.** For all real numbers ~a~ and ~b~, $|a+b|\leqslant|a|+|b|$. Applying it several times gives the same thing for a sum of ~n~ terms: the absolute value of a sum is less than or equal to the sum of the absolute values.

   $$|x_1+x_2+\ldots+x_n|\leqslant|x_1|+|x_2|+\ldots+|x_n|$$

   a. First tool, for practice: let $u_n=\dfrac{1}{n}$ and $\epsilon=0.01$. From which value of ~n~ onwards do we have $|u_n|<\epsilon$? And $|u_n|<\dfrac{\epsilon}{2}$?
   b. Second tool, for practice: check the triangle inequality with the three numbers ~3~, ~-5~ and ~1~.
3. **The theorem when the limit is ~0~.** Suppose that the sequence ~(u_n)~ has limit ~0~. We want to prove that ~(c_n)~ also has limit ~0~. We choose any number $\epsilon>0$.
   a. Justify that there is an integer ~N>=1~ such that $|u_n|<\dfrac{\epsilon}{2}$ for every integer ~n>N~.
   b. Let $A=|u_1|+|u_2|+\ldots+|u_N|$. For ~n>N~, we split the sum into two blocks: the first ~N~ terms, then the next ~n-N~ terms. Prove that:

      $$|c_n|\leqslant\dfrac{A}{n}+\dfrac{n-N}{n}\times\dfrac{\epsilon}{2}$$

      Deduce that $|c_n|\leqslant\dfrac{A}{n}+\dfrac{\epsilon}{2}$.
   c. The number ~A~ does not depend on ~n~. Deduce that $\dfrac{A}{n}<\dfrac{\epsilon}{2}$ from some value of ~n~ onwards, then conclude.
4. **The general case.** Suppose that the sequence ~(u_n)~ converges to a real number $\ell$. By applying question 3) to the sequence with general term $u_n-\ell$, prove **Cesàro's theorem**: the sequence of means ~(c_n)~ also converges to $\ell$.
5. **A consequence.** Let ~(x_n)~ be a sequence defined from ~n=0~ onwards, such that $\lim\limits_{n \to +\infty} (x_{n+1}-x_n)=\ell$. For every integer ~n>=1~, let ~u_n=x_n-x_{n-1}~.
   a. Simplify the sum $u_1+u_2+\ldots+u_n$.
   b. Deduce that $\lim\limits_{n \to +\infty} \dfrac{x_n}{n}=\ell$.
6. **How fast does a sequence tend to ~0~?** Consider the sequence ~(y_n)~ defined by ~y_0=1~ and, for every natural number ~n~:

   $$y_{n+1}=\dfrac{y_n}{1+y_n+y_n^2}$$

   a. Prove by induction that ~y_n>0~ for every natural number ~n~, then prove that the sequence ~(y_n)~ is decreasing.
   b. Deduce that the sequence ~(y_n)~ converges to a real number ~L~, and prove that ~L=0~. You may write the recurrence relation without a quotient.
   c. Prove that $\dfrac{1}{y_{n+1}}-\dfrac{1}{y_n}=1+y_n$.
   d. By applying question 5) to the sequence with general term $x_n=\dfrac{1}{y_n}$, prove that $\lim\limits_{n \to +\infty} n\times y_n=1$.
   e. Complete the Python function `produit(n)` (*produit* means product), which returns an approximate value of $n\times y_n$. Run it for ~n=10~, ~n=100~ and ~n=1000~, and comment.

      ```python
      def produit(n):
          y = 1
          for k in range(n):
              y = ............
          return n * y
      ```

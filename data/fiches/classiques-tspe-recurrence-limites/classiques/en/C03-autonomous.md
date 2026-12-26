We start with two numbers and replace them, again and again, by their mean and by the square root of their product. Carl Friedrich Gauss studied this process. Let ~a_0=2~, ~b_0=1~ and, for every natural number ~n~:

$$\begin{align*} a_{n+1} &= \dfrac{a_n+b_n}{2} \\ b_{n+1} &= \sqrt{a_n\times b_n} \end{align*}$$

We accept that all these numbers exist and are strictly positive.

1. Prove that, for every natural number ~n~, $a_n\geqslant b_n$. Deduce whether each of the sequences ~(a_n)~ and ~(b_n)~ is increasing or decreasing.
2. Prove that both sequences converge and that they have the same limit. Let $\ell$ be this limit, called the **arithmetic-geometric mean** of ~2~ and ~1~.
3. Prove that, for every natural number ~n~:

   $$a_{n+1}-b_{n+1}\leqslant\dfrac{\left(a_n-b_n\right)^2}{8}$$

4. Find an integer ~n~ for which we can be certain that ~a_n~ is an approximate value of $\ell$ to within $10^{-12}$. Calculate this approximate value with a Python program.

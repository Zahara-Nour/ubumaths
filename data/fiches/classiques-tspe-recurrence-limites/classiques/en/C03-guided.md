We start with two numbers and replace them, again and again, by their mean and by the square root of their product. Carl Friedrich Gauss studied this process. Let ~a_0=2~, ~b_0=1~ and, for every natural number ~n~:

$$\begin{align*} a_{n+1} &= \dfrac{a_n+b_n}{2} \\ b_{n+1} &= \sqrt{a_n\times b_n} \end{align*}$$

1. First terms.
   a. Calculate the exact values of ~a_1~ and ~b_1~, then approximate values of ~a_2~ and ~b_2~ to the nearest $10^{-4}$.
   b. Prove by induction that, for every natural number ~n~, ~a_n~ and ~b_n~ exist and are strictly positive.
2. Comparing the two sequences.
   a. Show that, for every natural number ~n~:

      $$a_{n+1}-b_{n+1}=\dfrac{\left(\sqrt{a_n}-\sqrt{b_n}\right)^2}{2}$$

   b. Deduce that, for every natural number ~n~, $a_n\geqslant b_n$.
   c. Determine whether each of the sequences ~(a_n)~ and ~(b_n)~ is increasing or decreasing.
3. Convergence.
   a. Show that, for every natural number ~n~, $1\leqslant b_n\leqslant a_n\leqslant2$.
   b. Justify that the sequences ~(a_n)~ and ~(b_n)~ converge. Let $\ell$ be the limit of ~(a_n)~ and ~m~ that of ~(b_n)~.
   c. Using the relation that defines ~a_{n+1}~, show that $\ell=m$. This common limit is called the **arithmetic-geometric mean** of ~2~ and ~1~.
4. The speed. For every natural number ~n~, let ~e_n=a_n-b_n~.
   a. Expand $\left(\sqrt{a_n}-\sqrt{b_n}\right)\left(\sqrt{a_n}+\sqrt{b_n}\right)$, then justify that $\sqrt{a_n}+\sqrt{b_n}\geqslant2$.
   b. Deduce that, for every natural number ~n~, $e_{n+1}\leqslant\dfrac{e_n^2}{8}$.
   c. Find upper bounds for ~e_1~, ~e_2~, ~e_3~ and ~e_4~ in turn. Check that $e_4<3\times10^{-14}$.
5. An approximate value.
   a. Justify that, for every natural number ~n~, $b_n\leqslant\ell\leqslant a_n$.
   b. Write a Python program that prints ~a_n~ and ~b_n~ for ~n~ from ~1~ to ~4~. Give an approximate value of $\ell$ to within $10^{-10}$.

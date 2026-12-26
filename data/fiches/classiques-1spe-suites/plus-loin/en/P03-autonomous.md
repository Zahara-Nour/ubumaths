For every integer ~n>=1~, we add up the reciprocals of the first ~n~ positive integers:

$$H_n=1+\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n}$$

The numbers being added become as small as we like. Does that mean that the sum stays below some fixed number?

1. Prove that, for every integer ~n>=1~, ~H_{2n}-H_n>=1/2~.
2. Deduce that ~H_n~ eventually exceeds any number, and find an integer ~n~ for which we can be sure that ~H_n>=10~. You may look at the integers ~n~ that are powers of ~2~.
3. Write a Python function `seuil(A)` (*seuil* means threshold) that returns the smallest integer ~n~ such that ~H_n>A~. State what `seuil(5)` and `seuil(10)` return.
4. Identical books of length ~1~ are stacked at the edge of a table, with only one book per layer. We **assume** that the greatest distance between the edge of the table and the far end of the top book, without the stack of ~n~ books falling, is ~H_n/2~. What is the minimum number of books needed for this distance to exceed the length of one book? And five book lengths?

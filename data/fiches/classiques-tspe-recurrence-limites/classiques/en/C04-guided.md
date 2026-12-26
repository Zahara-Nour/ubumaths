For every integer ~n>=1~, let:

$$S_n=1+\dfrac{1}{2^2}+\dfrac{1}{3^2}+\ldots+\dfrac{1}{n^2}$$

We add smaller and smaller terms. Does the sum eventually exceed any number, or does it get close to a limit?

1. First terms.
   a. Calculate ~S_1~, ~S_2~ and ~S_3~ as fractions.
   b. Determine whether the sequence ~(S_n)~ is increasing or decreasing.
2. Convergence.
   a. Show that, for every integer ~k>=2~, $\dfrac{1}{k(k-1)}=\dfrac{1}{k-1}-\dfrac{1}{k}$. Deduce that $\dfrac{1}{k^2}\leqslant\dfrac{1}{k-1}-\dfrac{1}{k}$.
   b. Prove by induction that, for every integer ~n>=1~, $S_n\leqslant2-\dfrac{1}{n}$.
   c. Justify that the sequence ~(S_n)~ converges. Let $\ell$ be its limit. Show that $\ell\leqslant2$.
3. Bounds for the limit. Let ~n>=1~ and ~p>n~ be two integers.
   a. By writing the last inequality of question 2) a) for ~k~ from ~n+1~ to ~p~, show that $S_p-S_n\leqslant\dfrac{1}{n}-\dfrac{1}{p}$.
   b. Show that, for every integer ~k>=1~, $\dfrac{1}{k^2}\geqslant\dfrac{1}{k}-\dfrac{1}{k+1}$. Deduce that $S_p-S_n\geqslant\dfrac{1}{n+1}-\dfrac{1}{p+1}$.
   c. We fix ~n~ and let ~p~ tend to $+\infty$. Show that:

      $$S_n+\dfrac{1}{n+1}\leqslant\ell\leqslant S_n+\dfrac{1}{n}$$

4. An approximate value.
   a. Write a Python function `somme(n)` that returns ~S_n~. Give ~S_{10}~ to the nearest $10^{-6}$, then deduce that $1.640<\ell<1.650$. What is the exact width of the interval obtained in question 3) c) for ~n=10~?
   b. Leonhard Euler proved that $\ell=\dfrac{\pi^2}{6}$; we accept this result. Let ~m~ be the midpoint of the interval obtained for ~n=10~. Among ~S_{100}~, ~S_{1000}~ and ~m~, which number is the closest to $\ell$? Comment.

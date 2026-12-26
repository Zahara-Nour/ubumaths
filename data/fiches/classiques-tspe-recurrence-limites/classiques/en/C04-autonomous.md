For every integer ~n>=1~, let:

$$S_n=1+\dfrac{1}{2^2}+\dfrac{1}{3^2}+\ldots+\dfrac{1}{n^2}$$

1. Show that, for every integer ~k>=2~, $\dfrac{1}{k^2}\leqslant\dfrac{1}{k-1}-\dfrac{1}{k}$. Deduce that, for every integer ~n>=1~, $S_n\leqslant2-\dfrac{1}{n}$, then that the sequence ~(S_n)~ converges. Let $\ell$ be its limit.
2. By finding an upper bound and a lower bound for ~S_p-S_n~ when ~p>n~, prove that, for every integer ~n>=1~:

   $$S_n+\dfrac{1}{n+1}\leqslant\ell\leqslant S_n+\dfrac{1}{n}$$

3. Calculate ~S_{10}~, ~S_{100}~ and ~S_{1000}~ with a Python program. Give the bounds for $\ell$ obtained for ~n=10~.
4. Leonhard Euler proved that $\ell=\dfrac{\pi^2}{6}$; we accept this result. Which number is closer to $\ell$: ~S_{1000}~, or the midpoint of the interval obtained for ~n=10~? Comment.

We compare each term $\dfrac{1}{k^2}$ with a difference of two reciprocals: when such differences are added, almost everything cancels out.

1. Let ~k>=2~ be an integer. We have:

   $$\dfrac{1}{k-1}-\dfrac{1}{k}=\dfrac{k-(k-1)}{k(k-1)}=\dfrac{1}{k(k-1)}$$

   Now ~0<k(k-1)<=k^2~, so $\dfrac{1}{k^2}\leqslant\dfrac{1}{k(k-1)}$. Hence $\dfrac{1}{k^2}\leqslant\dfrac{1}{k-1}-\dfrac{1}{k}$.

   For ~n>=2~, we add these inequalities for ~k~ from ~2~ to ~n~. On the right, the terms cancel out step by step, and $1-\dfrac{1}{n}$ is left. On the left, we obtain ~S_n-1~. So:

   $$S_n-1\leqslant1-\dfrac{1}{n}$$

   Hence $S_n\leqslant2-\dfrac{1}{n}$. This is also true for ~n=1~, because ~S_1=1=2-1~.

   The sequence ~(S_n)~ is increasing, because $S_{n+1}-S_n=\dfrac{1}{(n+1)^2}>0$. It is bounded above by ~2~, because $2-\dfrac{1}{n}\leqslant2$. Now every sequence that is increasing and bounded above converges: **the sequence ~(S_n)~ converges**.

2. Let ~n>=1~ and ~p>n~ be two integers. The difference ~S_p-S_n~ is the sum of the terms $\dfrac{1}{k^2}$ for ~k~ from ~n+1~ to ~p~.

   **Upper bound.** All these integers ~k~ satisfy ~k>=2~. We add the inequalities of question 1). The terms cancel out step by step:

   $$S_p-S_n\leqslant\dfrac{1}{n}-\dfrac{1}{p}$$

   **Lower bound.** For ~k>=1~, ~k(k+1)>=k^2>0~, so:

   $$\dfrac{1}{k^2}\geqslant\dfrac{1}{k(k+1)}=\dfrac{1}{k}-\dfrac{1}{k+1}$$

   We add for ~k~ from ~n+1~ to ~p~:

   $$S_p-S_n\geqslant\dfrac{1}{n+1}-\dfrac{1}{p+1}$$

   **Taking the limit.** We fix ~n~ and let ~p~ tend to $+\infty$: ~S_p~ tends to $\ell$, and $\dfrac{1}{p}$ and $\dfrac{1}{p+1}$ tend to ~0~. Non-strict inequalities are preserved in the limit:

   $$\dfrac{1}{n+1}\leqslant\ell-S_n\leqslant\dfrac{1}{n}$$

   So **$S_n+\dfrac{1}{n+1}\leqslant\ell\leqslant S_n+\dfrac{1}{n}$**.

3. We add the terms one by one.

   ```python
   def somme(n):
       s = 0
       for k in range(1, n + 1):
           s = s + 1 / k**2
       return s

   for n in [10, 100, 1000]:
       print(n, somme(n))
   ```

   We read $S_{10}\approx1.549768$, $S_{100}\approx1.634984$ and $S_{1000}\approx1.643935$. For ~n=10~, the bounds are:

   $$S_{10}+\dfrac{1}{11}\leqslant\ell\leqslant S_{10}+\dfrac{1}{10}$$

   Now $S_{10}+\dfrac{1}{11}\approx1.64068$ and $S_{10}+\dfrac{1}{10}\approx1.64977$. So **$1.640<\ell<1.650$**.

4. The midpoint of the interval is $m=S_{10}+\dfrac{1}{2}\left(\dfrac{1}{11}+\dfrac{1}{10}\right)\approx1.64522$. Now $\dfrac{\pi^2}{6}\approx1.64493$.

   The distance between $\ell$ and ~S_{1000}~ is about ~0.001~; the distance between $\ell$ and ~m~ is about ~0.0003~. **The midpoint of the interval is closer to $\ell$ with ~10~ terms than the sum of ~1000~ terms.** The sum on its own approaches its limit slowly: ~S_n~ always falls short by at least $\dfrac{1}{n+1}$. The bounds take into account what is missing.

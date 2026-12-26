We compare each term $\dfrac{1}{k^2}$ with a difference $\dfrac{1}{k-1}-\dfrac{1}{k}$: when such differences are added, almost everything cancels out.

1.
   a. $S_1=1$, then $S_2=1+\dfrac{1}{4}=\dfrac{5}{4}$, and $S_3=\dfrac{5}{4}+\dfrac{1}{9}=\dfrac{45+4}{36}=\dfrac{49}{36}$.
   b. For every integer ~n>=1~, $S_{n+1}-S_n=\dfrac{1}{(n+1)^2}$. This number is strictly positive, so the sequence ~(S_n)~ is **strictly increasing**.

2.
   a. For ~k>=2~, the numbers ~k~ and ~k-1~ are not zero:

      $$\begin{align*} \dfrac{1}{k-1}-\dfrac{1}{k} &= \dfrac{k-(k-1)}{k(k-1)} \\ &= \dfrac{1}{k(k-1)} \end{align*}$$

      Moreover, ~0<k-1<k~, so ~0<k(k-1)<=k^2~. The reciprocal function is decreasing on $]0\,;+\infty[$, so $\dfrac{1}{k^2}\leqslant\dfrac{1}{k(k-1)}$. Hence:

      $$\dfrac{1}{k^2}\leqslant\dfrac{1}{k-1}-\dfrac{1}{k}$$

   b. For every integer ~n>=1~, let $P(n)$ be the statement: “$S_n\leqslant2-\dfrac{1}{n}$”.

      **Base case.** ~S_1=1~ and $2-\dfrac{1}{1}=1$. Since $1\leqslant1$, $P(1)$ is true.

      **Inductive step.** Let ~n>=1~ be an integer such that $P(n)$ is true. We have $S_{n+1}=S_n+\dfrac{1}{(n+1)^2}$, so:

      $$S_{n+1}\leqslant2-\dfrac{1}{n}+\dfrac{1}{(n+1)^2}$$

      Since ~n+1>=2~, question 2) a) with ~k=n+1~ gives $\dfrac{1}{(n+1)^2}\leqslant\dfrac{1}{n}-\dfrac{1}{n+1}$. So:

      $$\begin{align*} S_{n+1} &\leqslant 2-\dfrac{1}{n}+\dfrac{1}{n}-\dfrac{1}{n+1} \\ &\leqslant 2-\dfrac{1}{n+1} \end{align*}$$

      The statement $P(n+1)$ is true.

      **Conclusion.** By induction, for every integer ~n>=1~, $S_n\leqslant2-\dfrac{1}{n}$.

   c. For every integer ~n>=1~, $S_n\leqslant2-\dfrac{1}{n}\leqslant2$: the sequence ~(S_n)~ is bounded above by ~2~. It is also increasing. Now every sequence that is increasing and bounded above converges, so **the sequence ~(S_n)~ converges**.

      Taking the limit in the inequality $S_n\leqslant2$, we obtain **$\ell\leqslant2$**.

3.
   a. The difference ~S_p-S_n~ is the sum of the terms $\dfrac{1}{k^2}$ for ~k~ from ~n+1~ to ~p~. Since ~n+1>=2~, we can write the inequality of question 2) a) for each of them:

      $$\begin{align*} \dfrac{1}{(n+1)^2} &\leqslant \dfrac{1}{n}-\dfrac{1}{n+1} \\ \dfrac{1}{(n+2)^2} &\leqslant \dfrac{1}{n+1}-\dfrac{1}{n+2} \\ &\ \,\vdots \\ \dfrac{1}{p^2} &\leqslant \dfrac{1}{p-1}-\dfrac{1}{p} \end{align*}$$

      We add these inequalities. On the left, we obtain ~S_p-S_n~. On the right, the terms cancel out step by step: the first and the last are left. So:

      $$S_p-S_n\leqslant\dfrac{1}{n}-\dfrac{1}{p}$$

   b. For ~k>=1~, we calculate:

      $$\dfrac{1}{k}-\dfrac{1}{k+1}=\dfrac{(k+1)-k}{k(k+1)}=\dfrac{1}{k(k+1)}$$

      Now ~k(k+1)>=k^2>0~, so $\dfrac{1}{k(k+1)}\leqslant\dfrac{1}{k^2}$. Hence $\dfrac{1}{k^2}\geqslant\dfrac{1}{k}-\dfrac{1}{k+1}$.

      We add these inequalities for ~k~ from ~n+1~ to ~p~. On the right, the terms again cancel out step by step: $\dfrac{1}{n+1}$ is left at the beginning and $-\dfrac{1}{p+1}$ at the end. So:

      $$S_p-S_n\geqslant\dfrac{1}{n+1}-\dfrac{1}{p+1}$$

   c. So for every integer ~p>n~, we have:

      $$\dfrac{1}{n+1}-\dfrac{1}{p+1}\leqslant S_p-S_n\leqslant\dfrac{1}{n}-\dfrac{1}{p}$$

      The integer ~n~ is fixed. When ~p~ tends to $+\infty$, ~S_p~ tends to $\ell$, and $\dfrac{1}{p}$ and $\dfrac{1}{p+1}$ tend to ~0~. Non-strict inequalities are preserved in the limit:

      $$\dfrac{1}{n+1}\leqslant\ell-S_n\leqslant\dfrac{1}{n}$$

      We add ~S_n~ throughout: **$S_n+\dfrac{1}{n+1}\leqslant\ell\leqslant S_n+\dfrac{1}{n}$**.

4.
   a. We add the terms one by one.

      ```python
      def somme(n):
          s = 0
          for k in range(1, n + 1):
              s = s + 1 / k**2
          return s
      ```

      `somme(10)` returns approximately `1.5497677`, so $S_{10}\approx1.549768$. The bounds of question 3) c) for ~n=10~ are:

      $$S_{10}+\dfrac{1}{11}\leqslant\ell\leqslant S_{10}+\dfrac{1}{10}$$

      Now $S_{10}+\dfrac{1}{11}\approx1.64068$ and $S_{10}+\dfrac{1}{10}\approx1.64977$. So **$1.640<\ell<1.650$**.

      The exact width is $\dfrac{1}{10}-\dfrac{1}{11}=\dfrac{1}{110}$, approximately ~0.009~.

   b. We calculate $\ell=\dfrac{\pi^2}{6}\approx1.64493$, and:

      $$\begin{align*} m &= S_{10}+\dfrac{1}{2}\left(\dfrac{1}{11}+\dfrac{1}{10}\right) \\ &\approx 1.64522 \end{align*}$$

      | Number | Value | Distance from $\ell$ |
      | --- | --- | --- |
      | $S_{100}$ | $1.63498$ | about $0.01$ |
      | $S_{1000}$ | $1.64393$ | about $0.001$ |
      | $m$ | $1.64522$ | about $0.0003$ |

      **The number ~m~ is the closest to $\ell$**, although it only requires ~10~ terms. The sum on its own approaches its limit slowly: by question 3) c), ~S_n~ always falls short by at least $\dfrac{1}{n+1}$. The bounds, on the other hand, take into account what is missing.

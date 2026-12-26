The gap between two adjacent sequences cannot become negative: each sequence blocks the other, which forces both to converge, and a gap that tends to zero forces the same limit.

1.
   a. For every integer ~n>=1~:

      $$\begin{align*} a_{n+1}-a_n &= \dfrac{1}{n}-\dfrac{1}{n+1} \\ &= \dfrac{1}{n(n+1)} \end{align*}$$

      This number is strictly positive: the sequence ~(a_n)~ is **increasing**.

      Since $0<n^2<(n+1)^2$, we have $\dfrac{1}{(n+1)^2}<\dfrac{1}{n^2}$, so ~b_{n+1}<b_n~: the sequence ~(b_n)~ is **decreasing**.

   b. The gap is:

      $$b_n-a_n=\dfrac{1}{n^2}+\dfrac{1}{n}$$

      Now $\lim\limits_{n \to +\infty} \dfrac{1}{n^2}=0$ and $\lim\limits_{n \to +\infty} \dfrac{1}{n}=0$. By the sum of limits, the gap has limit ~0~. All three conditions hold: the sequences ~(a_n)~ and ~(b_n)~ are **adjacent**. By the sum of limits again, **each one has limit ~1~**.

2.
   a. For every natural number ~n~:

      $$\begin{align*} d_{n+1}-d_n &= (v_{n+1}-u_{n+1})-(v_n-u_n) \\ &= (v_{n+1}-v_n)-(u_{n+1}-u_n) \end{align*}$$

      The sequence ~(v_n)~ is decreasing, so $v_{n+1}-v_n\leqslant0$. The sequence ~(u_n)~ is increasing, so $u_{n+1}-u_n\geqslant0$. Hence $d_{n+1}-d_n\leqslant0$: the sequence ~(d_n)~ is **decreasing**.

   b. Suppose that there is an integer ~p~ such that ~d_p<0~. The sequence ~(d_n)~ is decreasing, so $d_n\leqslant d_p$ for every integer ~n>=p~.

      By the definition of adjacent sequences, ~(d_n)~ has limit ~0~. We take limits in the inequality $d_n\leqslant d_p$, where ~d_p~ does not depend on ~n~: we get $0\leqslant d_p$. This is impossible, since ~d_p<0~.

      So there is no integer ~p~ such that ~d_p<0~. For every natural number ~n~, $d_n\geqslant0$, that is, **$u_n\leqslant v_n$**.

   c. The sequence ~(u_n)~ is increasing, so $u_0\leqslant u_n$. The sequence ~(v_n)~ is decreasing, so $v_n\leqslant v_0$. With question 2) b):

      $$u_0\leqslant u_n\leqslant v_n\leqslant v_0$$

      The sequence ~(u_n)~ is increasing and bounded above by ~v_0~, so **it converges**. The sequence ~(v_n)~ is decreasing and bounded below by ~u_0~, so **it converges**.

   d. Let $\ell$ be the limit of ~(u_n)~ and $\ell'$ the limit of ~(v_n)~. By the difference of limits, ~(v_n-u_n)~ has limit $\ell'-\ell$. But this limit is ~0~, and a sequence has only one limit. So $\ell'-\ell=0$: **$\ell'=\ell$**.

   e. Fix ~n~. For every integer ~p>=n~, we have $u_n\leqslant u_p$, because ~(u_n)~ is increasing. As ~p~ tends to $+\infty$, ~u_p~ tends to $\ell$ and ~u_n~ does not change. Taking limits in the inequality gives $u_n\leqslant\ell$.

      Similarly, ~(v_n)~ is decreasing, so $v_p\leqslant v_n$ for every integer ~p>=n~. Taking limits, $\ell\leqslant v_n$. Finally:

      $$u_n\leqslant\ell\leqslant v_n$$

3.
   a. $$\begin{align*} S_1 &= 1 \\ S_2 &= 1-\dfrac{1}{2}=\dfrac{1}{2} \\ S_3 &= \dfrac{1}{2}+\dfrac{1}{3}=\dfrac{5}{6} \\ S_4 &= \dfrac{5}{6}-\dfrac{1}{4}=\dfrac{7}{12} \end{align*}$$

   b. To go from ~S_{2n}~ to ~S_{2n+2}~, we add the reciprocal of the odd integer ~2n+1~, then subtract that of the even integer ~2n+2~:

      $$\begin{align*} S_{2n+2}-S_{2n} &= \dfrac{1}{2n+1}-\dfrac{1}{2n+2} \\ &= \dfrac{1}{(2n+1)(2n+2)} \end{align*}$$

      This number is strictly positive for every natural number ~n~: the sequence ~(S_{2n})~ is **increasing**.

   c. To go from ~S_{2n+1}~ to ~S_{2n+3}~, we subtract the reciprocal of ~2n+2~, then add that of ~2n+3~:

      $$\begin{align*} S_{2n+3}-S_{2n+1} &= -\dfrac{1}{2n+2}+\dfrac{1}{2n+3} \\ &= \dfrac{-1}{(2n+2)(2n+3)} \end{align*}$$

      This number is strictly negative: the sequence ~(S_{2n+1})~ is **decreasing**.

   d. It remains to study the gap:

      $$S_{2n+1}-S_{2n}=\dfrac{1}{2n+1}$$

      Since ~2n+1~ tends to $+\infty$, this gap has limit ~0~. The sequence ~(S_{2n})~ is increasing, the sequence ~(S_{2n+1})~ is decreasing and their gap tends to ~0~: they are **adjacent**.

   e. By the adjacent sequences theorem, the sequences ~(S_{2n})~ and ~(S_{2n+1})~ converge to the same limit. By the assumed result, **the sequence ~(S_n)~ converges** to this common limit.

4.
   a. By the adjacent sequences theorem, for every natural number ~p~:

      $$S_{2p}\leqslant s\leqslant S_{2p+1}$$

      **If ~n~ is even**, we write ~n=2p~. The inequalities above give:

      $$\begin{align*} 0\leqslant s-S_{2p} &\leqslant S_{2p+1}-S_{2p} \\ 0\leqslant s-S_{2p} &\leqslant \dfrac{1}{2p+1} \end{align*}$$

      Since ~2p+1=n+1~, we get $|S_n-s|\leqslant\dfrac{1}{n+1}$.

      **If ~n~ is odd**, we write ~n=2p+1~. We have $s\leqslant S_{2p+1}$ and, replacing ~p~ by ~p+1~ in the inequalities above, $S_{2p+2}\leqslant s$. So:

      $$\begin{align*} 0\leqslant S_{2p+1}-s &\leqslant S_{2p+1}-S_{2p+2} \\ 0\leqslant S_{2p+1}-s &\leqslant \dfrac{1}{2p+2} \end{align*}$$

      Since ~2p+2=n+1~, we again get $|S_n-s|\leqslant\dfrac{1}{n+1}$.

   b. Each time round the loop, we add the reciprocal of ~k~ with the correct sign, then change that sign:

      ```python
      def somme(n):
          s = 0
          signe = 1
          for k in range(1, n + 1):
              s = s + signe / k
              signe = -signe
          return s
      ```

      We obtain $S_{10}\approx0.6456$ and $S_{11}\approx0.7365$. Since $S_{10}\leqslant s\leqslant S_{11}$:

      $$0.645<s<0.737$$

      The assumed value, $\ln(2)\approx0.6931$, does lie in this interval.

5.
   a. In ~T_n~, the even-index terms are added and the odd-index terms are subtracted. For every natural number ~n~:

      $$\begin{align*} T_{2n+2}-T_{2n} &= -w_{2n+1}+w_{2n+2} \\ T_{2n+3}-T_{2n+1} &= w_{2n+2}-w_{2n+3} \end{align*}$$

      The sequence ~(w_n)~ is decreasing, so $w_{2n+2}\leqslant w_{2n+1}$ and $w_{2n+3}\leqslant w_{2n+2}$. The first difference is negative or zero: ~(T_{2n})~ is **decreasing**. The second is positive or zero: ~(T_{2n+1})~ is **increasing**.

   b. The gap between the two sequences is:

      $$T_{2n}-T_{2n+1}=w_{2n+1}$$

      The sequence ~(w_n)~ has limit ~0~: every open interval containing ~0~ contains all the ~w_n~ from some value ~n=N~ onwards. If ~n>=N~, then ~2n+1>=N~, so this interval also contains ~w_{2n+1}~. Hence $\lim\limits_{n \to +\infty} w_{2n+1}=0$.

      The sequence ~(T_{2n+1})~ is increasing, the sequence ~(T_{2n})~ is decreasing and their gap tends to ~0~: they are adjacent. So they converge to the same limit. By the result assumed in question 3) e), **the sequence ~(T_n)~ converges**.

   c. By the adjacent sequences theorem, for every natural number ~p~:

      $$T_{2p+1}\leqslant t\leqslant T_{2p}$$

      **If ~n=2p~:**

      $$\begin{align*} 0\leqslant T_{2p}-t &\leqslant T_{2p}-T_{2p+1} \\ 0\leqslant T_{2p}-t &\leqslant w_{2p+1} \end{align*}$$

      **If ~n=2p+1~**, we use $t\leqslant T_{2p+2}$:

      $$\begin{align*} 0\leqslant t-T_{2p+1} &\leqslant T_{2p+2}-T_{2p+1} \\ 0\leqslant t-T_{2p+1} &\leqslant w_{2p+2} \end{align*}$$

      In both cases, **$|T_n-t|\leqslant w_{n+1}$**: the error is no greater than the first term left out.

6.
   a. For every natural number ~n~, ~2n+1>0~, so ~w_n>0~. Since ~2n+3>2n+1>0~, we have ~w_{n+1}<w_n~: the sequence is decreasing. Finally, ~2n+1~ tends to $+\infty$, so ~w_n~ tends to ~0~. The conditions are satisfied.

      By question 5) c), with $w_{n+1}=\dfrac{1}{2(n+1)+1}=\dfrac{1}{2n+3}$:

      $$\left|T_n-\dfrac{\pi}{4}\right|\leqslant\dfrac{1}{2n+3}$$

      We multiply by ~4~:

      $$|4T_n-\pi|\leqslant\dfrac{4}{2n+3}$$

   b. We look for ~n~ such that $\dfrac{4}{2n+3}\leqslant0.01$. Since ~2n+3>0~:

      $$\begin{align*} 4 &\leqslant 0.01(2n+3) \\ 400 &\leqslant 2n+3 \\ 198.5 &\leqslant n \end{align*}$$

      The inequality guarantees the required accuracy from **~n=199~** onwards. The sum goes from ~w_0~ to ~w_{199}~: it contains **~200~ terms**.

   c. We add the ~w_k~ for ~k~ from ~0~ to ~n~, changing sign each time round the loop:

      ```python
      def approche_pi(n):
          t = 0
          signe = 1
          for k in range(n + 1):
              t = t + signe / (2 * k + 1)
              signe = -signe
          return 4 * t
      ```

      `approche_pi(199)` returns about ~3.13659~. The difference from $\pi\approx3.14159$ is about ~0.005~: well below ~0.01~. This sum is simple, but it approaches $\pi$ slowly: many terms are needed for few decimal places.

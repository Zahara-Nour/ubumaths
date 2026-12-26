The gap between two adjacent sequences cannot become negative: each sequence blocks the other, which forces both to converge. An alternating sum hides two sequences of this kind.

1. For every integer ~n>=1~:

   $$\begin{align*} a_{n+1}-a_n &= \dfrac{1}{n}-\dfrac{1}{n+1} \\ &= \dfrac{1}{n(n+1)} \end{align*}$$

   This number is strictly positive: the sequence ~(a_n)~ is increasing. Since $0<n^2<(n+1)^2$, we have $\dfrac{1}{(n+1)^2}<\dfrac{1}{n^2}$, so ~b_{n+1}<b_n~: the sequence ~(b_n)~ is decreasing. Finally:

   $$b_n-a_n=\dfrac{1}{n^2}+\dfrac{1}{n}$$

   Both terms of this sum have limit ~0~, so the gap has limit ~0~. The sequences ~(a_n)~ and ~(b_n)~ are **adjacent**.

2. Let ~d_n=v_n-u_n~.

   **The sequence ~(d_n)~ is decreasing.** Indeed:

   $$d_{n+1}-d_n=(v_{n+1}-v_n)-(u_{n+1}-u_n)$$

   The sequence ~(v_n)~ is decreasing, so $v_{n+1}-v_n\leqslant0$. The sequence ~(u_n)~ is increasing, so $u_{n+1}-u_n\geqslant0$. Hence $d_{n+1}-d_n\leqslant0$.

   **For every ~n~, $u_n\leqslant v_n$.** Suppose that there is an integer ~p~ such that ~d_p<0~. Since ~(d_n)~ is decreasing, $d_n\leqslant d_p$ for every integer ~n>=p~. But ~(d_n)~ has limit ~0~: taking limits in this inequality, we get $0\leqslant d_p$, which contradicts ~d_p<0~. So $d_n\geqslant0$ for every natural number ~n~, that is, $u_n\leqslant v_n$.

   **Both sequences converge.** Since ~(u_n)~ is increasing and ~(v_n)~ is decreasing, for every natural number ~n~:

   $$u_0\leqslant u_n\leqslant v_n\leqslant v_0$$

   The sequence ~(u_n)~ is increasing and bounded above by ~v_0~: it converges to a real number $\ell$. The sequence ~(v_n)~ is decreasing and bounded below by ~u_0~: it converges to a real number $\ell'$.

   **The limits are equal.** By the difference of limits, ~(v_n-u_n)~ has limit $\ell'-\ell$. But this limit is ~0~, so $\ell'=\ell$.

   **Lower and upper bounds.** Fix ~n~. For every integer ~p>=n~, we have $u_n\leqslant u_p$ and $v_p\leqslant v_n$. We let ~p~ tend to $+\infty$ in these inequalities, where ~u_n~ and ~v_n~ do not change: $u_n\leqslant\ell$ and $\ell\leqslant v_n$. Finally:

   $$u_n\leqslant\ell\leqslant v_n$$

3. We study the even-index terms and the odd-index terms separately.

   **Increasing or decreasing.** For every natural number ~n~:

   $$\begin{align*} T_{2n+2}-T_{2n} &= -w_{2n+1}+w_{2n+2} \\ T_{2n+3}-T_{2n+1} &= w_{2n+2}-w_{2n+3} \end{align*}$$

   Since ~(w_n)~ is decreasing, the first difference is negative or zero and the second is positive or zero: ~(T_{2n})~ is decreasing and ~(T_{2n+1})~ is increasing.

   **Gap.** We have:

   $$T_{2n}-T_{2n+1}=w_{2n+1}$$

   The sequence ~(w_n)~ has limit ~0~: every open interval containing ~0~ contains all the ~w_n~ from some value ~n=N~ onwards. If ~n>=N~, then ~2n+1>=N~, so it also contains ~w_{2n+1}~. Hence $\lim\limits_{n \to +\infty} w_{2n+1}=0$.

   So the sequences ~(T_{2n+1})~ and ~(T_{2n})~ are adjacent. By question 2), they converge to the same limit ~t~. By the assumed result, **the sequence ~(T_n)~ converges to ~t~**.

   **Bounding the error.** By question 2), for every natural number ~p~:

   $$T_{2p+1}\leqslant t\leqslant T_{2p}$$

   If ~n=2p~:

   $$\begin{align*} 0\leqslant T_{2p}-t &\leqslant T_{2p}-T_{2p+1} \\ 0\leqslant T_{2p}-t &\leqslant w_{2p+1} \end{align*}$$

   If ~n=2p+1~, we use $t\leqslant T_{2p+2}$:

   $$\begin{align*} 0\leqslant t-T_{2p+1} &\leqslant T_{2p+2}-T_{2p+1} \\ 0\leqslant t-T_{2p+1} &\leqslant w_{2p+2} \end{align*}$$

   In both cases, **$|T_n-t|\leqslant w_{n+1}$**.

4. For every natural number ~n~, $w_n=\dfrac{1}{2n+1}$ is strictly positive. Since ~2n+3>2n+1>0~, we have ~w_{n+1}<w_n~: the sequence is decreasing. Finally, ~2n+1~ tends to $+\infty$, so ~w_n~ tends to ~0~. We can apply question 3), with $w_{n+1}=\dfrac{1}{2n+3}$, then multiply by ~4~:

   $$|4T_n-\pi|\leqslant\dfrac{4}{2n+3}$$

   It is enough to have $\dfrac{4}{2n+3}\leqslant0.01$:

   $$\begin{align*} 4 &\leqslant 0.01(2n+3) \\ 400 &\leqslant 2n+3 \\ 198.5 &\leqslant n \end{align*}$$

   The integer ~n=199~ works. The sum goes from ~w_0~ to ~w_{199}~: **~200~ terms** are enough.

   ```python
   def approche_pi(n):
       t = 0
       signe = 1
       for k in range(n + 1):
           t = t + signe / (2 * k + 1)
           signe = -signe
       return 4 * t
   ```

   `approche_pi(199)` (*approche* means approximates, *signe* means sign) returns about ~3.13659~: the difference from $\pi\approx3.14159$ is about ~0.005~, well below ~0.01~.

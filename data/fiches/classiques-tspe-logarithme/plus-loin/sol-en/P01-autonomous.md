The increase $\ln(n+1)-\ln(n)$ is almost equal to $\dfrac{1}{n}$: so the sum ~H(n)~ grows at the same rate as $\ln(n)$, and the gap between them settles down.

1. **The inequality.** Let $f(x)=\ln(1+x)-x$ on $]-1\,;+\infty[$. We have:

   $$f'(x)=\dfrac{1}{1+x}-1=\dfrac{-x}{1+x}$$

   Since ~1+x>0~, ~f'(x)~ has the same sign as ~-x~: ~f~ is increasing on $]-1\,;0]$, then decreasing on $[0\,;+\infty[$. Its maximum is ~f(0)=0~. So $f(x)\leqslant0$, that is **$\ln(1+x)\leqslant x$ for every ~x>-1~**.

   **The double inequality.** With $x=\dfrac{1}{n}$, we have $1+x=\dfrac{n+1}{n}$, so $\ln(n+1)-\ln(n)\leqslant\dfrac{1}{n}$.

   With $x=-\dfrac{1}{n+1}$, we have $x\geqslant-\dfrac{1}{2}>-1$ and $1+x=\dfrac{n}{n+1}$, so:

   $$\ln(n)-\ln(n+1)\leqslant-\dfrac{1}{n+1}$$

   Multiplying by ~-1~ reverses the inequality: $\dfrac{1}{n+1}\leqslant\ln(n+1)-\ln(n)$. **The double inequality is proved.**

2. **Direction of variation.** We know that $H(n+1)-H(n)=\dfrac{1}{n+1}$. So:

   $$u_{n+1}-u_n=\dfrac{1}{n+1}-(\ln(n+1)-\ln(n))$$

   By question 1), this difference is negative or zero: **the sequence ~(u_n)~ is decreasing**. Similarly:

   $$v_{n+1}-v_n=\dfrac{1}{n+1}-(\ln(n+2)-\ln(n+1))$$

   Question 1), written with ~n+1~ in place of ~n~, shows that this difference is positive or zero: **the sequence ~(v_n)~ is increasing**.

   **Convergence.** We calculate the gap:

   $$\begin{align*} u_n-v_n &= \ln(n+1)-\ln(n) \\ &= \ln\left(1+\dfrac{1}{n}\right) \end{align*}$$

   It is positive, so $v_n\leqslant u_n$. Using the direction of variation of the two sequences:

   $$v_1\leqslant v_n\leqslant u_n\leqslant u_1$$

   The sequence ~(u_n)~ is decreasing and bounded below by ~v_1~: it converges. The sequence ~(v_n)~ is increasing and bounded above by ~u_1~: it converges.

   As ~n~ tends to $+\infty$, $1+\dfrac{1}{n}$ tends to ~1~, and $\ln$ is continuous at ~1~, so $u_n-v_n$ tends to $\ln(1)=0$. **The two limits are equal.**

   **Approximate value.** An increasing sequence is less than or equal to its limit, a decreasing sequence is greater than or equal to its limit: $v_n\leqslant\gamma\leqslant u_n$.

   ```python
   from math import log

   def encadrer(n):
       H = 0
       for k in range(1, n + 1):
           H = H + 1 / k
       return H - log(n + 1), H - log(n)
   ```

   With `encadrer(1000)`, we obtain $v_{1000}\approx0.57672$ and $u_{1000}\approx0.57772$. The numbers $\gamma$ and ~0.577~ both lie between these values, whose gap is less than ~0.001~. So **$\gamma\approx0.577$ to within $10^{-3}$**.

3. **The double inequality for ~H(n)~.** Since $v_n\geqslant v_1=1-\ln(2)>0$, we have $H(n)\geqslant\ln(n+1)$. Since $u_n\leqslant u_1=1$, we have $H(n)\leqslant1+\ln(n)$.

   **The sum does not settle down.** As ~n~ tends to $+\infty$, $\ln(n+1)$ tends to $+\infty$. By comparison, **~H(n)~ tends to $+\infty$**.

   **It reaches ~100~.** As soon as $n\geqslant e^{100}-1$, we have $\ln(n+1)\geqslant100$, so $H(n)\geqslant100$.

   **No computer will ever get that far.** If $H(n)\geqslant100$, then $1+\ln(n)\geqslant100$, so $\ln(n)\geqslant99$ and $n\geqslant e^{99}\approx9.9\times10^{42}$. At $10^9$ additions per second, it takes at least:

   $$\dfrac{9.9\times10^{42}}{10^9}=9.9\times10^{33}\text{ seconds}$$

   This is **more than $10^{16}$ times the age of the Universe**.

The increase $\ln(n+1)-\ln(n)$ is almost equal to $\dfrac{1}{n}$: so the sum ~H(n)~ grows at the same rate as $\ln(n)$, and the gap between them settles down.

1.
   a. The function $x\mapsto\ln(1+x)$ is of the form $\ln(u)$, with ~u(x)=1+x~ strictly positive on $]-1\,;+\infty[$. So:

      $$\begin{align*} f'(x) &= \dfrac{1}{1+x}-1 \\ &= \dfrac{1-(1+x)}{1+x} \\ &= \dfrac{-x}{1+x} \end{align*}$$

   b. Since ~1+x>0~, ~f'(x)~ has the same sign as ~-x~: positive on $]-1\,;0]$, negative on $[0\,;+\infty[$. Moreover, $f(0)=\ln(1)-0=0$.

      So the function ~f~ is increasing on $]-1\,;0]$, then decreasing on $[0\,;+\infty[$: its maximum is ~f(0)=0~. For every ~x>-1~, we therefore have $f(x)\leqslant0$, that is **$\ln(1+x)\leqslant x$**.

2.
   a. The number $x=\dfrac{1}{n}$ is greater than ~-1~, and $1+\dfrac{1}{n}=\dfrac{n+1}{n}$. The inequality gives $\ln\left(\dfrac{n+1}{n}\right)\leqslant\dfrac{1}{n}$, so **$\ln(n+1)-\ln(n)\leqslant\dfrac{1}{n}$**.

   b. Since $n+1\geqslant2$, we have $x\geqslant-\dfrac{1}{2}>-1$. Moreover:

      $$1+x=\dfrac{n+1-1}{n+1}=\dfrac{n}{n+1}$$

      The inequality gives $\ln\left(\dfrac{n}{n+1}\right)\leqslant-\dfrac{1}{n+1}$, that is:

      $$\ln(n)-\ln(n+1)\leqslant-\dfrac{1}{n+1}$$

      We multiply by ~-1~, which reverses the inequality: **$\dfrac{1}{n+1}\leqslant\ln(n+1)-\ln(n)$**.

3.
   a. Since $\ln(1)=0$, we have **$u_1=1$** and **$v_1=1-\ln(2)\approx0.307$**.

   b. We know that $H(n+1)-H(n)=\dfrac{1}{n+1}$. So:

      $$u_{n+1}-u_n=\dfrac{1}{n+1}-(\ln(n+1)-\ln(n))$$

      By question 2) b), this difference is negative or zero: **the sequence ~(u_n)~ is decreasing**.

      Similarly:

      $$v_{n+1}-v_n=\dfrac{1}{n+1}-(\ln(n+2)-\ln(n+1))$$

      Question 2) a), written with ~n+1~ in place of ~n~, gives $\ln(n+2)-\ln(n+1)\leqslant\dfrac{1}{n+1}$. The difference is positive or zero: **the sequence ~(v_n)~ is increasing**.

   c. The two terms ~H(n)~ cancel out:

      $$\begin{align*} u_n-v_n &= \ln(n+1)-\ln(n) \\ &= \ln\left(\dfrac{n+1}{n}\right) \\ &= \ln\left(1+\dfrac{1}{n}\right) \end{align*}$$

      Since $1+\dfrac{1}{n}>1$, this logarithm is positive, so **$v_n\leqslant u_n$**. As ~n~ tends to $+\infty$, $1+\dfrac{1}{n}$ tends to ~1~, and $\ln$ is continuous at ~1~, so **$u_n-v_n$ tends to $\ln(1)=0$**.

   d. The sequence ~(v_n)~ is increasing, so $v_n\geqslant v_1$. Thus $u_n\geqslant v_n\geqslant v_1$: the sequence ~(u_n)~ is decreasing and bounded below by ~v_1~, so it converges.

      The sequence ~(u_n)~ is decreasing, so $v_n\leqslant u_n\leqslant u_1$: the sequence ~(v_n)~ is increasing and bounded above by ~u_1~, so it converges.

      The difference $u_n-v_n$ tends to the difference between the two limits. But it tends to ~0~: **the two limits are equal**.

   e. The sequence ~(v_n)~ is increasing and converges to $\gamma$, so all its terms are less than or equal to $\gamma$. The sequence ~(u_n)~ is decreasing and converges to $\gamma$, so all its terms are greater than or equal to $\gamma$. Thus **$v_n\leqslant\gamma\leqslant u_n$**.

4.
   a. The sequence ~(v_n)~ is increasing, so $v_n\geqslant v_1>0$, that is $H(n)-\ln(n+1)\geqslant0$. The sequence ~(u_n)~ is decreasing, so $u_n\leqslant u_1=1$, that is $H(n)-\ln(n)\leqslant1$. Thus:

      $$\ln(n+1)\leqslant H(n)\leqslant1+\ln(n)$$

   b. As ~n~ tends to $+\infty$, $\ln(n+1)$ tends to $+\infty$. Since $H(n)\geqslant\ln(n+1)$, by comparison:

      $$\lim\limits_{n \to +\infty} H(n)=+\infty$$

      **The sum does not settle down**: it goes past any fixed number, although the terms we add tend to ~0~.

   c. The function $\ln$ is increasing, so $\ln(n)\leqslant\ln(n+1)\leqslant H(n)$. Thus $\ln(n)\leqslant H(n)\leqslant1+\ln(n)$. For $n\geqslant2$, $\ln(n)>0$; we divide by $\ln(n)$ and the inequalities keep their direction:

      $$1\leqslant\dfrac{H(n)}{\ln(n)}\leqslant1+\dfrac{1}{\ln(n)}$$

      Since $\ln(n)$ tends to $+\infty$, the right-hand side tends to ~1~. By the squeeze theorem, **$\dfrac{H(n)}{\ln(n)}$ tends to ~1~**: the sum grows as slowly as the logarithm.

5.
   a. At each step, we add the reciprocal of `k`.

      ```python
      from math import log

      def encadrer(n):
          H = 0
          for k in range(1, n + 1):
              H = H + 1 / k
          v = H - log(n + 1)
          u = H - log(n)
          return v, u
      ```

   b. We obtain $v_{1000}\approx0.57672$ and $u_{1000}\approx0.57772$. The number $\gamma$ lies between them, by question 3) e), and the gap between them is less than ~0.001~. The number ~0.577~ also lies between them. So **$\gamma\approx0.577$ to within $10^{-3}$**.

6.
   a. If $H(n)\geqslant100$, then $1+\ln(n)\geqslant H(n)\geqslant100$, so $\ln(n)\geqslant99$. The exponential function is increasing, so **$n\geqslant e^{99}$**, with **$e^{99}\approx9.9\times10^{42}$**.

   b. The computer performs $10^9$ additions per second. It would need at least:

      $$\dfrac{9.9\times10^{42}}{10^9}=9.9\times10^{33}\text{ seconds}$$

      This is **more than $10^{16}$ times the age of the Universe**: no computer of this kind will ever get that far.

   c. If $n\geqslant e^{100}-1$, then $n+1\geqslant e^{100}$. The function $\ln$ is increasing, so $\ln(n+1)\geqslant100$. Since $H(n)\geqslant\ln(n+1)$, **we do have $H(n)\geqslant100$**. The computer cannot observe it, but the proof guarantees it.

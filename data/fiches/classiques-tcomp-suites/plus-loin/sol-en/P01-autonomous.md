The law of total probability turns each chain into sequences of the form ~u_{n+1}=au_n+b~, which we know how to study.

1. The numbers in any one row add up to ~1~. In the order dry, rainy, the transition matrix is:

   $$T=\begin{pmatrix} 0.8 & 0.2 \\ 0.4 & 0.6 \end{pmatrix}$$

   In ~n~ days' time, it is dry with probability ~s_n~ and rainy with probability ~1-s_n~. By the law of total probability:

   $$\begin{align*} s_{n+1} &= 0.8s_n+0.4(1-s_n) \\ &= 0.4s_n+0.4 \end{align*}$$

   This working does not use today's weather, so we also have ~r_{n+1}=0.4r_n+0.4~.

   The constant solution satisfies ~x=0.4x+0.4~, so $x=\dfrac{2}{3}$. By subtraction:

   $$\begin{align*} s_{n+1}-\dfrac{2}{3} &= 0.4\left(s_n-\dfrac{2}{3}\right) \\ r_{n+1}-\dfrac{2}{3} &= 0.4\left(r_n-\dfrac{2}{3}\right) \end{align*}$$

   These two auxiliary sequences are geometric, with common ratio ~0.4~. As ~s_0=1~ and ~r_0=0~, their first terms are $\dfrac{1}{3}$ and $-\dfrac{2}{3}$. So:

   $$\begin{align*} s_n &= \dfrac{2}{3}+\dfrac{1}{3}\times0.4^n \\ r_n &= \dfrac{2}{3}-\dfrac{2}{3}\times0.4^n \end{align*}$$

   As ~0<0.4<1~, $\lim\limits_{n \to +\infty} 0.4^n=0$: the two sequences have the same limit, $\dfrac{2}{3}$. **In the long term, today's weather has almost no influence left**: the probability of a dry day is close to $\dfrac{2}{3}$ in both cases. The chain “forgets” its starting state.

2.
   a. We use column 1 of ~K~, then ~b_n+c_n=1-a_n~:

      $$\begin{align*} a_{n+1} &= 0.8a_n+0.2b_n+0.2c_n \\ &= 0.8a_n+0.2(1-a_n) \\ &= 0.6a_n+0.2 \end{align*}$$

      In the same way, we use column 3, then ~a_n+b_n=1-c_n~:

      $$\begin{align*} c_{n+1} &= 0.1a_n+0.1b_n+0.6c_n \\ &= 0.1(1-c_n)+0.6c_n \\ &= 0.5c_n+0.1 \end{align*}$$

      The constant solutions are ~0.5~ for the first relation and ~0.2~ for the second. The sequence ~(a_n-0.5)~ is geometric, with common ratio ~0.6~ and first term ~0.2-0.5=-0.3~. The sequence ~(c_n-0.2)~ is geometric, with common ratio ~0.5~ and first term ~0.5-0.2=0.3~. With ~b_n=1-a_n-c_n~, we get:

      $$\begin{align*} a_n &= 0.5-0.3\times0.6^n \\ c_n &= 0.2+0.3\times0.5^n \\ b_n &= 0.3+0.3\times0.6^n-0.3\times0.5^n \end{align*}$$

      As ~0<0.6<1~ and ~0<0.5<1~, the sequences ~(0.6^n)~ and ~(0.5^n)~ have limit ~0~. So the market shares of A, B and C have limits **~0.5~, ~0.3~ and ~0.2~**.

      These limits add up to ~1~. We multiply the row $\begin{pmatrix} 0.5 & 0.3 & 0.2 \end{pmatrix}$ by each column of ~K~:

      $$\begin{align*} 0.5\times0.8+0.3\times0.2+0.2\times0.2 &= 0.5 \\ 0.5\times0.1+0.3\times0.7+0.2\times0.2 &= 0.3 \\ 0.5\times0.1+0.3\times0.1+0.2\times0.6 &= 0.2 \end{align*}$$

      We get the same row again: **this distribution is invariant**.

   b. **Yes, customers still change company.** A customer of A leaves with probability ~0.1+0.1=0.2~, and a customer of B or C moves to A with probability ~0.2~. As proportions of all the customers:

      $$\begin{align*} \text{leaving A:}\ 0.5\times0.2 &= 0.1 \\ \text{joining A:}\ (0.3+0.2)\times0.2 &= 0.1 \end{align*}$$

      Each year, ~10~% of all the customers leave A and ~10~% join it. Departures and arrivals balance out: the market share of A no longer changes.

3. A lamp is flashing: every second, it changes state with probability ~1~. In the order on, off, the transition matrix is:

   $$L=\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$$

   The distribution $\begin{pmatrix} 0.5 & 0.5 \end{pmatrix}$ is invariant, because $0.5\times0+0.5\times1=0.5$ and $0.5\times1+0.5\times0=0.5$.

   If the lamp is on at the start, the distribution is $\begin{pmatrix} 1 & 0 \end{pmatrix}$, then $\begin{pmatrix} 0 & 1 \end{pmatrix}$, then $\begin{pmatrix} 1 & 0 \end{pmatrix}$ again, and so on. The probability that the lamp is on is ~1~ if ~n~ is even and ~0~ if ~n~ is odd: it has no limit. **So a chain that has an invariant distribution does not always get closer to it.**

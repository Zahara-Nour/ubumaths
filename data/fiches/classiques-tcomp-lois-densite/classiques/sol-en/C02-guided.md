The cumulative distribution function turns a time into a number between ~0~ and ~1~. We use it backwards: we start from a random number between ~0~ and ~1~, and go back to the time.

1.
   a. ~U~ follows the uniform distribution on $[0\,;1[$, so **$P(U\leqslant 0.3)=0.3$**. We call "`random() < 0.3`" a success: it happens with probability ~0.3~. (For a continuous distribution, taking $<$ or $\leqslant$ makes no difference.)
   b. The number ~6U~ is between ~0~ and ~6~, with ~6~ excluded. Its integer part is ~0~, ~1~, ~2~, ~3~, ~4~ or ~5~, and we add ~1~: we obtain an integer from ~1~ to ~6~. For each face ~k~, the program returns ~k~ when $k-1\leqslant 6U<k$, that is:

      $$\dfrac{k-1}{6}\leqslant U<\dfrac{k}{6}$$

      This interval has length $\dfrac{1}{6}$. **So each face comes up with probability $\dfrac{1}{6}$: it is indeed a fair dice.**

2.
   a. The expected value is the reciprocal of the parameter: $E(X)=\dfrac{1}{0.2}=5$. **There are ~5~ minutes between two calls on average.** For all $t\geqslant 0$, **$F(t)=1-\mathrm{e}^{-0.2t}$**.
   b. Since ~u<1~, the number ~1-u~ is strictly positive and has a logarithm:

      $$\begin{align*} 1-\mathrm{e}^{-0.2t} &= u \\ \mathrm{e}^{-0.2t} &= 1-u \\ -0.2t &= \ln(1-u) \\ t &= -5\ln(1-u) \end{align*}$$

      **The solution is $t=-5\ln(1-u)$.** It is positive or zero, because $0<1-u\leqslant 1$.

   c. For ~u=0.5~ and for ~u=0.9~, we obtain:

      $$\begin{align*} -5\ln(0.5) &= 5\ln(2)\approx 3.47 \\ -5\ln(0.1) &= 5\ln(10)\approx 11.51 \end{align*}$$

      On the graph, the points with y-coordinates ~0.5~ and ~0.9~ do have x-coordinates of about ~3.5~ and ~11.5~. **One time in two is less than about ~3.47~ minutes, and nine out of ten are less than about ~11.51~ minutes.**

3.
   a. We isolate ~U~, taking care with the direction of the inequalities:

      $$\begin{align*} -5\ln(1-U) &\leqslant t \\ \ln(1-U) &\geqslant -0.2t \\ 1-U &\geqslant \mathrm{e}^{-0.2t} \\ U &\leqslant 1-\mathrm{e}^{-0.2t} \end{align*}$$

      In the first step, we divide by ~-5~: the inequality changes direction. In the second, we use the exponential function, which is strictly increasing. Each step is an equivalence. **So $Y\leqslant t$ is equivalent to $U\leqslant 1-\mathrm{e}^{-0.2t}$.**

   b. For $t\geqslant 0$, the number $1-\mathrm{e}^{-0.2t}$ is in $[0\,;1[$. Since ~U~ is uniform, the probability that ~U~ is at most this number is the number itself:

      $$P(Y\leqslant t)=1-\mathrm{e}^{-0.2t}$$

      Moreover, ~Y~ is never negative. It has the same cumulative distribution function as ~X~. **So ~Y~ follows the exponential distribution with parameter ~0.2~.**

   c. For all ~x~ in $[0\,;1]$, $1-U\leqslant x$ is equivalent to $U\geqslant 1-x$. The interval from ~1-x~ to ~1~ has length ~x~, so:

      $$P(1-U\leqslant x)=x$$

      **So ~1-U~ also follows a uniform distribution between ~0~ and ~1~**, and $-5\ln(U)$ has the same distribution as ~Y~. But `random()` can return ~0~, and $\ln(0)$ does not exist: **the program would then stop with an error**. This is very rare, but possible. With `log(1 - random())`, there is no risk, because `random()` never returns ~1~.

4.
   a. We translate the formula of question 2) b).

      ```python
      from math import log
      from random import random

      def duration():
          return -5 * log(1 - random())

      total = 0
      for k in range(10000):
          total = total + duration()
      print(total / 10000)
      ```

      The result changes with each run, but it is almost always between ~4.8~ and ~5.2~. **It is close to the expected value $E(X)=5$.**

   b. We count the durations longer than ~5~ minutes.

      ```python
      long_ones = 0
      for k in range(10000):
          if duration() > 5:
              long_ones = long_ones + 1
      print(long_ones / 10000)
      ```

      The frequency is almost always between ~0.35~ and ~0.39~. The probability is:

      $$P(X>5)=\mathrm{e}^{-0.2\times 5}=\mathrm{e}^{-1}\approx 0.3679$$

      **The simulation agrees with the calculation.**

   c. We count one more call as long as the sum of the durations does not exceed ~60~ minutes.

      ```python
      def calls():
          number = 0
          time = duration()
          while time <= 60:
              number = number + 1
              time = time + duration()
          return number

      total = 0
      for k in range(10000):
          total = total + calls()
      print(total / 10000)
      ```

      The mean obtained is almost always between ~11.8~ and ~12.2~. **This was predictable: with ~5~ minutes between two calls on average, we expect about $\dfrac{60}{5}=12$ calls per hour.**

5.
   a. The function ~g~ is continuous and positive on $[0\,;1]$. An antiderivative of $t\mapsto 2t$ is $t\mapsto t^2$:

      $$\displaystyle\int_0^1 2t\,\mathrm{d}t=\left[t^2\right]_0^1=1$$

      **So ~g~ is a probability density function.** For all ~t~ in $[0\,;1]$:

      $$G(t)=\displaystyle\int_0^t 2x\,\mathrm{d}x=\left[x^2\right]_0^t=t^2$$

      **The cumulative distribution function is $G(t)=t^2$ on $[0\,;1]$.**

   b. Let ~t~ be in $[0\,;1]$. The numbers $\sqrt{U}$ and ~t~ are not negative, and the square function is strictly increasing on such numbers. So $\sqrt{U}\leqslant t$ is equivalent to $U\leqslant t^2$. Since $t^2$ is in $[0\,;1]$:

      $$P(Z\leqslant t)=P(U\leqslant t^2)=t^2$$

      **~Z~ has ~G~ as its cumulative distribution function: it follows the distribution with density ~g~.** It is the same method: $\sqrt{u}$ is the solution of $G(t)=u$ in $[0\,;1]$.

   c. We integrate $t\times g(t)$:

      $$\begin{align*} E(Z) &= \displaystyle\int_0^1 t\times 2t\,\mathrm{d}t \\ &= \left[\dfrac{2t^3}{3}\right]_0^1 \\ &= \dfrac{2}{3} \end{align*}$$

   d. The larger of the two numbers is at most ~t~ when both numbers are. Each one is with probability ~t~, and the two draws are independent. For all ~t~ in $[0\,;1]$:

      $$P(M\leqslant t)=t\times t=t^2$$

      **~M~ and ~Z~ have the same cumulative distribution function, so the same distribution.** Taking the square root of one random number, or the larger of two random numbers, makes the same randomness. In particular, the larger of the two is $\dfrac{2}{3}$ on average.

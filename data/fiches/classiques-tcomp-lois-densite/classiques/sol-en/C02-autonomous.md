The cumulative distribution function turns a time into a number between ~0~ and ~1~. We use it backwards: we start from a random number between ~0~ and ~1~, and go back to the time.

1. For the exponential distribution with parameter ~0.2~, $F(t)=1-\mathrm{e}^{-0.2t}$ for all $t\geqslant 0$. We solve $F(t)=u$; since ~u<1~, the number ~1-u~ has a logarithm:

   $$\begin{align*} 1-\mathrm{e}^{-0.2t} &= u \\ \mathrm{e}^{-0.2t} &= 1-u \\ -0.2t &= \ln(1-u) \\ t &= -5\ln(1-u) \end{align*}$$

   **So $t=-5\ln(1-u)$.** For ~u=0.5~ and for ~u=0.9~:

   $$\begin{align*} -5\ln(0.5) &= 5\ln(2)\approx 3.47 \\ -5\ln(0.1) &= 5\ln(10)\approx 11.51 \end{align*}$$

   On the graph, the points with y-coordinates ~0.5~ and ~0.9~ do have x-coordinates of about ~3.5~ and ~11.5~.

2. Let $t\geqslant 0$. We isolate ~U~ in the inequality $Y\leqslant t$:

   $$\begin{align*} -5\ln(1-U) &\leqslant t \\ \ln(1-U) &\geqslant -0.2t \\ 1-U &\geqslant \mathrm{e}^{-0.2t} \\ U &\leqslant 1-\mathrm{e}^{-0.2t} \end{align*}$$

   We divided by ~-5~, which changes the direction, then used the exponential function, which is strictly increasing. Each step is an equivalence. The number $1-\mathrm{e}^{-0.2t}$ is in $[0\,;1[$ and ~U~ is uniform, so:

   $$P(Y\leqslant t)=1-\mathrm{e}^{-0.2t}=F(t)$$

   Moreover, ~Y~ is never negative. **~Y~ has the same cumulative distribution function as ~X~: it follows the exponential distribution with parameter ~0.2~.**

   For all ~x~ in $[0\,;1]$, $1-U\leqslant x$ is equivalent to $U\geqslant 1-x$, which has probability ~x~. So ~1-U~ is uniform like ~U~, and $-5\ln(U)$ also follows the required distribution. **But `random()` can return ~0~, and $\ln(0)$ does not exist: the program would stop with an error.** It is better to keep `log(1 - random())`, because `random()` never returns ~1~.

3. We write a function which simulates a duration, then a function which counts the calls in one hour: we add up durations as long as their sum does not exceed ~60~ minutes.

   ```python
   from math import log
   from random import random

   def duration():
       return -5 * log(1 - random())

   def calls():
       number = 0
       time = duration()
       while time <= 60:
           number = number + 1
           time = time + duration()
       return number

   total = 0
   long_ones = 0
   for k in range(10000):
       d = duration()
       total = total + d
       if d > 5:
           long_ones = long_ones + 1
   print(total / 10000)
   print(long_ones / 10000)

   total = 0
   for k in range(10000):
       total = total + calls()
   print(total / 10000)
   ```

   The results change with each run. We compare them with the expected values:

   $$\begin{align*} E(X) &= \dfrac{1}{0.2}=5 \\ P(X>5) &= \mathrm{e}^{-1}\approx 0.3679 \end{align*}$$

   The mean is almost always between ~4.8~ and ~5.2~, and the frequency between ~0.35~ and ~0.39~. With ~5~ minutes between two calls on average, we expect about $\dfrac{60}{5}=12$ calls per hour: the last mean is almost always between ~11.8~ and ~12.2~. **The three simulations agree with the expected values.**

4. The function ~g~ is continuous and positive on $[0\,;1]$, and:

   $$\displaystyle\int_0^1 2t\,\mathrm{d}t=\left[t^2\right]_0^1=1$$

   **So ~g~ is a probability density function.** Its cumulative distribution function is, for all ~t~ in $[0\,;1]$:

   $$G(t)=\displaystyle\int_0^t 2x\,\mathrm{d}x=\left[x^2\right]_0^t=t^2$$

   First recipe: $\sqrt{U}\leqslant t$ is equivalent to $U\leqslant t^2$, because neither number is negative. So:

   $$P\left(\sqrt{U}\leqslant t\right)=P(U\leqslant t^2)=t^2$$

   Second recipe: let ~M~ be the larger of the two numbers. It is at most ~t~ when both numbers are, each with probability ~t~. The draws are independent, so:

   $$P(M\leqslant t)=t\times t=t^2$$

   **Both recipes have ~G~ as their cumulative distribution function: they both work.** The expected value is:

   $$\displaystyle\int_0^1 t\times 2t\,\mathrm{d}t=\left[\dfrac{2t^3}{3}\right]_0^1=\dfrac{2}{3}$$

   **So the larger of two random numbers between ~0~ and ~1~ is $\dfrac{2}{3}$ on average.**

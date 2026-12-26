The proportion of carbon-14 follows a decreasing exponential: over equal time intervals, it is multiplied by the same number. To work back to the age, we search with a program.

1.
   a. After ~5730~ years, half of the carbon-14 is left: $p(5730)=\dfrac{1}{2}$, that is, **$e^{-5730\lambda}=\dfrac{1}{2}$**.
   b. With $\lambda=1.21\times10^{-4}$, we have $5730\lambda=0.69333$ and $e^{-0.69333}\approx0.4999$. The difference from ~0.5~ is less than ~0.001~: this value works.

2.
   a. We use the relation $e^{a+b}=e^a\times e^b$:

      $$\begin{align*} p(t+5730) &= e^{-\lambda(t+5730)} \\ &= e^{-\lambda t}\times e^{-5730\lambda} \\ &= \dfrac{1}{2}p(t) \end{align*}$$

      **Whatever moment we choose, the proportion is divided by ~2~ after ~5730~ years**, and not only from the time of death.

   b. For every natural number ~n~, question a) with ~t=5730n~ gives $u_{n+1}=p(5730n+5730)=\dfrac{1}{2}u_n$. The sequence ~(u_n)~ is geometric with common ratio $\dfrac{1}{2}$ and first term $u_0=p(0)=1$: **$u_n=\left(\dfrac{1}{2}\right)^n$**.

      ```courbe
      x: 0 ; 24000
      y: 0 ; 1.1
      grille: 5730 ; 0.25
      f(x) = e^(-0.000121*x)   bleu
      points: A(5730 ; 0.5), B(11460 ; 0.25), C(17190 ; 0.125)
      taille: moyenne
      description: Decreasing curve of the proportion of carbon-14 against time in years; it is 1 at the start, one half at A after 5730 years, one quarter at B after 11460 years, one eighth at C after 17190 years.
      ```

3.
   a. The derivative of $t\mapsto e^{at}$ is $t\mapsto ae^{at}$. With $a=-\lambda$, we get $p'(t)=-\lambda e^{-\lambda t}=-\lambda p(t)$. Since $\lambda>0$ and $p(t)>0$, we have $p'(t)<0$: **the function ~p~ is strictly decreasing**.
   b. The rate of change $p'(t)$ is proportional to $p(t)$. **So the loss per year is proportional to what is left**: each year, it is about $1.21\times10^{-4}$ times the quantity present. The less carbon-14 is left, the slower the loss.
   c. For every real number ~t>=0~:

      $$p(t+100)=e^{-100\lambda}p(t)=e^{-0.0121}p(t)$$

      Now $e^{-0.0121}\approx0.988$, and ~1-0.988=0.012~. **About $1.2\%$ is lost in one century.** This percentage does not depend on ~t~: it is the same for every century.

4.
   a. We move forward one year as long as the proportion is still strictly greater than ~r~.

      ```python
      from math import exp

      def age(r):
          t = 0
          while exp(-0.000121 * t) > r:
              t = t + 1
          return t
      ```

      `age(0.53)` returns `5247`: **the mummy is about ~5247~ years old**.

   b. The function ~p~ is strictly decreasing: before the time we are looking for, the proportion is strictly greater than $53\%$; afterwards, it is strictly less. **So it can only be equal to $53\%$ once.** The program shows that this moment is between ~5246~ and ~5247~ years.

5. The greater the proportion, the more recent the mummy. `age(0.54)` returns `5093` and `age(0.52)` returns `5405`. **The mummy is between about ~5090~ and ~5410~ years old.** So an uncertainty of one percentage point, either way, leaves a range of about ~300~ years: stating ~5247~ years, to the nearest year, would make no sense.

6.
   a. $p(50000)=e^{-6.05}\approx0.0024$: **about $0.24\%$ of the carbon-14 is left**. Such a small trace is very difficult to measure: this is roughly the limit of the method.
   b. ~66~ million years represent more than ~11500~ half-lives: the proportion has been divided by ~2~ more than ~11500~ times. Nothing measurable is left. **We cannot date a dinosaur fossil with carbon-14.**

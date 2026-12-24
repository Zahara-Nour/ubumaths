The proportion of carbon-14 follows a decreasing exponential: over equal time intervals, it is multiplied by the same number. To work back to the age, we search with a program.

1. After ~5730~ years, half of the carbon-14 is left: **$e^{-5730\lambda}=\dfrac{1}{2}$**. For every real number ~t>=0~:

   $$\begin{align*} p(t+5730) &= e^{-\lambda t}\times e^{-5730\lambda} \\ &= \dfrac{1}{2}p(t) \end{align*}$$

   The proportion is divided by ~2~ at each half-life. So the sequence with general term $p(5730n)$ is geometric with common ratio $\dfrac{1}{2}$ and first term $p(0)=1$: **after ~n~ half-lives, $\left(\dfrac{1}{2}\right)^n$ is left**.

   With $\lambda=1.21\times10^{-4}$, we have $5730\lambda=0.69333$ and $e^{-0.69333}\approx0.4999$. The difference from ~0.5~ is less than ~0.001~: this value works.

2. The derivative of $t\mapsto e^{at}$ is $t\mapsto ae^{at}$. With $a=-\lambda$, we get $p'(t)=-\lambda e^{-\lambda t}=-\lambda p(t)$. Since $\lambda>0$ and $p(t)>0$, we have $p'(t)<0$: **the function ~p~ is strictly decreasing**. The equality $p'(t)=-\lambda p(t)$ also says that **the loss per year is proportional to what is left**.

   In one century, the proportion is multiplied by $e^{-100\lambda}=e^{-0.0121}\approx0.988$. Now ~1-0.988=0.012~: **about $1.2\%$ is lost per century**, whatever the century.

3. We move forward one year as long as the proportion is still strictly greater than ~r~.

   ```python
   from math import exp

   def age(r):
       t = 0
       while exp(-0.000121 * t) > r:
           t = t + 1
       return t
   ```

   `age(0.53)` returns `5247`: **the mummy is about ~5247~ years old**. It is the only possible age, because the function ~p~ is strictly decreasing: it takes each value only once.

   The greater the proportion, the more recent the mummy. `age(0.54)` returns `5093` and `age(0.52)` returns `5405`. **The mummy is between about ~5090~ and ~5410~ years old**, that is, a range of about ~300~ years.

4. $p(50000)=e^{-6.05}\approx0.0024$: only about $0.24\%$ of the carbon-14 is left. Such a small trace is very difficult to measure: **~50000~ years is roughly the limit of the method**.

   ~66~ million years represent more than ~11500~ half-lives: the proportion has been divided by ~2~ more than ~11500~ times. Nothing measurable is left. **We cannot date a dinosaur fossil with carbon-14.**

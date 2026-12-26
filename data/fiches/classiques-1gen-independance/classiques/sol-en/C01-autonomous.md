The idea: the tortoise has only one path to victory, never seeing a ~6~. As the rolls are independent, we multiply the probabilities along this path.

1.
   a. Let ~S~ be the event “a ~6~ comes up”. On each roll, a ~6~ comes up with probability $\dfrac{1}{6}$ and does not come up with probability $\dfrac{5}{6}$.

      ```probtree
      S:1/6
      \overline{S}:5/6
        S:1/6
        \overline{S}:5/6
      ```

      The tortoise wins if there is no ~6~ on either roll. Otherwise, the hare wins:

      $$\begin{align*} P(T) &= \dfrac{5}{6}\times\dfrac{5}{6}=\dfrac{25}{36} \\ P(L) &= 1-\dfrac{25}{36}=\dfrac{11}{36} \end{align*}$$

      **We have $P(T)=\dfrac{25}{36}$ and $P(L)=\dfrac{11}{36}$: the tortoise clearly has the advantage.**

   b. The tortoise wins if there is no ~6~ on any of the ~4~ rolls. They are independent, so:

      $$\begin{align*} P(T) &= \left(\dfrac{5}{6}\right)^4=\dfrac{625}{1296}\approx0.482 \\ P(L) &= 1-\dfrac{625}{1296}=\dfrac{671}{1296}\approx0.518 \end{align*}$$

      **The hare has a slight advantage**: it wins about ~52~ games out of ~100~.

2.
   a. **No.** The rolls are independent: the dice has no memory. The probability of a ~6~ on the fourth roll is still $\dfrac{1}{6}$.
   b. If the tortoise wins, then there was no ~6~ on the first three rolls: whenever ~T~ happens, ~A~ happens too. So $P(A\cap T)=P(T)=\dfrac{625}{1296}$. Also, $P(A)=\left(\dfrac{5}{6}\right)^3=\dfrac{125}{216}$. We get:

      $$\begin{align*} P_A(T) &= \dfrac{P(A\cap T)}{P(A)} \\ &= \dfrac{625}{1296}\times\dfrac{216}{125} \\ &= \dfrac{5}{6} \end{align*}$$

      We could have predicted this: there is only one ~6~ left to avoid. But $P_A(T)\approx0.833$ and $P(T)\approx0.482$: these probabilities are different. **The events ~A~ and ~T~ are not independent**: the tortoise is nearly there, so its chances have increased.

      Do not mix things up: the **rolls** are independent of each other, but the events ~A~ and ~T~ both depend on the first three rolls.

3.
   a. On a track with ~n~ squares, the tortoise must avoid a ~6~ on ~n~ independent rolls. It wins with probability $\left(\dfrac{5}{6}\right)^n$. This is a geometric sequence with common ratio $\dfrac{5}{6}$: its terms are strictly positive and its common ratio is less than ~1~, so it is decreasing.

      | $n$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- |
      | $\left(\dfrac{5}{6}\right)^n$ | $0.833$ | $0.694$ | $0.579$ | $0.482$ |

      We go from ~0.579~ to ~0.482~ without taking the value ~0.5~. After that, the terms are even smaller. **There is no fair track.** With ~4~ squares, we are very close.

   b. Now the tortoise moves forward with probability $\dfrac{4}{6}=\dfrac{2}{3}$. It wins with probability $\left(\dfrac{2}{3}\right)^n$. This sequence is also geometric and decreasing. For ~n=1~, we find $\dfrac{2}{3}\approx0.667$; for ~n=2~, we find $\dfrac{4}{9}\approx0.444$. Once again we jump over ~0.5~. **There is still no fair track.**
   c. With a fair coin and **a track with a single square**, one toss decides everything. The hare wins on heads, the tortoise wins on tails: each has probability $\dfrac{1}{2}$. **The game is fair.**

4.
   a. The hare wins if the dice shows ~6~. If the loop ends without any ~6~, the tortoise has covered all the squares.

      ```python
      from random import randint

      def race(n):
          for i in range(n):
              if randint(1, 6) == 6:
                  return "hare"
          return "tortoise"

      def frequency(n):
          total = 0
          for i in range(10000):
              if race(n) == "tortoise":
                  total = total + 1
          return total / 10000
      ```

   b. The result changes each time. For example, we obtained ~0.4837~, then ~0.4806~, then ~0.4797~. **The relative frequencies are close to the probability $\dfrac{625}{1296}\approx0.482$**, and rarely differ from it by more than ~0.01~. The simulation confirms the calculation: the hare has a slight advantage on a track with ~4~ squares.

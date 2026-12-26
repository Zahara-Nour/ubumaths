The idea: as long as the failures are independent, we multiply the probabilities, and a double failure becomes very rare. But everything rests on this assumption.

1.
   a. Each engine fails with probability ~0.1~ and works with probability ~0.9~. The failures are independent: the probabilities for the second engine do not depend on the first.

      ```probtree
      M_1:0.1
        M_2:0.1
        \overline{M_2}:0.9
      \overline{M_1}:0.9
        M_2:0.1
        \overline{M_2}:0.9
      ```

   b. Model X crashes if both engines fail. The failures are independent, so:

      $$P(M_1\cap M_2)=0.1\times0.1=0.01$$

      **Model X crashes with probability ~0.01~**, which is one mission in ~100~ on average. This is ten times better than with a single engine.

   c. The complement of “at least one of them fails” is “both work”. This event has probability ~0.9*0.9=0.81~, and ~1-0.81=0.19~. **Model Y crashes with probability ~0.19~.** A drone with a single engine crashes with probability ~0.1~. **So model Y is less safe than a drone with a single engine!** When all the engines are needed, adding one adds a cause of failure.

2.
   a. The four failures are independent: we multiply along the path. **The probability that all four engines fail is ~0.1^4=0.0001~.**
   b. The engine still running is the first, the second, the third or the fourth. **So there are ~4~ paths.** Each one contains three failures and one running engine:

      $$\begin{align*} 0.1^3\times0.9 &= 0.0009 \\ 4\times0.0009 &= 0.0036 \end{align*}$$

      **Exactly three engines fail with probability ~0.0036~.**

   c. Model Z crashes if three or four engines fail. We add: ~0.0036+0.0001=0.0037~. **Model Z crashes with probability ~0.0037~.** This is less than ~0.01~: **it is safer than model X.**

3.
   a. We replace ~p~ with ~0.4~:

      $$\begin{align*} f(0.4) &= 0.4^2=0.16 \\ g(0.4) &= 4\times0.4^3\times0.6+0.4^4 \\ &= 0.1536+0.0256 \\ &= 0.1792 \end{align*}$$

      Model Z crashes more often than model X. **If ~p=0.4~, model X is the safer one.** So having more engines is not always better.

   b. We first expand the last two brackets, then we multiply by ~p^2~:

      $$\begin{align*} (1-p)(1-3p) &= 1-3p-p+3p^2 \\ &= 1-4p+3p^2 \\ p^2(1-p)(1-3p) &= p^2-4p^3+3p^4 \end{align*}$$

      We also expand ~f(p)-g(p)~:

      $$\begin{align*} g(p) &= 4p^3-4p^4+p^4 \\ &= 4p^3-3p^4 \\ f(p)-g(p) &= p^2-4p^3+3p^4 \end{align*}$$

      **We find the same expression: $f(p)-g(p)=p^2(1-p)(1-3p)$.**

   c. Model Z is safer if ~g(p)<f(p)~, that is, if ~f(p)-g(p)>0~. As ~0<p<1~, the factors ~p^2~ and ~1-p~ are strictly positive. So the product has the same sign as ~1-3p~. And ~1-3p>0~ when $p<\dfrac{1}{3}$.

      **Model Z is safer than model X when $p<\dfrac{1}{3}$.** If $p=\dfrac{1}{3}$, the two models are equally safe. If $p>\dfrac{1}{3}$, model X is safer. So adding engines only helps if each engine is already reliable enough.

4.
   a. The failures are independent: ~0.001*0.001=0.000001~. **The drone crashes with probability ~0.000001~**, which is one mission in a million on average.
   b. Let ~C~ be the event “the drone crashes”. If the battery fails, the drone is certain to crash. If it holds, the drone crashes with probability ~0.000001~, as in question 4) a).

      ```probtree
      B:0.0001
        C:1
        \overline{C}:0
      \overline{B}:0.9999
        C:0.000001
        \overline{C}:0.999999
      ```

      We add the probabilities of the two paths which lead to ~C~:

      $$\begin{align*} P(C) &= 0.0001\times1+0.9999\times0.000001 \\ &= 0.0001+0.0000009999 \\ &= 0.0001009999 \end{align*}$$

      **The drone crashes with probability about ~0.000101~. This is roughly a hundred times more than ~0.000001~.** Almost all the crashes now come from the battery.

   c. Engine ~1~ stops if the battery fails, or if the battery holds and the engine fails:

      $$\begin{align*} P(M_1) &= 0.0001+0.9999\times0.001 \\ &= 0.0001+0.0009999 \\ &= 0.0010999 \end{align*}$$

      In the same way, $P(M_2)=0.0010999$. We compare the product with the probability that both engines stop, found in question 4) b):

      $$\begin{align*} P(M_1)\times P(M_2) &\approx 0.0000012 \\ P(M_1\cap M_2) &\approx 0.000101 \end{align*}$$

      These numbers are very different. **The events $M_1$ and $M_2$ are not independent**: when one engine stops, it may be because of the battery, and then the other one stops too.

      **Conclusion.** If a single engine is enough to fly, two engines are better than one. With independent failures, the risk goes from ~0.001~ to ~0.000001~: it is divided by ~1000~. With a shared battery, it goes from ~0.0010999~ to about ~0.000101~: it is only divided by about ~11~. Adding even more engines would be almost useless: the risk would stay above ~0.0001~, the risk from the battery. **So the battery must be doubled too.**

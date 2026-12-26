The idea: as long as the failures are independent, we multiply the probabilities, and a double failure becomes very rare. But everything rests on this assumption.

1. Each engine fails with probability ~0.1~ and works with probability ~0.9~. The failures are independent: we multiply the probabilities along the paths.

   **Model X.** It crashes if both engines fail: ~0.1*0.1=0.01~. **It crashes with probability ~0.01~.**

   **Model Y.** It flies if both engines work: ~0.9*0.9=0.81~. Otherwise it crashes: ~1-0.81=0.19~. **It crashes with probability ~0.19~.**

   A drone with a single engine crashes with probability ~0.1~. **Model X is ten times safer, but model Y is less safe!** When all the engines are needed, adding one adds a cause of failure.

2. Model Z crashes if three or four engines fail.

   All four engines fail with probability ~0.1^4=0.0001~.

   If exactly three engines fail, the one still running is the first, the second, the third or the fourth. This makes ~4~ paths, each with three failures and one running engine:

   $$\begin{align*} 0.1^3\times0.9 &= 0.0009 \\ 4\times0.0009 &= 0.0036 \end{align*}$$

   We add: ~0.0036+0.0001=0.0037~. **Model Z crashes with probability ~0.0037~. It is safer than model X.**

3.
   a. Model X crashes if both of its engines fail. **So ~f(p)=p^2~.**

      Model Z crashes if three or four engines fail. Four failures have probability ~p^4~. For exactly three failures, there are ~4~ paths, each with probability ~p^3*(1-p)~. **So ~g(p)=4p^3*(1-p)+p^4~.**

   b. We expand the two expressions separately:

      $$\begin{align*} g(p) &= 4p^3-4p^4+p^4 \\ &= 4p^3-3p^4 \\ f(p)-g(p) &= p^2-4p^3+3p^4 \end{align*}$$

      $$\begin{align*} (1-p)(1-3p) &= 1-3p-p+3p^2 \\ &= 1-4p+3p^2 \\ p^2(1-p)(1-3p) &= p^2-4p^3+3p^4 \end{align*}$$

      **We find the same expression: $f(p)-g(p)=p^2(1-p)(1-3p)$.**

   c. Model Z is safer if ~f(p)-g(p)>0~. As ~0<p<1~, the factors ~p^2~ and ~1-p~ are strictly positive. So the product has the same sign as ~1-3p~. And ~1-3p>0~ when $p<\dfrac{1}{3}$.

      **Model Z is safer than model X when $p<\dfrac{1}{3}$.** If $p=\dfrac{1}{3}$, the two models are equally safe. If $p>\dfrac{1}{3}$, model X is safer. For example, ~f(0.4)=0.16~ and ~g(0.4)=0.1792~. So adding engines only helps if each engine is already reliable enough.

4.
   a. The failures are independent: ~0.001*0.001=0.000001~. **The drone crashes with probability ~0.000001~**, which is one mission in a million on average.
   b. Let ~B~ be the event “the battery fails” and ~C~ the event “the drone crashes”. If the battery fails, the drone is certain to crash. If it holds, the drone crashes with probability ~0.000001~.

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

      In the same way, $P(M_2)=0.0010999$. Both engines stop exactly when the drone crashes, so $P(M_1\cap M_2)=P(C)$. We compare:

      $$\begin{align*} P(M_1)\times P(M_2) &\approx 0.0000012 \\ P(M_1\cap M_2) &\approx 0.000101 \end{align*}$$

      These numbers are very different. **The events $M_1$ and $M_2$ are not independent**: when one engine stops, it may be because of the battery, and then the other one stops too.

      **Advice.** The second engine is still useful. But with a shared battery, the risk goes from ~0.0010999~ to about ~0.000101~: it is only divided by about ~11~, instead of ~1000~ with independent failures. Adding even more engines would be almost useless: the risk would stay above ~0.0001~, the risk from the battery. **The battery must be doubled too.**

A company is designing an imaginary delivery drone. During a mission, each engine fails with the same probability ~p~. Should more engines be added to make the drone safer? All the data in this exercise are made up. We first assume that the engine failures are independent.

1. Two engines. The first prototype is fragile: ~p=0.1~. Let $M_1$ be the event “engine ~1~ fails” and $M_2$ the event “engine ~2~ fails”.
   a. Draw a tree diagram of the situation.
   b. Model X: the drone can still fly with a single engine. So it crashes if both engines fail. Work out the probability that it crashes.
   c. Model Y: the drone needs both of its engines. So it crashes if at least one of them fails. Work out the probability that it crashes. Is it safer than a drone with a single engine?
2. Four engines. We keep ~p=0.1~. Model Z: the drone has four engines, and it needs at least two of them running to fly. So it crashes if three or four engines fail.
   a. Work out the probability that all four engines fail.
   b. Only one engine is still running: how many paths of the tree diagram match this situation? Deduce the probability that exactly three engines fail.
   c. Work out the probability that model Z crashes. Is it safer than model X?
3. Always better? Now ~p~ is any number with ~0<p<1~. Model X crashes with probability ~f(p)=p^2~. Model Z crashes with probability ~g(p)=4p^3*(1-p)+p^4~.
   a. Work out ~f(0.4)~ and ~g(0.4)~. Which model is safer if ~p=0.4~?
   b. Expand $p^2(1-p)(1-3p)$, then check that this expression is equal to ~f(p)-g(p)~.
   c. Deduce the values of ~p~ for which model Z is safer than model X.
4. What if the failures are not independent? We go back to model X, with good engines: ~p=0.001~.
   a. If the failures are independent, what is the probability that the drone crashes?
   b. In fact, a single battery powers both engines. It fails with probability ~0.0001~: let ~B~ be this event. Both engines then stop at the same time. If the battery holds, the engine failures are independent, as before. Draw a tree diagram and work out the probability that the drone crashes. Compare it with the one in question 4) a).
   c. From now on, $M_1$ and $M_2$ mean “engine ~1~ stops” and “engine ~2~ stops”, whatever the cause. Show that $P(M_1)=0.0010999$. Are the events $M_1$ and $M_2$ independent? Conclude.

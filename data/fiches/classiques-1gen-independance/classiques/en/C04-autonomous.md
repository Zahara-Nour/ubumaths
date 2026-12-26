A company is designing an imaginary delivery drone. During a mission, each engine fails with the same probability ~p~. Should more engines be added to make the drone safer? All the data in this exercise are made up. We first assume that the engine failures are independent.

We study three models:

- model X has two engines, and one is enough to fly;
- model Y has two engines, and both are needed to fly;
- model Z has four engines, and at least two must be running to fly.

A drone crashes if it no longer has enough engines running.

1. The first prototype is fragile: ~p=0.1~. Work out the probability that model X crashes, then the probability that model Y crashes. Compare these two models with a drone with a single engine.
2. We keep ~p=0.1~. Work out the probability that model Z crashes. Is it safer than model X?
3. Now ~p~ is any number with ~0<p<1~. Let ~f(p)~ be the probability that model X crashes and ~g(p)~ the probability that model Z crashes.
   a. Express ~f(p)~ in terms of ~p~, and show that ~g(p)=4p^3*(1-p)+p^4~.
   b. Check that $f(p)-g(p)=p^2(1-p)(1-3p)$.
   c. For which values of ~p~ is model Z safer than model X?
4. We go back to model X, with good engines: ~p=0.001~.
   a. If the failures are independent, what is the probability that the drone crashes?
   b. In fact, a single battery powers both engines. It fails with probability ~0.0001~, and both engines then stop at the same time. If the battery holds, the engine failures are independent, as before. Work out the probability that the drone crashes. Compare it with the one in question 4) a).
   c. Let $M_1$ be the event “engine ~1~ stops” and $M_2$ the event “engine ~2~ stops”, whatever the cause. Are these events independent? What advice would you give the company?

A roulette wheel has ~37~ equally likely pockets: ~18~ red, ~18~ black and one green. When we bet on red and red comes up, we get our stake back and receive the same amount again; otherwise, we lose our stake.

A gambler thinks he has found an infallible method. He stakes ~10~ euros on red. As long as he loses, he doubles his stake and starts again. As soon as red comes up, he stops. The spins are independent. Let $q=\dfrac{19}{37}$ be the probability that red does not come up on one spin.

1. The stakes.
   a. Show that the stake on spin ~k~ is $10\times2^{k-1}$ euros.
   b. Show that, after ~n~ lost spins, the gambler has lost $10(2^n-1)$ euros in total.
   c. Red comes up for the first time on spin ~k~. Show that the gambler's net gain is ~10~ euros, whatever the value of ~k~.
2. One evening. The gambler arrives with ~1270~ euros.
   a. How many spins in a row can he lose, at most, before he has nothing left?
   b. Let ~G~ be his net gain, in euros, at the end of the evening. Give the probability distribution of ~G~ in terms of ~q~, then an approximate value of the probabilities to the nearest ~0.0001~.
   c. Calculate $E(G)$, to the nearest ~0.01~. Interpret.
3. What about more money? The gambler can now lose at most ~n~ spins.
   a. Show that $E(G)=10\left(1-(2q)^n\right)$.
   b. Calculate ~2q~. What is the sign of $E(G)$? How does $E(G)$ change as ~n~ increases?
   c. The roulette wheel is replaced with a fair coin. What does $E(G)$ become?
4. The function `evening()` simulates an evening with ~1270~ euros and returns the gambler's net gain. The instruction `random()` returns a random number between ~0~ and ~1~. Fill in the dotted lines.

   ```python
   from random import random

   def evening():
       stake = 10
       losses = 0
       for k in range(7):
           if random() < 18/37:
               return .........
           losses = losses + stake
           stake = .........
       return .........
   ```

5. The gambler spends ~100~ independent evenings, with ~1270~ euros each time.
   a. What is the probability that he never loses all his money?
   b. What should we think of his "infallible" method?

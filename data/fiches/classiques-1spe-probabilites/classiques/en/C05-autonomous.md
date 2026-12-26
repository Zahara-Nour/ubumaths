A roulette wheel has ~37~ equally likely pockets: ~18~ red, ~18~ black and one green. When we bet on red and red comes up, we get our stake back and receive the same amount again; otherwise, we lose our stake.

A gambler thinks he has found an infallible method. He stakes ~10~ euros on red. As long as he loses, he doubles his stake and starts again. As soon as red comes up, he stops. The spins are independent.

1. Show that, if red eventually comes up, the gambler always gains ~10~ euros in total, whatever the number of spins played.
2. The gambler arrives with ~1270~ euros. How many spins in a row can he lose, at most? Determine the probability distribution of his net gain ~G~, in euros, then calculate $E(G)$ to the nearest ~0.01~.
3. The gambler can now lose at most ~n~ spins. Show that $E(G)=10\left(1-\left(\dfrac{38}{37}\right)^n\right)$. Is it in his interest to come with more money? What would happen with a fair coin instead of the roulette wheel?
4. Write a Python function that simulates an evening with ~1270~ euros and returns the net gain. The gambler spends ~100~ independent evenings of this kind. Calculate the probability that he never loses all his money, then draw a conclusion about his method.

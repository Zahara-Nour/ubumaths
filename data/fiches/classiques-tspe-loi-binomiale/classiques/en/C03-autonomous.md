Hugo Steinhaus made up this problem as a tribute to his friend Stefan Banach. A mathematician has a box of ~n~ matches in his left pocket and another identical box in his right pocket ($n\geqslant 1$). Each time he needs a match, he chooses a pocket at random, with one chance in two for each, independently of the previous times. He opens the box and takes a match.

One day, he opens a box and finds it **empty**. We stop there, and we let ~K~ be the number of matches left in the other box. Be careful: when he takes the last match from a box, he notices nothing and puts the empty box back in his pocket. We only stop on the day he opens this box again.

1. Show that, for every integer ~k~ such that $0\leqslant k\leqslant n$:

   $$P(K=k)=\binom{2n-k}{n}\left(\dfrac{1}{2}\right)^{2n-k}$$

   You may first find how many times he has chosen each pocket before opening the empty box.
2. By comparing $P(K=k+1)$ and $P(K=k)$, find the most likely values of ~K~.
3. We take ~n=50~. With a Python program, calculate $E(K)$ and find the smallest integer ~k~ such that $P(K\leqslant k)\geqslant 0.5$. Interpret. After `from math import comb`, the instruction `comb(a, b)` gives the binomial coefficient $\binom{a}{b}$.

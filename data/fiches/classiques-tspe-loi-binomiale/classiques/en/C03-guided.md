Hugo Steinhaus made up this problem as a tribute to his friend Stefan Banach. A mathematician has a box of ~n~ matches in his left pocket and another identical box in his right pocket ($n\geqslant 1$). Each time he needs a match, he chooses a pocket at random, with one chance in two for each, independently of the previous times. He opens the box and takes a match.

One day, he opens a box and finds it **empty**. We stop there, and we let ~K~ be the number of matches left in the other box. Be careful: when he takes the last match from a box, he notices nothing and puts the empty box back in his pocket. We only stop on the day he opens this box again.

1. An example with ~n=2~. We write down the sequence of pockets chosen, L for left and R for right, until an empty box is opened.
   a. Explain why the sequence LRLL gives ~K=1~.
   b. Which sequences give ~K=2~? Show that $P(K=2)=\dfrac{1}{4}$.
   c. Write down all the sequences that give ~K=1~, then calculate $P(K=1)$ and $P(K=0)$.
2. The general case. Let ~k~ be an integer such that $0\leqslant k\leqslant n$. We first look for the probability that the box found empty is the **left** one and that ~k~ matches are left on the right.
   a. Before the empty box is opened, how many times has he chosen the left pocket? The right pocket? How many choices has he made altogether?
   b. Let ~X~ be the number of times he chooses the left pocket in the first ~2n-k~ choices. Give the distribution of ~X~, then express $P(X=n)$.
   c. Deduce that $P(K=k)=\binom{2n-k}{n}\left(\dfrac{1}{2}\right)^{2n-k}$.
3. The case ~n=4~.
   a. Give the probability distribution of ~K~ in a table. Check that the sum of the probabilities is ~1~.
   b. Calculate $E(K)$ and interpret the result.
4. The most likely values. We go back to the general case. Let ~k~ be an integer such that $0\leqslant k\leqslant n-1$.
   a. Show that $\dfrac{P(K=k+1)}{P(K=k)}=\dfrac{2(n-k)}{2n-k}$.
   b. Compare this quotient with ~1~. What are the most likely values of ~K~?
5. Real matchboxes: ~n=50~. After `from math import comb`, the Python instruction `comb(a, b)` gives the binomial coefficient $\binom{a}{b}$.
   a. Write a function `proba(n, k)` that returns $P(K=k)$. Calculate $P(K=0)$ for ~n=50~.
   b. Write a function `threshold(n, c)` that returns the smallest integer ~k~ such that $P(K\leqslant k)\geqslant c$. Use it with ~c=0.5~, then with ~c=0.95~. Interpret.
   c. Calculate $E(K)$ with a program.

How many people must be gathered to have more than a one in two chance that at least two of them share a birthday? Before any calculation, write down a guess.

We use a simple model. The year has ~365~ days (29 February is left out). Each person's birthday is a day chosen at random, all days being equally likely, and the birthdays of different people are independent. For every integer $n\geqslant1$, let $p(n)$ be the probability that at least two people, in a group of ~n~, have the same birthday.

1. Express $p(n)$ in terms of ~n~ for $2\leqslant n\leqslant365$. What is $p(n)$ equal to for $n\geqslant366$? Show that $p(n)$ strictly increases as ~n~ goes from ~1~ to ~366~.
2. Write a Python function `seuil(s)` that returns the smallest integer ~n~ such that $p(n)>s$, for $0\leqslant s<1$. Give the thresholds for ~0.5~, ~0.9~ and ~0.99~, then compare with your guess.
3. You are in a room with other people. What is the probability that at least one of them has the same birthday as **you** if there are ~22~ of them? What is the minimum number of them needed for this probability to exceed $\dfrac{1}{2}$? Compare with the number of pairs that can be formed with ~23~ people, and explain the surprise.
4. A company gives each of its ~n~ customers a code chosen at random among ~N~ equally likely codes, with $2\leqslant n\leqslant N$. The choices are independent.
   a. Show that $\mathrm{e}^{-x}\geqslant1-x$ for every real number ~x~. Deduce that the probability that the codes are all different is less than or equal to $\mathrm{e}^{-\frac{n(n-1)}{2N}}$.
   b. Show that, if $n(n-1)>2N\ln(2)$, a duplicate has more than a one in two chance of occurring. What is the smallest integer ~n~ that satisfies this condition for ~4~-digit codes? for ~6~-digit codes? Conclude.

We draw balls from an urn without putting them back, fill in a lottery ticket, fish in a lake: how many objects of a certain kind do we get? We will find the distribution of this number, then use it to estimate how many trout live in a lake.

**The model.** An urn contains ~N~ balls, of which ~R~ are red, with $1\leqslant R\leqslant N$. We draw ~n~ balls without replacement, with $1\leqslant n\leqslant N$, and let ~X~ be the number of red balls obtained. We can draw the ~n~ balls all at once, or one by one without putting them back: it comes to the same thing. Indeed, one by one, each set of ~n~ balls can come out in ~n!~ orders, all equally likely. In both cases, all the sets of ~n~ balls therefore have the same probability.

**A convention.** For natural numbers ~a~ and ~b~ such that ~b>a~, we let $\binom{a}{b}=0$: we cannot choose ~b~ objects from ~a~.

1. **A small urn.** In this question, ~N=10~, ~R=4~ and ~n=3~.
   a. The balls are drawn one by one. Calculate the probability that the second one is red, given that the first one is red, then given that the first one is not red. Is this a sequence of independent, identical Bernoulli trials?
   b. The ~3~ balls are now drawn all at once. How many sets of ~3~ balls are there? How many contain exactly ~2~ red balls? Deduce $P(X=2)$.
   c. Give the distribution of ~X~.
2. **The formula.** We return to the general case.
   a. Prove that, for every integer ~k~ from ~0~ to ~n~:

      $$P(X=k)=\dfrac{\binom{R}{k}\times\binom{N-R}{n-k}}{\binom{N}{n}}$$

      We say that ~X~ follows the **hypergeometric distribution** with parameters ~N~, ~R~ and ~n~.

   b. From the small urn in question 1), we now draw ~3~ balls **with** replacement. Let ~Y~ be the number of red balls obtained. What is the distribution of ~Y~? Calculate $P(Y=k)$ for ~k~ from ~0~ to ~3~, then compare with the distribution of ~X~.
   c. We draw ~3~ balls without replacement from a large urn of ~1000~ balls, of which ~400~ are red. Using a calculator, give the distribution of ~X~ (round to within $10^{-4}$). Compare with the distribution of ~Y~ and explain.
3. **The lottery.** In the French lottery, a player ticks ~5~ different numbers out of ~49~. Then ~5~ numbers are drawn at random, without replacement, from the ~49~. We ignore the extra "lucky number". Let ~X~ be the number of correct numbers ticked by the player.
   a. What are the "red balls"? Give ~N~, ~R~ and ~n~.
   b. How many draws are possible? What is the probability of having all ~5~ correct numbers?
   c. Calculate the probability of having exactly ~3~ correct numbers, then that of having none.
4. **The expected value.** Suppose that $N\geqslant2$. We want to calculate $E(X)$ in the general case.
   a. Let ~a~ and ~b~ be two integers such that $1\leqslant b\leqslant a$. Show that:

      $$b\times\binom{a}{b}=a\times\binom{a-1}{b-1}$$

      Check that this equality is still true when ~b>a~, with $a\geqslant1$.
   b. Deduce that, for every integer ~k~ from ~1~ to ~n~:

      $$k\times P(X=k)=\dfrac{nR}{N}\times\dfrac{\binom{R-1}{k-1}\times\binom{N-R}{n-k}}{\binom{N-1}{n-1}}$$

   c. We remove one red ball from the urn, then draw ~n-1~ balls without replacement. Let ~Z~ be the number of red balls obtained. Show that the last fraction in question 4) b) is equal to $P(Z=k-1)$.
   d. Deduce that $E(X)=\dfrac{nR}{N}$.
   e. Check this result with the distribution in question 1) c). Also calculate $E(Y)$ with the distribution in question 2) b). What do you notice?
5. **How many trout are in the lake?** A lake contains ~N~ trout, and ~N~ is unknown. We catch ~50~ of them, mark them and release them. A few days later, we catch ~40~: ~7~ of them are marked. We assume that the population has not changed and that all the sets of ~40~ trout had the same probability of being caught. Let $L(N)$ be the probability of getting exactly ~7~ marked trout out of ~40~ when the lake contains ~N~ trout.
   a. Explain why $N\geqslant83$, then express $L(N)$ using combinations.
   b. Show that $\binom{a}{b}=\dfrac{a}{a-b}\times\binom{a-1}{b}$ for integers ~a~ and ~b~ such that $0\leqslant b\leqslant a-1$. Deduce that, for every integer $N\geqslant84$:

      $$\dfrac{L(N)}{L(N-1)}=\dfrac{(N-50)(N-40)}{N(N-83)}$$

   c. For which integers ~N~ is this quotient greater than ~1~? Deduce the value of ~N~ for which $L(N)$ is greatest.
   d. We choose this value as our estimate: it is the number of trout that makes the result of the catch most likely. Find this number again, to within one unit, by assuming that the proportion of marked trout is the same in the catch and in the lake.
   e. Using a calculator, calculate $L(200)$, $L(285)$ and $L(400)$. Is the estimate precise?

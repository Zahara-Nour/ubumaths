The variance measures how spread out a random variable is around its expected value. What does it tell us about the probability of being far from the expected value? Irénée-Jules Bienaymé and Pafnuty Chebyshev, two 19th-century mathematicians, gave an answer that holds for all random variables.

Sources: I.-J. Bienaymé, Comptes rendus de l'Académie des sciences, 1853; P. Chebyshev, "Des valeurs moyennes", Journal de mathématiques pures et appliquées, 1867.

Let ~X~ be a random variable that takes a finite number of values, with expected value $\mu$ and variance ~V(X)~. Let $\delta$ be a strictly positive number.

**The event studied.** We are interested in the event "~X~ is at a distance of at least $\delta$ from $\mu$", that is "$X\leqslant\mu-\delta$ or $X\geqslant\mu+\delta$". The distance between the numbers ~X~ and $\mu$ is the absolute value of their difference, $|X-\mu|$. So the event is written $|X-\mu|\geqslant\delta$.

**The Bienaymé-Chebyshev inequality.** For every $\delta>0$:

$$P(|X-\mu|\geqslant\delta)\leqslant\dfrac{V(X)}{\delta^2}$$

*Example.* If $\mu=10$ and ~V(X)=4~, we take $\delta=5$. The event is "$X\leqslant5$ or $X\geqslant15$", and its probability is at most $\dfrac{4}{5^2}=0.16$. There is no need to know the distribution of ~X~.

1. Practice. A fair six-sided die is rolled, and ~X~ is the number obtained.
   a. Prove that $\mu=3.5$ and that $V(X)=\dfrac{35}{12}$.
   b. We take $\delta=2$. Which numbers are at a distance of at least ~2~ from ~3.5~? Deduce the exact value of $P(|X-3.5|\geqslant2)$.
   c. Work out the number $\dfrac{V(X)}{\delta^2}$ given by the inequality. Does the inequality hold?
2. The proof. We return to the general case: ~X~ takes the values $x_1$, $x_2$, …, $x_r$ with probabilities $p_1$, $p_2$, …, $p_r$. By definition:

   $$V(X)=p_1(x_1-\mu)^2+\ldots+p_r(x_r-\mu)^2$$

   In this sum, we keep only the terms for which the value $x_i$ is at a distance of at least $\delta$ from $\mu$. Let ~S~ be the sum of the terms kept (~S=0~ if there are none).

   a. For the die and $\delta=2$, which terms are kept? Work out ~S~.
   b. In the general case, explain why $S\leqslant V(X)$.
   c. Let $x_i$ be a value that is kept. Explain why $(x_i-\mu)^2\geqslant\delta^2$, then why $p_i(x_i-\mu)^2\geqslant p_i\delta^2$.
   d. Which probability do we get by adding the $p_i$ of all the values kept? Deduce that $S\geqslant\delta^2\,P(|X-\mu|\geqslant\delta)$.
   e. Conclude.
3. Counting in standard deviations. We assume that the standard deviation $\sigma$ of ~X~ is not zero.
   a. Let ~k~ be a strictly positive number. By taking $\delta=k\sigma$, prove that:

      $$P(|X-\mu|\geqslant k\sigma)\leqslant\dfrac{1}{k^2}$$

   b. Deduce that, for every random variable, the probability of being at a distance strictly less than $2\sigma$ from the expected value is at least ~0.75~.
   c. Let ~Z~ be the random variable that takes the values ~-1~, ~0~ and ~1~ with probabilities $\dfrac{1}{8}$, $\dfrac{3}{4}$ and $\dfrac{1}{8}$. Work out ~E(Z)~ and ~V(Z)~, then compare the two sides of the inequality for $\delta=1$. What can we conclude?
4. Bags of flour. The mass ~M~ of a bag chosen at random from a production run, in grams, has expected value ~500~ and standard deviation ~4~. Its distribution is not known.
   a. Write the complement of the event ~490<M<510~ using a distance.
   b. Prove that the probability that the mass is strictly between ~490~ g and ~510~ g is at least ~0.84~.
5. The frequency of heads. A fair coin is tossed ~n~ times, and ~F~ is the frequency of heads, that is the number of heads divided by ~n~. We **assume** that, for every integer ~n>=1~:

   $$E(F)=\dfrac{1}{2}\text{ and }V(F)=\dfrac{1}{4n}$$

   a. Practice. Give the distribution of ~F~ for ~n=2~ and check these two formulas in this case.
   b. Prove that the probability that ~F~ is at a distance of at least ~0.1~ from $\dfrac{1}{2}$ is at most $\dfrac{25}{n}$.
   c. From what number of tosses does this inequality guarantee a probability of at most ~0.05~? What can we then say about the frequency of heads?
   d. For ~n=100~, a computer gives the exact probability: about ~0.057~. Compare with the result of the inequality. What are the advantage and the drawback of this inequality?

The variance measures how spread out a random variable is around its expected value. What does it tell us about the probability of being far from the expected value? Irénée-Jules Bienaymé and Pafnuty Chebyshev, two 19th-century mathematicians, gave an answer that holds for all random variables.

Sources: I.-J. Bienaymé, Comptes rendus de l'Académie des sciences, 1853; P. Chebyshev, "Des valeurs moyennes", Journal de mathématiques pures et appliquées, 1867.

Let ~X~ be a random variable that takes a finite number of values, with expected value $\mu$ and variance ~V(X)~. Let $\delta$ be a strictly positive number.

**The event studied.** We are interested in the event "~X~ is at a distance of at least $\delta$ from $\mu$", that is "$X\leqslant\mu-\delta$ or $X\geqslant\mu+\delta$". The distance between the numbers ~X~ and $\mu$ is the absolute value of their difference, $|X-\mu|$. So the event is written $|X-\mu|\geqslant\delta$.

**The Bienaymé-Chebyshev inequality.** For every $\delta>0$:

$$P(|X-\mu|\geqslant\delta)\leqslant\dfrac{V(X)}{\delta^2}$$

*Example.* If $\mu=10$ and ~V(X)=4~, we take $\delta=5$. The event is "$X\leqslant5$ or $X\geqslant15$", and its probability is at most $\dfrac{4}{5^2}=0.16$. There is no need to know the distribution of ~X~.

1. Practice. A fair six-sided die is rolled, and ~X~ is the number obtained. Work out $\mu$ and ~V(X)~. For $\delta=2$, work out the exact value of $P(|X-\mu|\geqslant\delta)$ and compare it with the number given by the inequality.
2. Prove the inequality in the general case, where ~X~ takes the values $x_1$, $x_2$, …, $x_r$ with probabilities $p_1$, $p_2$, …, $p_r$. Start from the definition:

   $$V(X)=p_1(x_1-\mu)^2+\ldots+p_r(x_r-\mu)^2$$

   Keep only the terms for which $x_i$ is at a distance of at least $\delta$ from $\mu$, and compare each of them with $p_i\delta^2$.

3. We assume that the standard deviation $\sigma$ of ~X~ is not zero. Prove that the probability of being at a distance strictly less than $2\sigma$ from the expected value is always at least ~0.75~. Then study the random variable ~Z~ that takes the values ~-1~, ~0~ and ~1~ with probabilities $\dfrac{1}{8}$, $\dfrac{3}{4}$ and $\dfrac{1}{8}$: what does the inequality give for $\delta=1$, and what can we conclude?
4. Two applications.
   a. The mass ~M~ of a bag of flour chosen at random from a production run, in grams, has expected value ~500~ and standard deviation ~4~. Its distribution is not known. Prove that $P(490<M<510)\geqslant0.84$.
   b. A fair coin is tossed ~n~ times, and ~F~ is the frequency of heads, that is the number of heads divided by ~n~. We **assume** that $E(F)=\dfrac{1}{2}$ and that $V(F)=\dfrac{1}{4n}$. Check these formulas for ~n=2~. From what number of tosses does the inequality guarantee that ~F~ is at a distance of at least ~0.1~ from $\dfrac{1}{2}$ with a probability of at most ~0.05~? For ~n=100~, the exact probability is about ~0.057~: compare with the result of the inequality and comment.

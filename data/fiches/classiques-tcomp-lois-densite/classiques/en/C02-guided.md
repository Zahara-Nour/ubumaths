In Python, after `from random import random`, the instruction `random()` returns a random number, greater than or equal to ~0~ and strictly less than ~1~. We assume that it imitates a random variable ~U~ which follows the uniform distribution on $[0\,;1[$. How can we make other kinds of randomness from it?

In a call centre, the time ~X~ between two calls, in minutes, follows the exponential distribution with parameter ~0.2~. We want to simulate this time.

1. To warm up.
   a. Calculate $P(U\leqslant 0.3)$. How can you simulate, with `random()`, a Bernoulli trial with parameter ~0.3~?
   b. The instruction `int(6 * random()) + 1` imitates a fair dice. Explain why. (For a positive number, `int` removes the digits after the decimal point.)
2. Let $F(t)=P(X\leqslant t)$. Here is the graph of ~F~.

   ```courbe
   x: 0 ; 20
   y: 0 ; 1.1
   grille: 2 ; 0.1
   axes: x = t (min) ; y = u
   F(x) = 1-exp(-0.2*x)   bleu   nom=F
   taille: moyenne
   description: The graph of the cumulative distribution function F for t between 0 and 20 minutes. It starts at the origin, rises more and more slowly and gets closer and closer to the height 1.
   ```

   a. Calculate $E(X)$, then express $F(t)$ for $t\geqslant 0$.
   b. The idea: draw a random y-coordinate ~u~, with $0\leqslant u<1$, and take the x-coordinate ~t~ of the point of the graph which has this y-coordinate. Solve the equation $F(t)=u$.
   c. Calculate ~t~ for ~u=0.5~, then for ~u=0.9~. Give the exact values and round them to $10^{-2}$. Check them on the graph.
3. The proof. Let $Y=-5\ln(1-U)$.
   a. Let $t\geqslant 0$. Show that $Y\leqslant t$ is equivalent to $U\leqslant 1-\mathrm{e}^{-0.2t}$.
   b. Deduce the distribution of ~Y~.
   c. In Python, `log` is the natural logarithm. Someone replaces `log(1 - random())` with `log(random())`. Show that ~1-U~ also follows a uniform distribution. What is the risk, however?
4. In Python.
   a. Write a function `duration()` which simulates ~X~, then calculate the mean of ~10000~ durations. Which value should it be compared with?
   b. Calculate the frequency of the durations longer than ~5~ minutes. Compare it with the probability, rounded to $10^{-4}$.
   c. Write a function `calls()` which simulates the number of calls received during one hour: add up durations as long as their sum does not exceed ~60~. Calculate the mean over ~10000~ hours. Was this result predictable?
5. Other distributions. Consider the function ~g~ defined on $[0\,;1]$ by $g(t)=2t$.
   a. Show that ~g~ is a probability density function. Find its cumulative distribution function ~G~ on $[0\,;1]$.
   b. Show that $Z=\sqrt{U}$ follows the distribution with density ~g~.
   c. Calculate $E(Z)$.
   d. We call `random()` twice, independently, and let ~M~ be the larger of the two numbers obtained. Show that ~M~ follows the same distribution as ~Z~.

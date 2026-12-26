In Python, after `from random import random`, the instruction `random()` returns a random number, greater than or equal to ~0~ and strictly less than ~1~. We assume that it imitates a random variable ~U~ which follows the uniform distribution on $[0\,;1[$. How can we make other kinds of randomness from it?

In a call centre, the time ~X~ between two calls, in minutes, follows the exponential distribution with parameter ~0.2~. Let $F(t)=P(X\leqslant t)$. Here is the graph of ~F~.

```courbe
x: 0 ; 20
y: 0 ; 1.1
grille: 2 ; 0.1
axes: x = t (min) ; y = u
F(x) = 1-exp(-0.2*x)   bleu   nom=F
taille: moyenne
description: The graph of the cumulative distribution function F for t between 0 and 20 minutes. It starts at the origin, rises more and more slowly and gets closer and closer to the height 1.
```

The idea: draw a random y-coordinate ~u~, with $0\leqslant u<1$, and take the x-coordinate ~t~ of the point of the graph which has this y-coordinate.

1. Express ~t~ in terms of ~u~. Calculate ~t~ for ~u=0.5~ and for ~u=0.9~, rounded to $10^{-2}$, and check them on the graph.
2. Let $Y=-5\ln(1-U)$. Prove that ~Y~ follows the same distribution as ~X~. In Python, `log` is the natural logarithm: can we write `log(random())` instead of `log(1 - random())`?
3. Write a Python program which simulates ~10000~ durations between two calls. It calculates their mean and the frequency of those longer than ~5~ minutes. Then simulate the number of calls received during one hour and calculate its mean over ~10000~ hours. Compare each result with the expected value.
4. We want to simulate the distribution with density $g(t)=2t$ on $[0\,;1]$. Two students each suggest a recipe: the square root of one `random()`, or the larger of two independent `random()`. Check that ~g~ is a probability density function, show that both recipes work, then calculate the expected value of this distribution.

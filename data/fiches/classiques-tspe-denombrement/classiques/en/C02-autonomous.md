On arriving at a party, ~n~ guests left their hats in the cloakroom, with $n\geqslant1$. On leaving, each of them takes a hat at random. What is the probability that nobody leaves with their own?

We number the guests from ~1~ to ~n~, and the hat of guest ~i~ bears the number ~i~. A distribution of the hats is therefore a permutation of the numbers from ~1~ to ~n~. We assume that all distributions are equally likely. A **derangement** is a distribution in which no guest has their own hat. Let $D(n)$ be the number of derangements and $p(n)$ the probability that the distribution is a derangement.

1. Count the derangements.
   a. Find $D(1)$, $D(2)$ and $D(3)$.
   b. Show that $D(n)=(n-1)\left(D(n-1)+D(n-2)\right)$ for every integer $n\geqslant3$. *Hint.* Guest ~n~ takes the hat of another guest, denoted by ~k~. Consider two cases, according to whether or not guest ~k~ takes hat ~n~.
   c. Calculate $D(10)$ and $p(10)$.
2. Show that $D(n)=nD(n-1)+(-1)^n$ for every integer $n\geqslant2$. Deduce a relation between $p(n)$ and $p(n-1)$.
3. For every natural number ~n~, let $I(n)=\displaystyle\int_0^1 x^n\mathrm{e}^x\,\mathrm{d}x$.
   a. Find a relation between $I(n)$ and $I(n-1)$ for $n\geqslant1$. Deduce that, for every integer $n\geqslant1$:

      $$p(n)=\dfrac{1}{\mathrm{e}}+\dfrac{(-1)^n\,I(n)}{\mathrm{e}\times n!}$$

   b. Find the limit of $p(n)$ as ~n~ tends to $+\infty$, and give an upper bound for the distance between $p(n)$ and this limit. The party has ~10~ guests, or $10\,000$: what difference does it make?
4. Calculate the average number of guests who take back their own hat. *Hint.* Write this number as a sum of random variables, one per guest, each equal to ~0~ or ~1~.

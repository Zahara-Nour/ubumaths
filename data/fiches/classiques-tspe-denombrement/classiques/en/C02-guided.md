On arriving at a party, ~n~ guests left their hats in the cloakroom, with $n\geqslant1$. On leaving, each of them takes a hat at random. What is the probability that nobody leaves with their own?

We number the guests from ~1~ to ~n~, and the hat of guest ~i~ bears the number ~i~. A distribution of the hats is therefore a permutation of the numbers from ~1~ to ~n~. We assume that all distributions are equally likely. A **derangement** is a distribution in which no guest has their own hat. Let $D(n)$ be the number of derangements and $p(n)$ the probability that the distribution is a derangement.

1. The small cases.
   a. How many distributions are there? Express $p(n)$ in terms of $D(n)$.
   b. Give $D(1)$ and $D(2)$. Write the list of derangements for ~n=3~, then give $D(3)$.
   c. For ~n=4~, write the list of derangements in which guest ~1~ takes hat ~2~. Deduce $D(4)$ and $p(4)$.
2. A relation. We assume $n\geqslant3$. In a derangement, guest ~n~ takes the hat of another guest, denoted by ~k~.
   a. How many possible values are there for ~k~?
   b. We fix ~k~. How many derangements are there in which guest ~k~ takes hat ~n~?
   c. We still fix ~k~. Show that there are $D(n-1)$ derangements in which guest ~k~ does not take hat ~n~. *Hint.* Set aside guest ~n~ and hat ~k~; for guest ~k~, hat ~n~ then plays the role of their own hat.
   d. Deduce that $D(n)=(n-1)\left(D(n-1)+D(n-2)\right)$. Calculate $D(5)$ and $D(6)$.
3. Step by step.
   a. Prove by induction that $D(n)=nD(n-1)+(-1)^n$ for every integer $n\geqslant2$.
   b. Deduce that $p(n)=p(n-1)+\dfrac{(-1)^n}{n!}$ for every integer $n\geqslant2$. Calculate $p(5)$ and $p(6)$, to the nearest ~0.0001~. What do you notice?
4. The limit. For every natural number ~n~, let $I(n)=\displaystyle\int_0^1 x^n\mathrm{e}^x\,\mathrm{d}x$.
   a. Calculate $I(0)$. Show that $I(n)=\mathrm{e}-nI(n-1)$ for every integer $n\geqslant1$. Deduce $I(1)$.
   b. Prove by induction that, for every integer $n\geqslant1$:

      $$p(n)=\dfrac{1}{\mathrm{e}}+\dfrac{(-1)^n\,I(n)}{\mathrm{e}\times n!}$$

   c. Show that $0\leqslant I(n)\leqslant\dfrac{\mathrm{e}}{n+1}$. Deduce that the distance between $p(n)$ and $\dfrac{1}{\mathrm{e}}$ is at most $\dfrac{1}{(n+1)!}$, then the limit of $p(n)$ as ~n~ tends to $+\infty$. The party has ~10~ guests, or $10\,000$: what difference does it make?
   d. Show that, for $n\geqslant2$, $D(n)$ is the integer nearest to $\dfrac{n!}{\mathrm{e}}$. Deduce $D(10)$ with a calculator.
5. How many guests, on average, take back their own hat? For each guest ~i~, let $X_i$ be the random variable equal to ~1~ if they have their own hat and ~0~ otherwise. Let ~X~ be the number of guests who have their own hat.
   a. Show that $P(X_i=1)=\dfrac{1}{n}$, then calculate $E(X_i)$.
   b. Express ~X~ in terms of $X_1$, $X_2$, …, $X_n$. Deduce $E(X)$. What do you notice?
6. Simulate. In Python, `shuffle(liste)` shuffles a list at random, all permutations being equally likely. The function `derangement(n)` must return `True` if the simulated distribution is a derangement, and `False` otherwise. The function `frequence(n, essais)` must return the frequency of derangements. Here the guests are numbered from ~0~ to ~n-1~. Fill in the dotted parts, then run `frequence(10, 10000)` and compare with question 4).

   ```python
   from random import shuffle

   def derangement(n):
       chapeaux = list(range(n))
       shuffle(chapeaux)
       for i in range(n):
           if chapeaux[i] == ......... :
               return False
       return .........

   def frequence(n, essais):
       total = 0
       for j in range(essais):
           if derangement(n):
               total = .........
       return .........
   ```

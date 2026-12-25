A gambler has ~k~ euros. In each game, he stakes €1: he wins €1 with probability ~p~ and loses €1 with probability ~q=1-p~, where ~0<p<1~. The games are independent. He stops as soon as he has nothing left (this is **ruin**) or as soon as he has ~N~ euros (this is his **goal**). What is the probability that he reaches his goal?

The numbers ~k~ and ~N~ are integers, with $N\geqslant2$ and $0\leqslant k\leqslant N$. Let $u_k$ be the probability of reaching ~N~ euros when the gambler has ~k~ euros. The number of games is not fixed in advance, which goes beyond the syllabus. We **assume** that these probabilities exist, that we can calculate with them as usual, and that the gambler always ends up stopping: the probability of playing forever is zero.

**The idea: look at the first game.** *Example.* We take ~N=4~, ~k=2~ and $p=\dfrac{1}{2}$. After the first game, the gambler has €3 or €1, with probability $\dfrac{1}{2}$ in each case. The following games do not depend on the first one: from then on, everything happens as if he were starting with €3 or with €1. So the probability of reaching €4 is $u_3$ in the first case and $u_1$ in the second. By the law of total probability:

$$u_2=\dfrac{1}{2}\times u_3+\dfrac{1}{2}\times u_1$$

1. The ruin equation.
   a. Explain why $u_0=0$ and $u_N=1$.
   b. Let ~k~ be an integer such that $1\leqslant k\leqslant N-1$. Let ~G~ be the event "winning the first game" and ~B~ the event "reaching the goal". Express $P_G(B)$ and $P_{\overline{G}}(B)$ in terms of the sequence $(u_k)$.
   c. Deduce the **ruin equation**:

      $$u_k=p\,u_{k+1}+q\,u_{k-1}$$

2. Practice. We take ~N=4~ and $p=\dfrac{1}{2}$. Write the ruin equation for ~k=1~, ~k=2~ and ~k=3~, then work out $u_1$, $u_2$ and $u_3$.
3. The fair game. We take $p=\dfrac{1}{2}$, and any ~N~.
   a. Prove that $u_{k+1}-u_k=u_k-u_{k-1}$ for every integer ~k~ from ~1~ to ~N-1~. What can we deduce about the numbers $u_0$, $u_1$, …, $u_N$?
   b. Prove that $u_k=\dfrac{k}{N}$.
4. The unfair game. We now assume that $p\neq\dfrac{1}{2}$. Let $r=\dfrac{q}{p}$ and, for every integer ~k~ from ~0~ to ~N-1~, let $d_k=u_{k+1}-u_k$.
   a. Explain why $r\neq1$. By writing $u_k=p\,u_k+q\,u_k$ in the ruin equation, prove that $d_k=r\,d_{k-1}$ for every integer ~k~ from ~1~ to ~N-1~. Deduce $d_k$ in terms of $d_0$, ~r~ and ~k~.
   b. Let ~k~ be an integer from ~1~ to ~N~. Simplify the sum $d_0+d_1+\ldots+d_{k-1}$, then prove that:

      $$u_k=d_0\times\dfrac{1-r^k}{1-r}$$

   c. Using $u_N=1$, work out $d_0$, then prove that:

      $$u_k=\dfrac{1-r^k}{1-r^N}$$

5. At the roulette table. The gambler stakes €1 on "red" in each game. The roulette wheel has ~37~ pockets, ~18~ of which are red: he wins €1 with probability $p=\dfrac{18}{37}$ and loses €1 otherwise.
   a. Prove that $r=\dfrac{19}{18}$.
   b. The gambler wants to double his money. Work out the probability that he succeeds if he starts with €10, with €50, then with €100. What would a fair game give in each of these cases?
   c. The gambler can also stake everything on "red" in one go. What is then the probability of doubling his money? Compare with question 5) b) and conclude.
6. Checking with a simulation. In Python, `random()` returns a random number between ~0~ and ~1~, which is less than ~p~ with probability ~p~. The function `jeu(k, N, p)` (*jeu* means game) must simulate the games until the gambler stops and return the final amount of money, `fortune`. The function `frequence(k, N, p, n)` returns the frequency of goals reached (*buts* means goals) over ~n~ trials. Fill in the dotted gaps, run `frequence(10, 20, 18 / 37, 1000)` and compare with question 5) b).

   ```python
   from random import random

   def jeu(k, N, p):
       fortune = k
       while ............ :
           if random() < p:
               fortune = ............
           else:
               fortune = ............
       return fortune

   def frequence(k, N, p, n):
       buts = 0
       for i in range(n):
           if jeu(k, N, p) == N:
               buts = buts + 1
       return buts / n
   ```

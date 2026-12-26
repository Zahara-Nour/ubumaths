All the paths have the same probability, but many lead to the middle and very few lead to the edges: so everything comes down to counting paths.

1.
   a. RLRR has three bounces to the right: ~X=3~, and the figure shows that the ball lands in bin ~3~. LLRL has only one bounce to the right: ~X=1~, and the ball lands in bin ~1~.

   b. A ball that always bounces to the left lands in bin ~0~. Each time a bounce to the left is replaced with a bounce to the right, the ball ends up one bin further to the right. So, with ~X~ bounces to the right, it lands in bin **number ~X~**.

   c. The bounces are independent, and each one has probability $\dfrac{1}{2}$. We multiply ~n~ factors equal to $\dfrac{1}{2}$: the probability of a given path is $\dfrac{1}{2^n}$. **All the paths have the same probability.**

2.
   a. For ~2~ bounces, only LL has no bounce to the right and only RR has two: $\dbinom{2}{0}=1$ and $\dbinom{2}{2}=1$.

      For ~3~ bounces, we sort the ~8~ paths by the number of bounces to the right:

      - none: LLL;
      - one: RLL, LRL, LLR;
      - two: RRL, RLR, LRR;
      - three: RRR.

      So **$\dbinom{3}{0}=1$, $\dbinom{3}{1}=3$, $\dbinom{3}{2}=3$ and $\dbinom{3}{3}=1$**.

   b. Only one path has no bounce to the right: the one that always goes left. Only one path has ~n~ bounces to the right: the one that always goes right. So $\dbinom{n}{0}=1$ and $\dbinom{n}{n}=1$.

3.
   a. If the last bounce is to the right, there are ~k-1~ bounces to the right among the first ~n-1~. If it is to the left, the ~k~ bounces to the right are all among the first ~n-1~.

   b. So there are $\dbinom{n-1}{k-1}$ paths that end with a bounce to the right, and $\dbinom{n-1}{k}$ that end with a bounce to the left. Each path is in exactly one of these two groups, so we add:

      $$\dbinom{n}{k}=\dbinom{n-1}{k-1}+\dbinom{n-1}{k}$$

   c. The edges are equal to ~1~. Inside, we add two neighbouring numbers from the row above: for example, $\dbinom{4}{2}=3+3=6$.

      | $n$ | $k=0$ | $k=1$ | $k=2$ | $k=3$ | $k=4$ |
      | --- | --- | --- | --- | --- | --- |
      | $1$ | $1$ | $1$ | | | |
      | $2$ | $1$ | $2$ | $1$ | | |
      | $3$ | $1$ | $3$ | $3$ | $1$ | |
      | $4$ | $1$ | $4$ | $6$ | $4$ | $1$ |

4.
   a. The event ~X=k~ is made up of the $\dbinom{n}{k}$ paths that have ~k~ bounces to the right. Each of them has probability $\dfrac{1}{2^n}$. We add these equal probabilities: $P(X=k)=\dfrac{1}{2^n}\dbinom{n}{k}$.

   b. For ~n=4~, we divide row ~4~ of the triangle by ~2^4=16~:

      | $k$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $P(X=k)$ | $\dfrac{1}{16}$ | $\dfrac{4}{16}$ | $\dfrac{6}{16}$ | $\dfrac{4}{16}$ | $\dfrac{1}{16}$ |

      The most likely bin is the middle one, **bin ~2~**.

   c. We extend Pascal's triangle, row by row:

      - row ~5~: ~1~, ~5~, ~10~, ~10~, ~5~, ~1~;
      - row ~6~: ~1~, ~6~, ~15~, ~20~, ~15~, ~6~, ~1~;
      - row ~7~: ~1~, ~7~, ~21~, ~35~, ~35~, ~21~, ~7~, ~1~;
      - row ~8~: ~1~, ~8~, ~28~, ~56~, ~70~, ~56~, ~28~, ~8~, ~1~.

      Since ~2^8=256~:

      $$\begin{align*} P(X=4) &= \dfrac{70}{256}=\dfrac{35}{128}\approx0.273 \\ P(3\leqslant X\leqslant5) &= \dfrac{56+70+56}{256} \\ &= \dfrac{182}{256}=\dfrac{91}{128}\approx0.711 \end{align*}$$

      **The ball lands in one of the three central bins about ~7~ times out of ~10~.**

   d. We divide row ~8~ by ~256~.

      ```barres
      titre: Distribution of X for n = 8
      axes: value of X ; probability (in %)
      0 = 0.4 %
      1 = 3.1 %
      2 = 10.9 %
      3 = 21.9 %
      4 = 27.3 %
      5 = 21.9 %
      6 = 10.9 %
      7 = 3.1 %
      8 = 0.4 %
      valeurs: oui
      ```

      The bar chart is symmetrical, high in the middle and low at the edges: it is **bell-shaped**.

   e. We expect $1000\times\dfrac{70}{256}\approx273$: **about ~273~ balls in the middle bin**. This is an average: the number observed changes a little from one experiment to the next.

5.
   a. $Y_i$ is equal to ~1~ with probability $\dfrac{1}{2}$ and to ~0~ with probability $\dfrac{1}{2}$, so $E(Y_i)=1\times\dfrac{1}{2}+0\times\dfrac{1}{2}=\dfrac{1}{2}$.

      Adding up the $Y_i$ counts ~1~ for each bounce to the right: $X=Y_1+Y_2+\ldots+Y_n$. By linearity of the expected value, $E(X)$ is the sum of ~n~ numbers equal to $\dfrac{1}{2}$:

      $$E(X)=\dfrac{n}{2}$$

   b. With the distribution found for ~n=4~:

      $$\begin{align*} E(X) &= \dfrac{0\times1+1\times4+2\times6+3\times4+4\times1}{16} \\ &= \dfrac{32}{16}=2 \end{align*}$$

      This is indeed $\dfrac{4}{2}$.

6.
   a. For RLRR, we multiply $p\times(1-p)\times p\times p=p^3(1-p)$. For LRRR, we multiply $(1-p)\times p\times p\times p=p^3(1-p)$. **The two probabilities are equal**: the order of the bounces does not change the product.

   b. A path with ~k~ bounces to the right has ~n-k~ bounces to the left. The bounces are independent, so its probability is the product of ~k~ factors ~p~ and ~n-k~ factors ~1-p~, that is $p^k(1-p)^{n-k}$, whatever the order. The event ~X=k~ is made up of $\dbinom{n}{k}$ paths of this kind. We add their probabilities:

      $$P(X=k)=\dbinom{n}{k}p^k(1-p)^{n-k}$$

   c. For ~n=4~ and ~p=0.6~, we have ~1-p=0.4~. For example, $P(X=3)=4\times0.6^3\times0.4=0.3456$.

      | $k$ | $P(X=k)$ |
      | --- | --- |
      | $0$ | $1\times0.4^4=0.0256$ |
      | $1$ | $4\times0.6\times0.4^3=0.1536$ |
      | $2$ | $6\times0.6^2\times0.4^2=0.3456$ |
      | $3$ | $4\times0.6^3\times0.4=0.3456$ |
      | $4$ | $1\times0.6^4=0.1296$ |

      The sum of these probabilities is indeed equal to ~1~. We multiply each value by its probability (the value ~0~ contributes nothing), then add:

      $$\begin{align*} E(X) &= 0.1536+0.6912+1.0368+0.5184 \\ &= 2.4 \end{align*}$$

      We get $4\times0.6=2.4$ again. This makes sense: each bounce now counts for ~0.6~ on average, so, by linearity, $E(X)=np$.

7. The ball goes to the right when `random()` returns a number less than ~p~; we then add ~1~ to the number of the bin.

   ```python
   from random import random

   def bille(n, p):
       x = 0
       for i in range(n):
           if random() < p:
               x = x + 1
       return x

   def planche(n, p, b):
       cases = [0] * (n + 1)
       for i in range(b):
           x = bille(n, p)
           cases[x] = cases[x] + 1
       return cases
   ```

   The result changes with each run. For example, `planche(8, 0.5, 1000)` returned `[2, 27, 123, 224, 272, 200, 113, 32, 7]`. Here the middle bin contains ~272~ balls, a number close to the ~273~ expected.

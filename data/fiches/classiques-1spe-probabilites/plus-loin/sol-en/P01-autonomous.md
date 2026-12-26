All the paths have the same probability, but many lead to the middle and very few lead to the edges: so everything comes down to counting paths.

1. We sort the ~8~ paths of ~3~ bounces by the number of bounces to the right:

   - none: LLL;
   - one: RLL, LRL, LLR;
   - two: RRL, RLR, LRR;
   - three: RRR.

   So row ~3~ of the triangle is **~1~, ~3~, ~3~, ~1~**.

   For ~n~ bounces, only one path always goes left and only one always goes right: $\dbinom{n}{0}=1$ and $\dbinom{n}{n}=1$.

2. We consider the paths of ~n~ bounces, ~k~ of which are to the right.

   - If the last bounce is to the right, the first ~n-1~ contain ~k-1~ bounces to the right: there are $\dbinom{n-1}{k-1}$ paths of this kind.
   - If the last bounce is to the left, the first ~n-1~ contain ~k~ bounces to the right: there are $\dbinom{n-1}{k}$ paths of this kind.

   Each path is in exactly one of these two groups, so we add:

   $$\dbinom{n}{k}=\dbinom{n-1}{k-1}+\dbinom{n-1}{k}$$

   The edges of the triangle are equal to ~1~. Inside, each number is the sum of two neighbouring numbers from the row above:

   - row ~4~: ~1~, ~4~, ~6~, ~4~, ~1~;
   - row ~5~: ~1~, ~5~, ~10~, ~10~, ~5~, ~1~;
   - row ~6~: ~1~, ~6~, ~15~, ~20~, ~15~, ~6~, ~1~;
   - row ~7~: ~1~, ~7~, ~21~, ~35~, ~35~, ~21~, ~7~, ~1~;
   - row ~8~: ~1~, ~8~, ~28~, ~56~, ~70~, ~56~, ~28~, ~8~, ~1~.

3. **Distribution of ~X~.** The bounces are independent, so each path has probability $\dfrac{1}{2^n}$, the product of ~n~ factors equal to $\dfrac{1}{2}$. The event ~X=k~ is made up of $\dbinom{n}{k}$ paths. For every integer ~k~ from ~0~ to ~n~:

   $$P(X=k)=\dfrac{1}{2^n}\dbinom{n}{k}$$

   **Case ~n=8~.** Since ~2^8=256~:

   $$\begin{align*} P(X=4) &= \dfrac{70}{256}=\dfrac{35}{128}\approx0.273 \\ P(3\leqslant X\leqslant5) &= \dfrac{56+70+56}{256} \\ &= \dfrac{182}{256}=\dfrac{91}{128}\approx0.711 \end{align*}$$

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

   The bar chart is symmetrical, high in the middle and low at the edges: it is bell-shaped. **The most likely bin is the middle one.** With ~1000~ balls, we expect $1000\times\dfrac{70}{256}\approx273$ balls there, that is **about ~273~**.

   **The expected value.** For each row ~i~, let $Y_i$ be the random variable equal to ~1~ if the bounce is to the right and to ~0~ otherwise. Then $E(Y_i)=\dfrac{1}{2}$ and $X=Y_1+Y_2+\ldots+Y_n$. By linearity of the expected value:

   $$E(X)=\dfrac{n}{2}$$

4. A path with ~k~ bounces to the right has ~n-k~ bounces to the left. The bounces are independent, so its probability is $p^k(1-p)^{n-k}$, whatever the order of the bounces. There are $\dbinom{n}{k}$ paths of this kind, and we add their probabilities:

   $$P(X=k)=\dbinom{n}{k}p^k(1-p)^{n-k}$$

   For ~n=4~ and ~p=0.6~:

   | $k$ | $P(X=k)$ |
   | --- | --- |
   | $0$ | $1\times0.4^4=0.0256$ |
   | $1$ | $4\times0.6\times0.4^3=0.1536$ |
   | $2$ | $6\times0.6^2\times0.4^2=0.3456$ |
   | $3$ | $4\times0.6^3\times0.4=0.3456$ |
   | $4$ | $1\times0.6^4=0.1296$ |

   Each bounce now counts for ~0.6~ on average. By linearity, **$E(X)=4\times0.6=2.4$**, which the calculation from the distribution confirms.

   For the simulation, `random()` returns a random number between ~0~ and ~1~: it is less than ~p~ with probability ~p~.

   ```python
   from random import random

   def planche(n, p, b):
       cases = [0] * (n + 1)
       for i in range(b):
           x = 0
           for j in range(n):
               if random() < p:
                   x = x + 1
           cases[x] = cases[x] + 1
       return cases
   ```

   The result changes with each run. For example, `planche(8, 0.5, 1000)` returned `[2, 27, 123, 224, 272, 200, 113, 32, 7]`. Here the middle bin contains ~272~ balls, a number close to the ~273~ expected.

A Galton board is an upright board studded with nails. A ball is dropped at the top. At each row, it hits a nail, then bounces to the left or to the right, with probability $\dfrac{1}{2}$ on each side, independently of the previous bounces. After ~n~ rows, it falls into one of the bins, numbered from ~0~ to ~n~ from left to right. Where is the ball most likely to land?

```figure
fenetre: -3 ; 3 ; -0.5 ; 5.1
description: Galton board with 4 rows of nails: 1 nail at the top, then 2, 3 and 4 nails. At the bottom, 5 bins numbered from 0 to 4, from left to right. An orange path bounces right, left, right, then right, and ends in bin 3.
---
C1 = point(0, 4, etiquette="aucune", couleur="noir")
C2 = point(-0.5, 3.2, etiquette="aucune", couleur="noir")
C3 = point(0.5, 3.2, etiquette="aucune", couleur="noir")
C4 = point(-1, 2.4, etiquette="aucune", couleur="noir")
C5 = point(0, 2.4, etiquette="aucune", couleur="noir")
C6 = point(1, 2.4, etiquette="aucune", couleur="noir")
C7 = point(-1.5, 1.6, etiquette="aucune", couleur="noir")
C8 = point(-0.5, 1.6, etiquette="aucune", couleur="noir")
C9 = point(0.5, 1.6, etiquette="aucune", couleur="noir")
C10 = point(1.5, 1.6, etiquette="aucune", couleur="noir")
segment(point(-2.5, 0, visible=faux), point(2.5, 0, visible=faux), couleur="noir")
segment(point(-2.5, 0, visible=faux), point(-2.5, 1.1, visible=faux), couleur="noir")
segment(point(-1.5, 0, visible=faux), point(-1.5, 1.1, visible=faux), couleur="noir")
segment(point(-0.5, 0, visible=faux), point(-0.5, 1.1, visible=faux), couleur="noir")
segment(point(0.5, 0, visible=faux), point(0.5, 1.1, visible=faux), couleur="noir")
segment(point(1.5, 0, visible=faux), point(1.5, 1.1, visible=faux), couleur="noir")
segment(point(2.5, 0, visible=faux), point(2.5, 1.1, visible=faux), couleur="noir")
segment(point(0, 4.9, visible=faux), point(0, 4.14, visible=faux), couleur="orange", epaisseur=2)
segment(point(0, 4.14, visible=faux), point(0.5, 3.34, visible=faux), couleur="orange", epaisseur=2)
segment(point(0.5, 3.34, visible=faux), point(0, 2.54, visible=faux), couleur="orange", epaisseur=2)
segment(point(0, 2.54, visible=faux), point(0.5, 1.74, visible=faux), couleur="orange", epaisseur=2)
segment(point(0.5, 1.74, visible=faux), point(1, 0.9, visible=faux), couleur="orange", epaisseur=2)
segment(point(1, 0.9, visible=faux), point(1, 0.3, visible=faux), couleur="orange", epaisseur=2)
texte(-2, -0.25, "0", couleur="noir")
texte(-1, -0.25, "1", couleur="noir")
texte(0, -0.25, "2", couleur="noir")
texte(1, -0.25, "3", couleur="noir")
texte(2, -0.25, "4", couleur="noir")
```

Let ~X~ be the number of times the ball bounces to the right.

1. Understanding the board.
   a. The orange path in the figure is "right, left, right, right", written RLRR. Give the value of ~X~ and the number of the bin for this path, then for the path LLRL.
   b. Explain why ~X~ is always equal to the number of the bin in which the ball lands.
   c. Remember that, for independent trials, probabilities are multiplied along a path. What is the probability of a given path of ~n~ bounces?
2. A new tool: counting paths.

   The number of paths of ~n~ bounces, exactly ~k~ of which are to the right, is written $\dbinom{n}{k}$ and is read "~n~ choose ~k~": we choose the positions of the ~k~ bounces to the right among the ~n~ bounces. *Example.* The paths of ~2~ bounces are LL, LR, RL and RR. Two of them have exactly one bounce to the right, so $\dbinom{2}{1}=2$.

   a. Practice. Give $\dbinom{2}{0}$ and $\dbinom{2}{2}$. List the ~8~ paths of ~3~ bounces, then deduce $\dbinom{3}{0}$, $\dbinom{3}{1}$, $\dbinom{3}{2}$ and $\dbinom{3}{3}$.
   b. Explain why $\dbinom{n}{0}=1$ and $\dbinom{n}{n}=1$ for every integer ~n>=1~.
3. Counting without a list. Let ~n~ and ~k~ be two integers such that $n\geqslant2$ and $1\leqslant k\leqslant n-1$. We consider the paths of ~n~ bounces, ~k~ of which are to the right.
   a. If the last bounce is to the right, how many of the first ~n-1~ bounces are to the right? What if the last bounce is to the left?
   b. Deduce that:

      $$\dbinom{n}{k}=\dbinom{n-1}{k-1}+\dbinom{n-1}{k}$$

   c. These numbers are arranged in a table, **Pascal's triangle**: $\dbinom{n}{k}$ is written in row ~n~, in column ~k~. By question 3) b), a number inside the triangle is the sum of the number just above it and of the one to the left of that number. Complete rows ~3~ and ~4~.

      | $n$ | $k=0$ | $k=1$ | $k=2$ | $k=3$ | $k=4$ |
      | --- | --- | --- | --- | --- | --- |
      | $1$ | $1$ | $1$ | | | |
      | $2$ | $1$ | $2$ | $1$ | | |
      | $3$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ | |
      | $4$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ |

4. The probability distribution of ~X~.
   a. Explain why $P(X=k)=\dfrac{1}{2^n}\dbinom{n}{k}$ for every integer ~k~ from ~0~ to ~n~.
   b. Give the distribution of ~X~ for ~n=4~. Which bin is the most likely?
   c. Extend Pascal's triangle down to row ~8~. For ~n=8~, work out $P(X=4)$ and $P(3\leqslant X\leqslant5)$.
   d. Draw a bar chart of the distribution of ~X~ for ~n=8~. Describe its shape.
   e. ~1000~ balls are dropped on a board with ~8~ rows. How many balls can we expect to find in the middle bin?
5. The expected value of ~X~. For each row ~i~, let $Y_i$ be the random variable equal to ~1~ if the bounce is to the right and to ~0~ otherwise.
   a. Work out $E(Y_i)$. Express ~X~ in terms of $Y_1$, $Y_2$, …, $Y_n$, and deduce $E(X)$ in terms of ~n~.
   b. Check this result for ~n=4~ using the distribution found in question 4) b).
6. The tilted board. The ball now bounces to the right with probability ~p~, where ~0<p<1~, and to the left with probability ~1-p~.
   a. For ~n=4~, express in terms of ~p~ the probability of the path RLRR, then that of the path LRRR. What do you notice?
   b. Prove that, for every integer ~k~ from ~0~ to ~n~:

      $$P(X=k)=\dbinom{n}{k}p^k(1-p)^{n-k}$$

      We say that ~X~ follows the **binomial distribution** with parameters ~n~ and ~p~. It is studied in the final year.

   c. Give the distribution of ~X~ for ~n=4~ and ~p=0.6~. Work out $E(X)$ from this distribution, then compare with $4\times0.6$.
7. Simulating the board. In Python, `random()` returns a random number between ~0~ and ~1~, which is less than ~p~ with probability ~p~. The instruction `[0] * (n + 1)` creates a list of ~n+1~ zeros. The function `bille(n, p)` (*bille* means ball) must return the number of the bin in which one ball lands, and `planche(n, p, b)` (*planche* means board) the list of the numbers of balls in each bin (*cases* means bins) when ~b~ balls are dropped. Fill in the dotted gaps, then run `planche(8, 0.5, 1000)`. Compare with question 4) e).

   ```python
   from random import random

   def bille(n, p):
       x = 0
       for i in range(n):
           if random() < ......... :
               x = .........
       return x

   def planche(n, p, b):
       cases = [0] * (n + 1)
       for i in range(b):
           x = .........
           cases[x] = cases[x] + 1
       return cases
   ```

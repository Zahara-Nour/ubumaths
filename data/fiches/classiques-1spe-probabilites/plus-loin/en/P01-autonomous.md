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

Let ~X~ be the number of bounces to the right. The orange path, "right, left, right, right", is written RLRR: it has ~3~ bounces to the right and ends in bin ~3~. In the same way, ~X~ is always the number of the bin, because each bounce to the right moves the ball one more bin to the right.

**A new tool.** The number of paths of ~n~ bounces, exactly ~k~ of which are to the right, is written $\dbinom{n}{k}$ and is read "~n~ choose ~k~". *Example.* The paths of ~2~ bounces are LL, LR, RL and RR. Two of them have exactly one bounce to the right, so $\dbinom{2}{1}=2$. In the same way, $\dbinom{2}{0}=1$ (LL) and $\dbinom{2}{2}=1$ (RR).

These numbers are arranged in a table, **Pascal's triangle**: $\dbinom{n}{k}$ is written in row ~n~, in column ~k~.

| $n$ | $k=0$ | $k=1$ | $k=2$ | $k=3$ |
| --- | --- | --- | --- | --- |
| $1$ | $1$ | $1$ | | |
| $2$ | $1$ | $2$ | $1$ | |
| $3$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ |

1. Practice. List the paths of ~3~ bounces and complete row ~3~ of the triangle. Give, for every integer ~n>=1~, the values of $\dbinom{n}{0}$ and $\dbinom{n}{n}$.
2. By sorting the paths according to their last bounce, prove that, for $n\geqslant2$ and $1\leqslant k\leqslant n-1$:

   $$\dbinom{n}{k}=\dbinom{n-1}{k-1}+\dbinom{n-1}{k}$$

   Deduce rows ~4~ to ~8~ of the triangle.
3. Remember that, for independent trials, probabilities are multiplied along a path. Express $P(X=k)$ in terms of ~n~ and ~k~. For ~n=8~, work out $P(X=4)$ and $P(3\leqslant X\leqslant5)$, draw a bar chart of the distribution of ~X~, and predict the number of balls in the middle bin when ~1000~ balls are dropped. By writing ~X~ as a sum of random variables equal to ~0~ or ~1~, express $E(X)$ in terms of ~n~.
4. The board is tilted: the ball now bounces to the right with probability ~p~, where ~0<p<1~. Prove that:

   $$P(X=k)=\dbinom{n}{k}p^k(1-p)^{n-k}$$

   We say that ~X~ follows the **binomial distribution** with parameters ~n~ and ~p~; it is studied in the final year. Give this distribution and its expected value for ~n=4~ and ~p=0.6~. Write a Python function `planche(n, p, b)` (*planche* means board) that simulates the fall of ~b~ balls and returns the list of the numbers of balls in each bin. Remember that `random()` returns a random number between ~0~ and ~1~, and that `[0] * (n + 1)` creates a list of ~n+1~ zeros.

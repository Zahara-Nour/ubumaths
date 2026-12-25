This problem comes from a Chinese book of the 5th century, written by Zhang Qiujian. A rooster is worth ~5~ coins, a hen ~3~ coins, and three chicks ~1~ coin. Chicks are sold in threes. With exactly ~100~ coins, we buy exactly ~100~ fowls. How many roosters, hens and chicks do we buy? One of these numbers may be zero.

**A new idea.** There are three unknowns, but only two equations. We eliminate one unknown, then use the fact that the numbers we want are **integers**.

*Example.* We buy ~10~ pieces of fruit for ~22~ coins: ~a~ mangoes at ~4~ coins each, ~b~ apples at ~3~ coins each and ~c~ plums at ~1~ coin each. The numbers ~a~, ~b~ and ~c~ are natural numbers, with ~a+b+c=10~ and ~4a+3b+c=22~.

**Step 1: eliminate one unknown.** The first equation gives ~c=10-a-b~. We replace ~c~ in the second one:

$$\begin{align*} 4a+3b+(10-a-b) &= 22 \\ 3a+2b &= 12 \end{align*}$$

**Step 2: use the integers.** We have ~3a=12-2b=2(6-b)~, so ~3a~ is a multiple of ~2~. So is the number ~2a~, and it differs from ~3a~ only by ~a~. Now ~a=3a-2a~: this is the difference of two multiples of ~2~, so ~a~ is a multiple of ~2~.

**Step 3: try the possible values.** Since $b\geqslant0$, we have $3a\leqslant12$, so $a\leqslant4$. This leaves ~a=0~, ~a=2~ or ~a=4~. We work out ~b~, then ~c~:

| $a$ | $b$ | $c$ |
| --- | --- | --- |
| $0$ | $6$ | $4$ |
| $2$ | $3$ | $5$ |
| $4$ | $0$ | $6$ |

We check each row in the two original equations: there are three solutions.

1. Let ~x~ be the number of roosters, ~y~ the number of hens and ~z~ the number of chicks. Write two equations, then show that ~7x+4y=100~.
2. Find all the solutions of the problem of the hundred fowls, and prove that there are no others. How many of them have at least one rooster?
3. An ox is worth ~10~ coins, a pig ~3~ coins, and two sheep ~1~ coin. Sheep are sold in twos. With exactly ~100~ coins, we buy exactly ~100~ animals: ~u~ oxen, ~v~ pigs and ~w~ sheep. Find all the solutions. How many of them have at least one animal of each kind?
4. We stick stamps on a letter to make an exact amount.
   a. With only ~6~ cent stamps and ~9~ cent stamps, can we make ~100~ cents? Justify.
   b. With only ~3~ cent stamps and ~5~ cent stamps, which whole amounts, from ~1~ cent upwards, are impossible? Prove that the list is complete. You may look for three consecutive possible amounts, then add ~3~ cent stamps.

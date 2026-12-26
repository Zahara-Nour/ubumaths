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

1. Setting up the equations. Let ~x~ be the number of roosters, ~y~ the number of hens and ~z~ the number of chicks.
   a. In which set of numbers do we look for ~x~, ~y~ and ~z~? Write two equations: one for the number of fowls, one for the price.
   b. Check that ~4~ roosters, ~18~ hens and ~78~ chicks work.
2. Eliminating one unknown.
   a. Express ~z~ in terms of ~x~ and ~y~.
   b. Replace ~z~ in the price equation, then show that ~7x+4y=100~.
   c. Let us forget the fowls for a moment: ~x~ and ~y~ are two real numbers. Express ~y~ in terms of ~x~, then work out ~y~ for ~x=1~ and for ~x=2~. How many real solutions does the equation ~7x+4y=100~ have?
3. Using the integers. Once again, ~x~, ~y~ and ~z~ are natural numbers.
   a. Show that ~7x~ is a multiple of ~4~.
   b. Work out ~8x-7x~. Deduce that ~x~ is a multiple of ~4~.
   c. We write ~x=4k~, where ~k~ is a natural number. Express ~y~, then ~z~, in terms of ~k~.
4. Finding all the solutions.
   a. The number ~y~ cannot be negative. What are the possible values of ~k~?
   b. Give all the solutions of the problem, and check that they work. How many of them have at least one rooster?
   c. The program below tries all the useful values of ~x~ and ~y~. Remember that `range(21)` gives the integers from ~0~ to ~20~. For each value of `x`, the second loop tries all the values of `y`. Explain the choice of ~21~ and ~34~, then run the program and compare.

      ```python
      for x in range(21):
          for y in range(34):
              z = 100 - x - y
              if 7 * x + 4 * y == 100:
                  print(x, y, z)
      ```

5. Other animals. An ox is worth ~10~ coins, a pig ~3~ coins, and two sheep ~1~ coin. Sheep are sold in twos. With exactly ~100~ coins, we buy exactly ~100~ animals: ~u~ oxen, ~v~ pigs and ~w~ sheep.
   a. Write two equations, then show that ~19u+5v=100~.
   b. Show that ~u~ is a multiple of ~5~. You may work out ~20u-19u~.
   c. Find all the solutions. How many of them have at least one animal of each kind?
   d. Adapt the program in question 4) c) to this problem, then run it.
6. Possible or impossible? We stick stamps on a letter to make an exact amount.
   a. We only have ~6~ cent stamps and ~9~ cent stamps. With ~m~ stamps at ~6~ cents and ~p~ stamps at ~9~ cents, can we make ~100~ cents? Justify.
   b. Now we only have ~3~ cent stamps and ~5~ cent stamps. Among the whole amounts from ~1~ to ~10~ cents, which ones are impossible?
   c. Prove that all whole amounts greater than ~10~ cents are possible. You may start from three consecutive possible amounts, and add ~3~ cent stamps.

The idea is to eliminate one unknown, then to use multiples: among infinitely many real solutions, **very few are integers**.

1.
   a. We are counting animals: ~x~, ~y~ and ~z~ are **natural numbers**. Moreover, ~z~ is a multiple of ~3~, because chicks are sold in threes.

      There are ~100~ fowls: **~x+y+z=100~**.

      Three chicks are worth ~1~ coin, so ~z~ chicks are worth $\dfrac{z}{3}$ coins. The total price is ~100~ coins:

      $$5x+3y+\dfrac{z}{3}=100$$

   b. We have ~4+18+78=100~ fowls. The number ~78~ is a multiple of ~3~, and the price is:

      $$\begin{align*} 5\times4+3\times18+\dfrac{78}{3} &= 20+54+26 \\ &= 100 \end{align*}$$

      **This purchase works.**

2.
   a. The first equation gives **~z=100-x-y~**.

   b. We first multiply the price equation by ~3~, to get rid of the fraction. We then replace ~z~:

      $$\begin{align*} 15x+9y+z &= 300 \\ 15x+9y+(100-x-y) &= 300 \\ 14x+8y+100 &= 300 \\ 14x+8y &= 200 \end{align*}$$

      We divide both sides by ~2~: **~7x+4y=100~**.

   c. We make ~y~ the subject:

      $$\begin{align*} 4y &= 100-7x \\ y &= 25-\dfrac{7x}{4} \end{align*}$$

      For ~x=1~, we find ~y=25-1.75=23.25~. For ~x=2~, we find ~y=25-3.5=21.5~.

      Each real number ~x~ gives a value of ~y~: the equation has **infinitely many real solutions**. But these two do not work for fowls, because ~23.25~ and ~21.5~ are not integers.

3.
   a. We have:

      $$7x=100-4y=4(25-y)$$

      Since ~25-y~ is an integer, **~7x~ is a multiple of ~4~**.

   b. We have ~8x-7x=x~. The number $8x=4\times2x$ is a multiple of ~4~, and so is ~7x~. The difference of two multiples of ~4~ is a multiple of ~4~, so **~x~ is a multiple of ~4~**.

   c. We replace ~x~ by ~4k~ in the equation ~7x+4y=100~:

      $$\begin{align*} 28k+4y &= 100 \\ 4y &= 100-28k \\ y &= 25-7k \end{align*}$$

      We then work out ~z~:

      $$\begin{align*} z &= 100-x-y \\ &= 100-4k-(25-7k) \\ &= 75+3k \end{align*}$$

      So **~y=25-7k~ and ~z=75+3k~**.

4.
   a. We solve the inequality:

      $$\begin{align*} 25-7k &\geqslant 0 \\ 25 &\geqslant 7k \\ k &\leqslant \dfrac{25}{7} \end{align*}$$

      Now $\dfrac{25}{7}\approx3.57$, and ~k~ is a natural number. The possible values are **~0~, ~1~, ~2~ and ~3~**.

   b. We work out ~x=4k~, ~y=25-7k~ and ~z=75+3k~:

      | $k$ | roosters $x$ | hens $y$ | chicks $z$ |
      | --- | --- | --- | --- |
      | $0$ | $0$ | $25$ | $75$ |
      | $1$ | $4$ | $18$ | $78$ |
      | $2$ | $8$ | $11$ | $81$ |
      | $3$ | $12$ | $4$ | $84$ |

      In each row, the total is ~100~ and ~z~ is a multiple of ~3~. We check the prices:

      $$\begin{align*} 0+75+25 &= 100 \\ 20+54+26 &= 100 \\ 40+33+27 &= 100 \\ 60+12+28 &= 100 \end{align*}$$

      So there are **four solutions**, and **three of them have at least one rooster**.

   c. The roosters cost at most ~100~ coins: $5x\leqslant100$, so $x\leqslant20$. The values from ~0~ to ~20~ are given by `range(21)`.

      Similarly, $3y\leqslant100$, so $y\leqslant\dfrac{100}{3}$. Since $\dfrac{100}{3}\approx33.3$, the integer ~y~ goes from ~0~ to ~33~: this is `range(34)`.

      The program prints `0 25 75`, `4 18 78`, `8 11 81` then `12 4 84`.

      **These are exactly the four solutions found by calculation.**

5.
   a. Two sheep are worth ~1~ coin, so ~w~ sheep are worth $\dfrac{w}{2}$ coins. The two equations are ~u+v+w=100~ and:

      $$10u+3v+\dfrac{w}{2}=100$$

      We multiply the second one by ~2~, then replace ~w~ by ~100-u-v~:

      $$\begin{align*} 20u+6v+w &= 200 \\ 20u+6v+(100-u-v) &= 200 \\ 19u+5v+100 &= 200 \\ 19u+5v &= 100 \end{align*}$$

   b. We have ~19u=100-5v=5(20-v)~, and ~20-v~ is an integer: ~19u~ is a multiple of ~5~. So is the number $20u=5\times4u$.

      Now ~20u-19u=u~: this is the difference of two multiples of ~5~. So **~u~ is a multiple of ~5~**.

   c. Since $v\geqslant0$, we have $19u\leqslant100$, so $u\leqslant\dfrac{100}{19}$. Now $\dfrac{100}{19}\approx5.26$: the only choice is ~u=0~ or ~u=5~.

      If ~u=0~, then ~5v=100~, so ~v=20~ and ~w=100-0-20=80~.

      If ~u=5~, then ~5v=100-95=5~, so ~v=1~ and ~w=100-5-1=94~.

      In both cases, ~w~ is even. We check the prices: ~0+60+40=100~ and ~50+3+47=100~.

      There are **two solutions**: ~20~ pigs and ~80~ sheep, or ~5~ oxen, ~1~ pig and ~94~ sheep. **Only one** has at least one animal of each kind: the second.

   d. We have $10u\leqslant100$, so $u\leqslant10$: we write `range(11)`. We have $3v\leqslant100$, as for the hens: we keep `range(34)`.

      ```python
      for u in range(11):
          for v in range(34):
              w = 100 - u - v
              if 19 * u + 5 * v == 100:
                  print(u, v, w)
      ```

      The program prints `0 20 80` then `5 1 94`.

      **We find the two solutions again.**

6.
   a. We want two natural numbers ~m~ and ~p~ such that ~6m+9p=100~. Now:

      $$6m+9p=3(2m+3p)$$

      So the amount we make is always a multiple of ~3~. But $100=3\times33+1$ is not a multiple of ~3~: **it is impossible**.

   b. With just one ~5~ cent stamp, we already go over ~4~ cents. So for ~1~, ~2~ and ~4~, we would need only ~3~ cent stamps. Now ~1~, ~2~ and ~4~ are not multiples of ~3~: these amounts are impossible.

      For ~7~, we use at most one ~5~ cent stamp. With such a stamp, ~2~ cents are left, which is impossible. Without it, ~7~ would have to be a multiple of ~3~, which is false.

      The other amounts are possible:

      $$\begin{align*} 3 &= 1\times3 \\ 5 &= 1\times5 \\ 6 &= 2\times3 \\ 8 &= 3+5 \\ 9 &= 3\times3 \\ 10 &= 2\times5 \end{align*}$$

      The impossible amounts are **~1~, ~2~, ~4~ and ~7~**.

   c. The amounts ~8~, ~9~ and ~10~ are possible and consecutive. Let ~n~ be an integer greater than ~10~. Let ~t~ be the quotient when ~n-8~ is divided by ~3~. The remainder is ~0~, ~1~ or ~2~. We consider three cases. If the remainder is ~0~, then ~n=8+3t~. If the remainder is ~1~, then ~n=9+3t~. If the remainder is ~2~, then ~n=10+3t~.

      In each case, we start from ~8~, ~9~ or ~10~ cents, and add ~t~ stamps at ~3~ cents. For example, $100=10+3\times30$: two ~5~ cent stamps and ~30~ stamps at ~3~ cents.

      **All whole amounts greater than ~10~ cents are possible.**

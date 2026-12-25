The idea is to eliminate one unknown, then to use multiples: among infinitely many real solutions, **very few are integers**.

1. The numbers ~x~, ~y~ and ~z~ are natural numbers, and ~z~ is a multiple of ~3~, because chicks are sold in threes. There are ~100~ fowls, so ~x+y+z=100~. Three chicks are worth ~1~ coin, so ~z~ chicks are worth $\dfrac{z}{3}$ coins. The total price gives:

   $$5x+3y+\dfrac{z}{3}=100$$

   We multiply this equation by ~3~, then replace ~z~ by ~100-x-y~:

   $$\begin{align*} 15x+9y+z &= 300 \\ 15x+9y+(100-x-y) &= 300 \\ 14x+8y &= 200 \\ 7x+4y &= 100 \end{align*}$$

2. **The number ~x~ is a multiple of ~4~.** We have ~7x=100-4y=4(25-y)~, and ~25-y~ is an integer: ~7x~ is a multiple of ~4~. So is the number $8x=4\times2x$. Now ~x=8x-7x~: this is the difference of two multiples of ~4~, so it is a multiple of ~4~.

   **The possible values.** We write ~x=4k~, where ~k~ is a natural number. Then:

   $$\begin{align*} 28k+4y &= 100 \\ y &= 25-7k \end{align*}$$

   We then work out ~z~:

   $$\begin{align*} z &= 100-4k-(25-7k) \\ &= 75+3k \end{align*}$$

   Since $y\geqslant0$, we have $7k\leqslant25$, so $k\leqslant\dfrac{25}{7}$. Now $\dfrac{25}{7}\approx3.57$: ~k~ is ~0~, ~1~, ~2~ or ~3~. There is no other possibility.

   | $k$ | roosters $x$ | hens $y$ | chicks $z$ |
   | --- | --- | --- | --- |
   | $0$ | $0$ | $25$ | $75$ |
   | $1$ | $4$ | $18$ | $78$ |
   | $2$ | $8$ | $11$ | $81$ |
   | $3$ | $12$ | $4$ | $84$ |

   **Check.** In each row, the total is ~100~ and ~z~ is a multiple of ~3~. The prices work too:

   $$\begin{align*} 0+75+25 &= 100 \\ 20+54+26 &= 100 \\ 40+33+27 &= 100 \\ 60+12+28 &= 100 \end{align*}$$

   So there are exactly **four solutions**, and **three of them have at least one rooster**.

3. **Setting up the equations.** The numbers ~u~, ~v~ and ~w~ are natural numbers, and ~w~ is even. We have ~u+v+w=100~ and:

   $$10u+3v+\dfrac{w}{2}=100$$

   We multiply the second equation by ~2~, then replace ~w~ by ~100-u-v~:

   $$\begin{align*} 20u+6v+w &= 200 \\ 20u+6v+(100-u-v) &= 200 \\ 19u+5v &= 100 \end{align*}$$

   **The number ~u~ is a multiple of ~5~.** We have ~19u=100-5v=5(20-v)~, so ~19u~ is a multiple of ~5~. So is the number $20u=5\times4u$. Now ~u=20u-19u~: this is the difference of two multiples of ~5~, so it is a multiple of ~5~.

   **The solutions.** Since $v\geqslant0$, we have $19u\leqslant100$, so $u\leqslant\dfrac{100}{19}$. Now $\dfrac{100}{19}\approx5.26$: the only choice is ~u=0~ or ~u=5~.

   If ~u=0~, then ~5v=100~, so ~v=20~ and ~w=100-0-20=80~. If ~u=5~, then ~5v=100-95=5~, so ~v=1~ and ~w=100-5-1=94~.

   In both cases, ~w~ is even. We check the prices: ~0+60+40=100~ and ~50+3+47=100~.

   There are **two solutions**: ~20~ pigs and ~80~ sheep, or ~5~ oxen, ~1~ pig and ~94~ sheep. **Only one** has at least one animal of each kind: the second.

4.
   a. With ~m~ stamps at ~6~ cents and ~p~ stamps at ~9~ cents, the amount is:

      $$6m+9p=3(2m+3p)$$

      It is always a multiple of ~3~. But $100=3\times33+1$ is not a multiple of ~3~: **it is impossible**.

   b. **The impossible amounts.** For ~1~, ~2~ and ~4~, one ~5~ cent stamp is already too much. So we would need only ~3~ cent stamps, but ~1~, ~2~ and ~4~ are not multiples of ~3~.

      For ~7~, we use at most one ~5~ cent stamp. With such a stamp, ~2~ cents are left, which is impossible. Without it, ~7~ would have to be a multiple of ~3~, which is false.

      **The small possible amounts.** These are all the others, up to ~10~:

      $$\begin{align*} 3 &= 1\times3 \\ 5 &= 1\times5 \\ 6 &= 2\times3 \\ 8 &= 3+5 \\ 9 &= 3\times3 \\ 10 &= 2\times5 \end{align*}$$

      **All amounts from ~8~ upwards are possible.** Let ~n~ be an integer, with $n\geqslant8$. Let ~t~ be the quotient when ~n-8~ is divided by ~3~. The remainder is ~0~, ~1~ or ~2~. We consider three cases. If the remainder is ~0~, then ~n=8+3t~. If the remainder is ~1~, then ~n=9+3t~. If the remainder is ~2~, then ~n=10+3t~.

      In each case, we start from ~8~, ~9~ or ~10~ cents, and add ~t~ stamps at ~3~ cents.

      So the only impossible amounts are **~1~, ~2~, ~4~ and ~7~**.

The idea: the population is multiplied at each step, whereas the food only increases by the same amount. Exponential growth always ends up overtaking linear growth.

1.
   a. For ~p~, we multiply by ~2~ each time. For ~r~, we add ~1~ each time.

      | $n$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $p(n)$ | $1$ | $2$ | $4$ | $8$ | $16$ |
      | $r(n)$ | $1$ | $2$ | $3$ | $4$ | $5$ |

   b. For ~p~, we go from one term to the next by always multiplying by ~2~. **The sequence ~p~ is geometric, with common ratio ~2~.** Its first term is ~p(0)=1~, so **$p(n)=2^n$**.

      For ~r~, we go from one term to the next by always adding ~1~. **The sequence ~r~ is arithmetic, with common difference ~1~.** Its first term is ~r(0)=1~, so **~r(n)=1+n~**.

   c. We also work out ~p(5)=32~ and ~r(5)=6~.

      ```courbe
      x: 0 ; 6
      y: 0 ; 35
      grille: 1 ; 5
      axes: x = periods of 25 years ; y = population p, food r
      p(n) = 2^n pour n de 0 à 5   bleu   nom=p
      r(n) = n+1 pour n de 0 à 5   orange   nom=r
      taille: moyenne
      description: Two sets of points. In blue, the population p: 1, 2, 4, 8, 16, 32. In orange, the food r: 1, 2, 3, 4, 5, 6, on a straight line. The first two points are the same.
      ```

      The points of ~r~ lie on a straight line. Those of ~p~ go up faster and faster. **The two sequences are equal for ~n=0~ and ~n=1~, then the population very quickly moves away from the food.**

2.
   a. We divide the food by the population:

      $$\begin{align*} \dfrac{r(1)}{p(1)} &= \dfrac{2}{2}=1 \\ \dfrac{r(2)}{p(2)} &= \dfrac{3}{4}=0.75 \\ \dfrac{r(4)}{p(4)} &= \dfrac{5}{16}=0.3125 \end{align*}$$

      **Each person's share is ~1~, then ~0.75~, then ~0.3125~.** After ~4~ periods, each person has less than a third of their share at the start.

   b. $200\div25=8$: this makes ~8~ periods. The population is $p(8)=2^8=256$ and the food is ~r(8)=1+8=9~. So:

      $$\dfrac{r(8)}{p(8)}=\dfrac{9}{256}\approx0.035$$

      **After ~200~ years, each person would only have about ~3.5~ % of their share at the start.**

   c. $300\div25=12$: this makes ~12~ periods. $p(12)=2^{12}=4\,096$ and ~r(12)=1+12=13~. **After ~300~ years, the population would be $4\,096$ times as large, and the food only ~13~ times.**

3.
   a. Increasing by ~3~ % means multiplying by ~1.03~. We go from one term to the next by always multiplying by ~1.03~: the sequence ~a~ is geometric, with common ratio ~1.03~. Its first term is ~a(0)=10~. **So $a(n)=10\times1.03^n$.**

      Every year, we add ~0.6~: the sequence ~b~ is arithmetic, with common difference ~0.6~. Its first term is ~b(0)=15~. **So ~b(n)=15+0.6n~.**

   b. Here are some values, rounded to two decimal places. The last row gives the gap ~b(n)-a(n)~.

      | $n$ | $0$ | $20$ | $40$ | $51$ | $52$ |
      | --- | --- | --- | --- | --- | --- |
      | $a(n)$ | $10$ | $18.06$ | $32.62$ | $45.15$ | $46.51$ |
      | $b(n)$ | $15$ | $27$ | $39$ | $45.6$ | $46.2$ |
      | Gap | $5$ | $8.94$ | $6.38$ | $0.45$ | $-0.31$ |

      **The gap grows at first, then it shrinks.** At the beginning, the population gains less than ~0.6~ million people per year. But ~3~ % of a larger and larger population is more and more people. Once the population exceeds ~20~ million, it gains more than ~0.6~ million per year, and it catches up with the food.

      After ~51~ years, there is still enough food: ~45.15<45.6~. After ~52~ years, there is no longer enough: ~46.51>46.2~. **There is not enough food for the first time after ~52~ years.**

   c. It is now possible to feed ~30+0.6n~ million people. With a calculator:

      - for ~n=65~, the population is $a(65)\approx68.30$ and the food is ~30+0.6*65=69~: there is still enough;
      - for ~n=66~, the population is $a(66)\approx70.35$ and the food is ~30+0.6*66=69.6~: there is no longer enough.

      There is not enough food after ~66~ years, and ~66-52=14~. **Doubling the food at the start only gives ~14~ extra years.**

4.
   a. From ~1800~ to ~2025~, there are ~225~ years, and $225\div25=9$. This makes ~9~ doublings: $2^9=512$. **There would be ~512~ billion people in ~2025~.** This is ~64~ times the ~8~ billion of ~2022~.
   b. $8=2^3$: **the population doubled ~3~ times**. From ~1800~ to ~2022~, there are ~222~ years, and $222\div3=74$. **This makes one doubling every ~74~ years or so**, and not every ~25~ years.
   c. Here are two reasons.

      - **The population did not grow at a constant rate.** Families have fewer children than in the past. Since the late 1960s, the growth of the world population has been slowing down.
      - **Food production increased much faster than expected.**

      A model is only as good as its assumptions. And no growth at a constant rate lasts for ever.

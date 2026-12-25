The idea is to compare the observed table with the one we would expect if the treatment made no difference, then to ask a simulation whether chance alone often produces such a large difference.

1.
   a. We enter the data from the question. We subtract to complete the rows, then we add.

      | | cured | not cured | total |
      | --- | --- | --- | --- |
      | treatment | $60$ | $40$ | $100$ |
      | placebo | $50$ | $50$ | $100$ |
      | total | $110$ | $90$ | $200$ |

   b. Among the people treated, the frequency of cures is $\dfrac{60}{100}$, that is **~60~%**. Among those who received the placebo, it is $\dfrac{50}{100}$, that is **~50~%**. Among all ~200~ people, it is $\dfrac{110}{200}$, that is **~55~%**.

   c. Yes, it seems better: the frequency of cures is ~10~ percentage points higher, since ~60-50=10~.

      But two series of ~100~ tosses of the same coin rarely give exactly the same number of heads. In the same way, two groups treated alike would not necessarily have the same number of cures. **So the observed difference is not enough: we need to know whether chance can easily produce it.**

2.
   a. If the treatment made no difference, we would expect in each group the frequency worked out for all ~200~ people, ~55~%. Each group has ~100~ people: we expect $0.55\times100=55$ people cured and ~100-55=45~ not cured.

      | | cured | not cured | total |
      | --- | --- | --- | --- |
      | treatment | $55$ | $45$ | $100$ |
      | placebo | $55$ | $45$ | $100$ |
      | total | $110$ | $90$ | $200$ |

   b. For the treatment, the differences are ~60-55=5~ and ~40-45=-5~. For the placebo, they are ~50-55=-5~ and ~50-45=5~.

      The sum of the four differences is $5-5-5+5=0$. **The positive and negative differences cancel out: the sum measures nothing.** This always happens, because the two tables have the same totals. A square is never negative: the squares do not cancel out.

   c. We divide each square by the expected number, then add:

      $$\begin{align*} \chi^2 &= \dfrac{5^2}{55}+\dfrac{(-5)^2}{45}+\dfrac{(-5)^2}{55}+\dfrac{5^2}{45} \\ &= \dfrac{50}{55}+\dfrac{50}{45} \\ &= \dfrac{10}{11}+\dfrac{10}{9} \\ &= \dfrac{200}{99} \end{align*}$$

      **So $\chi^2\approx2.02$.**

   d. We add four numbers that are positive or zero. Their sum is equal to ~0~ only if all four are zero, so only if the four differences are zero. **$\chi^2=0$ when the observed table is exactly the expected table, and only then.** The two groups then have the same frequency of cures. Conversely, if the two frequencies are equal, they are equal to the frequency among all the people: observed equals expected, and $\chi^2=0$.

3.
   a. The frequency of cures among the ~200~ people is ~0.55~. In `khi2`, the two groups have the same size. So we expect `g` cures in each one, half of the total `a + b`.

      ```python
      from random import random

      def guerisons(n):
          total = 0
          for i in range(n):
              if random() < 0.55:
                  total = total + 1
          return total

      def khi2(a, b):
          # expected numbers in each group
          g = (a + b) / 2   # people cured
          m = 100 - g       # not cured
          s = (a - g) ** 2 / g
          s = s + (b - g) ** 2 / g
          s = s + (100 - a - m) ** 2 / m
          s = s + (100 - b - m) ** 2 / m
          return s

      def frequence(seuil):
          compteur = 0
          for i in range(10000):
              a = guerisons(100)
              b = guerisons(100)
              if khi2(a, b) > seuil:
                  compteur = compteur + 1
          return compteur / 10000
      ```

   b. We read that, for a useless treatment, $\chi^2$ is above ~2~ in ~17.0~% of the trials. Now $\dfrac{200}{99}$ is only just larger than ~2~. With `frequence(2.02)`, we got ~16.2~%. **Chance alone produces a difference at least as large about one time in six: this is not rare.**

   c. We have $2.02\leqslant3.84$. **The difference is not significant: we cannot conclude.** The gap of ~10~ points may come from the treatment, but also from the random choice of the groups.

   d. Can we claim that the treatment is useless? **No. Drawing no conclusion does not prove that the treatment is useless.** Chance is enough to explain the difference, but a useful treatment would explain it too. The trial may be too small to decide.

4.
   a. These are the same frequencies as in the first trial: $\dfrac{600}{1000}$, or ~60~%, and $\dfrac{500}{1000}$, or ~50~%. Among all the people, it is $\dfrac{1100}{2000}$, that is ~55~%. So we expect ~550~ people cured and ~450~ not cured in each group. The four differences are ~50~, ~-50~, ~-50~ and ~50~.

      $$\begin{align*} \chi^2 &= 2\times\dfrac{50^2}{550}+2\times\dfrac{50^2}{450} \\ &= \dfrac{100}{11}+\dfrac{100}{9} \\ &= \dfrac{2000}{99} \end{align*}$$

      **So $\chi^2\approx20.2$, far above ~3.84~: the difference is significant.** We judge that it is not due to chance. With the same frequencies, larger groups allow us to conclude.

   b. The frequency of cures among all the people is still ~55~%. In each group, we expect $0.55\times100k=55k$ people cured and ~100k-55k=45k~ not cured. The differences are ~60k-55k=5k~ and ~40k-45k=-5k~ for the treatment, ~-5k~ and ~5k~ for the placebo.

      The square of ~5k~ is ~25k^2~, and so is the square of ~-5k~. We cancel by ~k~, which is not zero:

      $$\begin{align*} \chi^2 &= 2\times\dfrac{25k^2}{55k}+2\times\dfrac{25k^2}{45k} \\ &= \dfrac{10k}{11}+\dfrac{10k}{9} \\ &= \dfrac{90k+110k}{99} \end{align*}$$

      **So $\chi^2=\dfrac{200k}{99}$.** Check: for ~k=1~ and ~k=10~, we get the two trials again. When the groups are ~k~ times larger, $\chi^2$ is ~k~ times larger.

   c. We look for ~k~ such that $\dfrac{200k}{99}>3.84$. We multiply by ~99~, then divide by ~200~; these numbers are positive:

      $$\begin{align*} 200k &> 380.16 \\ k &> 1.9008 \end{align*}$$

      The smallest integer that works is ~2~, and then $\chi^2=\dfrac{400}{99}\approx4.04$. **With ~200~ people in each group, the difference becomes significant.**

   d. We work out $\chi^2$ for ~a~ cures with the treatment and ~50~ with the placebo. For example, for ~a=64~, we expect $\dfrac{64+50}{2}=57$ people cured and ~43~ not cured in each group. The differences are ~7~, ~-7~, ~-7~ and ~7~:

      $$\begin{align*} \chi^2 &= 2\times\dfrac{7^2}{57}+2\times\dfrac{7^2}{43} \\ &\approx 3.998 \end{align*}$$

      Here are the nearby values, rounded to ~0.01~.

      | ~a~ | $60$ | $61$ | $62$ | $63$ | $64$ |
      | --- | --- | --- | --- | --- | --- |
      | $\chi^2$ | $2.02$ | $2.45$ | $2.92$ | $3.44$ | $4.00$ |

      To be sure we miss nothing, we add these lines to the program. They try every value from ~50~ upwards and display the first one that works, ~64~.

      ```python
      a = 50
      while khi2(a, 50) <= 3.84:
          a = a + 1
      print(a)
      ```

      **We need at least ~64~ cures out of ~100~ with the treatment.**

5.
   a. With a useless treatment, the difference is significant about ~5~ times out of ~100~. For ~20~ trials, we have $20\times0.05=1$. **We can expect about one significant difference, that is, one false discovery.** This is not certain: there may be none, or several.

   b. **The newspaper hides the ~19~ other trials.** Its readers believe in a discovery. Yet if we keep running trials, we almost always end up with a significant difference, even if no treatment works.

      **To check, we run the trial of this treatment again with other people.** If it is useless, another significant difference is unlikely: about ~5~ times out of ~100~.

6.
   a. Does this mean that the treatment is very effective? **No. A very large $\chi^2$ says that the difference is probably not due to chance, not that the difference is large.** Here, the treatment raises the frequency of cures from ~50~% to ~60~%: the difference is ~10~ percentage points, as in the first trial. It is the size of the groups that made $\chi^2$ grow. To judge how effective the treatment is, we look at the frequencies.

   b. **No.** Young people may recover more easily, even without treatment. The two groups then differ by the treatment **and** by age, and we cannot tell which of the two causes was at work. The test only says that chance probably does not explain the difference. **Choosing the groups at random is what lets us rule out other causes**: it tends to spread the young people between the two groups.

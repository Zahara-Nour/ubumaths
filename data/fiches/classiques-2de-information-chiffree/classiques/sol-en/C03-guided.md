The idea: for successive changes, we do not add the rates, we multiply the multipliers.

1.
   a. Increasing by ~2~ % means multiplying by ~1.02~. After ~1~ year, we have $1\,000\times1.02=1\,020$: **$1\,020$ €**. After ~2~ years, we have $1\,020\times1.02=1\,040.4$: **$1\,040.40$ €**, and not $1\,040$ €. In the second year, we take ~2~ % of $1\,020$ €, and not of $1\,000$ €.
   b. In ~50~ years, we multiply ~50~ times by ~1.02~, and $1.02^{50}\approx2.69$. **The overall rate of change is about $+169$ %**, and not $+100$ %. **The mistake is to add the rates: we must multiply the multipliers.** Each year, the ~2~ % is worked out on a larger sum.
   c. We look for the first number of years for which the sum reaches $2\,000$ €. With a calculator:

      $$\begin{align*} 1\,000\times1.02^{35} &\approx 1\,999.89 \\ 1\,000\times1.02^{36} &\approx 2\,039.89 \end{align*}$$

      After ~35~ years, ~11~ cents are still missing. **The sum has at least doubled after ~36~ years.** The rule of 70 gives ~70/2=35~: it is only one year out.

2.
   a. We go on as long as the sum has not reached ~2~, the double of ~1~. Increasing by ~t~ % means multiplying by $1+\dfrac{t}{100}$.

      ```python
      def annees(t):
          somme = 1
          n = 0
          while somme < 2:
              somme = somme * (1 + t / 100)
              n = n + 1
          return n
      ```

   b. After ~n~ years, the sum ~S~ has become $S\times c^n$. We want to know when it is at least ~2S~. Since ~S>0~, we can divide by ~S~ without changing the direction: $S\times c^n\geqslant2S$ is equivalent to $c^n\geqslant2$. **The starting sum has disappeared: the time depends only on the rate.** So we can start with ~1~ €.
   c. We run the function for each rate.

      | $t$ | $1$ | $2$ | $5$ | $7$ | $10$ |
      | --- | --- | --- | --- | --- | --- |
      | `annees(t)` | $70$ | $36$ | $15$ | $11$ | $8$ |
      | $70\div t$ | $70$ | $35$ | $14$ | $10$ | $7$ |

      **For these rates, the difference is at most ~1~ year.** The rule gives a time that is exact or slightly too short.

   d. For ~t=35~, `annees(35)` returns ~3~, and the rule gives ~70/35=2~. For ~t=100~, the sum doubles in ~1~ year, and the rule gives ~70/100=0.7~. The difference is then large compared with the time itself. **The rule is useful for small rates.**

3.
   a. **~(1+x)^2=1+2x+x^2~.** For ~x=0.01~:

      $$\begin{align*} 1.01^2 &= 1+0.02+0.0001 \\ &= 1.0201 \end{align*}$$

      One year at ~2~ % multiplies the sum by ~1.02~. **Two years at ~1~ % have almost the same effect.** The small difference is ~x^2~, that is ~0.0001~.

   b. $1.01^5\approx1.0510$. One year at ~5~ % multiplies the sum by ~1.05~. **Five years at ~1~ % have almost the same effect as one year at ~5~ %.**
   c. $1.01^{69}\approx1.987$ and $1.01^{70}\approx2.007$. **At ~1~ % per year, it takes ~70~ years to double**: we find the result of the table again.
   d. To double, we need ~70~ years at ~1~ %. One year at ~t~ % replaces about ~t~ of them. **So we need about $\dfrac{70}{t}$ years at ~t~ %.** This is an explanation, not a proof: we replaced numbers by numbers close to them, without measuring the error.
   e. $1.01^{10}\approx1.1046$, whereas one year at ~10~ % multiplies the sum by ~1.10~. The difference is about ~0.0046~; it was ~0.0001~ for ~2~ % and about ~0.0010~ for ~5~ %. **When ~t~ gets larger, replacing ~t~ years at ~1~ % by one year at ~t~ % is less and less accurate.** The rule becomes less accurate.

4.
   a. $1.07^{10}\approx1.967$. **The sum is multiplied by about ~1.967~**: it almost doubles every ~10~ years.
   b. The rule gives ~70/7=10~ years to double, so **~10~ doublings in ~100~ years**. The sum would be multiplied by **$2^{10}=1\,024$**.
   c. $1.07^{100}\approx868$. **The sum is multiplied by about ~868~.** This is less than $1\,024$: in ~10~ years, the sum does not quite double, and this small difference is repeated ~10~ times.
   d. $1.02^{100}\approx7.24$. At ~2~ %, the sum is multiplied by about ~7.24~ in ~100~ years. We compare the two results:

      $$\dfrac{1.07^{100}}{1.02^{100}}\approx120$$

      **No: the final sum is about ~120~ times as large**, and not ~3.5~ times. Over a long time, a few more percentage points on the rate change everything.

5.
   a. We look for ~t~ such that $\dfrac{70}{t}=10$. **The rule gives ~7~ % per year.** Now $1.07^{10}\approx1.967$, and this number is less than ~2~. **This rate is not quite enough.**
   b. The multiplier for one year must have a tenth power equal to ~2~. We try slightly larger rates:

      $$\begin{align*} 1.071^{10} &\approx 1.986 \\ 1.072^{10} &\approx 2.004 \end{align*}$$

      The first result is less than ~2~, the second is greater than ~2~. The larger the multiplier, the larger its tenth power. So the multiplier we want is between ~1.071~ and ~1.072~. **The rate we want is between ~7.1~ % and ~7.2~ %.**

6.
   a. Prices are multiplied by ~1.02~ each year. So, with the same amount of money, the quantity we buy is divided by ~1.02~: **it is multiplied by $\dfrac{1}{1.02}$**. This is the reverse change. Now $\dfrac{1}{1.02}-1\approx-0.0196$. **The yearly rate of change is about $-1.96$ %**, and not $-2$ %.
   b. In ~35~ years, the quantity is multiplied ~35~ times by $\dfrac{1}{1.02}$:

      $$\dfrac{1}{1.02^{35}}\approx0.500$$

      **In ~35~ years, the quantity bought with this note is almost exactly divided by ~2~.** We say that the purchasing power of the note is halved, that is divided by ~2~. The rule of 70 does give ~70/2=35~.

   c. Each year, the population is multiplied by ~1-0.02=0.98~. With a calculator:

      $$\begin{align*} 0.98^{34} &\approx 0.5031 \\ 0.98^{35} &\approx 0.4931 \end{align*}$$

      The first result is greater than ~0.5~, the second is less than ~0.5~. **The population falls below half after ~35~ years.** The rule of 70 gives ~70/2=35~: **it still works**, for a small decrease as for a small increase.

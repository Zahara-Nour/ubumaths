The idea: for successive changes, we do not add the rates, we multiply the multipliers.

1. Increasing by ~2~ % means multiplying by ~1.02~. In ~50~ years, we multiply ~50~ times by ~1.02~, and $1.02^{50}\approx2.69$. **The overall rate of change is about $+169$ %**, and not $+100$ %. **The mistake is to add the rates: we must multiply the multipliers.** Each year, the ~2~ % is worked out on a larger sum.

   Then we look for the first number of years for which the sum reaches $2\,000$ €. With a calculator:

   $$\begin{align*} 1\,000\times1.02^{35} &\approx 1\,999.89 \\ 1\,000\times1.02^{36} &\approx 2\,039.89 \end{align*}$$

   **The sum has at least doubled after ~36~ years.** The rule of 70 gives ~70/2=35~: it is only one year out.

2.
   a. Increasing by ~t~ % means multiplying by $1+\dfrac{t}{100}$. We go on as long as the sum has not reached ~2~, the double of ~1~. In the program, `somme` means sum.

      ```python
      def annees(t):
          somme = 1
          n = 0
          while somme < 2:
              somme = somme * (1 + t / 100)
              n = n + 1
          return n
      ```

      Let ~S~ be the starting sum, with ~S>0~, and ~c~ the multiplier for one year. After ~n~ years, the sum is $S\times c^n$. Since ~S>0~, we can divide by ~S~ without changing the direction: $S\times c^n\geqslant2S$ is equivalent to $c^n\geqslant2$. **The time does not depend on the starting sum**: we can start with ~1~ €.

   b. We run the function for each rate.

      | $t$ | $1$ | $2$ | $5$ | $7$ | $10$ |
      | --- | --- | --- | --- | --- | --- |
      | `annees(t)` | $70$ | $36$ | $15$ | $11$ | $8$ |
      | $70\div t$ | $70$ | $35$ | $14$ | $10$ | $7$ |

      For these rates, the difference is at most ~1~ year. For ~t=100~, the sum doubles in ~1~ year, and the rule gives ~70/100=0.7~: the difference is large compared with the time itself. **The rule is useful for small rates.**

3.
   a. **~(1+x)^2=1+2x+x^2~.** For ~x=0.01~:

      $$\begin{align*} 1.01^2 &= 1+0.02+0.0001 \\ &= 1.0201 \end{align*}$$

      One year at ~2~ % multiplies the sum by ~1.02~. **Two years at ~1~ % have almost the same effect.** The small difference is ~x^2~, that is ~0.0001~.

   b. $1.01^{69}\approx1.987$ and $1.01^{70}\approx2.007$. So, at ~1~ % per year, it takes ~70~ years to double. One year at ~t~ % replaces about ~t~ years at ~1~ %. **So we need about $\dfrac{70}{t}$ years at ~t~ %.**

      **This is not a proof**: we replaced numbers by numbers close to them, without measuring the error. This error gets larger with ~t~. For example, $1.01^{10}\approx1.1046$, whereas one year at ~10~ % multiplies the sum by ~1.10~.

4.
   a. We look for ~t~ such that $\dfrac{70}{t}=10$. **The rule gives ~7~ % per year.** We work out the tenth power of several multipliers:

      $$\begin{align*} 1.07^{10} &\approx 1.967 \\ 1.071^{10} &\approx 1.986 \\ 1.072^{10} &\approx 2.004 \end{align*}$$

      The first result is less than ~2~: **the rate of ~7~ % is not quite enough**. The second is also less than ~2~, but the third is greater than ~2~. The larger the multiplier, the larger its tenth power. So the multiplier we want is between ~1.071~ and ~1.072~. **The rate we want is between ~7.1~ % and ~7.2~ %.**

   b. Prices are multiplied by ~1.02~ each year. So, with the same amount of money, the quantity we buy is multiplied by $\dfrac{1}{1.02}$: this is the reverse change. Now $\dfrac{1}{1.02}-1\approx-0.0196$. **The yearly rate of change is about $-1.96$ %**, and not $-2$ %.

      In ~35~ years, the quantity is multiplied ~35~ times by $\dfrac{1}{1.02}$:

      $$\dfrac{1}{1.02^{35}}\approx0.500$$

      **In ~35~ years, the quantity bought with this note is almost exactly divided by ~2~.** We say that the purchasing power of the note is halved, that is divided by ~2~. The rule of 70 does give ~70/2=35~.

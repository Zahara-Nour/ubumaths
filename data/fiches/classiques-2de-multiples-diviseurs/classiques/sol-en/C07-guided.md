Two populations come out together when the number of years that have passed is a common multiple of their two cycles. So we look for the smallest non-zero common multiple.

1.
   a. We have ~17k=13k+4k~, and ~13k~ is a multiple of ~13~.

      If ~4k~ is a multiple of ~13~, then ~17k~ is the sum of two multiples of ~13~: it is a multiple of ~13~.

      Conversely, if ~17k~ is a multiple of ~13~, then ~4k=17k-13k~ is the difference of two multiples of ~13~: it is a multiple of ~13~.

   b. For ~k~ from ~1~ to ~12~, ~4k~ is ~4~, ~8~, ~12~, ~16~, ~20~, ~24~, ~28~, ~32~, ~36~, ~40~, ~44~ and ~48~. The multiples of ~13~ up to ~48~ are ~13~, ~26~ and ~39~: none of them is in the list.
   c. For ~k=13~, ~4k=4*13~ is a multiple of ~13~. This is the first value that works. The number of years is ~17*13=221~. **We must wait ~221~ years.** Since ~2024+221=2245~, they will next come out together **in 2245**.

2.
   a. We get:

      | | $p=2$ | $p=3$ | $p=4$ | $p=5$ | $p=6$ |
      | --- | --- | --- | --- | --- | --- |
      | $n=12$ | $12$ | $12$ | $12$ | $60$ | $12$ |
      | $n=13$ | $26$ | $39$ | $52$ | $65$ | $78$ |
      | $n=14$ | $14$ | $42$ | $28$ | $70$ | $42$ |
      | $n=15$ | $30$ | $15$ | $60$ | $15$ | $30$ |
      | $n=16$ | $16$ | $48$ | $16$ | $80$ | $48$ |
      | $n=17$ | $34$ | $51$ | $68$ | $85$ | $102$ |
      | $n=18$ | $18$ | $18$ | $36$ | $90$ | $18$ |

   b. When the number in the table is equal to ~n~, the cicadas meet the predators **every time they come out**. This happens for example for ~n=12~ with ~p=2~, and for ~n=15~ with ~p=3~.

      Only the rows ~n=13~ and ~n=17~ never contain ~n~. **The ~13~-year and ~17~-year cycles avoid this situation.**

3.
   a. We have ~r=n*p-q*M~. The number ~n*p~ is a multiple of ~n~, and so is ~q*M~, because ~M~ is a multiple of ~n~. So their difference ~r~ is a multiple of ~n~. In the same way, ~n*p~ and ~q*M~ are multiples of ~p~, so ~r~ is a multiple of ~p~.
   b. ~r~ is a common multiple of ~n~ and ~p~, and it is strictly less than ~M~. But ~M~ is the smallest non-zero common multiple. So ~r~ is zero: **~r=0~**, and ~n*p=q*M~.
   c. We replace ~M~ by ~n*s~: ~n*p=q*n*s~. We divide by ~n~, which is not zero: **~p=q*s~**.

      We replace ~M~ by ~p*t~: ~n*p=q*p*t~. We divide by ~p~, which is not zero: **~n=q*t~**.

   d. By question c), ~q~ divides ~n~. Since ~n~ is prime, ~q=1~ or ~q=n~. Moreover, ~q~ divides ~p~, so ~q<=p<n~: the case ~q=n~ is impossible. So ~q=1~, and ~n*p=M~.

      **If ~n~ is prime and ~1<p<n~, the smallest non-zero common multiple of ~n~ and ~p~ is ~n*p~.**

      For ~n=17~ and ~p=13~, we find ~17*13=221~ again.

4.
   a. `m` goes through the multiples of `n`. We stop at the first one that is also a multiple of `p`.

      ```python
      def rencontre(n, p):
          m = n
          while m % p != 0:
              m = m + n
          return m
      ```

   b. `m` is successively ~17~, ~34~, ~51~, ~68~ and ~85~. Since ~85=5*17~, the loop stops: `rencontre(17, 5)` returns **`85`**.
   c. `m` takes all the values ~n~, ~2n~, ~3n~, and so on. At the latest, it reaches ~p*n~, which is a multiple of ~p~: the loop stops.

5.
   a. Population with a ~17~-year cycle: 2021, 2038, 2055, 2072, 2089.

      Population with a ~13~-year cycle: 2024, 2037, 2050, 2063, 2076, 2089.

      **They will first come out together in 2089.**

   b. From 2089 onwards, the situation is the same as in question 1): we must wait ~221~ years. Since ~2089+221=2310~, the next time will be **in 2310**.

6. The multiples of ~18~ are ~18~, ~36~… ~18~ is not a multiple of ~12~, but ~36=12*3~ is. These populations would come out together **every ~36~ years**, instead of ~221~ years. Yet these cycles have about the same length: with prime numbers, the meetings are much rarer.

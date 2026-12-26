The idea: to keep his promise, the fraudster needs more new investors each month than the month before. This number grows exponentially, whereas the population is limited.

1. In month ~n+1~, the fraudster receives $1\,000$ € from each of the ~p(n+1)~ new investors. With this money, he pays exactly $1\,500$ € to each of the ~p(n)~ investors of month ~n~. So $1\,000\times p(n+1)=1\,500\times p(n)$. We divide by $1\,000$:

   $$p(n+1)=1.5\times p(n)$$

   We go from one term to the next by always multiplying by ~1.5~. **The sequence ~p~ is geometric, with common ratio ~1.5~.** Its first term is ~p(0)=160~. **So $p(n)=160\times1.5^n$.**

2. The sequence ~p~ is increasing, because its terms are strictly positive and its common ratio ~1.5~ is greater than ~1~. The model does not always give a whole number: we round.
   a. With a calculator, $p(15)\approx70\,063$ and $p(16)\approx105\,095$. So $p(15)<100\,000$ and $p(16)>100\,000$. **It is month ~16~.**
   b. ~8~ billion is $8\times10^9$. With a calculator, $p(43)\approx5.97\times10^9$ and $p(44)\approx8.96\times10^9$. So $p(43)<8\times10^9$ and $p(44)>8\times10^9$. **It is month ~44~, less than ~4~ years after the start.**

      At that point, the scheme would need more new investors than there are people on Earth. **So the scheme is bound to collapse. This is not bad luck: it is certain from the very first day.**

3.
   a. The investors of month ~5~ were due to be paid in month ~6~: they never are. The numbers of investors in months ~0~ to ~5~ are ~160~, ~240~, ~360~, ~540~, ~810~ and $1\,215$. Each investor of month ~5~ loses the $1\,000$ € they paid in, and $1\,215\times1\,000=1\,215\,000$. **$1\,215$ investors lose their money, $1\,215\,000$ € in total.**
   b. The investors of months ~0~ to ~4~ have been paid:

      $$160+240+360+540+810=2\,110$$

      Each of them gains ~500~ €, and $2\,110\times500=1\,055\,000$. **The other investors gained $1\,055\,000$ € in total.**

      Now $1\,215\,000-1\,055\,000=160\,000$. **The difference, $160\,000$ €, is in the fraudster's pocket: it is the money paid in during month ~0~.**

      | People | Number | For each one (€) | Total (€) |
      | --- | --- | --- | --- |
      | Investors of months $0$ to $4$ | $2\,110$ | $+500$ | $+1\,055\,000$ |
      | Investors of month $5$ | $1\,215$ | $-1\,000$ | $-1\,215\,000$ |
      | Fraudster | $1$ | $+160\,000$ | $+160\,000$ |

      The sum of the three totals is ~0~. No wealth has been created: everything that some people gain, others lose.

4. Increasing by ~10~ % means multiplying by ~1.1~: each investor receives $1\,100$ €. The same reasoning as in question 1) gives $1\,000\times q(n+1)=1\,100\times q(n)$, so $q(n+1)=1.1\times q(n)$. The sequence ~q~ is geometric, with common ratio ~1.1~, and ~q(0)=160~. **So $q(n)=160\times1.1^n$.**

   The sequence ~q~ is increasing, because its common ratio ~1.1~ is greater than ~1~. With a calculator, $q(67)\approx94\,936$ and $q(68)\approx104\,429$. So $q(67)<100\,000$ and $q(68)>100\,000$. **It is month ~68~.**

   **No, this scheme is not any safer: the collapse may come later, but it is certain.** As soon as the common ratio is greater than ~1~, the number of investors needed ends up exceeding any population.

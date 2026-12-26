The idea: to keep his promise, the fraudster needs more new investors each month than the month before. This number grows exponentially, whereas the population is limited.

1.
   a. $160\times1\,000=160\,000$ and $160\times1\,500=240\,000$. **The fraudster receives $160\,000$ € and must pay back $240\,000$ € one month later.**
   b. Each new investor brings in $1\,000$ €, and $240\,000\div1\,000=240$. **He needs ~240~ new investors in month ~1~: ~p(1)=240~.**
   c. In month ~2~, he must pay ~240~ investors: $240\times1\,500=360\,000$. He needs ~360~ new investors. In month ~3~, he must pay these ~360~ investors: $360\times1\,500=540\,000$. **So ~p(2)=360~ and ~p(3)=540~.**

2.
   a. In month ~n+1~, the fraudster receives $1\,000$ € from each of the ~p(n+1)~ new investors. With this money, he pays exactly $1\,500$ € to each of the ~p(n)~ investors of month ~n~. **So $1\,000\times p(n+1)=1\,500\times p(n)$.** We divide by $1\,000$:

      $$p(n+1)=1.5\times p(n)$$

      We go from one term to the next by always multiplying by ~1.5~. **The sequence ~p~ is geometric, with common ratio ~1.5~.** Multiplying by ~1.5~ means increasing by ~50~ %: this is the promised gain.

   b. The first term is ~p(0)=160~. **So $p(n)=160\times1.5^n$.**
   c. With a calculator, $p(12)=160\times1.5^{12}\approx20\,759$. **About $20\,759$ new investors are needed in month ~12~ alone.** The model does not always give a whole number: we round.

3. The sequence ~p~ is increasing, because its terms are strictly positive and its common ratio ~1.5~ is greater than ~1~.
   a. With a calculator, $p(15)\approx70\,063$ and $p(16)\approx105\,095$. So $p(15)<100\,000$ and $p(16)>100\,000$. **It is month ~16~.**
   b. ~8~ billion is $8\times10^9$. With a calculator, $p(43)\approx5.97\times10^9$ and $p(44)\approx8.96\times10^9$. So $p(43)<8\times10^9$ and $p(44)>8\times10^9$. **It is month ~44~, less than ~4~ years after the start.**
   c. **No, this is not bad luck.** By month ~44~ at the latest, the scheme would need more new investors than there are people on Earth. **The collapse is certain from the very first day.** We do not know when it will happen, but it will happen.

4.
   a. The investors of month ~5~ were due to be paid in month ~6~. Nobody comes, so they are never paid. Now ~p(4)=1.5*540=810~ and ~p(5)=1.5*810=1215~. Each of them loses the $1\,000$ € they paid in, and $1\,215\times1\,000=1\,215\,000$. **The $1\,215$ investors of month ~5~ lose $1\,215\,000$ € in total.**
   b. The investors of months ~0~ to ~4~ have been paid:

      $$160+240+360+540+810=2\,110$$

      Each of them paid in $1\,000$ € and received $1\,500$ €: a gain of ~500~ €. Now $2\,110\times500=1\,055\,000$. **The $2\,110$ investors who were paid gained $1\,055\,000$ € in total.**

   c. $1\,215\,000-1\,055\,000=160\,000$. The losers lost $160\,000$ € more than the others gained.

      | People | Number | For each one (€) | Total (€) |
      | --- | --- | --- | --- |
      | Investors of months $0$ to $4$ | $2\,110$ | $+500$ | $+1\,055\,000$ |
      | Investors of month $5$ | $1\,215$ | $-1\,000$ | $-1\,215\,000$ |
      | Fraudster | $1$ | $+160\,000$ | $+160\,000$ |

      **The difference is in the fraudster's pocket: it is the money paid in during month ~0~.** The sum of the three totals is ~0~. No wealth has been created: everything that some people gain, others lose.

5.
   a. Each investor pays in $1\,000$ € and receives ~10~ % more. Increasing by ~10~ % means multiplying by ~1.1~: they receive $1\,100$ €. The same reasoning as in question 2) gives $1\,000\times q(n+1)=1\,100\times q(n)$, so $q(n+1)=1.1\times q(n)$. We go from one term to the next by always multiplying by ~1.1~: the sequence ~q~ is geometric, with common ratio ~1.1~. Its first term is ~q(0)=160~. **So $q(n)=160\times1.1^n$.**
   b. The sequence ~q~ is increasing, because its common ratio ~1.1~ is greater than ~1~. With a calculator, $q(67)\approx94\,936$ and $q(68)\approx104\,429$. So $q(67)<100\,000$ and $q(68)>100\,000$. **It is month ~68~.**
   c. **What changes: the collapse may come later.** The scheme needs $100\,000$ new investors in month ~68~, instead of month ~16~. **What does not change: the collapse is certain.** As soon as the common ratio is greater than ~1~, the number of investors needed ends up exceeding any population.

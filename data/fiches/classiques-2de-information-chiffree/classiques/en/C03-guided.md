A sum of money is put in a savings account at ~t~ % per year. At the end of each year, the interest is added: it is equal to ~t~ % of the sum in the account at the start of that year. So the interest earns interest in turn: this is called compound interest. Nothing is taken out, and the rate does not change.

After how many whole years has the sum at least doubled? The **rule of 70** gives a quick answer: about $\dfrac{70}{t}$ years. A similar rule, with ~72~, appears in Luca Pacioli's arithmetic book, printed in Venice in 1494.

1. We put $1\,000$ € in an account at ~2~ % per year.
   a. Work out the sum after ~1~ year, then after ~2~ years.
   b. Someone says: "~2~ % per year makes ~100~ % in ~50~ years. So it takes ~50~ years to double." Work out the overall rate of change over ~50~ years, to the nearest whole number. Where is the mistake?
   c. With a calculator, find after how many years the sum has at least doubled. Compare with the rule of 70.
2. Testing the rule with a program. The function `annees(t)` must return the number of whole years needed for a sum at ~t~ % per year to at least double. In the program, `annees` means years and `somme` means sum.

   ```python
   def annees(t):
       somme = 1
       n = 0
       while somme < ......:
           somme = somme * ......
           n = n + 1
       return n
   ```

   a. Fill in the dots.
   b. The program starts with a sum of ~1~ €. Explain why the time is the same for any starting sum ~S~, with ~S>0~. You may call ~c~ the multiplier for one year.
   c. Copy and complete the table. What do you notice?

      | $t$ | $1$ | $2$ | $5$ | $7$ | $10$ |
      | --- | --- | --- | --- | --- | --- |
      | `annees(t)` | | | | | |
      | $70\div t$ | | | | | |

   d. Compare also for ~t=35~, then for ~t=100~. For what rates is the rule useful?
3. Where does this ~70~ come from? The following questions give an approximate explanation, not a proof.
   a. Expand ~(1+x)^2~. Work out the exact value for ~x=0.01~. Compare two years at ~1~ % and one year at ~2~ %.
   b. Work out ~1.01^5~ with a calculator, to four decimal places. Compare five years at ~1~ % and one year at ~5~ %.
   c. Work out ~1.01^69~ and ~1.01^70~, to three decimal places. What do you find again?
   d. We accept that, for a small whole number ~t~, one year at ~t~ % has almost the same effect as ~t~ years at ~1~ %. Deduce the rule of 70.
   e. Work out ~1.01^10~, to four decimal places, and compare it with ~1.10~. Why is the rule less accurate when ~t~ gets larger?
4. Doubling, and doubling again.
   a. At ~7~ % per year, by how much is a sum multiplied in ~10~ years? Round to three decimal places.
   b. According to the rule of 70, how many times does a sum at ~7~ % double in ~100~ years? By how much would it then be multiplied?
   c. Work out the true multiplier over ~100~ years, to the nearest whole number, and compare.
   d. Work it out also for ~2~ % per year, to two decimal places. The rate of ~7~ % is ~3.5~ times as large as the rate of ~2~ %. Is the final sum ~3.5~ times as large?
5. What rate is needed to double in ~10~ years?
   a. What rate does the rule of 70 give? Is it really enough?
   b. We accept that, if a positive number increases, then its tenth power increases too. With a calculator, find two numbers with one decimal place, ~0.1~ apart, such that the rate we want is between them.
6. What about dividing by ~2~?
   a. Prices go up by ~2~ % per year. So, with a ~100~ € note, we buy a smaller quantity each year. By what number is this quantity multiplied each year? Work out its yearly rate of change, to two decimal places.
   b. By what number is this quantity multiplied in ~35~ years? Round to three decimal places and conclude.
   c. A population goes down by ~2~ % per year. After how many whole years does it become less than half of the starting population? Does the rule of 70 still work?

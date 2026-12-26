A sum of money is put in a savings account at ~t~ % per year. At the end of each year, the interest is added: it is equal to ~t~ % of the sum in the account at the start of that year. So the interest earns interest in turn: this is called compound interest. Nothing is taken out, and the rate does not change.

After how many whole years has the sum at least doubled? The **rule of 70** gives a quick answer: about $\dfrac{70}{t}$ years. A similar rule, with ~72~, appears in Luca Pacioli's arithmetic book, printed in Venice in 1494.

1. We put $1\,000$ € in an account at ~2~ % per year. Someone says: "~2~ % per year makes ~100~ % in ~50~ years. So it takes ~50~ years to double." Work out the overall rate of change over ~50~ years, to the nearest whole number, and explain the mistake. Then find the exact time, in whole years, and compare it with the rule of 70.
2. Testing the rule.
   a. Write in Python a function `annees(t)` (`annees` means years) which returns the number of whole years needed for a sum at ~t~ % per year to at least double. Explain why we can start with a sum of ~1~ €.
   b. Compare `annees(t)` and $\dfrac{70}{t}$ for ~t=1~, ~t=2~, ~t=5~, ~t=7~ and ~t=10~, then for ~t=100~. Conclude.
3. Giving an approximate explanation of the rule.
   a. Expand ~(1+x)^2~. Taking ~x=0.01~, compare two years at ~1~ % and one year at ~2~ %.
   b. We accept that, for a small whole number ~t~, one year at ~t~ % has almost the same effect as ~t~ years at ~1~ %. Work out ~1.01^69~ and ~1.01^70~, to three decimal places, then explain the rule of 70. Why is this not a proof?
4. Other questions.
   a. We want to double a sum in ~10~ years. What rate does the rule of 70 give? Is it enough? With a calculator, find two numbers with one decimal place, ~0.1~ apart, such that the rate we want is between them. We accept that, if a positive number increases, then its tenth power increases too.
   b. Prices go up by ~2~ % per year. So, with a ~100~ € note, we buy a smaller quantity each year. Work out the yearly rate of change of this quantity, to two decimal places. By what number is it multiplied in ~35~ years, to three decimal places? Conclude.

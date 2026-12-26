The government spends €~10~ billion on public works. The people who receive this money spend part of it within the country, which becomes the income of other people, and so on. The economist John Maynard Keynes made this idea famous in 1936. How much income does this spending create in total?

We study a model: in each wave, ~80~% of the money received is spent within the country and ~20~% is saved. Let $d_n$ be the amount spent in wave ~n~, in billions of euros. Wave ~0~ is the government's spending: $d_0=10$.

1. The waves of spending.
   a. Calculate $d_1$ and $d_2$.
   b. What type of sequence is $(d_n)$? Express $d_n$ in terms of ~n~, then give the limit of the sequence.
2. The total income. For every natural number ~n~, let $S_n=d_0+d_1+\ldots+d_n$ be the income created by waves ~0~ to ~n~.
   a. Calculate $S_1$, $S_2$ and $S_3$.
   b. Write the sums $S_n$ and $0.8S_n$ one below the other, then subtract them. Deduce that $S_n=50\left(1-0.8^{n+1}\right)$.
   c. Find the limit of the sequence $(S_n)$. By how much is the government's spending multiplied? This number is called the **multiplier**.
3. Write a Python program that prints the first integer ~n~ such that $S_n\geqslant45$. What result does it print?
4. Where do the €~10~ billion go? Express in terms of $S_n$ the total amount saved by those who received the money from waves ~0~ to ~n~. What is its limit? Interpret the result.
5. The general case. The proportion spent within the country in each wave is a number ~c~ such that ~0<c<1~.
   a. Using the method of question 2), show that the total income tends to $\dfrac{10}{1-c}$. What is the multiplier?
   b. The proportion saved rises from ~20~% to ~25~%. How many billion euros of income are lost?
   c. For which value of ~c~ is the multiplier equal to ~2~?
6. A more realistic model. Out of every €~100~ received, each person pays €~25~ in taxes. They spend ~80~% of what is left, but one sixth of this spending buys foreign products.
   a. Calculate the proportion ~c~ spent within the country, then the multiplier.
   b. Give one assumption of the model that does not always hold in reality.

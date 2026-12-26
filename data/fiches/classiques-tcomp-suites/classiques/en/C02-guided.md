A region has ~1000~ thousand inhabitants, and this total does not change. Each year, ~8~% of country dwellers move to town and ~2~% of town dwellers move to the country. Will the countryside empty out?

We study this model. For every natural number ~n~, let ~r_n~ be the number of country dwellers and ~v_n~ the number of town dwellers, in thousands, after ~n~ years. We are given ~r_0=700~ and ~v_0=300~.

1. From one year to the next.
   a. Calculate ~r_1~ and ~v_1~.
   b. Express $r_{n+1}$ in terms of ~r_n~ and ~v_n~. Deduce that $r_{n+1}=0.9r_n+20$ for every natural number ~n~.
2. An expression for ~r_n~.
   a. Find the number ~c~ such that the constant sequence equal to ~c~ satisfies this relation.
   b. For every natural number ~n~, let $w_n=r_n-c$. Show that the sequence ~(w_n)~ is geometric. State its common ratio and its first term.
   c. Deduce ~r_n~ in terms of ~n~.
3. In the long run.
   a. Study whether the sequence ~(r_n)~ is increasing or decreasing.
   b. Find the limit of the sequence ~(r_n)~, then that of the sequence ~(v_n)~. Interpret the results.
4. Two thresholds.
   a. After how many years do town dwellers outnumber country dwellers?
   b. Write a Python program that prints the first integer ~n~ for which at most ~210~ thousand country dwellers are left. What result does it print?
5. Does the exodus stop?
   a. Suppose that the two populations are equal to their limits. How many people leave the country in one year? How many leave the town? Conclude.
   b. Now suppose that ~r_0=50~. Express ~r_n~ in terms of ~n~, then describe how the number of country dwellers changes.
6. The region wants to keep ~400~ thousand country dwellers in the long run. It tries to change the proportion of town dwellers who move to the country each year from ~2~% to another value ~t~. We go back to ~r_0=700~.
   a. Show that $r_{n+1}=(0.92-t)r_n+1000t$ for every natural number ~n~.
   b. For which value of ~t~ does the constant sequence equal to ~400~ satisfy this relation? Give the exact value, then a percentage rounded to one decimal place.
   c. Check that, for this value of ~t~, the sequence ~(r_n)~ tends to ~400~.

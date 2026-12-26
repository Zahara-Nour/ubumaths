We invest €~1~ for one year, at an annual rate of $100\%$. If the bank pays the interest all at once, we have €~2~ at the end of the year. Jacob Bernoulli wondered what happens when the interest is paid more often: the year is split into ~n~ equal periods and, at the end of each one, the capital increases by the fraction ~1/n~ of its value. Do we become rich if the bank pays the interest every second?

Source: J. Bernoulli, "Quaestiones nonnullae de usuris", Acta Eruditorum, May 1690.

For every integer ~n>=1~, let ~u_n~ be the capital, in euros, at the end of the year.

1. First calculations.
   a. Work out ~u_1~ and ~u_2~, then justify that ~u_n=(1+1/n)^n~.
   b. Give an approximate value of $u_{12}$ (interest paid every month) and of $u_{365}$ (interest paid every day). What do you notice?
2. For every real number ~x~, let ~f(x)=e^x-1-x~.
   a. Study the variations of ~f~ and determine its minimum.
   b. Deduce that ~e^x>=1+x~ for every real number ~x~, with equality only for ~x=0~. Interpret this using the tangent to the curve of the exponential function at the point where ~x=0~.
3. Upper and lower bounds.
   a. By taking ~x=1/n~, show that ~u_n<e~.
   b. By taking $x=-\dfrac{1}{n+1}$, show that $e<\left(1+\dfrac{1}{n}\right)^{n+1}$. Deduce that $e<u_n\left(1+\dfrac{1}{n}\right)$.
4. The answer to Bernoulli.
   a. Using question 3) b) with ~n=5~, show that ~e<3~.
   b. Show that, for every integer ~n>=1~, ~0<e-u_n<3/n~.
   c. With interest paid every day, how far are we, at most, from the number ~e~? Answer the question asked in the introduction.
5. The following program works out ~u_n~ for larger and larger values of ~n~.

   ```python
   def u(n):
       return (1 + 1 / n)**n

   for k in range(1, 17):
       print(k, u(10**k))
   ```

   a. Run the program. What does ~u_n~ seem to do for ~k~ from ~1~ to ~6~?
   b. Note the results for ~k=15~ and ~k=16~. Why must they be wrong?
   c. The computer keeps about ~16~ significant figures per number. Explain the result obtained for ~k=16~.
6. A realistic rate. The annual rate is now a real number ~x>0~: for $3\%$, we have ~x=0.03~. With ~n~ payments of interest, the final capital is ~(1+x/n)^n~.
   a. Show that ~(1+x/n)^n<e^x~.
   b. At a rate of $3\%$, how much more do we earn, at most, per euro invested, by replacing the single payment of interest with very frequent payments?

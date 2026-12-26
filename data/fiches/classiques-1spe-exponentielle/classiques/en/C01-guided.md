A living organism constantly renews its carbon-14. When it dies, this supply stops and the carbon-14 gradually disappears. The proportion of carbon-14 left ~t~ years after death is modelled by $p(t)=e^{-\lambda t}$, where $\lambda$ is a strictly positive real number. The **half-life** of carbon-14 is ~5730~ years: after this time, half of it is left.

Source: H. Godwin, "Half-life of Radiocarbon", Nature, 1962.

1. The constant $\lambda$.
   a. Which equation does $\lambda$ satisfy?
   b. Check with a calculator that $\lambda=1.21\times10^{-4}$ works, to within ~0.001~.
2. Here we use the exact relation of question 1) a).
   a. Show that, for every real number ~t>=0~, $p(t+5730)=\dfrac{1}{2}p(t)$. Interpret.
   b. For every natural number ~n~, let $u_n=p(5730n)$. What type of sequence is ~(u_n)~? Express ~u_n~ in terms of ~n~.
3. The speed of disappearance. From now on, we take $\lambda=1.21\times10^{-4}$.
   a. Show that $p'(t)=-\lambda p(t)$. Deduce whether ~p~ is increasing or decreasing.
   b. What does this equality say about the loss of carbon-14 per year?
   c. Work out the percentage of carbon-14 lost in one century. Does it depend on the century chosen?
4. A mummy was found in the Alps in 1991. We suppose that $53\%$ of its carbon-14 is left. The function `age` returns the smallest integer ~t~ such that $e^{-\lambda t}$ is less than or equal to ~r~.

   ```python
   from math import exp

   def age(r):
       t = 0
       while .........:
           t = .........
       return t
   ```

   a. Fill in the dotted gaps, then give `age(0.53)`.
   b. Why does only one age correspond to the proportion $53\%$?
5. A measurement is never exact. We now assume that the proportion is between $52\%$ and $54\%$. Find a lower and an upper bound for the age of the mummy with the program. How large is the uncertainty?
6. The limits of the method.
   a. What proportion of carbon-14 is left after ~50000~ years?
   b. Can we date a dinosaur fossil, ~66~ million years old, in this way?

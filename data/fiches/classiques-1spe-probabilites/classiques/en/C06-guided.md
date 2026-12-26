This game is named after the city where the mathematician Daniel Bernoulli published his study of it. A fair coin is tossed until the first head, but at most ~n~ times. The tosses are independent. If the first head comes up on toss ~k~, we receive ~2^k~ euros. If no head comes up in ~n~ tosses, we receive nothing. Let ~X~ be the amount received, in euros. The **fair price** of the game is $E(X)$: at this price, the net gain is zero on average.

Source: D. Bernoulli, "Specimen theoriae novae de mensura sortis", Commentarii of the Academy of Saint Petersburg, 1738.

1. An example: ~n=3~.
   a. Represent the game with a tree diagram.
   b. Give the probability distribution of ~X~, then the fair price.
2. The general case: ~n~ is an integer greater than or equal to ~1~.
   a. Show that $P(X=2^k)=\dfrac{1}{2^k}$ for every integer ~k~ from ~1~ to ~n~. What is the value of $P(X=0)$?
   b. Deduce that $E(X)=n$.
3. We play with ~n=20~, at the fair price.
   a. How much do we pay? How much can we receive, at best?
   b. Show that $P(X>20)=\dfrac{1}{2^4}-\dfrac{1}{2^{20}}$. About how many times out of ~100~ do we lose money?
   c. Show that, for every ~n~, $V(X)=2^{n+1}-2-n^2$. Deduce the standard deviation for ~n=20~, to the nearest unit. Comment.
4. The function `game(n)` simulates one game and returns the amount received. The instruction `random()` returns a random number between ~0~ and ~1~. Fill in the dotted lines.

   ```python
   from random import random

   def game(n):
       for k in range(1, n + 1):
           if random() < 0.5:
               return .........
       return .........
   ```

5. The paradox.
   a. What happens to the fair price as ~n~ increases? What price would we really agree to pay?
   b. Gabriel Cramer suggests measuring the **satisfaction** given by an amount ~x~ by $\sqrt{x}$: ten times more money does not make us ten times happier. Let $r=\dfrac{1}{\sqrt{2}}$. Show that $E(\sqrt{X})=r+r^2+\ldots+r^n$, then that $E(\sqrt{X})<\dfrac{r}{1-r}$.

      Source: letter from Gabriel Cramer to Nicolaus Bernoulli, 1728, quoted by Daniel Bernoulli.

   c. Check that $\dfrac{r}{1-r}=1+\sqrt{2}$. A certain amount ~c~ gives the same satisfaction as the game if $\sqrt{c}=E(\sqrt{X})$. Show that ~c~ never exceeds ~6~ euros, whatever the value of ~n~.

This game is named after the city where the mathematician Daniel Bernoulli published his study of it. A fair coin is tossed until the first head, but at most ~n~ times. The tosses are independent. If the first head comes up on toss ~k~, we receive ~2^k~ euros. If no head comes up in ~n~ tosses, we receive nothing. Let ~X~ be the amount received, in euros. The **fair price** of the game is $E(X)$: at this price, the net gain is zero on average.

Source: D. Bernoulli, "Specimen theoriae novae de mensura sortis", Commentarii of the Academy of Saint Petersburg, 1738.

1. For ~n=3~, represent the game with a tree diagram and calculate the fair price. Then show that, for every integer ~n>=1~, the fair price is ~n~ euros.
2. We play with ~n=20~, at the fair price. Calculate the probability of receiving more than we paid. Why is this result surprising?
3. Show that $V(X)=2^{n+1}-2-n^2$. Calculate the standard deviation for ~n=20~ and comment.
4. What happens to the fair price as ~n~ increases? To explain this paradox, Gabriel Cramer suggests measuring the satisfaction given by an amount ~x~ by $\sqrt{x}$. So a certain amount ~c~ gives the same satisfaction as the game if $\sqrt{c}=E(\sqrt{X})$. Write $E(\sqrt{X})$ as a sum of terms of a geometric sequence with common ratio $\dfrac{1}{\sqrt{2}}$, then show that ~c~ never exceeds ~6~ euros, whatever the value of ~n~.

   Source: letter from Gabriel Cramer to Nicolaus Bernoulli, 1728, quoted by Daniel Bernoulli.

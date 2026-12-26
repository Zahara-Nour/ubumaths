Every spring, vegetable growers decide how much to plant according to the **previous year's** price. The whole harvest is then sold, and the price adjusts so that the quantity demanded is equal to the quantity supplied. Does this price eventually settle?

We study a model. For every natural number ~n~, let ~p_n~ be the price of a crate of vegetables, in euros, in year ~n~. We are given ~p_0=2~. For every integer ~n>=1~, the quantities in year ~n~, in thousands of crates, are:

- quantity demanded: $120-5p_n$;
- quantity supplied: $4p_{n-1}+12$.

1. The first few years.
   a. Justify that, for every natural number ~n~, $120-5p_{n+1}=4p_n+12$. Deduce that $p_{n+1}=-0.8p_n+21.6$.
   b. Calculate ~p_1~, ~p_2~, ~p_3~ and ~p_4~. Is the sequence ~(p_n)~ increasing? decreasing?
2. The equilibrium price.
   a. Find the number ~c~ such that $c=-0.8c+21.6$.
   b. Calculate the quantity demanded and the quantity supplied when the price stays equal to ~c~ from one year to the next. Explain the name “equilibrium price”.
3. The cobweb. The lines with equations $y=-0.8x+21.6$ and $y=x$ have been drawn.

   ```courbe
   x: 0 ; 25
   y: 0 ; 25
   grille: 5 ; 5
   repere: orthonormé
   taille: grande
   f(x) = -0.8*x + 21.6   bleu
   g(x) = x   vert pointillé
   description: Two lines in a coordinate system with equal scales. The line with equation y = -0.8x + 21.6, drawn solid, goes down. The line with equation y = x, drawn dashed, goes up.
   ```

   a. Mark ~p_0~ on the horizontal axis, then construct ~p_1~, ~p_2~, ~p_3~ and ~p_4~ using the two lines.
   b. What conjecture can be made about the price as ~n~ becomes large?
4. The limit. For every natural number ~n~, let $v_n=p_n-c$, where ~c~ is the equilibrium price.
   a. Show that the sequence ~(v_n)~ is geometric. State its common ratio and its first term.
   b. Express ~v_n~, then ~p_n~, in terms of ~n~.
   c. By treating even ~n~ and odd ~n~ separately, show that $-10\times0.8^n\leqslant v_n\leqslant10\times0.8^n$.
   d. Deduce the limit of the sequence ~(v_n)~, then that of the sequence ~(p_n)~.
5. Write a Python program that prints the first integer ~n~ for which the gap between ~p_n~ and ~c~ is at most €~0.10~. Does the gap then stay below €~0.10~?
6. More responsive growers. The demand does not change.
   a. The quantity supplied becomes $6p_{n-1}-12$, and ~p_0=11~. You may assume that the equilibrium price ~c~ is the same and that, for every natural number ~n~, $p_n=c-(-1.2)^n$. Calculate ~p_1~, ~p_2~, ~p_3~ and an approximate value of ~p_{14}~. What happens to the gap from the equilibrium price? What do you think of the model?
   b. The quantity supplied becomes $5p_{n-1}$, and ~p_0=2~. Show that $p_{n+1}=24-p_n$ for every natural number ~n~. Describe how the price changes.
   c. In the three cases, compare the coefficient of the price in the supply (~4~, ~5~ or ~6~) with the number ~5~ in the demand. When does the price settle?

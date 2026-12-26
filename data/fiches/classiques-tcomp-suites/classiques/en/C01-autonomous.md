Every spring, vegetable growers decide how much to plant according to the **previous year's** price. The whole harvest is then sold, and the price adjusts so that the quantity demanded is equal to the quantity supplied. Does this price eventually settle?

We study a model. For every natural number ~n~, let ~p_n~ be the price of a crate of vegetables, in euros, in year ~n~. We are given ~p_0=2~. For every integer ~n>=1~, the quantities in year ~n~, in thousands of crates, are:

- quantity demanded: $120-5p_n$;
- quantity supplied: $4p_{n-1}+12$.

1. Show that, for every natural number ~n~, $p_{n+1}=-0.8p_n+21.6$. Construct the first terms of the sequence using the lines with equations $y=-0.8x+21.6$ and $y=x$, then make a conjecture about how the price changes.
2. The equilibrium price is the number ~c~ such that the constant sequence equal to ~c~ satisfies this relation. Find ~c~, then study the sequence with general term $v_n=p_n-c$ to prove the conjecture.
3. From which year onwards does the gap between the price and the equilibrium price stay at most €~0.10~? You may write a program.
4. The demand does not change, but the growers become more responsive. Study how the price changes when the quantity supplied is $6p_{n-1}-12$ with ~p_0=11~, then when it is $5p_{n-1}$ with ~p_0=2~. Does the model still make sense? In which case does the price settle?

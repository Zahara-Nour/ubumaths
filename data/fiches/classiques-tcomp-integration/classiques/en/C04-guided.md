At a market, a customer buys strawberries if the price is not more than the maximum they are willing to pay. The difference between this maximum and the price paid is their **surplus**: it is what they save compared with what they were ready to give.

1. Counting. Five customers each want one punnet. They are willing to pay at most €10, €8, €6, €4 and €2.
   a. A punnet costs €4. How many customers buy one? Calculate the sum of their surpluses.
   b. Same question if a punnet costs €6.
2. Many buyers. Quantities $q$ are now in tonnes and prices in €/kg, with $0\leqslant q\leqslant11$. The buyers who offer the most are served first. When $q$ tonnes have already been sold, the next buyer is willing to pay at most $d(q)=\dfrac{12}{q+1}$: this is the **demand**. In the same way, when $q$ tonnes have already been sold, the producers agree to sell the next kilogram from the price $o(q)=q$ upwards: this is the **supply**.

   ```courbe
   x: 0 ; 6
   y: 0 ; 12
   grille: 1 ; 1
   axes: x = Quantity (tonnes) ; y = Price (€/kg)
   d(x) = 12/(x+1)   bleu   nom=d
   o(x) = x   orange   nom=o
   taille: grande
   description: The curve of d, in blue, falls from height 12. The curve of o, in orange, is a straight line rising from the origin. The two curves cross.
   ```

   a. At **equilibrium**, demand is equal to supply. Find by calculation the quantity sold and the equilibrium price.
   b. On the graph, how many euros does one unit of area represent, that is, a rectangle of width ~1~ tonne and height €1/kg?
3. The surpluses at equilibrium. The consumer surplus is the area between the curve of $d$ and the horizontal line whose height is the equilibrium price, from ~0~ to the quantity sold. The producer surplus is the area between this line and the curve of $o$.
   a. Calculate the consumer surplus. Give the exact value, then the amount rounded to the nearest euro.
   b. Calculate the producer surplus.
   c. Calculate the total surplus. Which area does it represent on the graph?
4. Why the equilibrium? If $q$ tonnes are exchanged, the total surplus is $W(q)=\displaystyle\int_0^q\left(d(x)-x\right)\,\mathrm{d}x$.
   a. Find $W'(q)$. Deduce the variations of $W$ on $[0\,;11]$. For which quantity is the total surplus greatest?
   b. Express $W(q)$ using the function $\ln$. Find the total surplus of question 3) again.
5. A price ceiling. The price can no longer be more than €2/kg.
   a. What quantity do the producers supply at this price? We assume that the buyers who offer the most are served first.
   b. Calculate the new consumer and producer surpluses. Who gains? Who loses?
   c. Calculate the loss in total surplus. Which area does it represent on the graph?
6. A tax. There is no longer a ceiling, but the State collects a tax of €2 per kilogram: when the buyer pays €7/kg, the producer receives only €5/kg.
   a. The quantity sold $q$ now satisfies $d(q)-q=2$. Explain why, then find $q$, the price paid and the price received.
   b. Calculate the consumer surplus, the producer surplus and the revenue of the State.
   c. Compare the total loss with that of the ceiling. What is different? Which questions does this model leave aside?

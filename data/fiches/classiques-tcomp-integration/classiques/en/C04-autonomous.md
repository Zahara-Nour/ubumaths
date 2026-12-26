At a market, a customer buys strawberries if the price is not more than the maximum they are willing to pay. The difference between this maximum and the price paid is their **surplus**. For example, a customer ready to pay €10 for a punnet sold at €4 has a surplus of €6.

Quantities $q$ are in tonnes and prices in €/kg, with $0\leqslant q\leqslant11$. The buyers who offer the most are served first. When $q$ tonnes have already been sold, the next buyer is willing to pay at most $d(q)=\dfrac{12}{q+1}$: this is the **demand**. In the same way, when $q$ tonnes have already been sold, the producers agree to sell the next kilogram from the price $o(q)=q$ upwards: this is the **supply**. At **equilibrium**, demand is equal to supply.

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

The **consumer surplus** is the area between the curve of $d$ and the horizontal line whose height is the price paid, from ~0~ to the quantity sold. The **producer surplus** is the area between the horizontal line whose height is the price received and the curve of $o$. One unit of area represents €$1\,000$.

1. Find the equilibrium quantity and price. Calculate the consumer surplus, the producer surplus and their total, rounded to the nearest euro.
2. If $q$ tonnes are exchanged, the total surplus is $W(q)=\displaystyle\int_0^q\left(d(x)-x\right)\,\mathrm{d}x$. Show that it is greatest at equilibrium.
3. The price is capped at €2/kg. We assume that the buyers who offer the most are served first. What quantity is sold? Who gains, who loses, and how much? Interpret the total loss as an area.
4. Instead of the ceiling, the State collects a tax of €2 per kilogram: the producer receives €2/kg less than what the buyer pays. Find the quantity sold, the price paid and the price received. Calculate the surpluses and the revenue of the State. Compare with the ceiling. Which questions does this model leave aside?

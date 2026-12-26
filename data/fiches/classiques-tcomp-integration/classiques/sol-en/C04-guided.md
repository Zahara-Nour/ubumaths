A customer's surplus is a difference between two prices. When there are many buyers, adding up all these differences amounts to finding an area between two curves.

1.
   a. The customers ready to pay €10, €8, €6 and €4 buy a punnet; the fourth one pays exactly their maximum. **There are ~4~ buyers.** Their surpluses are €6, €4, €2 and €0. **The sum of the surpluses is €12.**

   b. **There are ~3~ buyers**, with surpluses of €4, €2 and €0. **The sum is €6.** When the price rises, there are fewer buyers, and each of them saves less.

2.
   a. We solve $d(q)=o(q)$, with $q\geqslant0$:

      $$\begin{align*} \dfrac{12}{q+1}=q &\iff q(q+1)=12 \\ &\iff q^2+q-12=0 \end{align*}$$

      The discriminant is $1+48=49$. The solutions are $\dfrac{-1-7}{2}=-4$ and $\dfrac{-1+7}{2}=3$. A quantity is positive, so $q=3$. The price is $o(3)=3$. **~3~ tonnes are sold, at a price of €3 per kg.**

   b. One tonne is equal to $1\,000$ kg. At €1/kg, this makes €$1\,000$. **One unit of area represents €$1\,000$.**

3.
   a. The price is ~3~ and the quantity is ~3~. Under the line, there is a square of area $3\times3=9$. On $[0\,;3]$, the function $d$ is continuous and its curve is above this line. An antiderivative of $x\mapsto\dfrac{12}{x+1}$ is $x\mapsto12\ln(x+1)$. The consumer surplus is:

      $$\begin{align*} \displaystyle\int_0^3 d(x)\,\mathrm{d}x-9 &= \left[12\ln(x+1)\right]_0^3-9 \\ &= 12\ln(4)-9 \end{align*}$$

      We have $12\ln(4)-9\approx7.6355$. **The consumers save about €$7\,636$ in total.**

   b. From the square, we remove the area under the curve of $o$:

      $$9-\displaystyle\int_0^3 x\,\mathrm{d}x=9-\left[\dfrac{x^2}{2}\right]_0^3=9-4.5=4.5$$

      **The producer surplus is €$4\,500$**: this is what they earn on top of their minimum prices.

   c. The total is $12\ln(4)-9+4.5=12\ln(4)-4.5\approx12.1355$. **The total surplus is about €$12\,136$.** It is the area between the two curves, from ~0~ to ~3~ tonnes. In the figure, the consumer surplus is in blue and the producer surplus in orange.

      ```courbe
      x: 0 ; 6
      y: 0 ; 12
      grille: 1 ; 1
      axes: x = Quantity (tonnes) ; y = Price (€/kg)
      d(x) = 12/(x+1)   bleu   nom=d
      o(x) = x   orange   nom=o
      p(x) = 3 sur [0 ; 3]   gris
      aire: d ; p ; 0 ; 3
      aire: o ; p ; 0 ; 3
      taille: grande
      description: The curves of d and o cross at the point with coordinates 3 and 3. In blue, the region between the curve of d and the line at height 3: the consumer surplus. In orange, the region between this line and the curve of o: the producer surplus.
      ```

4.
   a. The function $x\mapsto d(x)-x$ is continuous on $[0\,;11]$. By the theorem seen in class, $W$ is differentiable and its derivative is this function:

      $$\begin{align*} W'(q) &= \dfrac{12}{q+1}-q=\dfrac{12-q-q^2}{q+1} \\ &= \dfrac{(3-q)(q+4)}{q+1} \end{align*}$$

      On $[0\,;11]$, $q+4$ and $q+1$ are strictly positive. So $W'(q)$ has the sign of $3-q$. **The function $W$ is increasing on $[0\,;3]$ and decreasing on $[3\,;11]$. The total surplus is greatest for $q=3$: this is the equilibrium quantity.**

      Before ~3~ tonnes, a buyer is still ready to pay more than what the producer asks for: both benefit from the exchange. After ~3~ tonnes, this is no longer true.

   b. An antiderivative of $x\mapsto\dfrac{12}{x+1}-x$ is $x\mapsto12\ln(x+1)-\dfrac{x^2}{2}$, which is zero at $0$. **So $W(q)=12\ln(q+1)-\dfrac{q^2}{2}$.** We find $W(3)=12\ln(4)-4.5$ again.

5.
   a. At €2/kg, the producers sell as long as $o(q)\leqslant2$. **They supply ~2~ tonnes.** The buyers would like more: there is a shortage.

   b. The buyers pay €2/kg for ~2~ tonnes. The consumer surplus is:

      $$\displaystyle\int_0^2 d(x)\,\mathrm{d}x-2\times2=12\ln(3)-4\approx9.183$$

      The producer surplus is $4-\displaystyle\int_0^2 x\,\mathrm{d}x=4-2=2$.

      | Surplus | Equilibrium | Ceiling |
      | --- | --- | --- |
      | Consumers | €$7\,636$ | €$9\,183$ |
      | Producers | €$4\,500$ | €$2\,000$ |

      **Taken together, the consumers gain about €$1\,548$ and the producer surplus falls by €$2\,500$.** But not all consumers gain: those who can no longer find strawberries lose out.

   c. The new total is $12\ln(3)-2$. The loss is:

      $$\begin{align*} W(3)-W(2) &= 12\ln(4)-4.5-(12\ln(3)-2) \\ &= 12\ln\left(\dfrac{4}{3}\right)-2.5 \\ &\approx 0.952 \end{align*}$$

      **About €952 is lost.** This is the area between the two curves, from ~2~ to ~3~ tonnes: it represents the exchanges that no longer take place. In the figure, it is hatched.

      ```courbe
      x: 0 ; 6
      y: 0 ; 12
      grille: 1 ; 1
      axes: x = Quantity (tonnes) ; y = Price (€/kg)
      d(x) = 12/(x+1)   bleu   nom=d
      o(x) = x   orange   nom=o
      p(x) = 2 sur [0 ; 2]   gris
      r(x) = 12/(x+1) sur [2 ; 3]   rouge
      aire: d ; p ; 0 ; 2
      aire: o ; p ; 0 ; 2
      aire: r ; o ; 2 ; 3 hachures
      taille: grande
      description: Between 0 and 2 tonnes, in blue, the region between the curve of d and the line at height 2, and in orange, the region between this line and the curve of o. Between 2 and 3 tonnes, hatched in red, the small region between the two curves: the loss.
      ```

6.
   a. If the buyer pays $d(q)$, the producer receives $d(q)-2$. At equilibrium, this price received is $o(q)=q$. So $d(q)-2=q$, that is, **$d(q)-q=2$**. We solve:

      $$\begin{align*} \dfrac{12}{q+1}=q+2 &\iff 12=(q+1)(q+2) \\ &\iff q^2+3q-10=0 \end{align*}$$

      The discriminant is $9+40=49$. The solutions are $\dfrac{-3-7}{2}=-5$ and $\dfrac{-3+7}{2}=2$. A quantity is positive: **$q=2$ tonnes**. **The buyer pays $d(2)=4$, that is, €4 per kg, and the producer receives €2 per kg.** The price paid rises by only €1/kg compared with the equilibrium: both sides bear the tax.

   b. The consumer surplus is:

      $$\displaystyle\int_0^2 d(x)\,\mathrm{d}x-2\times4=12\ln(3)-8\approx5.183$$

      **It is about €$5\,183$.** The producer receives €2/kg for ~2~ tonnes, as with the ceiling: **the producer surplus is €$2\,000$**. The State receives €2/kg on ~2~ tonnes, that is, $2\times2=4$: **its revenue is €$4\,000$**.

   c. The total is $12\ln(3)-8+2+4=12\ln(3)-2$, as with the ceiling. **The total loss is the same, about €952**, because the quantity sold is the same: ~2~ tonnes. **What changes is how it is shared**: with the tax, €$4\,000$ goes to the State instead of the consumers.

      The model adds up euros without looking at who receives them, or at what the tax is used for. **So it is not enough to say which measure is better.**

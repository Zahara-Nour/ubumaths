A customer's surplus is a difference between two prices. When there are many buyers, adding up all these differences amounts to finding an area between two curves.

1. We solve $d(q)=o(q)$, with $q\geqslant0$:

   $$\begin{align*} \dfrac{12}{q+1}=q &\iff q(q+1)=12 \\ &\iff q^2+q-12=0 \end{align*}$$

   The discriminant is ~49~ and the solutions are ~-4~ and ~3~. A quantity is positive, so $q=3$, and the price is $o(3)=3$. **At equilibrium, ~3~ tonnes are sold at €3 per kg.**

   An antiderivative of $x\mapsto\dfrac{12}{x+1}$ is $x\mapsto12\ln(x+1)$. On $[0\,;3]$, the curve of $d$ is above the line at height ~3~. The consumer surplus is:

   $$\begin{align*} \displaystyle\int_0^3 d(x)\,\mathrm{d}x-3\times3 &= \left[12\ln(x+1)\right]_0^3-9 \\ &= 12\ln(4)-9\approx7.6355 \end{align*}$$

   The producer surplus is:

   $$3\times3-\displaystyle\int_0^3 x\,\mathrm{d}x=9-\left[\dfrac{x^2}{2}\right]_0^3=4.5$$

   **The consumer surplus is about €$7\,636$ and the producer surplus is €$4\,500$. The total is about €$12\,136$**: this is the area between the two curves, from ~0~ to ~3~ tonnes.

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

2. The function $x\mapsto d(x)-x$ is continuous on $[0\,;11]$. By the theorem seen in class, $W$ is differentiable and:

   $$\begin{align*} W'(q) &= \dfrac{12}{q+1}-q=\dfrac{12-q-q^2}{q+1} \\ &= \dfrac{(3-q)(q+4)}{q+1} \end{align*}$$

   On $[0\,;11]$, $q+4$ and $q+1$ are strictly positive: $W'(q)$ has the sign of $3-q$. The function $W$ is increasing on $[0\,;3]$, then decreasing on $[3\,;11]$. **The total surplus is therefore greatest for $q=3$, at equilibrium.** Beyond that, the next buyer would pay less than what the producer asks for.

3. At €2/kg, the producers sell as long as $o(q)\leqslant2$. **So ~2~ tonnes are sold.** The consumer surplus is:

   $$\displaystyle\int_0^2 d(x)\,\mathrm{d}x-2\times2=12\ln(3)-4\approx9.183$$

   The producer surplus is $4-\displaystyle\int_0^2 x\,\mathrm{d}x=4-2=2$.

   | Surplus | Equilibrium | Ceiling |
   | --- | --- | --- |
   | Consumers | €$7\,636$ | €$9\,183$ |
   | Producers | €$4\,500$ | €$2\,000$ |

   **The consumers, taken together, gain about €$1\,548$, and the producers lose €$2\,500$.** But the consumers who can no longer find strawberries lose out.

   The new total is $12\ln(3)-2$. The loss is:

   $$\begin{align*} 12\ln(4)-4.5-(12\ln(3)-2) &= 12\ln\left(\dfrac{4}{3}\right)-2.5 \\ &\approx 0.952 \end{align*}$$

   **About €952 is lost in total.** This is the area between the two curves, from ~2~ to ~3~ tonnes: it represents the exchanges that no longer take place.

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

4. The buyer pays $d(q)$ and the producer receives $o(q)=q$. The difference is the tax: $d(q)-q=2$. We solve:

   $$\begin{align*} \dfrac{12}{q+1}=q+2 &\iff 12=(q+1)(q+2) \\ &\iff q^2+3q-10=0 \end{align*}$$

   The discriminant is ~49~ and the solutions are ~-5~ and ~2~. A quantity is positive, so $q=2$. **~2~ tonnes are sold; the buyer pays $d(2)=4$, that is, €4 per kg, and the producer receives €2 per kg.**

   The consumer surplus is $12\ln(3)-2\times4\approx5.183$, **about €$5\,183$**. The producers receive the same price as with the ceiling, for the same quantity: **their surplus is €$2\,000$**. The State receives €2/kg on ~2~ tonnes: **its revenue is €$4\,000$**.

   The total is $12\ln(3)-8+2+4=12\ln(3)-2$, as with the ceiling. **The total loss is the same, about €952, but it is shared differently**: with the tax, €$4\,000$ goes to the State instead of the consumers.

   The model adds up euros without looking at who receives them, or at what the tax is used for. **So it is not enough to say which measure is better.**

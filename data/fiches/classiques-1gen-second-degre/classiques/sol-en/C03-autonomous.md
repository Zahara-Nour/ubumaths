The idea: if the price is too low, each bottle brings in little. If it is too high, few are sold. The best price is in between, at the vertex of a parabola.

1. The revenue is the price multiplied by the quantity:

   $$\begin{align*} R(x) &= x(1\,200-100x) \\ &= x\times(-100)(x-12) \\ &= -100x(x-12) \end{align*}$$

   The roots are ~0~ and ~12~. The coefficient of ~x^2~ is ~-100~, which is negative: the parabola opens downwards. Its vertex is the highest point. Its axis passes midway between the roots: it is the line with equation ~x=6~.

   At this price, the owner sells $1\,200-100\times6=600$ bottles and his revenue is $R(6)=6\times600=3\,600$.

   ```variation
   variable: x
   domain: 0, 6, 12

   variation: R(x)
     0: 0, bottom
     6: 3600, top
     12: 0, bottom
   ```

   **The price of ~6~ € gives the greatest revenue: $3\,600$ € per day, for ~600~ bottles sold.**

2. We expand each side:

   $$\begin{align*} R(x)-3\,200 &= -100x(x-12)-3\,200 \\ &= -100x^2+1\,200x-3\,200 \end{align*}$$

   $$\begin{align*} &-100(x-4)(x-8) \\ &= -100(x^2-12x+32) \\ &= -100x^2+1\,200x-3\,200 \end{align*}$$

   The two results are the same: the equality is true. The factor ~-100~ is always negative. The factors ~x-4~ and ~x-8~ are zero for ~x=4~ and for ~x=8~. Each one is negative before this value and positive after.

   ```variation
   variable: x
   domain: 0, 4, 8, 12

   sign: -100
     0,4: -
     4,8: -
     8,12: -

   sign: x-4
     0,4: -
     4: z
     4,8: +
     8,12: +

   sign: x-8
     0,4: -
     4,8: -
     8: z
     8,12: +

   sign: R(x)-3200
     0,4: -
     4: z
     4,8: +
     8: z
     8,12: -
   ```

   The revenue is at least $3\,200$ € when $R(x)-3\,200$ is positive or zero. **All prices from ~4~ € to ~8~ € are suitable.**

3.
   a. On each bottle sold for ~x~ euros, the owner keeps ~x-2~ euros. He sells $1\,200-100x$ bottles:

      $$\begin{align*} B(x) &= (x-2)(1\,200-100x) \\ &= -100(x-2)(x-12) \end{align*}$$

   b. The roots are ~2~ and ~12~. The parabola still opens downwards. Its axis passes midway between the roots:

      $$\dfrac{2+12}{2}=7$$

      At ~7~ €, he sells $1\,200-100\times7=500$ bottles, and $B(7)=5\times500=2\,500$. **The price of ~7~ € gives the greatest profit: $2\,500$ € per day.**

      **It is not the same price as in question 1).** At ~6~ €, the revenue is greatest, but the profit is only $B(6)=4\times600=2\,400$ euros. The graph shows the revenue ~R~ and the profit ~B~, with their vertices.

      ```courbe
      x: 0 ; 15
      y: 0 ; 4000
      grille: 1 ; 500
      axes: x = price (€) ; y = euros per day
      R(x) = -100*x*(x-12) sur [0 ; 12]   bleu   nom=R
      B(x) = -100*(x-2)*(x-12) sur [2 ; 12]   orange pointillé   nom=B
      points: S(6 ; 3600), T(7 ; 2500)
      taille: moyenne
      description: Two parabolas that open downwards. That of the revenue R goes from 0 to 12, with its vertex at S(6 ; 3600). That of the profit B, dotted, goes from 2 to 12, with its vertex at T(7 ; 2500).
      ```

4.
   a. The owner keeps ~x-c~ euros per bottle. So his profit is:

      $$(x-c)(1\,200-100x)=-100(x-c)(x-12)$$

      The roots are ~c~ and ~12~. The parabola opens downwards: the ideal price is midway between the roots.

      $$\dfrac{c+12}{2}=6+\dfrac{c}{2}$$

      **The ideal price is $6+\dfrac{c}{2}$ euros.** We find ~6~ € again for ~c=0~ and ~7~ € for ~c=2~.

   b. If ~c~ goes up by ~2~, then $\dfrac{c}{2}$ goes up by ~1~. **The ideal price goes up by only ~1~ €, half of the rise in the cost.** It is in the owner's interest to take the other half out of what he earns per bottle: if he raised his price too much, he would lose too many customers.

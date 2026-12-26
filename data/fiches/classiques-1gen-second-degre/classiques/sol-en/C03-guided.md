The idea: if the price is too low, each bottle brings in little. If it is too high, few are sold. The best price is in between, at the vertex of a parabola.

1.
   a. The revenue is $R(x)=x(1\,200-100x)$. We work out:

      $$\begin{align*} R(1) &= 1\times1\,100=1\,100 \\ R(4) &= 4\times800=3\,200 \\ R(8) &= 8\times400=3\,200 \\ R(10) &= 10\times200=2\,000 \end{align*}$$

   b. At ~1~ €, the owner sells $1\,100$ bottles, but his revenue is only $1\,100$ €. At ~4~ €, he sells only ~800~ bottles, and his revenue is $3\,200$ €. **No: selling as many bottles as possible is not enough to earn the most money.**
   c. We take out ~-100~ as a factor: $1\,200-100x=-100(x-12)$. So:

      $$R(x)=x\times(-100)(x-12)=-100x(x-12)$$

      **The roots are ~0~ and ~12~.** At ~0~ €, the water is free: the revenue is zero. At ~12~ €, the water is too expensive: nobody buys any, and the revenue is zero too.

2.
   a. The coefficient of ~x^2~ is ~-100~, which is negative: **the parabola opens downwards**. The axis of symmetry passes midway between the roots ~0~ and ~12~: **it is the line with equation ~x=6~**.
   b. The y-coordinate of the vertex is $R(6)=6\times600=3\,600$.

      ```variation
      variable: x
      domain: 0, 6, 12

      variation: R(x)
        0: 0, bottom
        6: 3600, top
        12: 0, bottom
      ```

   c. The revenue is greatest at the vertex of the parabola. Also, $1\,200-100\times6=600$. **The ideal price is ~6~ €. The owner sells ~600~ bottles per day and his revenue is $3\,600$ €.**

3.
   a. We expand each side:

      $$\begin{align*} R(x)-3\,200 &= -100x(x-12)-3\,200 \\ &= -100x^2+1\,200x-3\,200 \end{align*}$$

      $$\begin{align*} &-100(x-4)(x-8) \\ &= -100(x^2-12x+32) \\ &= -100x^2+1\,200x-3\,200 \end{align*}$$

      **The two results are the same: the equality is true.**

   b. The factor ~-100~ is always negative. The factor ~x-4~ is zero for ~x=4~, negative before and positive after. The factor ~x-8~ is zero for ~x=8~, negative before and positive after.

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

      The revenue is at least $3\,200$ € when $R(x)-3\,200$ is positive or zero. **All prices from ~4~ € to ~8~ € are suitable.** The prices at both ends are those of question 1) a) that give exactly $3\,200$ €.

4.
   a. On each bottle sold for ~x~ euros, the owner keeps ~x-2~ euros. He sells $1\,200-100x$ bottles. **So the profit is $B(x)=(x-2)(1\,200-100x)$.** Now $1\,200-100x=-100(x-12)$, so:

      $$B(x)=-100(x-2)(x-12)$$

   b. The roots are ~2~ and ~12~. The parabola opens downwards, because ~-100~ is negative. Its axis passes midway between the roots:

      $$\dfrac{2+12}{2}=7$$

      The number of bottles sold is $1\,200-100\times7=500$, and $B(7)=5\times500=2\,500$. **The ideal price is now ~7~ €. The owner sells ~500~ bottles and his profit is $2\,500$ € per day.**

   c. $B(6)=4\times600=2\,400$. This is less than $2\,500$ €. **No: the price of ~6~ € gives the greatest revenue, but not the greatest profit.** At ~7~ €, the owner sells less, but he also has fewer bottles to pay for.

      The graph shows the revenue ~R~ and the profit ~B~, with their vertices.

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

5.
   a. The owner keeps ~x-4~ euros per bottle:

      $$\begin{align*} D(x) &= (x-4)(1\,200-100x) \\ &= -100(x-4)(x-12) \end{align*}$$

      The roots are ~4~ and ~12~. The parabola opens downwards and its axis passes through their midpoint, ~8~. Also, $D(8)=4\times400=1\,600$. **The new ideal price is ~8~ €, and the profit is $1\,600$ € per day.**

   b. ~4-2=2~ and ~8-7=1~. **The cost of one bottle has gone up by ~2~ €, but the ideal price by only ~1~ €.**
   c. The roots are ~c~ and ~12~. The parabola opens downwards: the ideal price is midway between the roots.

      $$\dfrac{c+12}{2}=6+\dfrac{c}{2}$$

      **The ideal price is $6+\dfrac{c}{2}$ euros.** We check: for ~c=2~, we find ~6+1=7~; for ~c=4~, we find ~6+2=8~.

      **Only half of the rise in the cost is found in the ideal price.** It is in the owner's interest to take the other half out of what he earns per bottle: if he raised his price too much, he would lose too many customers.

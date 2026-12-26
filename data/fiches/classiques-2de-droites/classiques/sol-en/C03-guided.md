The idea is to translate each piece of information into the equation of a line: the solution is the point shared by the two lines.

1.
   a. Each animal has one head: **~x+y=35~**. There are ~2~ legs per pheasant and ~4~ per rabbit: **~2x+4y=94~**.
   b. The first equation gives **~y=-x+35~**. For the second one, ~4y=-2x+94~, so **~y=-0.5x+23.5~**.
   c. The gradients are ~-1~ and ~-0.5~. They are different: **the lines intersect**. They have exactly one common point, so **the problem has at most one solution**. The coordinates of this point must also be integers that are positive or zero.

2.
   a. The first line, called $d$, passes through $(0\,;35)$ and $(35\,;0)$. The second one, called $m$, passes through $(0\,;23.5)$ and $(35\,;6)$.

      ```courbe
      x: 0 ; 50
      y: 0 ; 40
      grille: 5 ; 5
      axes: x = x (pheasants) ; y = y (rabbits)
      f(x) = -x+35 sur [0 ; 35]   bleu   nom=d
      g(x) = -0.5*x+23.5 sur [0 ; 35]   orange   nom=m
      points: I(23 ; 12)
      taille: moyenne
      description: The line d for the heads, starting at the point (0 ; 35), and the line m for the legs, starting at the point (0 ; 23.5). They meet at the point I with coordinates (23 ; 12).
      ```

      **We read that the lines meet at about the point $(23\,;12)$.**

   b. At the point of intersection, the two expressions for ~y~ are equal:

      $$\begin{align*} -x+35 &= -0.5x+23.5 \\ 11.5 &= 0.5x \\ x &= 23 \end{align*}$$

      Then ~y=-23+35=12~. **The lines meet at the point $(23\,;12)$.**

   c. There are indeed ~23+12=35~ heads and ~2*23+4*12=46+48=94~ legs. **The cage contains ~23~ pheasants and ~12~ rabbits.**

3.
   a. Half of ~94~ is ~47~, and ~47-35=12~. **We find the number of rabbits.**
   b. **There are ~47~ legs left on the ground: one per pheasant and two per rabbit.** Subtract one leg on the ground per animal, that is one per head: subtract ~35~. Nothing is left for the pheasants, and one leg is left for each rabbit. **So the result is the number of rabbits.**
   c. The equation ~2x+4y=94~ becomes ~x+2y=47~. Write ~x+2y=(x+y)+y~. But ~x+y=35~, so ~35+y=47~. **We get ~y=47-35=12~: this is the trick.**

4.
   a. The equations are ~x+y=t~ and ~2x+4y=p~. The second one gives $x+2y=\dfrac{p}{2}$, that is $(x+y)+y=\dfrac{p}{2}$. Replace ~x+y~ by ~t~: **$y=\dfrac{p}{2}-t$**.

      Next, ~x=t-y~:

      $$\begin{align*} x &= t-\left(\dfrac{p}{2}-t\right) \\ &= 2t-\dfrac{p}{2} \end{align*}$$

      **We do have $x=2t-\dfrac{p}{2}$.**

   b. The numbers ~x~ and ~y~ must be integers that are positive or zero.

      - As ~y~ and ~t~ are integers, $\dfrac{p}{2}$ is an integer: ~p~ is even.
      - As ~y>=0~, we have $\dfrac{p}{2}\geqslant t$, so ~p>=2t~.
      - As ~x>=0~, we have $\dfrac{p}{2}\leqslant 2t$, so ~p<=4t~.

      **These conditions are enough.** If they are true, the formulas give two integers that are positive or zero, with ~x+y=t~ and ~2x+4y=p~.

      They are easy to understand: ~2t~ is the number of legs if there are only pheasants, and ~4t~ if there are only rabbits.

   c. **With ~93~ legs, there is no solution**, because ~93~ is odd.

      With ~150~ legs, the formula gives ~x=70-75=-5~. **This is impossible**: with ~35~ heads, there are at most ~4*35=140~ legs.

5.
   a. The equations are ~x+y=35~ and ~2x+2y=94~. They can be written ~y=-x+35~ and ~y=-x+47~. The lines have the same gradient ~-1~ and different y-intercepts. **They are parallel and distinct: there is no solution.** We can also see it directly: ~35~ animals with two legs have ~70~ legs, not ~94~.
   b. The second equation becomes ~2x+2y=70~, that is ~y=-x+35~. **The two lines are the same line.** The second piece of information tells us nothing more. The number of pheasants can be any integer from ~0~ to ~35~: **there are ~36~ possible ways**.

6.
   a. In the first case, ~8x~ coins are collected, which is ~3~ more than the price: **~y=8x-3~**. In the second case, ~7x~ coins are collected, which is ~4~ less than the price: **~y=7x+4~**.
   b. We look for the point shared by the two lines: ~8x-3=7x+4~ gives ~x=7~. Then ~y=8*7-3=53~. Check: ~7*7+4=53~.

      **There are ~7~ people and the object costs ~53~ coins.**

The idea is to translate each piece of information into the equation of a line: the solution is the point shared by the two lines.

1. Let ~x~ be the number of pheasants and ~y~ the number of rabbits. The heads give ~x+y=35~, so ~y=-x+35~. The legs give ~2x+4y=94~, so ~y=-0.5x+23.5~.

   The gradients ~-1~ and ~-0.5~ are different: the two lines intersect. They have exactly one common point.

   Let $d$ be the line for the heads and $m$ the line for the legs.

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

   We read that the lines meet at about the point $(23\,;12)$. By calculation:

   $$\begin{align*} -x+35 &= -0.5x+23.5 \\ 11.5 &= 0.5x \\ x &= 23 \end{align*}$$

   Then ~y=-23+35=12~. Check: ~23+12=35~ heads and ~2*23+4*12=46+48=94~ legs.

   **The cage contains ~23~ pheasants and ~12~ rabbits.**

2. Imagine that each animal lifts half of its legs. Half of the legs stay on the ground: one per pheasant and two per rabbit. Subtract one leg per head. Nothing is left for the pheasants, and one leg is left for each rabbit. **So the result is always the number of rabbits.** Here, ~47-35=12~.

   We can also see it with the equations. If there are ~t~ heads and ~p~ legs, then ~x+y=t~ and ~2x+4y=p~. The second one gives $x+2y=\dfrac{p}{2}$, that is $(x+y)+y=\dfrac{p}{2}$. Replace ~x+y~ by ~t~: **$y=\dfrac{p}{2}-t$**.

3.
   a. We have just seen that $y=\dfrac{p}{2}-t$. Next, ~x=t-y~:

      $$\begin{align*} x &= t-\left(\dfrac{p}{2}-t\right) \\ &= 2t-\dfrac{p}{2} \end{align*}$$

      These two numbers must be integers that are positive or zero.

      - As ~y~ and ~t~ are integers, $\dfrac{p}{2}$ is an integer: ~p~ is even.
      - As ~y>=0~, we have $\dfrac{p}{2}\geqslant t$, so ~p>=2t~.
      - As ~x>=0~, we have $\dfrac{p}{2}\leqslant 2t$, so ~p<=4t~.

      Conversely, if these conditions are true, the formulas give two integers that are positive or zero, with ~x+y=t~ and ~2x+4y=p~. **The problem has a solution exactly when ~p~ is even and ~2t<=p<=4t~.**

      **With ~35~ heads and ~93~ legs, there is no solution**, because ~93~ is odd. **With ~35~ heads and ~150~ legs, there is none either**: there are at most ~4*35=140~ legs. The formula would give ~x=70-75=-5~.

   b. Now ~y~ is the number of ducks. The heads still give ~y=-x+35~.

      - With ~94~ legs: ~2x+2y=94~ gives ~y=-x+47~. The lines have the same gradient ~-1~ and different y-intercepts. **They are parallel and distinct: there is no solution.**
      - With ~70~ legs: ~2x+2y=70~ gives ~y=-x+35~. **The two lines are the same line.** The number of pheasants can be any integer from ~0~ to ~35~: **there are ~36~ possible ways**.

4. Now ~x~ is the number of people and ~y~ is the price of the object, in coins. With ~8~ coins each, they collect ~3~ coins more than the price: ~y=8x-3~. With ~7~ coins each, they collect ~4~ coins less than the price: ~y=7x+4~.

   We look for the point shared by the two lines: ~8x-3=7x+4~ gives ~x=7~. Then ~y=8*7-3=53~. Check: ~7*7+4=53~.

   **There are ~7~ people and the object costs ~53~ coins.**

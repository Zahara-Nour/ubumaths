The idea is to find the equation of the line $(AB)$: its y-intercept is the product we want.

1. For ~2*3~, join $A(-2\,;4)$ and $B(3\,;9)$: we read the height ~6~. For ~3*4~, join $A(-3\,;9)$ and $B(4\,;16)$: we read the height ~12~.

   **Proof.** The points are $A(-a\,;a^2)$ and $B(b\,;b^2)$. As ~a~ and ~b~ are strictly positive, ~b+a~ is not zero. The gradient of $(AB)$ is:

   $$\begin{align*} \dfrac{b^2-a^2}{b-(-a)} &= \dfrac{(b-a)(b+a)}{b+a} \\ &= b-a \end{align*}$$

   So the equation has the form ~y=(b-a)x+k~. The point $B(b\,;b^2)$ gives:

   $$\begin{align*} k &= b^2-(b-a)b \\ &= b^2-b^2+ab \\ &= ab \end{align*}$$

   The equation of $(AB)$ is ~y=(b-a)x+ab~. The x-coordinate ~0~ is between ~-a~ and ~b~, so it is indeed the segment that crosses the y-axis. **It crosses it at height ~ab~: the parabola always multiplies correctly.**

2. **Dividing.** The quotient $35\div5$ is the number ~b~ such that ~5b=35~. So the segment that joins the points with x-coordinates ~-5~ and ~b~ arrives at height ~35~.

   Draw the line through the point $(-5\,;25)$ of the parabola and the point $(0\,;35)$ of the axis. **It meets the parabola again to the right of the axis, and the x-coordinate of this point is the quotient.**

   Check: the gradient of this line is $\dfrac{35-25}{0-(-5)}=\dfrac{10}{5}=2$, and its equation is ~y=2x+35~. For ~x=7~, we have ~2x+35=14+35=49~, and ~7^2=49~: the point $(7\,;49)$ is on the line and on the parabola. **We find $35\div5=7$.**

   **Reading a square root.** We want a positive ~a~ such that ~a*a=12~. When ~a=b~, the gradient ~b-a~ is zero: the segment is horizontal. Draw the line with equation ~y=12~. **It meets the parabola at the points with x-coordinates $-\sqrt{12}$ and $\sqrt{12}$.** We read about ~3.5~, and the calculator gives $\sqrt{12}\approx3.46$.

3.
   a. A segment arrives at height ~n~ when ~ab=n~, with ~a>=2~ and ~b>=2~.

      - Height ~12~: the pairs are $(2\,;6)$, $(3\,;4)$, $(4\,;3)$ and $(6\,;2)$. **Four segments.**
      - Height ~7~: the only products are ~1*7~ and ~7*1~, which use the number ~1~. **No segment.**
      - Height ~36~: ~a~ can be ~2~, ~3~, ~4~, ~6~, ~9~, ~12~ or ~18~, and each ~a~ gives exactly one ~b~. **Seven segments.**

   b. An integer is reached when it has a divisor other than ~1~ and itself. **So the integers that are never reached are exactly the prime numbers.**

      ```courbe
      x: -5 ; 5
      y: 0 ; 17
      grille: 1 ; 1
      f(x) = x^2 sur [-4 ; 4]   bleu
      g(x) = 0*x+4 sur [-2 ; 2]   orange
      h(x) = 1*x+6 sur [-2 ; 3]   gris
      k(x) = 2*x+8 sur [-2 ; 4]   gris
      l(x) = -1*x+6 sur [-3 ; 2]   gris
      m(x) = 0*x+9 sur [-3 ; 3]   orange
      p(x) = 1*x+12 sur [-3 ; 4]   gris
      r(x) = -2*x+8 sur [-4 ; 2]   gris
      s(x) = -1*x+12 sur [-4 ; 3]   gris
      v(x) = 0*x+16 sur [-4 ; 4]   orange
      points: P(0 ; 2), P(0 ; 3), P(0 ; 5), P(0 ; 7), P(0 ; 11), P(0 ; 13)
      taille: grande
      description: The parabola and the nine segments obtained for a and b between 2 and 4. They cross the y-axis at heights 4, 6, 8, 9, 12 and 16. The points P, at heights 2, 3, 5, 7, 11 and 13, are on none of the segments.
      ```

      Here, ~a~ and ~b~ go from ~2~ to ~4~. The points $P$ mark the prime numbers. The heights ~10~, ~14~ and ~15~ are not prime: they will be reached with larger numbers, such as ~2*5~, ~2*7~ and ~3*5~.

      The pairs $(a\,;b)$ and $(b\,;a)$ go two by two when ~a~ and ~b~ are different. Only a pair with ~a=b~ is left alone, and it exists when the integer is a square. **The number of segments is odd only for the squares: ~4~, ~9~, ~16~, ~25~, ~36~, etc.**

4. The points are $(p\,;p^2)$ and $(q\,;q^2)$, and ~q-p~ is not zero. The gradient is:

   $$\begin{align*} \dfrac{q^2-p^2}{q-p} &= \dfrac{(q-p)(q+p)}{q-p} \\ &= p+q \end{align*}$$

   The point $(p\,;p^2)$ gives the y-intercept ~p^2-(p+q)p=-pq~. **The line crosses the y-axis at height ~-pq~: it gives the opposite of the product.** For example, for ~p=2~ and ~q=3~, the line has equation ~y=5x-6~.

   This calculation is valid for any two different x-coordinates: the y-intercept is the opposite of the product of the two x-coordinates. In question 1), the x-coordinates were ~-a~ and ~b~. The opposite of ~(-a)*b~ is ~ab~: **this is the rule of signs**. Two x-coordinates with different signs have a negative product, and the line crosses the axis above the origin. Two x-coordinates with the same sign have a positive product, and the line crosses it below.

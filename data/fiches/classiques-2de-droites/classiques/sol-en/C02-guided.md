The idea is to find the equation of the line $(AB)$: its y-intercept is the product we want.

1.
   a. We have $A(-2\,;4)$ and $B(3\,;9)$. **We read that the segment crosses the y-axis at height ~6~.**
   b. The gradient is $\dfrac{9-4}{3-(-2)}=\dfrac{5}{5}=1$. So the equation has the form ~y=x+k~. The point $B(3\,;9)$ gives ~k=9-3=6~. **The equation of $(AB)$ is ~y=x+6~, and its y-intercept is indeed ~6=2*3~.**
   c. We have $A(-3\,;9)$ and $B(4\,;16)$. We read the height ~12~. The gradient is $\dfrac{16-9}{4-(-3)}=\dfrac{7}{7}=1$. The point $B$ gives the y-intercept ~16-4=12~. **The equation is ~y=x+12~, and ~12=3*4~.**

2.
   a. As ~a~ and ~b~ are strictly positive, ~b+a~ is not zero. Use ~b^2-a^2=(b-a)(b+a)~:

      $$\begin{align*} \dfrac{b^2-a^2}{b-(-a)} &= \dfrac{(b-a)(b+a)}{b+a} \\ &= b-a \end{align*}$$

      **The gradient of $(AB)$ is ~b-a~.**

   b. The equation has the form ~y=(b-a)x+k~. The point $B(b\,;b^2)$ gives:

      $$\begin{align*} k &= b^2-(b-a)b \\ &= b^2-b^2+ab \\ &= ab \end{align*}$$

      The equation of $(AB)$ is ~y=(b-a)x+ab~. The x-coordinate ~0~ is between ~-a~ and ~b~, so it is indeed the segment that crosses the axis. **It crosses it at height ~ab~: the parabola multiplies.**

3.
   a. **The three segments are parallel.** The gradient ~b-a~ depends only on the difference between the two numbers. Here, this difference is always ~1~: ~2-1=1~, ~3-2=1~ and ~4-3=1~. The three lines have the same gradient ~1~.
   b. The segment is horizontal when its gradient is zero, that is when ~a=b~. **These are the squares**: for example, the segment that gives ~5*5=25~ is horizontal.
   c. We want a positive ~a~ such that ~a*a=12~. Draw the horizontal line with equation ~y=12~. **It meets the parabola at the points with x-coordinates $-\sqrt{12}$ and $\sqrt{12}$.** We read about ~3.5~, and the calculator gives $\sqrt{12}\approx3.46$.

4.
   a. The line passes through $(-5\,;25)$ and $(0\,;35)$. Its gradient is $\dfrac{35-25}{0-(-5)}=\dfrac{10}{5}=2$, and its y-intercept is ~35~. **Its equation is ~y=2x+35~.**
   b. The point of the parabola with x-coordinate ~7~ is $(7\,;49)$. For ~x=7~, we have ~2x+35=14+35=49~. **This point is on the line.**

      By question 2), this line crosses the axis at height ~5*7~. So ~5*7=35~, and $35\div5=7$.

      **To divide ~35~ by ~5~**, draw the line through the point of the parabola with x-coordinate ~-5~ and the point $(0\,;35)$. It meets the parabola again to the right of the axis. **The x-coordinate of this point is the quotient.**

5.
   a. We look for the products ~ab=12~ with ~a>=2~ and ~b>=2~. **Four pairs work: $(2\,;6)$, $(3\,;4)$, $(4\,;3)$ and $(6\,;2)$.** For ~7~, the only products are ~1*7~ and ~7*1~, which use the number ~1~. **No segment arrives at height ~7~.**
   b. An integer ~n~ is reached when it can be written ~n=ab~ with ~a>=2~ and ~b>=2~, that is when it has a divisor other than ~1~ and itself. **So the integers that are never reached are exactly the prime numbers.**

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

   c. The possible values of ~a~ are the divisors of ~36~, except ~1~ and ~36~: ~2~, ~3~, ~4~, ~6~, ~9~, ~12~ and ~18~. Each of them has exactly one ~b~. **Seven segments arrive at height ~36~.**

      The pairs $(a\,;b)$ and $(b\,;a)$ go two by two when ~a~ and ~b~ are different. Only a pair with ~a=b~ is left alone, and it exists when the integer is a square. **The number of segments is odd only for the squares: ~4~, ~9~, ~16~, ~25~, ~36~, etc.** The segment left alone is horizontal.

6.
   a. The points are $(2\,;4)$ and $(3\,;9)$. The gradient is $\dfrac{9-4}{3-2}=5$. The point $(2\,;4)$ gives the y-intercept ~4-5*2=-6~. **The equation is ~y=5x-6~: the y-intercept is ~-6~, the opposite of ~2*3~.**
   b. The points are $(p\,;p^2)$ and $(q\,;q^2)$, and ~q-p~ is not zero. The gradient is:

      $$\begin{align*} \dfrac{q^2-p^2}{q-p} &= \dfrac{(q-p)(q+p)}{q-p} \\ &= p+q \end{align*}$$

      The point $(p\,;p^2)$ gives the y-intercept ~p^2-(p+q)p=-pq~. **The line crosses the axis at height ~-pq~: it gives the opposite of the product.**

      This calculation is valid for any two different x-coordinates: the y-intercept is the opposite of the product of the two x-coordinates. In questions 1) to 5), the x-coordinates were ~-a~ and ~b~. The opposite of ~(-a)*b~ is ~ab~: **this is the rule of signs**. Two x-coordinates with different signs have a negative product, and the line crosses the axis above the origin. Two x-coordinates with the same sign have a positive product, and the line crosses it below.

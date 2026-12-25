The idea is to study the sign of the difference ~A-G~: it is half of a square, so it is never negative.

1.
   a. We calculate:

      | $a$ | $b$ | $A$ | $G$ |
      | --- | --- | --- | --- |
      | $2$ | $8$ | $5$ | $\sqrt{16}=4$ |
      | $4$ | $9$ | $6.5$ | $\sqrt{36}=6$ |
      | $5$ | $5$ | $5$ | $\sqrt{25}=5$ |

      **We conjecture that the geometric mean is never greater than the arithmetic mean**, and that they are equal when the two numbers are equal.

   b. The perimeter of the rectangle is ~2(a+b)~. That of the square of side ~A~ is $4\times\dfrac{a+b}{2}=2(a+b)$: it is the same.

      The area of the rectangle is ~ab~. That of the square of side ~G~ is $(\sqrt{ab})^2=ab$, since $ab>0$: it is the same.

2.
   a. Since ~a~ and ~b~ are positive, $(\sqrt{a})^2=a$, $(\sqrt{b})^2=b$ and $\sqrt{a}\times\sqrt{b}=\sqrt{ab}$. So:

      $$(\sqrt{a}-\sqrt{b})^2=a-2\sqrt{ab}+b$$

   b. We write ~A-G~ over a common denominator:

      $$\begin{align*} A-G &= \dfrac{a+b}{2}-\sqrt{ab} \\ &= \dfrac{a+b-2\sqrt{ab}}{2} \\ &= \dfrac{(\sqrt{a}-\sqrt{b})^2}{2} \end{align*}$$

   c. A square is always positive or zero, so $A-G\geqslant0$: $G\leqslant A$.

      We have ~A=G~ exactly when $(\sqrt{a}-\sqrt{b})^2=0$, that is when $\sqrt{a}=\sqrt{b}$. Equality holds if and only if ~a=b~.

3.
   a. Let ~a~ and ~b~ be the sides of the rectangle, in cm. Here ~ab=36~, so $G=\sqrt{36}=6$. By question 2), $A\geqslant6$. The perimeter is ~2(a+b)=4A~, so it is at least ~24~ cm.

      It is ~24~ cm when ~A=G~, so when ~a=b~. This is the square of side ~6~ cm, and no other rectangle.

   b. Here ~2(a+b)=40~, so ~a+b=20~ and ~A=10~. By question 2), $G\leqslant10$. Since ~G~ is positive, $G^2\leqslant100$. Now the area is ~ab=G^2~. The largest possible area is ~100~ cm². It is reached only by the square of side ~10~ cm.

4.
   a. The diameter $[BC]$ has length ~a+b~. The line segment $[OM]$ is a radius, so $OM=\dfrac{a+b}{2}=A$.

      The line segment $[OB]$ is also a radius. Since ~a>b~, the point $O$ is between $B$ and $H$, so:

      $$\begin{align*} OH &= BH-BO \\ &= a-\dfrac{a+b}{2} \\ &= \dfrac{a-b}{2} \end{align*}$$

   b. The triangle $OHM$ has a right angle at $H$. By Pythagoras' theorem:

      $$\begin{align*} MH^2 &= OM^2-OH^2 \\ &= \dfrac{(a+b)^2}{4}-\dfrac{(a-b)^2}{4} \\ &= \dfrac{4ab}{4} \\ &= ab \end{align*}$$

      Indeed, ~(a+b)^2-(a-b)^2=4ab~, because the terms ~a^2~ and ~b^2~ cancel out. A length is positive, so $MH=\sqrt{ab}=G$.

   c. The longest side of a right-angled triangle is the hypotenuse, here $[OM]$. So $MH<OM$, that is ~G<A~ when ~a>b~.

      If ~a=b~, then $H$ is at $O$. The line segment $[MH]$ is itself a radius, and ~G=A~. We find $G\leqslant A$ again, with equality when ~a=b~. If ~a<b~, we swap the roles of ~a~ and ~b~.

5.
   a. We write everything over the common denominator ~x~, which is not zero:

      $$\begin{align*} x+\dfrac{1}{x}-2 &= \dfrac{x^2+1-2x}{x} \\ &= \dfrac{(x-1)^2}{x} \end{align*}$$

   b. The numerator is a square, so it is positive or zero. The denominator ~x~ is positive. So the quotient is positive or zero: $x+\dfrac{1}{x}\geqslant2$.

      Equality holds when ~(x-1)^2=0~, so only for ~x=1~.

   c. For ~a=x~ and $b=\dfrac{1}{x}$, we have $ab=1$, so ~G=1~. The inequality $A\geqslant G$ becomes:

      $$\dfrac{1}{2}\left(x+\dfrac{1}{x}\right)\geqslant1$$

      Multiplying by ~2~, we find $x+\dfrac{1}{x}\geqslant2$ again.

      For ~x=-1~, we find ~-1-1=-2~, which is less than ~2~: **the inequality is false**. The two means need positive numbers.

6.
   a. When the object is on the left, ~m*p=1.6*q~. When the object is on the right, ~2.5*p=m*q~.
   b. We write the second equality the other way round, ~m*q=2.5*p~, then we multiply side by side:

      $$\begin{align*} m\times p\times m\times q &= 1.6\times q\times2.5\times p \\ m^2\times pq &= 4\times pq \end{align*}$$

      Since ~pq~ is not zero, we divide by ~pq~: ~m^2=4~. A mass is positive, so ~m=2~ kg. This is the geometric mean of the two readings: $\sqrt{1.6\times2.5}=2$.

   c. The arithmetic mean is $\dfrac{1.6+2.5}{2}=2.05$ kg. This is not the correct mass: it is ~50~ g too much.

      With another object, the mass is again the geometric mean of the two readings, by the same calculation. Also, the readings are $m\times\dfrac{p}{q}$ and $m\times\dfrac{q}{p}$. Since $p\neq q$, one is greater than ~m~ and the other is smaller: they are different, so ~G<A~. **The arithmetic mean is always too large.**

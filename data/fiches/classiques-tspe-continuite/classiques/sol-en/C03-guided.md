To each position of the table we associate a number that is zero when the table is stable. A quarter turn changes this number into its opposite, so it is zero somewhere between the two positions.

1.
   a. The table is stable, so each leg touches the ground: the ends ~A~ and ~C~ are at heights ~z(x)~ and $z(x+\pi)$. The centre ~O~ is the midpoint of $[AC]$, so its height is the mean of these two heights:

      $$\dfrac{z(x)+z(x+\pi)}{2}$$

      The centre ~O~ is also the midpoint of $[BD]$, so its height is also:

      $$\dfrac{z\left(x+\frac{\pi}{2}\right)+z\left(x+\frac{3\pi}{2}\right)}{2}$$

   b. These two expressions give the height of the same point ~O~, so they are equal. We multiply by ~2~:

      $$z(x)+z(x+\pi)=z\left(x+\dfrac{\pi}{2}\right)+z\left(x+\dfrac{3\pi}{2}\right)$$

      The difference between the two sides is ~b(x)~. **If the table is stable, then ~b(x)=0~.**

2.
   a. The function ~z~ is continuous on $\mathbb{R}$, and so are linear functions. The functions $x\mapsto z(x+\pi)$, $x\mapsto z\left(x+\dfrac{\pi}{2}\right)$ and $x\mapsto z\left(x+\dfrac{3\pi}{2}\right)$ are continuous, as composites of continuous functions. **So ~b~ is continuous on $\mathbb{R}$**, as a sum and difference of continuous functions.
   b. We replace ~x~ with $x+\dfrac{\pi}{2}$ in the expression for ~b~:

      $$\begin{align*} b\left(x+\dfrac{\pi}{2}\right) &= z\left(x+\dfrac{\pi}{2}\right)+z\left(x+\dfrac{3\pi}{2}\right) \\ &-z(x+\pi)-z(x+2\pi) \end{align*}$$

      Now $z(x+2\pi)=z(x)$. We recognise the four terms of ~b(x)~, with the opposite signs: **$b\left(x+\dfrac{\pi}{2}\right)=-b(x)$**.

   c. At the start, leg ~A~ is at the point with angle $x_0$. A quarter turn brings it to the point with angle $x_0+\dfrac{\pi}{2}$. The function ~b~ is continuous on the interval $\left[x_0\,;x_0+\dfrac{\pi}{2}\right]$, and its values at the two endpoints, $b(x_0)$ and $-b(x_0)$, are opposites: ~0~ lies between them. By the intermediate value theorem, there is a real number $x_1$ in this interval such that $b(x_1)=0$.

      **When leg ~A~ is at the point with angle $x_1$, the table is stable**: we have turned it by at most a quarter turn.

3.
   a. When ~x=0~, the legs ~A~, ~B~, ~C~ and ~D~ are at the points with angles ~0~, $\dfrac{\pi}{2}$, $\pi$ and $\dfrac{3\pi}{2}$.

      $$\begin{align*} z(0) &= 2\cos(0)+\cos(0)=3 \\ z\left(\dfrac{\pi}{2}\right) &= 2\cos(\pi)+\cos\left(\dfrac{\pi}{2}\right)=-2 \\ z(\pi) &= 2\cos(2\pi)+\cos(\pi)=1 \\ z\left(\dfrac{3\pi}{2}\right) &= 2\cos(3\pi)+\cos\left(\dfrac{3\pi}{2}\right)=-2 \end{align*}$$

      So ~b(0)=3+1-(-2)-(-2)=8~. This number is not zero: **the table wobbles**.

   b. For every real number ~x~, $\cos(2x+2\pi)=\cos(2x)$ and $\cos(x+\pi)=-\cos(x)$. So:

      $$\begin{align*} z(x)+z(x+\pi) &= 2\cos(2x)+\cos(x) \\ &+2\cos(2x)-\cos(x) \\ &= 4\cos(2x) \end{align*}$$

      We replace ~x~ with $x+\dfrac{\pi}{2}$ in this equality:

      $$\begin{align*} z\left(x+\dfrac{\pi}{2}\right)+z\left(x+\dfrac{3\pi}{2}\right) &= 4\cos(2x+\pi) \\ &= -4\cos(2x) \end{align*}$$

      Subtracting, $b(x)=4\cos(2x)-(-4\cos(2x))$, that is, **$b(x)=8\cos(2x)$**.

   c. If ~x~ is in $\left[0\,;\dfrac{\pi}{2}\right]$, then $2x$ is in $[0\,;\pi]$. On this interval, the cosine is zero only at $\dfrac{\pi}{2}$. So ~b(x)=0~ is equivalent to $2x=\dfrac{\pi}{2}$, that is, $x=\dfrac{\pi}{4}$. **The table must be turned by $\dfrac{\pi}{4}$, which is an eighth of a turn.**

      We calculate the heights of the ground under ~A~, ~B~, ~C~ and ~D~ in this position:

      $$\begin{align*} z\left(\dfrac{\pi}{4}\right) &= 2\cos\left(\dfrac{\pi}{2}\right)+\cos\left(\dfrac{\pi}{4}\right)=\dfrac{\sqrt{2}}{2} \\ z\left(\dfrac{3\pi}{4}\right) &= 2\cos\left(\dfrac{3\pi}{2}\right)+\cos\left(\dfrac{3\pi}{4}\right)=-\dfrac{\sqrt{2}}{2} \\ z\left(\dfrac{5\pi}{4}\right) &= 2\cos\left(\dfrac{5\pi}{2}\right)+\cos\left(\dfrac{5\pi}{4}\right)=-\dfrac{\sqrt{2}}{2} \\ z\left(\dfrac{7\pi}{4}\right) &= 2\cos\left(\dfrac{7\pi}{2}\right)+\cos\left(\dfrac{7\pi}{4}\right)=\dfrac{\sqrt{2}}{2} \end{align*}$$

      The sum of the heights under ~A~ and ~C~ is zero, and so is the sum of the heights under ~B~ and ~D~: the table is indeed stable. But the four heights are not equal: **the table no longer wobbles, but it is not horizontal**.

4. At the step, the height of the ground jumps from one value to another: **the function ~z~ is not continuous**. The function ~b~ may then fail to be continuous, and the intermediate value theorem no longer applies: ~b~ can go from a positive number to a negative number without being zero. We can no longer claim that a stable position exists.

5.
   a. The table is square when leg ~B~ is a quarter turn away from leg ~A~: **$c=\dfrac{\pi}{2}$**.

      For every real number ~x~, $s(x+\pi)=z(x+\pi)+z(x+2\pi)$. Now $z(x+2\pi)=z(x)$, so **$s(x+\pi)=s(x)$**.

   b. We calculate ~r(x+c)=s(x+c)-s(x+2c)~.

      If $c=\dfrac{\pi}{2}$, then $2c=\pi$ and $s(x+2c)=s(x+\pi)=s(x)$. So ~r(x+c)=s(x+c)-s(x)~, that is, **~r(x+c)=-r(x)~**: this is the reasoning used for the square table.

      For the other values of ~c~, there is no reason for ~s(x+2c)~ to be equal to ~s(x)~. **We no longer know whether ~r(x)~ and ~r(x+c)~ have opposite signs**: we must find in another way two real numbers where ~r~ takes opposite signs.

   c. The number ~s(m)~ is the maximum of ~s~, so $s(m)\geqslant s(x)$ for every real number ~x~.

      $r(m)=s(m)-s(m+c)$, so $r(m)\geqslant0$.

      $r(m-c)=s(m-c)-s(m)$, so $r(m-c)\leqslant0$.

      The function ~s~ is continuous, as a sum of continuous functions, so ~r~ is continuous on $[m-c\,;m]$, as a difference of continuous functions. Moreover, ~0~ lies between ~r(m-c)~ and ~r(m)~. By the intermediate value theorem, there is a real number $x_2$ in $[m-c\,;m]$ such that $r(x_2)=0$, that is, $s(x_2)=s(x_2+c)$.

      **When leg ~A~ is at the point with angle $x_2$, the rectangular table is stable.** We cannot find $x_2$ by calculation in general, but it is enough to turn the table until it no longer wobbles.

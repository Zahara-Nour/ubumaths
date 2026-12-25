We replace the point $B$, which moves with the line, by the point $E$: the vectors $\overrightarrow{MA}$ and $\overrightarrow{ME}$ can be expressed with the centre $O$, and the difference of two squares makes the line disappear.

1.
   a. For $MO=13$: ~13^2-5^2=144~. For $MO=5$: ~5^2-5^2=0~. For $MO=3$: ~3^2-5^2=-16~.

   b. $MO$ and $R$ are positive, so $MO^2-R^2$ has the same sign as $MO-R$. The power is **positive** if $M$ is outside the circle ($MO>R$), **zero** if $M$ is on the circle ($MO=R$) and **negative** if $M$ is inside it ($MO<R$).

2.
   a. $[AE]$ is a diameter of the circle and $B$ is a point of the circle, distinct from $A$ and from $E$. So the angle $\widehat{ABE}$ is a right angle, and $\overrightarrow{BA}\cdot\overrightarrow{BE}=0$.

      The points $M$, $A$ and $B$ lie on one line and $\overrightarrow{BA}\neq\vec{0}$: there is a number ~k~ such that $\overrightarrow{MA}=k\,\overrightarrow{BA}$. So:

      $$\overrightarrow{MA}\cdot\overrightarrow{BE}=k\left(\overrightarrow{BA}\cdot\overrightarrow{BE}\right)=0$$

   b. We expand, then use the previous question:

      $$\begin{align*} \overrightarrow{MA}\cdot\overrightarrow{ME} &= \overrightarrow{MA}\cdot\left(\overrightarrow{MB}+\overrightarrow{BE}\right) \\ &= \overrightarrow{MA}\cdot\overrightarrow{MB}+\overrightarrow{MA}\cdot\overrightarrow{BE} \\ &= \overrightarrow{MA}\cdot\overrightarrow{MB} \end{align*}$$

      In other words, $B$ is the orthogonal projection of $E$ onto the line $(AB)$.

   c. If $B$ is at $E$, then $\overrightarrow{MB}=\overrightarrow{ME}$: the equality is **obvious**. In this case, $[AB]$ is a diameter: the line $(AB)$ passes through the centre $O$.

   d. By the triangle rule for vectors, $\overrightarrow{MA}=\overrightarrow{MO}+\overrightarrow{OA}$ and $\overrightarrow{ME}=\overrightarrow{MO}+\overrightarrow{OE}$. Since $O$ is the midpoint of $[AE]$, $\overrightarrow{OE}=-\overrightarrow{OA}$, so $\overrightarrow{ME}=\overrightarrow{MO}-\overrightarrow{OA}$. Hence:

      $$\begin{align*} \overrightarrow{MA}\cdot\overrightarrow{MB} &= \overrightarrow{MA}\cdot\overrightarrow{ME} \\ &= \left(\overrightarrow{MO}+\overrightarrow{OA}\right)\cdot\left(\overrightarrow{MO}-\overrightarrow{OA}\right) \\ &= MO^2-OA^2 \\ &= MO^2-R^2 \end{align*}$$

      The result no longer contains $A$ or $B$: **it is the same for every line through $M$ that meets the circle at two points**.

3.
   a. $M$ is not on the circle, so $\overrightarrow{MA}$ and $\overrightarrow{MB}$ are not zero; they are collinear.

      If $M$ is outside, their scalar product is positive: they have **the same direction**. If $M$ is inside, it is negative: they have **opposite directions**, and $M$ is between $A$ and $B$.

   b. By the reminder, $\overrightarrow{MA}\cdot\overrightarrow{MB}$ equals $MA\times MB$ outside and $-MA\times MB$ inside. So:

      $$\begin{align*} MA\times MB &= MO^2-R^2 \text{ (outside)} \\ MA\times MB &= R^2-MO^2 \text{ (inside)} \end{align*}$$

      The same calculation with the second line gives the same value for $MC\times MD$. In both cases, **$MA\times MB=MC\times MD$**.

   c. Triangle $MTO$ is right-angled at $T$. By Pythagoras' theorem, $MO^2=MT^2+OT^2$, with $OT=R$. So **$MT^2=MO^2-R^2$**: this is the power of $M$. But $M$ is outside, so $MA\times MB=MO^2-R^2$ as well, and **$MT^2=MA\times MB$**.

4.
   a. The power of $M$ equals ~144~. So $MT=\sqrt{144}=12$.

      Moreover $9\times MB=144$, so **$MB=16$**. Since $M$ is outside, $\overrightarrow{MA}$ and $\overrightarrow{MB}$ have the same direction, and $AB=16-9=7$.

      Let $H$ be the midpoint of $[AB]$. Since $OA=OB$, the line $(OH)$ is the perpendicular bisector of $[AB]$: the distance from $O$ to the line is $OH$. In triangle $OHA$, right-angled at $H$:

      $$\begin{align*} OH^2 &= OA^2-AH^2 \\ &= 5^2-3.5^2=12.75 \end{align*}$$

      So $OH=\sqrt{12.75}=\dfrac{\sqrt{51}}{2}$, that is, about **~3.57~**.

   b. The power of $M$ equals ~-16~ and $M$ is inside, so $2\times MB=16$ and **$MB=8$**. This time, $M$ is between $A$ and $B$, so $AB=2+8=10$. This is twice the radius: **the chord $[AB]$ is a diameter**.

5.
   a. We cut the Earth by the plane containing $M$, $T$ and the centre $O$: this gives a circle of radius $R$, and $MO=R+h$. By question 3) c):

      $$\begin{align*} MT^2 &= (R+h)^2-R^2 \\ &= 2Rh+h^2 \\ &= h(2R+h) \end{align*}$$

      Since $MT>0$, **$MT=\sqrt{h(2R+h)}$**.

   b. For the lighthouse, $h=0.05$ km: $MT=\sqrt{0.05\times12740.05}\approx25.2$. From the top of the lighthouse, we can see as far as about **~25.2~ km**.

      For the summit, $h=3$ km: $MT=\sqrt{3\times12743}\approx195.5$. From the summit, we can see as far as about **~195.5~ km**.

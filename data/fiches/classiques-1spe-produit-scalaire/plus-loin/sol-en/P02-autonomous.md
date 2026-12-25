We replace the point $B$, which moves with the line, by the point $E$: the vectors $\overrightarrow{MA}$ and $\overrightarrow{ME}$ can be expressed with the centre $O$, and the difference of two squares makes the line disappear.

1. With ~R=5~, the power equals ~13^2-5^2=144~ for $MO=13$, then ~5^2-5^2=0~ for $MO=5$, and ~3^2-5^2=-16~ for $MO=3$.

   $MO$ and $R$ are positive, so $MO^2-R^2$ has the same sign as $MO-R$. The power is **positive** if $M$ is outside the circle, **zero** if $M$ is on the circle, **negative** if $M$ is inside.

2. **First step.** If $B$ is at $E$, then $\overrightarrow{MB}=\overrightarrow{ME}$ and the equality $\overrightarrow{MA}\cdot\overrightarrow{MB}=\overrightarrow{MA}\cdot\overrightarrow{ME}$ is obvious.

   Otherwise, $B$ is a point of the circle with diameter $[AE]$, distinct from $A$ and from $E$: the angle $\widehat{ABE}$ is a right angle. So the vector $\overrightarrow{BE}$ is orthogonal to $\overrightarrow{BA}$, and also to $\overrightarrow{MA}$, because $M$ lies on the line $(AB)$. So:

   $$\begin{align*} \overrightarrow{MA}\cdot\overrightarrow{ME} &= \overrightarrow{MA}\cdot\left(\overrightarrow{MB}+\overrightarrow{BE}\right) \\ &= \overrightarrow{MA}\cdot\overrightarrow{MB}+0 \end{align*}$$

   **Second step.** $O$ is the midpoint of $[AE]$, so $\overrightarrow{OE}=-\overrightarrow{OA}$. By the triangle rule for vectors, $\overrightarrow{MA}=\overrightarrow{MO}+\overrightarrow{OA}$ and $\overrightarrow{ME}=\overrightarrow{MO}-\overrightarrow{OA}$. Hence:

   $$\begin{align*} \overrightarrow{MA}\cdot\overrightarrow{MB} &= \left(\overrightarrow{MO}+\overrightarrow{OA}\right)\cdot\left(\overrightarrow{MO}-\overrightarrow{OA}\right) \\ &= MO^2-OA^2 \\ &= MO^2-R^2 \end{align*}$$

   **The result does not depend on the line chosen.**

3. **Two lines.** $M$ is not on the circle: $\overrightarrow{MA}$ and $\overrightarrow{MB}$ are collinear and non-zero. If $M$ is outside, their scalar product is positive: they have the same direction and $MA\times MB=MO^2-R^2$. If $M$ is inside, it is negative: they have opposite directions, $M$ is between $A$ and $B$, and $MA\times MB=R^2-MO^2$.

   The same calculation with the other line gives the same value for $MC\times MD$. So **$MA\times MB=MC\times MD$** in both cases.

   **Tangent.** Triangle $MTO$ is right-angled at $T$ and $OT=R$. By Pythagoras' theorem, $MT^2=MO^2-R^2$. Since $M$ is outside, **$MT^2=MA\times MB$**.

   a. The power of $M$ equals ~144~, so $MT=12$ and $9\times MB=144$, hence **$MB=16$**. The vectors $\overrightarrow{MA}$ and $\overrightarrow{MB}$ have the same direction, so $AB=16-9=7$.

      Let $H$ be the midpoint of $[AB]$. Since $OA=OB$, the line $(OH)$ is the perpendicular bisector of $[AB]$: the required distance is $OH$. Triangle $OHA$ is right-angled at $H$, so:

      $$OH=\sqrt{5^2-3.5^2}=\dfrac{\sqrt{51}}{2}\approx3.57$$

   b. The power of $M$ equals ~-16~ and $M$ is inside, so $2\times MB=16$ and **$MB=8$**. Here $M$ is between $A$ and $B$, so $AB=2+8=10=2R$: **the chord $[AB]$ is a diameter**.

4. In the plane containing $M$, $T$ and the centre $O$ of the Earth, we have a circle of radius $R$, and $MO=R+h$. By question 3):

   $$\begin{align*} MT^2 &= (R+h)^2-R^2 \\ &= 2Rh+h^2 \\ &= h(2R+h) \end{align*}$$

   So **$MT=\sqrt{h(2R+h)}$**.

   Lighthouse: $h=0.05$ km and $MT=\sqrt{0.05\times12740.05}\approx25.2$, that is, about **~25.2~ km**.

   Summit: $h=3$ km and $MT=\sqrt{3\times12743}\approx195.5$, that is, about **~195.5~ km**.

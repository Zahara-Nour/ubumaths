Everything comes down to the same question: which coefficients give the zero vector? We answer it by writing one equation for each coordinate.

1.
   a. We calculate coordinate by coordinate:

      $$2\vec{u}-\vec{v}=(2\,;-1\,;3\,;-5)$$

   b. For all real numbers $x$ and $y$:

      $$x\vec{u}+y\vec{v}=(x\,;y\,;2x+y\,;-x+3y)$$

      The first two coordinates of $\vec{w}$ force $x=3$ and $y=-2$. We check the other two: ~2*3-2=4~ and ~-3+3*(-2)=-9~. So **$\vec{w}=3\vec{u}-2\vec{v}$**.

   c. If $\vec{r}=x\vec{u}+y\vec{v}$, the first two coordinates force $x=1$ and $y=1$. The third would then be ~2*1+1=3~, whereas that of $\vec{r}$ is ~1~. This is impossible: **$\vec{r}$ is not a linear combination of $\vec{u}$ and $\vec{v}$**.

   d. If $x\vec{u}+y\vec{v}=\vec{0}$, the first two coordinates give $x=0$ and $y=0$: **the family $(\vec{u},\vec{v})$ is linearly independent**.

      By question 1) b), $3\vec{u}-2\vec{v}-\vec{w}=\vec{0}$, with coefficients that are not all zero: **the family $(\vec{u},\vec{v},\vec{w})$ is linearly dependent**.

2.
   a. We prove both directions. Let $\vec{u}$ and $\vec{v}$ be any two vectors.

      If the family is linearly dependent, there are $x$ and $y$, not both zero, such that $x\vec{u}+y\vec{v}=\vec{0}$. If $x\neq0$, then $\vec{u}=-\dfrac{y}{x}\vec{v}$; otherwise $y\neq0$ and $\vec{v}=-\dfrac{x}{y}\vec{u}$. In both cases, the vectors are collinear.

      Conversely, if the vectors are collinear, one is the product of the other by a real number, for example $\vec{v}=x\vec{u}$. Then $x\vec{u}-\vec{v}=\vec{0}$, and the coefficient ~-1~ is not zero: the family is linearly dependent.

   b. The reasoning is the same with three vectors $\vec{u}$, $\vec{v}$ and $\vec{w}$.

      If the family is linearly dependent, we have $x\vec{u}+y\vec{v}+z\vec{w}=\vec{0}$ with at least one non-zero coefficient. If it is $z$, we divide by $z$:

      $$\vec{w}=-\dfrac{x}{z}\vec{u}-\dfrac{y}{z}\vec{v}$$

      If it is $x$ or $y$, we isolate $\vec{u}$ or $\vec{v}$ in the same way. So one of the vectors is a linear combination of the other two.

      Conversely, if for example $\vec{w}=x\vec{u}+y\vec{v}$, then $x\vec{u}+y\vec{v}-\vec{w}=\vec{0}$, and the coefficient ~-1~ is not zero: the family is linearly dependent.

   c. By question 2) b) and the reminder, three vectors in space form a linearly dependent family if and only if they are coplanar. So they form a linearly independent family if and only if they are **not coplanar**, that is, if and only if they form a basis of space.

3.
   a. We add coordinate by coordinate:

      $$\begin{align*} &x\vec{a}+y\vec{b}+z\vec{c}+t\vec{d} \\ &=(x+y+z+t\,;y+z+t\,;z+t\,;t) \end{align*}$$

      If this vector is zero, we read from the last coordinate: $t=0$, then $z=0$, then $y=0$, then $x=0$. **The family is linearly independent.**

   b. We look for $x$, $y$, $z$ and $t$ such that:

      $$\begin{cases} x+y+z+t=x_1 \\ y+z+t=x_2 \\ z+t=x_3 \\ t=x_4 \end{cases}$$

      Subtracting from each line the next one, we obtain an equivalent system:

      $$\begin{cases} x=x_1-x_2 \\ y=x_2-x_3 \\ z=x_3-x_4 \\ t=x_4 \end{cases}$$

      There is always a solution, and only one: every vector in $\mathbb{R}^4$ can be written in exactly one way as a linear combination of $\vec{a}$, $\vec{b}$, $\vec{c}$ and $\vec{d}$. **The family $(\vec{a},\vec{b},\vec{c},\vec{d})$ is a basis of $\mathbb{R}^4$.**

   c. The coefficients are ~5-3=2~, ~3-2=1~, ~2-(-1)=3~ and ~-1~:

      $$(5\,;3\,;2\,;-1)=2\vec{a}+\vec{b}+3\vec{c}-\vec{d}$$

4.
   a. By question 2) a), the two collinear vectors form a linearly dependent family: one of their linear combinations is zero, with coefficients that are not all zero. We add ~0~ times the third vector: the sum is still zero, and the coefficients are still not all zero. **The family of three vectors is linearly dependent.**

   b. Two non-collinear vectors in the plane form a **basis** of the plane. So the third vector is a linear combination of these two and, by question 2) b), **the family of three vectors is still linearly dependent**.

5.
   a. $\vec{q}=(0\,;0\,;2)$, $\vec{k}=(1\,;0\,;2)$ and $\vec{h}=(0\,;2\,;1)$. Together with $\vec{p}$, these are four vectors in $\mathbb{R}^3$: by the assumed result with $n=3$, **the family is linearly dependent**.

   b. We write one equation for each kind of atom, in the order carbon, hydrogen, oxygen:

      $$\begin{cases} 3x+z=0 \\ 8x+2t=0 \\ 2y+2z+t=0 \end{cases}$$

      The first two equations are equivalent to $z=-3x$ and $t=-4x$. Substituting, the third is equivalent to $2y-6x-4x=0$, that is, to $y=5x$. We do obtain **$y=5x$, $z=-3x$ and $t=-4x$**.

   c. For $x=1$, we have $\vec{p}+5\vec{q}-3\vec{k}-4\vec{h}=\vec{0}$, that is:

      $$\vec{p}+5\vec{q}=3\vec{k}+4\vec{h}$$

      Each atom is counted as many times before as after. So the balanced reaction is:

      $$\text{C}_3\text{H}_8+5\,\text{O}_2\to3\,\text{CO}_2+4\,\text{H}_2\text{O}$$

      We check: ~3~ carbon atoms, ~8~ hydrogen atoms and ~10~ oxygen atoms on each side.

      The number $x$ of propane molecules is an integer at least equal to ~1~: the value $x=1$ gives the smallest integers. By question 5) b), all the other solutions are obtained by multiplying the four coefficients by the same number: **up to a factor, there is only one way of balancing this reaction**.

Everything comes down to the same question: which coefficients give the zero vector? We answer it by writing one equation for each coordinate.

1. For all real numbers $x$ and $y$:

   $$x\vec{u}+y\vec{v}=(x\,;y\,;2x+y\,;-x+3y)$$

   **The vector $\vec{w}$.** Its first two coordinates force $x=3$ and $y=-2$. We check the other two: ~2*3-2=4~ and ~-3+3*(-2)=-9~. So $\vec{w}=3\vec{u}-2\vec{v}$: it is a linear combination of $\vec{u}$ and $\vec{v}$.

   **The vector $\vec{r}$.** Its first two coordinates force $x=1$ and $y=1$. The third would then be ~2*1+1=3~, whereas that of $\vec{r}$ is ~1~: $\vec{r}$ is not a linear combination of $\vec{u}$ and $\vec{v}$.

   **The families.** If $x\vec{u}+y\vec{v}=\vec{0}$, the first two coordinates give $x=0$ and $y=0$: **the family $(\vec{u},\vec{v})$ is linearly independent**.

   Since $3\vec{u}-2\vec{v}-\vec{w}=\vec{0}$, with coefficients that are not all zero, **the family $(\vec{u},\vec{v},\vec{w})$ is linearly dependent**.

   Finally, suppose that $x\vec{u}+y\vec{v}+z\vec{r}=\vec{0}$. If $z$ were not zero, we would have $\vec{r}=-\dfrac{x}{z}\vec{u}-\dfrac{y}{z}\vec{v}$, which is impossible. So $z=0$. This leaves $x\vec{u}+y\vec{v}=\vec{0}$, so $x=y=0$ because $(\vec{u},\vec{v})$ is linearly independent: **the family $(\vec{u},\vec{v},\vec{r})$ is linearly independent**.

2. Let $\vec{u}$, $\vec{v}$ and $\vec{w}$ be any three vectors. We prove both directions.

   If the family is linearly dependent, we have $x\vec{u}+y\vec{v}+z\vec{w}=\vec{0}$ with at least one non-zero coefficient. If it is $z$, we divide by $z$:

   $$\vec{w}=-\dfrac{x}{z}\vec{u}-\dfrac{y}{z}\vec{v}$$

   If it is $x$ or $y$, we isolate $\vec{u}$ or $\vec{v}$ in the same way. So one of the vectors is a linear combination of the other two.

   Conversely, if for example $\vec{w}=x\vec{u}+y\vec{v}$, then $x\vec{u}+y\vec{v}-\vec{w}=\vec{0}$, and the coefficient ~-1~ is not zero: the family is linearly dependent.

   In space, three vectors one of which is a linear combination of the other two are **coplanar**. So a linearly independent family of three vectors in space consists of three non-coplanar vectors: it is a basis of space.

   Now consider three vectors in $\mathbb{R}^2$. There are two cases.

   - Two of them are collinear: one is the product of the other by a real number. We add ~0~ times the third: it is a linear combination of the other two vectors.
   - Two of them are not collinear: they form a basis of the plane, and the third is a linear combination of these two.

   In both cases, one of the vectors is a linear combination of the other two: **the family is linearly dependent**.

3. For all real numbers $x$, $y$, $z$ and $t$:

   $$\begin{align*} &x\vec{a}+y\vec{b}+z\vec{c}+t\vec{d} \\ &=(x+y+z+t\,;y+z+t\,;z+t\,;t) \end{align*}$$

   Let $(x_1\,;x_2\,;x_3\,;x_4)$ be any vector in $\mathbb{R}^4$. It equals this linear combination if and only if:

   $$\begin{cases} x+y+z+t=x_1 \\ y+z+t=x_2 \\ z+t=x_3 \\ t=x_4 \end{cases}$$

   Subtracting from each line the next one, we obtain an equivalent system:

   $$\begin{cases} x=x_1-x_2 \\ y=x_2-x_3 \\ z=x_3-x_4 \\ t=x_4 \end{cases}$$

   There is always a solution, and only one: **the family $(\vec{a},\vec{b},\vec{c},\vec{d})$ is a basis of $\mathbb{R}^4$**.

   For $(5\,;3\,;2\,;-1)$, the coefficients are ~5-3=2~, ~3-2=1~, ~2-(-1)=3~ and ~-1~:

   $$(5\,;3\,;2\,;-1)=2\vec{a}+\vec{b}+3\vec{c}-\vec{d}$$

4. Let $\vec{q}=(0\,;0\,;2)$ be the vector of oxygen, $\vec{k}=(1\,;0\,;2)$ that of carbon dioxide and $\vec{h}=(0\,;2\,;1)$ that of water. Together with $\vec{p}$, these are four vectors in $\mathbb{R}^3$: by the assumed result with $n=3$, they form a linearly dependent family. So there is a zero linear combination whose coefficients are not all zero.

   We solve $x\vec{p}+y\vec{q}+z\vec{k}+t\vec{h}=\vec{0}$, with one equation for each kind of atom, in the order carbon, hydrogen, oxygen:

   $$\begin{cases} 3x+z=0 \\ 8x+2t=0 \\ 2y+2z+t=0 \end{cases}$$

   The first two equations are equivalent to $z=-3x$ and $t=-4x$. Substituting, the third is equivalent to $2y-6x-4x=0$, that is, to $y=5x$. So the zero combinations are those with coefficients $x$, $5x$, $-3x$ and $-4x$, where $x$ is any real number. For $x=1$:

   $$\vec{p}+5\vec{q}=3\vec{k}+4\vec{h}$$

   Each atom is counted as many times before as after. So the balanced reaction is:

   $$\text{C}_3\text{H}_8+5\,\text{O}_2\to3\,\text{CO}_2+4\,\text{H}_2\text{O}$$

   We check: ~3~ carbon atoms, ~8~ hydrogen atoms and ~10~ oxygen atoms on each side.

   The number $x$ of propane molecules is an integer at least equal to ~1~: the value $x=1$ gives the smallest integers. All the other solutions are obtained by multiplying the four coefficients by the same number: **up to a factor, there is only one way of balancing this reaction**.

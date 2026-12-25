In this coordinate system, everything can be calculated with distances and scalar products.

1. An edge joins two vertices on two different axes. So its vector has two coordinates equal to ~1~ or ~-1~, and one coordinate equal to zero, like $\overrightarrow{AB}\begin{pmatrix}-1\\1\\0\end{pmatrix}$. The twelve edges have length $\sqrt{2}$. **So the eight faces are congruent equilateral triangles with side $\sqrt{2}$.**

   The height of a face is $\sqrt{2}\times\dfrac{\sqrt{3}}{2}=\dfrac{\sqrt{6}}{2}$, so its area is $\dfrac{1}{2}\times\sqrt{2}\times\dfrac{\sqrt{6}}{2}=\dfrac{\sqrt{3}}{2}$. **The total area is $8\times\dfrac{\sqrt{3}}{2}=4\sqrt{3}$.**

   The quadrilateral $ABA'B'$ has four sides of length $\sqrt{2}$, and its diagonals, both of length ~2~, meet at their common midpoint ~O~: it is a square, with area ~2~. The octahedron is made of two pyramids with base $ABA'B'$ and apexes ~C~ and $C'$. The vector $\overrightarrow{OC}$ is orthogonal to $\overrightarrow{OA}$ and to $\overrightarrow{OB}$, so to the plane of the base, and $OC=OC'=1$. So the volume is:

   $$2\times\dfrac{1}{3}\times2\times1=\dfrac{4}{3}$$

   The volume of the cube is $2^3=8$. **The octahedron has volume $\dfrac{4}{3}$: it fills $\dfrac{1}{6}$ of the cube.**

2. $I\left(\dfrac{1}{2}\,;\dfrac{1}{2}\,;0\right)$. In the equilateral triangle ~ABC~, the median $(IC)$ is also an altitude: **it is perpendicular to $(AB)$**. **The same is true of $(IC')$** in the equilateral triangle $ABC'$.

   With $\overrightarrow{IC}\begin{pmatrix}-0.5\\-0.5\\1\end{pmatrix}$ and $\overrightarrow{IC'}\begin{pmatrix}-0.5\\-0.5\\-1\end{pmatrix}$, we obtain:

   $$\begin{align*} \overrightarrow{IC}\cdot\overrightarrow{IC'} &= \dfrac{1}{4}+\dfrac{1}{4}-1=-\dfrac{1}{2} \\ IC^2 &= IC'^2=\dfrac{1}{4}+\dfrac{1}{4}+1=\dfrac{3}{2} \end{align*}$$

   So the cosine of this angle is $-\dfrac{1}{2}\times\dfrac{2}{3}=-\dfrac{1}{3}$. **The angle between the two faces is about $109.47°$.**

3.
   a. The centre ~T~ of the triangle ~ABC~ satisfies $\overrightarrow{TA}+\overrightarrow{TB}+\overrightarrow{TC}=\vec{0}$, so $\overrightarrow{OT}=\dfrac{1}{3}(\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC})$ and $T\left(\dfrac{1}{3}\,;\dfrac{1}{3}\,;\dfrac{1}{3}\right)$. We calculate, with $\overrightarrow{AC}\begin{pmatrix}-1\\0\\1\end{pmatrix}$:

      $$\begin{align*} \overrightarrow{OT}\cdot\overrightarrow{AB} &= -\dfrac{1}{3}+\dfrac{1}{3}=0 \\ \overrightarrow{OT}\cdot\overrightarrow{AC} &= -\dfrac{1}{3}+\dfrac{1}{3}=0 \end{align*}$$

      The vectors $\overrightarrow{AB}$ and $\overrightarrow{AC}$ are not collinear and span the plane $(ABC)$: **$(OT)$ is orthogonal to this plane**. Since ~T~ is in this plane, it is the orthogonal projection of ~O~. **The distance from ~O~ to the plane $(ABC)$ is $OT=\sqrt{\dfrac{3}{9}}=\dfrac{\sqrt{3}}{3}$.**
   b. Each face has one vertex on each of the three axes. The same calculation gives as centres the eight points $\left(\pm\dfrac{1}{3}\,;\pm\dfrac{1}{3}\,;\pm\dfrac{1}{3}\right)$. They are the images of the vertices of the cube under the reduction with centre ~O~ and scale factor $\dfrac{1}{3}$: **they are the vertices of a cube, with edge $\dfrac{2}{3}$**. Its volume is $\dfrac{8}{27}$: **it fills $\dfrac{1}{27}$ of the original cube**.
   c. At each step, the volume is divided by ~27~. After ~n~ steps, the cube fills the fraction $\dfrac{1}{27^n}$ of the original cube. We want $27^n>10^9$. Now $27^6=387\,420\,489$ and $27^7=10\,460\,353\,203$, and the sequence $(27^n)$ is increasing. **At least ~7~ steps are needed.**

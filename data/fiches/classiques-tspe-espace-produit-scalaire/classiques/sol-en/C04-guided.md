In this coordinate system, everything can be calculated with distances and scalar products.

1.
   a. We have $\overrightarrow{AB}\begin{pmatrix}-1\\1\\0\end{pmatrix}$, $\overrightarrow{AC}\begin{pmatrix}-1\\0\\1\end{pmatrix}$ and $\overrightarrow{BC}\begin{pmatrix}0\\-1\\1\end{pmatrix}$. So $AB=AC=BC=\sqrt{2}$.

      An edge joins two vertices on two different axes. So its vector has two coordinates equal to ~1~ or ~-1~, and one coordinate equal to zero. **The twelve edges have length $\sqrt{2}$.**
   b. Each face has three sides of the same length: **the eight faces are equilateral triangles with side $\sqrt{2}$**. The height of a face is $\sqrt{2}\times\dfrac{\sqrt{3}}{2}=\dfrac{\sqrt{6}}{2}$, so its area is:

      $$\dfrac{1}{2}\times\sqrt{2}\times\dfrac{\sqrt{6}}{2}=\dfrac{\sqrt{12}}{4}=\dfrac{\sqrt{3}}{2}$$

      **The total area is $8\times\dfrac{\sqrt{3}}{2}=4\sqrt{3}$.**

2. The four sides of $ABA'B'$ have length $\sqrt{2}$, and its diagonals $[AA']$ and $[BB']$ meet at their common midpoint ~O~: it is a rhombus. Moreover, $AA'=BB'=2$. **A rhombus whose diagonals have the same length is a square.** Its area is $(\sqrt{2})^2=2$.

   The octahedron is made of two pyramids with base $ABA'B'$ and apexes ~C~ and $C'$. The vector $\overrightarrow{OC}$ is orthogonal to $\overrightarrow{OA}$ and to $\overrightarrow{OB}$, so to the plane of the base: each height is ~OC=1~. So the volume is:

   $$2\times\dfrac{1}{3}\times2\times1=\dfrac{4}{3}$$

   The volume of the cube is $2^3=8$. **The octahedron has volume $\dfrac{4}{3}$: it fills $\dfrac{1}{6}$ of the cube.**

3.
   a. $\overrightarrow{OS}\begin{pmatrix}1\\1\\1\end{pmatrix}$, so:

      $$\begin{align*} \overrightarrow{OS}\cdot\overrightarrow{AB} &= -1+1=0 \\ \overrightarrow{OS}\cdot\overrightarrow{AC} &= -1+1=0 \end{align*}$$

      The vectors $\overrightarrow{AB}$ and $\overrightarrow{AC}$ are not collinear and span the plane $(ABC)$. **So $\overrightarrow{OS}$ is normal to this plane.**

      On the one hand, $\overrightarrow{OT}=\dfrac{1}{3}\overrightarrow{OS}$, so $(OT)$ is orthogonal to the plane $(ABC)$. On the other hand, $3\overrightarrow{AT}\begin{pmatrix}-2\\1\\1\end{pmatrix}$, so $\overrightarrow{AT}\cdot\overrightarrow{OS}=0$ and ~T~ is in the plane $(ABC)$. **The point ~T~ is the orthogonal projection of ~O~ onto $(ABC)$.**
   b. The distance from ~O~ to the plane $(ABC)$ is:

      $$OT=\sqrt{\dfrac{1}{9}+\dfrac{1}{9}+\dfrac{1}{9}}=\dfrac{\sqrt{3}}{3}$$

      The points $A'$, $B'$ and $C'$ are the images of ~A~, ~B~ and ~C~ under point symmetry about ~O~. So $\overrightarrow{A'B'}=-\overrightarrow{AB}$ and $\overrightarrow{A'C'}=-\overrightarrow{AC}$: **the planes $(ABC)$ and $(A'B'C')$ are parallel**.

      The orthogonal projection of ~O~ onto $(A'B'C')$ is the image of ~T~, written $T'$. The line $(TT')$ is orthogonal to both planes, and ~O~ is the midpoint of $[TT']$. **The distance between the two planes is $TT'=2\,OT=\dfrac{2\sqrt{3}}{3}$.**

      We can check the volume: the octahedron is made of eight pyramids with apex ~O~, whose bases are the faces, and $8\times\dfrac{1}{3}\times\dfrac{\sqrt{3}}{2}\times\dfrac{\sqrt{3}}{3}=\dfrac{4}{3}$.

4. $I\left(\dfrac{1}{2}\,;\dfrac{1}{2}\,;0\right)$. The triangle ~ABC~ is equilateral, so its median $(IC)$ is also an altitude: it is perpendicular to $(AB)$. The same is true of $(IC')$ in the equilateral triangle $ABC'$. **So the angle between the two faces is $\widehat{CIC'}$.**

   With $\overrightarrow{IC}\begin{pmatrix}-0.5\\-0.5\\1\end{pmatrix}$ and $\overrightarrow{IC'}\begin{pmatrix}-0.5\\-0.5\\-1\end{pmatrix}$, we obtain:

   $$\begin{align*} \overrightarrow{IC}\cdot\overrightarrow{IC'} &= \dfrac{1}{4}+\dfrac{1}{4}-1=-\dfrac{1}{2} \\ IC^2 &= IC'^2=\dfrac{1}{4}+\dfrac{1}{4}+1=\dfrac{3}{2} \end{align*}$$

   So the cosine of this angle is $-\dfrac{1}{2}\times\dfrac{2}{3}=-\dfrac{1}{3}$. **The angle between the two faces is about $109.47°$.**

5.
   a. The vectors of the six edges are:

      $$\overrightarrow{SU}\begin{pmatrix}0\\-2\\-2\end{pmatrix},\ \overrightarrow{SV}\begin{pmatrix}-2\\0\\-2\end{pmatrix},\ \overrightarrow{SW}\begin{pmatrix}-2\\-2\\0\end{pmatrix}$$

      $$\overrightarrow{UV}\begin{pmatrix}-2\\2\\0\end{pmatrix},\ \overrightarrow{UW}\begin{pmatrix}-2\\0\\2\end{pmatrix},\ \overrightarrow{VW}\begin{pmatrix}0\\-2\\2\end{pmatrix}$$

      Each has norm $\sqrt{4+4}=2\sqrt{2}$. **The tetrahedron ~SUVW~ is regular, with edge $2\sqrt{2}$.**

      The midpoint of $[SU]$ is $\left(\dfrac{1+1}{2}\,;\dfrac{1-1}{2}\,;\dfrac{1-1}{2}\right)$, that is ~A~. In the same way, the midpoints of $[SV]$, $[SW]$, $[UV]$, $[UW]$ and $[VW]$ are ~B~, ~C~, $C'$, $B'$ and $A'$. **These are indeed the six vertices of the octahedron.**
   b. Each corner removed from the cube is a pyramid with three edges of length ~2~, each perpendicular to the other two. Its volume is $\dfrac{1}{3}\times\dfrac{2\times2}{2}\times2=\dfrac{4}{3}$. **The volume of ~SUVW~ is $8-4\times\dfrac{4}{3}=\dfrac{8}{3}$.**

      The tetrahedron ~SABC~ is a reduction of ~SUVW~ with scale factor $\dfrac{1}{2}$, because ~A~, ~B~ and ~C~ are the midpoints of $[SU]$, $[SV]$ and $[SW]$. So its volume is $\left(\dfrac{1}{2}\right)^3\times\dfrac{8}{3}=\dfrac{1}{3}$. The same is true of the other three corners. What remains is:

      $$\dfrac{8}{3}-4\times\dfrac{1}{3}=\dfrac{4}{3}$$

      **We recover the volume of the octahedron.**
   c. The triangles ~SUV~ and ~SUW~ are equilateral, so their medians $(AV)$ and $(AW)$ are perpendicular to $(SU)$: **$\widehat{VAW}$ is the angle between these two faces**.

      With $\overrightarrow{AV}\begin{pmatrix}-2\\1\\-1\end{pmatrix}$ and $\overrightarrow{AW}\begin{pmatrix}-2\\-1\\1\end{pmatrix}$, we obtain:

      $$\begin{align*} \overrightarrow{AV}\cdot\overrightarrow{AW} &= 4-1-1=2 \\ AV^2 &= AW^2=6 \end{align*}$$

      **So the cosine of this angle is $\dfrac{2}{6}=\dfrac{1}{3}$**, and the angle is about $70.53°$.

      The cosines $\dfrac{1}{3}$ and $-\dfrac{1}{3}$ are opposite numbers, so **the sum of the two angles is exactly $180°$**. If a regular octahedron and a regular tetrahedron with the same edge are placed side by side, two of their faces lie in the same plane, one extending the other.

6.
   a. Two neighbouring vertices of this cube differ only by the sign of one coordinate. **So its edge is $\dfrac{1}{3}-\left(-\dfrac{1}{3}\right)=\dfrac{2}{3}$.** Its volume is $\left(\dfrac{2}{3}\right)^3=\dfrac{8}{27}$, and the original cube has volume ~8~: **it fills $\dfrac{1}{27}$ of it**.
   b. At each step, the edge is divided by ~3~, so the volume is divided by ~27~. **After ~n~ steps, the volume of the cube is $\dfrac{8}{27^n}$.** This is a geometric sequence with common ratio $\dfrac{1}{27}$, between ~0~ and ~1~: **the volume tends to ~0~**.

Around a vertex, the angles of the faces cannot be too large: this constraint leaves only five possibilities. The scalar product then lets us check one of them, the icosahedron.

1. **The angle of a face.** The diagonals from one vertex cut a convex polygon with $p$ sides into $p-2$ triangles. So the sum of its angles is $180^\circ\times(p-2)$. In a regular polygon, the $p$ angles are equal: **each of them measures $\dfrac{180^\circ\times(p-2)}{p}$**.

   **The inequality.** Around a vertex, there are $q$ angles of this size, and their sum is strictly less than $360^\circ$:

   $$q\times\dfrac{180(p-2)}{p}<360$$

   We divide by $180$ and multiply by $p$, which are positive: $q(p-2)<2p$, so $pq-2p-2q<0$. We add $4$ to both sides. Since $pq-2p-2q+4=(p-2)(q-2)$, we obtain:

   $$(p-2)(q-2)<4$$

   **The pairs.** The numbers $p-2$ and $q-2$ are integers greater than or equal to $1$, and their product is $1$, $2$ or $3$. The possible products are $1\times1$, $1\times2$, $1\times3$, $2\times1$ and $3\times1$. Adding $2$ to each factor, we find **five pairs**:

   $$(3\,;3)\,,\ (3\,;4)\,,\ (3\,;5)\,,\ (4\,;3)\,,\ (5\,;3)$$

2. **Counting in two ways.** The $F$ faces each have $p$ sides, and each edge is a side of two faces: $pF=2E$. Around each of the $S$ vertices, there are as many edges as faces, that is, $q$, and each edge has two ends: $qS=2E$. So **$F=\dfrac{2E}{p}$ and $S=\dfrac{2E}{q}$**.

   **The edges.** We substitute into Euler's formula, then multiply by $pq$:

   $$\begin{align*} \dfrac{2E}{q}-E+\dfrac{2E}{p} &= 2 \\ E(2p+2q-pq) &= 2pq \end{align*}$$

   But $2p+2q-pq=4-(p-2)(q-2)$, which is strictly positive by question 1). So:

   $$E=\dfrac{2pq}{4-(p-2)(q-2)}$$

   For example, for $(3\,;5)$: $E=\dfrac{2\times3\times5}{4-1\times3}=30$, then $S=\dfrac{2\times30}{5}=12$ and $F=\dfrac{2\times30}{3}=20$.

   | $(p\,;q)$ | $S$ | $E$ | $F$ | Solid |
   | --- | --- | --- | --- | --- |
   | $(3\,;3)$ | $4$ | $6$ | $4$ | tetrahedron |
   | $(3\,;4)$ | $6$ | $12$ | $8$ | octahedron |
   | $(3\,;5)$ | $12$ | $30$ | $20$ | icosahedron |
   | $(4\,;3)$ | $8$ | $12$ | $6$ | cube |
   | $(5\,;3)$ | $20$ | $30$ | $12$ | dodecahedron |

   When we swap $p$ and $q$, the numbers $S$ and $F$ are swapped too.

3. **The golden ratio.** We expand the square:

   $$\begin{align*} \phi^2 &= \dfrac{1+2\sqrt{5}+5}{4} \\ &= \dfrac{3+\sqrt{5}}{2} \\ &= \phi+1 \end{align*}$$

   **The triangles.** We have $\overrightarrow{AB}\begin{pmatrix}0\\-2\\0\end{pmatrix}$ and $\overrightarrow{DG}\begin{pmatrix}-2\\0\\0\end{pmatrix}$, so $AB=DG=2$. Moreover:

   $$\overrightarrow{AC}\begin{pmatrix}\phi\\-1\\1-\phi\end{pmatrix}\,,\ \overrightarrow{AD}\begin{pmatrix}1\\\phi-1\\-\phi\end{pmatrix}$$

   $$\overrightarrow{BC}\begin{pmatrix}\phi\\1\\1-\phi\end{pmatrix}\,,\ \overrightarrow{CD}\begin{pmatrix}1-\phi\\\phi\\-1\end{pmatrix}$$

   For these four vectors, the squares of the coordinates are, in some order, $\phi^2$, $1$ and $(\phi-1)^2$. Their sum is:

   $$\begin{align*} \phi^2+1+(\phi-1)^2 &= 2\phi^2-2\phi+2 \\ &= 2(\phi+1)-2\phi+2 \\ &= 4 \end{align*}$$

   So $AC=AD=BC=CD=2$.

   The points $C$ and $H$ have opposite $x$-coordinates and the same other coordinates. The same is true for $D$ and $G$, and the $x$-coordinate of $A$ and $B$ is zero. Changing the sign of all the $x$-coordinates does not change distances, so $AH=AC$, $AG=AD$, $GH=DC$ and $HB=CB$. These four lengths are equal to $2$.

   The triangles $ABC$, $ACD$, $ADG$, $AGH$ and $AHB$ all have sides of length $2$: **five congruent equilateral triangles meet at $A$**.

   **The plane.** We calculate with $\overrightarrow{OA}\begin{pmatrix}0\\1\\\phi\end{pmatrix}$. For $B$:

   $$\overrightarrow{OB}\cdot\overrightarrow{OA}=-1+\phi^2=\phi$$

   For $C$ and $H$, we obtain $1\times\phi=\phi$. For $D$ and $G$, we obtain $\phi\times1=\phi$. Let $M$ be one of the points $C$, $D$, $G$ and $H$. Then:

   $$\begin{align*} \overrightarrow{BM}\cdot\overrightarrow{OA} &= \overrightarrow{OM}\cdot\overrightarrow{OA}-\overrightarrow{OB}\cdot\overrightarrow{OA} \\ &= \phi-\phi=0 \end{align*}$$

   **So the five points are in the plane passing through $B$ with normal vector $\overrightarrow{OA}$.** There, they form a pentagon whose five sides measure $2$.

   We accept without proof that the same is true at the other eleven vertices and that the polyhedron is convex. So it is a regular polyhedron, with $p=3$ and $q=5$: **the icosahedron exists**.

4. **The angle to calculate.** The triangles $ABC$ and $ABH$ are equilateral, and $I$ is the midpoint of their common side $[AB]$. A median of an equilateral triangle is also an altitude: $(IC)$ and $(IH)$ are perpendicular to $(AB)$. So the angle between the two faces is the angle $CIH$.

   **The vectors.** We have $I(0\,;0\,;\phi)$, so:

   $$\overrightarrow{IC}\begin{pmatrix}\phi\\0\\1-\phi\end{pmatrix}\,,\ \overrightarrow{IH}\begin{pmatrix}-\phi\\0\\1-\phi\end{pmatrix}$$

   $$\begin{align*} \overrightarrow{IC}\cdot\overrightarrow{IH} &= -\phi^2+(1-\phi)^2 \\ &= 1-2\phi \\ &= -\sqrt{5} \end{align*}$$

   $$\begin{align*} IC^2 &= \phi^2+(1-\phi)^2 \\ &= 2(\phi+1)-2\phi+1 \\ &= 3 \end{align*}$$

   The same calculation gives $IH^2=3$.

   **The angle.** Let $t$ be the measure of the angle $CIH$. We deduce:

   $$\begin{align*} \cos(t) &= \dfrac{\overrightarrow{IC}\cdot\overrightarrow{IH}}{IC\times IH} \\ &= -\dfrac{\sqrt{5}}{3} \end{align*}$$

   **The angle between the two faces is about $138.19^\circ$.**

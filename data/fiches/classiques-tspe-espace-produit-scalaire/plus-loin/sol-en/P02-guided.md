Around a vertex, the angles of the faces cannot be too large: this constraint leaves only five possibilities. The scalar product then lets us check one of them, the icosahedron.

1.
   a. We draw all the diagonals from one vertex of the polygon. They cut it into $p-2$ triangles: one for each side, except the two sides which start at this vertex. The sum of the angles of each triangle is $180^\circ$, so the sum of the angles of the polygon is $180^\circ\times(p-2)$.

      In a regular polygon, the $p$ angles are equal. **Each of them measures $\dfrac{180^\circ\times(p-2)}{p}$.**

   b. We obtain $60^\circ$ for $p=3$, $90^\circ$ for $p=4$, $\dfrac{540^\circ}{5}=108^\circ$ for $p=5$ and $\dfrac{720^\circ}{6}=120^\circ$ for $p=6$.

2.
   a. Around a vertex, there are $q$ angles equal to $\dfrac{180^\circ\times(p-2)}{p}$. Their sum is strictly less than $360^\circ$:

      $$q\times\dfrac{180(p-2)}{p}<360$$

      We divide by $180$, which is positive: **$\dfrac{q(p-2)}{p}<2$**.

   b. We multiply by $p$, which is positive: $q(p-2)<2p$, that is, $pq-2q-2p<0$. But:

      $$(p-2)(q-2)=pq-2p-2q+4$$

      Adding $4$ to both sides of the inequality, we obtain **$(p-2)(q-2)<4$**.

   c. The numbers $p-2$ and $q-2$ are integers greater than or equal to $1$, and their product is $1$, $2$ or $3$. The possible products are $1\times1$, $1\times2$, $1\times3$, $2\times1$ and $3\times1$. Adding $2$ to each factor, we find **five pairs**:

      $$(3\,;3)\,,\ (3\,;4)\,,\ (3\,;5)\,,\ (4\,;3)\,,\ (5\,;3)$$

3.
   a. The cube has $8$ vertices, $12$ edges and $6$ faces: $8-12+6=2$. **The formula is true for the cube.**

   b. **The sides of the faces.** There are $F$ faces, and each has $p$ sides: this makes $pF$ sides. But each edge is a side of two faces, so we have counted it twice. Thus **$pF=2E$**.

      **The ends of the edges.** Around a vertex, there are as many edges as faces, that is, $q$: this makes $qS$ ends. But each edge has two ends, so **$qS=2E$**.

   c. We replace $S$ with $\dfrac{2E}{q}$ and $F$ with $\dfrac{2E}{p}$ in Euler's formula, then multiply by $pq$:

      $$\begin{align*} \dfrac{2E}{q}-E+\dfrac{2E}{p} &= 2 \\ 2pE-pqE+2qE &= 2pq \\ E(2p+2q-pq) &= 2pq \end{align*}$$

      But $4-(p-2)(q-2)=2p+2q-pq$, and this number is strictly positive by question 2) b). We can divide: **$E=\dfrac{2pq}{4-(p-2)(q-2)}$**.

   d. For example, for $(3\,;5)$: $E=\dfrac{2\times3\times5}{4-1\times3}=30$, then $S=\dfrac{2\times30}{5}=12$ and $F=\dfrac{2\times30}{3}=20$.

      | $(p\,;q)$ | $S$ | $E$ | $F$ | Solid |
      | --- | --- | --- | --- | --- |
      | $(3\,;3)$ | $4$ | $6$ | $4$ | tetrahedron |
      | $(3\,;4)$ | $6$ | $12$ | $8$ | octahedron |
      | $(3\,;5)$ | $12$ | $30$ | $20$ | icosahedron |
      | $(4\,;3)$ | $8$ | $12$ | $6$ | cube |
      | $(5\,;3)$ | $20$ | $30$ | $12$ | dodecahedron |

   e. The expression for $E$ does not change when we swap $p$ and $q$. Since $S=\dfrac{2E}{q}$ and $F=\dfrac{2E}{p}$, **the numbers $S$ and $F$ are swapped**. So the cube and the octahedron form a pair, and so do the dodecahedron and the icosahedron. The tetrahedron is its own partner.

4.
   a. We expand the square:

      $$\begin{align*} \phi^2 &= \dfrac{1+2\sqrt{5}+5}{4} \\ &= \dfrac{3+\sqrt{5}}{2} \\ &= \dfrac{1+\sqrt{5}}{2}+1 \end{align*}$$

      **So $\phi^2=\phi+1$.** The coordinates of each of the twelve points are, in some order and up to sign, $0$, $1$ and $\phi$. So its distance from $O$ is $\sqrt{0+1+\phi^2}=\sqrt{\phi+2}$. **The twelve points are at distance $\sqrt{\phi+2}$ from $O$.**

   b. We have $\overrightarrow{AB}\begin{pmatrix}0\\-2\\0\end{pmatrix}$, so $AB=2$. Moreover:

      $$\overrightarrow{AC}\begin{pmatrix}\phi\\-1\\1-\phi\end{pmatrix}\,,\ \overrightarrow{AD}\begin{pmatrix}1\\\phi-1\\-\phi\end{pmatrix}$$

      $$\overrightarrow{BC}\begin{pmatrix}\phi\\1\\1-\phi\end{pmatrix}\,,\ \overrightarrow{CD}\begin{pmatrix}1-\phi\\\phi\\-1\end{pmatrix}$$

      For these four vectors, the squares of the coordinates are, in some order, $\phi^2$, $1$ and $(\phi-1)^2$. Their sum is:

      $$\begin{align*} \phi^2+1+(\phi-1)^2 &= 2\phi^2-2\phi+2 \\ &= 2(\phi+1)-2\phi+2 \\ &= 4 \end{align*}$$

      So $AC=AD=BC=CD=2$. Finally $\overrightarrow{DG}\begin{pmatrix}-2\\0\\0\end{pmatrix}$, so $DG=2$. **All these lengths are equal to $2$.**

      The points $C$ and $H$ have opposite $x$-coordinates and the same other coordinates. The same is true for $D$ and $G$, and the $x$-coordinate of $A$ and $B$ is zero. Changing the sign of all the $x$-coordinates does not change distances, so $AH=AC$, $AG=AD$, $GH=DC$ and $HB=CB$. **Thus $AG=AH=2$ and $GH=HB=2$.**

   c. We calculate with $\overrightarrow{OA}\begin{pmatrix}0\\1\\\phi\end{pmatrix}$. For $B$:

      $$\overrightarrow{OB}\cdot\overrightarrow{OA}=-1+\phi^2=\phi$$

      For $C$ and $H$, we obtain $0+0+1\times\phi=\phi$. For $D$ and $G$, we obtain $0+\phi\times1+0=\phi$. **The five scalar products are equal to $\phi$.**

      Let $M$ be one of the points $C$, $D$, $G$ and $H$. Then:

      $$\begin{align*} \overrightarrow{BM}\cdot\overrightarrow{OA} &= \overrightarrow{OM}\cdot\overrightarrow{OA}-\overrightarrow{OB}\cdot\overrightarrow{OA} \\ &= \phi-\phi=0 \end{align*}$$

      So $M$ is in the plane passing through $B$ with normal vector $\overrightarrow{OA}$. **The points $B$, $C$, $D$, $G$ and $H$ are in this plane.** There, they form a pentagon whose five sides measure $2$.

   d. By question b), the triangles $ABC$, $ACD$, $ADG$, $AGH$ and $AHB$ all have sides of length $2$: **five congruent equilateral triangles meet at $A$**.

      We accept without proof that the same is true at the other eleven vertices and that the polyhedron is convex. So it is a regular polyhedron, with $p=3$ and $q=5$: **the icosahedron exists**.

5.
   a. The triangles $ABC$ and $ABH$ are equilateral, and $I$ is the midpoint of their common side $[AB]$. In an equilateral triangle, a median is also an altitude: $(IC)$ and $(IH)$ are perpendicular to $(AB)$. **So the angle between the two faces is the angle $CIH$.**

   b. The midpoint of $[AB]$ is $I(0\,;0\,;\phi)$, so:

      $$\overrightarrow{IC}\begin{pmatrix}\phi\\0\\1-\phi\end{pmatrix}\,,\ \overrightarrow{IH}\begin{pmatrix}-\phi\\0\\1-\phi\end{pmatrix}$$

      $$\begin{align*} \overrightarrow{IC}\cdot\overrightarrow{IH} &= -\phi^2+(1-\phi)^2 \\ &= 1-2\phi \\ &= 1-(1+\sqrt{5}) \\ &= -\sqrt{5} \end{align*}$$

      $$\begin{align*} IC^2 &= \phi^2+(1-\phi)^2 \\ &= 2\phi^2-2\phi+1 \\ &= 2(\phi+1)-2\phi+1 \\ &= 3 \end{align*}$$

      The same calculation gives $IH^2=3$. **We do have $\overrightarrow{IC}\cdot\overrightarrow{IH}=-\sqrt{5}$ and $IC^2=IH^2=3$.**

   c. Let $t$ be the measure of the angle $CIH$. We write the scalar product with this angle:

      $$\begin{align*} \cos(t) &= \dfrac{\overrightarrow{IC}\cdot\overrightarrow{IH}}{IC\times IH} \\ &= -\dfrac{\sqrt{5}}{3} \end{align*}$$

      The calculator gives $t\approx138.19^\circ$. **The angle between the two faces is about $138.19^\circ$.**

6. Each tetrahedron has $4$ faces, and the two faces glued together disappear: there remain **$6$ faces, which are congruent equilateral triangles**.

   The two vertices which do not belong to the common face are surrounded by $3$ faces. Each of the other three vertices touches $2$ faces of each tetrahedron, so it is surrounded by $4$ faces. The number of faces is not the same around each vertex: **this solid is not a regular polyhedron**.

   So congruent regular faces are not enough. **The condition on the number $q$ of faces around each vertex is necessary in the definition.**

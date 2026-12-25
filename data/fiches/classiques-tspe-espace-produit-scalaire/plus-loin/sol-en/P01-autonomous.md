A point is at the same distance from four points when it is in three perpendicular bisector planes: we intersect the first two, then we intersect the line obtained with the third.

1. **The perpendicular bisector plane.** $I$ is the midpoint of $[AB]$, so $\overrightarrow{MA}+\overrightarrow{MB}=2\,\overrightarrow{MI}$. Thus:

   $$\begin{align*} MB^2-MA^2 &= \left(\overrightarrow{MB}-\overrightarrow{MA}\right)\cdot\left(\overrightarrow{MB}+\overrightarrow{MA}\right) \\ &= \overrightarrow{AB}\cdot\left(2\,\overrightarrow{MI}\right) \\ &= -2\,\overrightarrow{IM}\cdot\overrightarrow{AB} \end{align*}$$

   Distances are not negative, so $MA=MB$ is equivalent to $\overrightarrow{IM}\cdot\overrightarrow{AB}=0$: **the point $M$ is in the perpendicular bisector plane of $[AB]$**.

   **Two planes.** The vectors $\overrightarrow{AB}$ and $\overrightarrow{AC}$ are normal to the perpendicular bisector planes of $[AB]$ and $[AC]$. They are not collinear, because $A$, $B$ and $C$ are not on the same line. So the two planes are not parallel: they intersect in a line $\Delta$. It is the set of points at the same distance from $A$, $B$ and $C$.

   Let $\vec{d}$ be a direction vector of $\Delta$. The line $\Delta$ is contained in both planes, so $\vec{d}\cdot\overrightarrow{AB}=0$ and $\vec{d}\cdot\overrightarrow{AC}=0$. Since $\overrightarrow{AB}$ and $\overrightarrow{AC}$ are two non-collinear vectors of the plane $(ABC)$, the vector $\vec{d}$ is normal to this plane.

   **The third plane.** If $\Delta$ were parallel to the perpendicular bisector plane of $[AD]$, or contained in this plane, $\vec{d}$ would be orthogonal to its normal vector $\overrightarrow{AD}$. We would have $\overrightarrow{AD}\cdot\vec{d}=0$, so $D$ would be in the plane $(ABC)$: this is impossible. So the line $\Delta$ meets the perpendicular bisector plane of $[AD]$ at exactly one point $\Omega$, which is the only point at the same distance from $A$, $B$, $C$ and $D$.

   **Conclusion.** The sphere with centre $\Omega$ and radius $\Omega A$ passes through the four points. Conversely, the centre of a sphere passing through these points is at the same distance from all four: it is $\Omega$, and the radius is $\Omega A$. **Only one sphere passes through $A$, $B$, $C$ and $D$.**

2. **The equivalence.** Since $\overrightarrow{IM}=\overrightarrow{AM}-\dfrac{1}{2}\overrightarrow{AB}$:

   $$\overrightarrow{IM}\cdot\overrightarrow{AB}=\overrightarrow{AM}\cdot\overrightarrow{AB}-\dfrac{AB^2}{2}$$

   So $MA=MB$ is equivalent to $\overrightarrow{AM}\cdot\overrightarrow{AB}=\dfrac{AB^2}{2}$. We have the same result with $C$ or $D$ instead of $B$.

   **The centre.** We have $\overrightarrow{AB}\begin{pmatrix}4\\0\\0\end{pmatrix}$, $\overrightarrow{AC}\begin{pmatrix}6\\6\\0\end{pmatrix}$ and $\overrightarrow{AD}\begin{pmatrix}0\\2\\6\end{pmatrix}$, so $AB^2=16$, $AC^2=72$ and $AD^2=40$. The coordinates of $\Omega(x\,;y\,;z)$ satisfy:

   $$\begin{align*} 4x &= 8 \\ 6x+6y &= 36 \\ 2y+6z &= 20 \end{align*}$$

   We find $x=2$, then $y=6-2=4$, then $z=\dfrac{20-8}{6}=2$. **The centre is $\Omega(2\,;4\,;2)$.**

   **The radius.** Since $A$ is the origin of the coordinate system:

   $$\begin{align*} \Omega A &= \sqrt{2^2+4^2+2^2} \\ &= \sqrt{24}=2\sqrt{6} \end{align*}$$

   **The radius is $2\sqrt{6}\approx4.90$.**

3. **In a cube.** In an orthonormal coordinate system, consider the cube with edge $c$ whose vertices have coordinates $0$ or $c$. We choose $A(0\,;0\,;0)$, $B(c\,;c\,;0)$, $C(c\,;0\,;c)$ and $D(0\,;c\,;c)$. Then:

   $$\overrightarrow{AB}\begin{pmatrix}c\\c\\0\end{pmatrix}\,,\ \overrightarrow{AC}\begin{pmatrix}c\\0\\c\end{pmatrix}\,,\ \overrightarrow{AD}\begin{pmatrix}0\\c\\c\end{pmatrix}$$

   $$\overrightarrow{BC}\begin{pmatrix}0\\-c\\c\end{pmatrix}\,,\ \overrightarrow{BD}\begin{pmatrix}-c\\0\\c\end{pmatrix}\,,\ \overrightarrow{CD}\begin{pmatrix}-c\\c\\0\end{pmatrix}$$

   The six edges have length $\sqrt{c^2+c^2}=c\sqrt{2}$.

   The vector $\vec{n}\begin{pmatrix}1\\-1\\-1\end{pmatrix}$ is orthogonal to $\overrightarrow{AB}$ and $\overrightarrow{AC}$, which are not collinear: it is normal to the plane $(ABC)$. But $\vec{n}\cdot\overrightarrow{AD}=-2c\neq0$, so $D$ is not in this plane. Thus $ABCD$ is a regular tetrahedron with edge $a=c\sqrt{2}$.

   **The sphere.** Let $\Omega$ be the point with coordinates $\dfrac{c}{2}$, $\dfrac{c}{2}$ and $\dfrac{c}{2}$. For each vertex $M$ of the cube, the coordinates of $\overrightarrow{\Omega M}$ are equal to $\dfrac{c}{2}$ or $-\dfrac{c}{2}$, so $\Omega M=\sqrt{\dfrac{3c^2}{4}}=\dfrac{c\sqrt{3}}{2}$. The sphere with centre $\Omega$ and radius $\dfrac{c\sqrt{3}}{2}$ passes through $A$, $B$, $C$ and $D$: it is the circumscribed sphere, by question 1). With $c=\dfrac{a}{\sqrt{2}}$:

   $$\begin{align*} \dfrac{c\sqrt{3}}{2} &= \dfrac{a\sqrt{3}}{2\sqrt{2}} \\ &= \dfrac{a\sqrt{3}\times\sqrt{2}}{4} \\ &= \dfrac{a\sqrt{6}}{4} \end{align*}$$

   Two regular tetrahedra with the same edge are congruent: the result is true for all of them. **The radius is $\dfrac{a\sqrt{6}}{4}$.**

4. **One edge.** Let $I$ be the midpoint of $[AB]$. We have $\overrightarrow{\Omega I}=\dfrac{1}{2}\left(\overrightarrow{\Omega A}+\overrightarrow{\Omega B}\right)$, so:

   $$\begin{align*} \overrightarrow{IN} &= \overrightarrow{\Omega N}-\overrightarrow{\Omega I} \\ &= \dfrac{1}{2}\left(\overrightarrow{\Omega C}+\overrightarrow{\Omega D}\right) \end{align*}$$

   The edge opposite to $[AB]$ is $[CD]$, and $\overrightarrow{CD}=\overrightarrow{\Omega D}-\overrightarrow{\Omega C}$:

   $$\begin{align*} \overrightarrow{IN}\cdot\overrightarrow{CD} &= \dfrac{1}{2}\left(\overrightarrow{\Omega D}+\overrightarrow{\Omega C}\right)\cdot\left(\overrightarrow{\Omega D}-\overrightarrow{\Omega C}\right) \\ &= \dfrac{1}{2}\left(\Omega D^2-\Omega C^2\right) \\ &= 0 \end{align*}$$

   Indeed, $\Omega C=\Omega D$, because $C$ and $D$ are on the circumscribed sphere. So $N$ is in the plane passing through $I$ with normal vector $\overrightarrow{CD}$: this is the plane associated with $[AB]$.

   **The six edges.** The four vertices play the same role in the definition of $N$, and they are all at the same distance from $\Omega$. So the same calculation is valid for each edge and its opposite edge. **The point $N$ is in the six planes.**

   **The example.** With $\Omega(2\,;4\,;2)$:

   $$\overrightarrow{\Omega A}\begin{pmatrix}-2\\-4\\-2\end{pmatrix}\,,\ \overrightarrow{\Omega B}\begin{pmatrix}2\\-4\\-2\end{pmatrix}$$

   $$\overrightarrow{\Omega C}\begin{pmatrix}4\\2\\-2\end{pmatrix}\,,\ \overrightarrow{\Omega D}\begin{pmatrix}-2\\-2\\4\end{pmatrix}$$

   The sum of these vectors has coordinates $2$, $-8$ and $-2$, so $\overrightarrow{\Omega N}\begin{pmatrix}1\\-4\\-1\end{pmatrix}$ and **$N(3\,;0\,;1)$**.

   The midpoint of $[AB]$ is $I(2\,;0\,;0)$, so $\overrightarrow{IN}\begin{pmatrix}1\\0\\1\end{pmatrix}$. With $\overrightarrow{CD}\begin{pmatrix}-6\\-4\\6\end{pmatrix}$, the scalar product is:

   $$1\times(-6)+0\times(-4)+1\times6=0$$

   **The point $N$ is indeed in the plane passing through $I$ and orthogonal to $(CD)$.**

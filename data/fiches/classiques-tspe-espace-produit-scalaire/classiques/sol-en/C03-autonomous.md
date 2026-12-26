We translate each orthogonality into a zero scalar product. To prove that a line is orthogonal to a plane, we compare it with two intersecting lines of this plane.

1. **If the two altitudes meet at ~H~.** The vector $\overrightarrow{AH}$ is orthogonal to every vector of the plane $(BCD)$, and $\overrightarrow{BH}$ to every vector of the plane $(ACD)$. So $\overrightarrow{AH}\cdot\overrightarrow{CD}=0$ and $\overrightarrow{BH}\cdot\overrightarrow{CD}=0$. Subtracting:

   $$\overrightarrow{AB}\cdot\overrightarrow{CD}=\overrightarrow{AH}\cdot\overrightarrow{CD}-\overrightarrow{BH}\cdot\overrightarrow{CD}=0$$

   The lines $(AB)$ and $(CD)$ are orthogonal.

   **If $(AB)$ and $(CD)$ are orthogonal.** The plane ~P~ that passes through ~A~ and has normal vector $\overrightarrow{CD}$ is the set of points ~M~ such that $\overrightarrow{AM}\cdot\overrightarrow{CD}=0$. So it contains ~B~. The altitudes from ~A~ and from ~B~ are orthogonal to $(CD)$ and pass through a point of ~P~: they are contained in ~P~.

   If they were parallel, a common direction vector would be normal to the planes $(BCD)$ and $(ACD)$. These planes would be parallel, with the line $(CD)$ in common, so they would coincide: impossible, because ~A~, ~B~, ~C~ and ~D~ are not coplanar. The two altitudes are in the same plane and are not parallel, so they meet.

   **The altitudes from ~A~ and from ~B~ meet if and only if $(AB)$ and $(CD)$ are orthogonal.**

2. Let $\vec{b}=\overrightarrow{AB}$, $\vec{c}=\overrightarrow{AC}$ and $\vec{d}=\overrightarrow{AD}$. The sum is equal to:

   $$\begin{align*} &\vec{b}\cdot(\vec{d}-\vec{c})+\vec{c}\cdot(\vec{b}-\vec{d})+\vec{d}\cdot(\vec{c}-\vec{b}) \\ &=\vec{b}\cdot\vec{d}-\vec{b}\cdot\vec{c}+\vec{c}\cdot\vec{b} \\ &\ \ \ -\vec{c}\cdot\vec{d}+\vec{d}\cdot\vec{c}-\vec{d}\cdot\vec{b} \\ &=0 \end{align*}$$

   **If two of these scalar products are zero, so is the third**: the opposite edges are then all orthogonal.

   By question 1), the altitudes from ~A~ and from ~B~ meet at a point ~H~. We have $\overrightarrow{AH}\cdot\overrightarrow{BD}=0$ and $\overrightarrow{BH}\cdot\overrightarrow{AD}=0$, so:

   $$\begin{align*} \overrightarrow{CH}\cdot\overrightarrow{BD} &= \overrightarrow{CA}\cdot\overrightarrow{BD}+\overrightarrow{AH}\cdot\overrightarrow{BD}=0 \\ \overrightarrow{CH}\cdot\overrightarrow{AD} &= \overrightarrow{CB}\cdot\overrightarrow{AD}+\overrightarrow{BH}\cdot\overrightarrow{AD}=0 \end{align*}$$

   The vectors $\overrightarrow{BD}$ and $\overrightarrow{AD}$ are not collinear: $\overrightarrow{CH}$ is orthogonal to the plane $(ABD)$, and ~H~ is on the altitude from ~C~. In the same way, $\overrightarrow{AH}\cdot\overrightarrow{BC}=0$ and $\overrightarrow{BH}\cdot\overrightarrow{AC}=0$, so:

   $$\begin{align*} \overrightarrow{DH}\cdot\overrightarrow{BC} &= \overrightarrow{DA}\cdot\overrightarrow{BC}+\overrightarrow{AH}\cdot\overrightarrow{BC}=0 \\ \overrightarrow{DH}\cdot\overrightarrow{AC} &= \overrightarrow{DB}\cdot\overrightarrow{AC}+\overrightarrow{BH}\cdot\overrightarrow{AC}=0 \end{align*}$$

   The vectors $\overrightarrow{BC}$ and $\overrightarrow{AC}$ are not collinear: ~H~ is on the altitude from ~D~. **The four altitudes pass through ~H~.**

3. We calculate:

   $$\overrightarrow{AB}\begin{pmatrix}5\\0\\0\end{pmatrix},\ \overrightarrow{CD}\begin{pmatrix}0\\-1\\2\end{pmatrix}$$

   $$\overrightarrow{AC}\begin{pmatrix}2\\3\\0\end{pmatrix},\ \overrightarrow{BD}\begin{pmatrix}-3\\2\\2\end{pmatrix}$$

   So $\overrightarrow{AB}\cdot\overrightarrow{CD}=0$ and $\overrightarrow{AC}\cdot\overrightarrow{BD}=-6+6=0$. **By question 2), the four altitudes have a common point ~H~.**

   The third coordinate of ~A~, ~B~ and ~C~ is zero, so the vector $\vec{k}\begin{pmatrix}0\\0\\1\end{pmatrix}$ is normal to the plane $(ABC)$. It is a direction vector of the altitude from ~D~: $H(0\,;2\,;z)$. Moreover, $\overrightarrow{CH}\begin{pmatrix}0\\-1\\z\end{pmatrix}$ is orthogonal to $\overrightarrow{AD}\begin{pmatrix}2\\2\\2\end{pmatrix}$, so ~-2+2z=0~ and ~z=1~. **The common point is $H(0\,;2\,;1)$.**

4. We take three consecutive edges of a cube with edge ~1~, each orthogonal to the other two: $E(0\,;0\,;0)$, $F(1\,;0\,;0)$, $G(1\,;1\,;0)$ and $K(1\,;1\,;1)$. These points are not coplanar. We have $\overrightarrow{EG}\begin{pmatrix}1\\1\\0\end{pmatrix}$ and $\overrightarrow{FK}\begin{pmatrix}0\\1\\1\end{pmatrix}$, so $\overrightarrow{EG}\cdot\overrightarrow{FK}=1$: the opposite edges $[EG]$ and $[FK]$ are not orthogonal. By question 1), the altitudes from ~E~ and from ~G~ do not meet. **The four altitudes of the tetrahedron ~EFGK~ have no common point.**

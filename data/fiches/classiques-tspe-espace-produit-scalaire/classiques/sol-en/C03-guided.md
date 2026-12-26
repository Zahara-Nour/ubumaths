We translate each orthogonality into a zero scalar product. To prove that a line is orthogonal to a plane, we compare it with two intersecting lines of this plane.

1.
   a. We have $\overrightarrow{CD}=\vec{d}-\vec{c}$, $\overrightarrow{DB}=\vec{b}-\vec{d}$ and $\overrightarrow{BC}=\vec{c}-\vec{b}$. So the sum is equal to:

      $$\begin{align*} &\vec{b}\cdot(\vec{d}-\vec{c})+\vec{c}\cdot(\vec{b}-\vec{d})+\vec{d}\cdot(\vec{c}-\vec{b}) \\ &=\vec{b}\cdot\vec{d}-\vec{b}\cdot\vec{c}+\vec{c}\cdot\vec{b} \\ &\ \ \ -\vec{c}\cdot\vec{d}+\vec{d}\cdot\vec{c}-\vec{d}\cdot\vec{b} \\ &=0 \end{align*}$$

      **The sum of the three scalar products is zero.**
   b. If two of these scalar products are zero, so is the third. **So the edges of the third pair are orthogonal.**

2. The line $(AH)$ is the altitude from ~A~, or else ~H=A~. In both cases, $\overrightarrow{AH}$ is orthogonal to every vector of the plane $(BCD)$, so $\overrightarrow{AH}\cdot\overrightarrow{CD}=0$. In the same way, $\overrightarrow{BH}$ is orthogonal to every vector of the plane $(ACD)$, so $\overrightarrow{BH}\cdot\overrightarrow{CD}=0$. Then:

   $$\begin{align*} \overrightarrow{AB}\cdot\overrightarrow{CD} &= (\overrightarrow{AH}+\overrightarrow{HB})\cdot\overrightarrow{CD} \\ &= \overrightarrow{AH}\cdot\overrightarrow{CD}-\overrightarrow{BH}\cdot\overrightarrow{CD} \\ &= 0 \end{align*}$$

   **The lines $(AB)$ and $(CD)$ are orthogonal.**

3.
   a. A point ~M~ is in ~P~ if and only if $\overrightarrow{AM}\cdot\overrightarrow{CD}=0$. Now $\overrightarrow{AB}\cdot\overrightarrow{CD}=0$, so **~B~ is in ~P~**.

      The altitude from ~A~ passes through ~A~ and is orthogonal to the plane $(BCD)$, so to $(CD)$. Every point ~M~ of this altitude satisfies $\overrightarrow{AM}\cdot\overrightarrow{CD}=0$: it is contained in ~P~. In the same way, the altitude from ~B~ passes through the point ~B~ of ~P~ and is orthogonal to $(CD)$. **Both altitudes are contained in ~P~.**
   b. Suppose that these altitudes are parallel. A common direction vector would be normal to the planes $(BCD)$ and $(ACD)$, which would therefore be parallel. Since they share the line $(CD)$, they would coincide, and ~A~, ~B~, ~C~ and ~D~ would lie in the same plane. This is impossible in a tetrahedron.

      The two altitudes are in the same plane and are not parallel: they intersect. **The altitudes from ~A~ and from ~B~ meet if and only if $(AB)$ and $(CD)$ are orthogonal.**

4.
   a. The point ~H~ is on the altitude from ~A~, so $\overrightarrow{AH}\cdot\overrightarrow{BD}=0$. It is on the altitude from ~B~, so $\overrightarrow{BH}\cdot\overrightarrow{AD}=0$. The opposite edges are orthogonal. So:

      $$\begin{align*} \overrightarrow{CH}\cdot\overrightarrow{BD} &= \overrightarrow{CA}\cdot\overrightarrow{BD}+\overrightarrow{AH}\cdot\overrightarrow{BD}=0 \\ \overrightarrow{CH}\cdot\overrightarrow{AD} &= \overrightarrow{CB}\cdot\overrightarrow{AD}+\overrightarrow{BH}\cdot\overrightarrow{AD}=0 \end{align*}$$

      The vectors $\overrightarrow{BD}$ and $\overrightarrow{AD}$ are not collinear and span the plane $(ABD)$. So the vector $\overrightarrow{CH}$ is orthogonal to this plane: **~H~ is on the altitude from ~C~**.
   b. In the same way, $\overrightarrow{AH}\cdot\overrightarrow{BC}=0$ and $\overrightarrow{BH}\cdot\overrightarrow{AC}=0$, so:

      $$\begin{align*} \overrightarrow{DH}\cdot\overrightarrow{BC} &= \overrightarrow{DA}\cdot\overrightarrow{BC}+\overrightarrow{AH}\cdot\overrightarrow{BC}=0 \\ \overrightarrow{DH}\cdot\overrightarrow{AC} &= \overrightarrow{DB}\cdot\overrightarrow{AC}+\overrightarrow{BH}\cdot\overrightarrow{AC}=0 \end{align*}$$

      The vectors $\overrightarrow{BC}$ and $\overrightarrow{AC}$ are not collinear and span the plane $(ABC)$: **~H~ is on the altitude from ~D~**.

      Conversely, if the four altitudes have a common point, question 2), applied to each pair of vertices, shows that the opposite edges are orthogonal. **The four altitudes have a common point if and only if the opposite edges are orthogonal in all three pairs.**

5.
   a. We calculate the vectors of the opposite edges:

      $$\overrightarrow{AB}\begin{pmatrix}5\\0\\0\end{pmatrix},\ \overrightarrow{CD}\begin{pmatrix}0\\-1\\2\end{pmatrix}$$

      $$\overrightarrow{AC}\begin{pmatrix}2\\3\\0\end{pmatrix},\ \overrightarrow{BD}\begin{pmatrix}-3\\2\\2\end{pmatrix}$$

      $\overrightarrow{AB}\cdot\overrightarrow{CD}=0$ and $\overrightarrow{AC}\cdot\overrightarrow{BD}=-6+6=0$. By question 1) b), the edges of the third pair are also orthogonal: **~ABCD~ is orthocentric**.

      We check ~H~ with two scalar products for each altitude. We also use $\overrightarrow{BC}\begin{pmatrix}-3\\3\\0\end{pmatrix}$ and $\overrightarrow{AD}\begin{pmatrix}2\\2\\2\end{pmatrix}$.

      - $\overrightarrow{AH}\begin{pmatrix}2\\2\\1\end{pmatrix}$ is orthogonal to $\overrightarrow{BC}$ (~-6+6=0~) and to $\overrightarrow{CD}$ (~-2+2=0~).
      - $\overrightarrow{BH}\begin{pmatrix}-3\\2\\1\end{pmatrix}$ is orthogonal to $\overrightarrow{AC}$ (~-6+6=0~) and to $\overrightarrow{CD}$ (~-2+2=0~).
      - $\overrightarrow{CH}\begin{pmatrix}0\\-1\\1\end{pmatrix}$ is orthogonal to $\overrightarrow{AB}$ and to $\overrightarrow{AD}$ (~-2+2=0~).
      - $\overrightarrow{DH}\begin{pmatrix}0\\0\\-1\end{pmatrix}$ is orthogonal to $\overrightarrow{AB}$ and to $\overrightarrow{AC}$.

      Each time, the two edge vectors are not collinear and span the opposite face. **The point ~H~ is on the four altitudes.**

   b. By questions 2) and 3), applied to other vertices, the altitudes from two vertices meet if and only if the edge joining these vertices is orthogonal to the opposite edge. We calculate:

      $$\begin{align*} \overrightarrow{EF}\cdot\overrightarrow{GK} &= 1\times0+0\times0+0\times1=0 \\ \overrightarrow{EG}\cdot\overrightarrow{FK} &= 1\times0+1\times1+0\times1=1 \\ \overrightarrow{EK}\cdot\overrightarrow{FG} &= 1\times0+1\times1+1\times0=1 \end{align*}$$

      **The altitude from ~E~ meets the one from ~F~, but neither the one from ~G~ nor the one from ~K~.** This tetrahedron is not orthocentric.

      We can see this on the cube: the altitude from ~E~ is the line $(EF)$ and the one from ~K~ is the line $(KG)$, and these are skew lines.

6.
   a. We factorise differences of two squares:

      $$\begin{align*} AC^2-AD^2 &= (\overrightarrow{AC}-\overrightarrow{AD})\cdot(\overrightarrow{AC}+\overrightarrow{AD}) \\ BD^2-BC^2 &= (\overrightarrow{BD}-\overrightarrow{BC})\cdot(\overrightarrow{BD}+\overrightarrow{BC}) \end{align*}$$

      Now $\overrightarrow{AC}-\overrightarrow{AD}=-\overrightarrow{CD}$ and $\overrightarrow{BD}-\overrightarrow{BC}=\overrightarrow{CD}$. So the sum is:

      $$\begin{align*} &\overrightarrow{CD}\cdot(\overrightarrow{BD}+\overrightarrow{BC}-\overrightarrow{AC}-\overrightarrow{AD}) \\ &=\overrightarrow{CD}\cdot(\overrightarrow{BD}+\overrightarrow{DA}+\overrightarrow{BC}+\overrightarrow{CA}) \\ &=\overrightarrow{CD}\cdot(2\,\overrightarrow{BA}) \end{align*}$$

      **We do obtain $-2\,\overrightarrow{AB}\cdot\overrightarrow{CD}$.**
   b. By question 6) a), $(AB)$ and $(CD)$ are orthogonal if and only if $AC^2+BD^2=AD^2+BC^2$. Swapping the roles of ~B~ and ~C~, $(AC)$ and $(BD)$ are orthogonal if and only if $AB^2+CD^2=AD^2+BC^2$. By question 1) b), these two conditions are enough for all three pairs. **The tetrahedron is orthocentric if and only if the three sums are equal.**

      In the example:

      $$\begin{align*} AB^2+CD^2 &= 25+5=30 \\ AC^2+BD^2 &= 13+17=30 \\ AD^2+BC^2 &= 12+18=30 \end{align*}$$

      The three sums are indeed equal. In a regular tetrahedron with edge ~a~, each one is ~2a^2~: **a regular tetrahedron is orthocentric**.

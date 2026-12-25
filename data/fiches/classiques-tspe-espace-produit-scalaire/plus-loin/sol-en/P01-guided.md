A point is at the same distance from four points when it is in three perpendicular bisector planes: we intersect the first two, then we intersect the line obtained with the third.

1.
   a. $I$ is the midpoint of $[AB]$, so $\overrightarrow{MA}+\overrightarrow{MB}=2\,\overrightarrow{MI}$. We factorise a difference of two squares:

      $$\begin{align*} MB^2-MA^2 &= \left(\overrightarrow{MB}-\overrightarrow{MA}\right)\cdot\left(\overrightarrow{MB}+\overrightarrow{MA}\right) \\ &= \overrightarrow{AB}\cdot\left(2\,\overrightarrow{MI}\right) \\ &= -2\,\overrightarrow{IM}\cdot\overrightarrow{AB} \end{align*}$$

      Distances are not negative, so $MA=MB$ is equivalent to $MB^2-MA^2=0$, that is, to $\overrightarrow{IM}\cdot\overrightarrow{AB}=0$. This equality characterises the points of the plane passing through $I$ with normal vector $\overrightarrow{AB}$. **The perpendicular bisector plane of $[AB]$ is the set of points $M$ such that $MA=MB$.**

   b. We have $\overrightarrow{IM}=\overrightarrow{AM}-\overrightarrow{AI}$ and $\overrightarrow{AI}=\dfrac{1}{2}\overrightarrow{AB}$, so:

      $$\begin{align*} \overrightarrow{IM}\cdot\overrightarrow{AB} &= \overrightarrow{AM}\cdot\overrightarrow{AB}-\dfrac{1}{2}\overrightarrow{AB}\cdot\overrightarrow{AB} \\ &= \overrightarrow{AM}\cdot\overrightarrow{AB}-\dfrac{AB^2}{2} \end{align*}$$

      By question a), $MA=MB$ is equivalent to $\overrightarrow{IM}\cdot\overrightarrow{AB}=0$, so to **$\overrightarrow{AM}\cdot\overrightarrow{AB}=\dfrac{AB^2}{2}$**.

2.
   a. The vectors $\overrightarrow{AB}$ and $\overrightarrow{AC}$ are normal to these two planes. They are not collinear, because $A$, $B$ and $C$ are not on the same line. So the two planes are not parallel: **they intersect in a line $\Delta$**.

      A point $M$ is on $\Delta$ when it is in both planes, that is, when $MA=MB$ and $MA=MC$. So **$\Delta$ is the set of points at the same distance from $A$, $B$ and $C$**.

   b. The line $\Delta$ is contained in the perpendicular bisector plane of $[AB]$, with normal vector $\overrightarrow{AB}$: so $\vec{d}\cdot\overrightarrow{AB}=0$. It is also contained in the perpendicular bisector plane of $[AC]$: so $\vec{d}\cdot\overrightarrow{AC}=0$.

      The non-zero vector $\vec{d}$ is orthogonal to the two vectors $\overrightarrow{AB}$ and $\overrightarrow{AC}$, which are not collinear and are direction vectors of the plane $(ABC)$. **It is a normal vector to the plane $(ABC)$.**

   c. If $\Delta$ were parallel to the perpendicular bisector plane of $[AD]$, or contained in this plane, then $\vec{d}$ would be orthogonal to a normal vector of this plane, $\overrightarrow{AD}$. We would have $\overrightarrow{AD}\cdot\vec{d}=0$. Since $\vec{d}$ is normal to the plane $(ABC)$, which passes through $A$, the point $D$ would be in the plane $(ABC)$.

      This is impossible, because $ABCD$ is a tetrahedron. **So the line $\Delta$ meets the perpendicular bisector plane of $[AD]$ at exactly one point.**

   d. A point is at the same distance from $A$, $B$, $C$ and $D$ when it is on $\Delta$ (it is then at the same distance from $A$, $B$ and $C$) and in the perpendicular bisector plane of $[AD]$. By question c), **there is such a point $\Omega$, and only one**.

      The sphere with centre $\Omega$ and radius $\Omega A$ passes through the four points. Conversely, if a sphere passes through these points, its centre is at the same distance from all four: it is $\Omega$, and its radius is $\Omega A$. **Only one sphere passes through $A$, $B$, $C$ and $D$.**

3.
   a. We have $\overrightarrow{AB}\begin{pmatrix}4\\0\\0\end{pmatrix}$ and $\overrightarrow{AC}\begin{pmatrix}6\\6\\0\end{pmatrix}$. These vectors are not collinear: the second coordinate is zero for the first vector, but not for the second. Moreover $\vec{k}\cdot\overrightarrow{AB}=0$ and $\vec{k}\cdot\overrightarrow{AC}=0$: **$\vec{k}$ is normal to the plane $(ABC)$**.

      We have $\overrightarrow{AD}\begin{pmatrix}0\\2\\6\end{pmatrix}$, so $\overrightarrow{AD}\cdot\vec{k}=6\neq0$: **$D$ is not in the plane $(ABC)$**.

   b. The point $\Omega(x\,;y\,;z)$ is in the perpendicular bisector planes of $[AB]$, $[AC]$ and $[AD]$. We calculate $AB^2=16$, $AC^2=6^2+6^2=72$ and $AD^2=2^2+6^2=40$. By question 1) b):

      $$\begin{align*} 4x &= 8 \\ 6x+6y &= 36 \\ 2y+6z &= 20 \end{align*}$$

      The first equation gives $x=2$. The second gives $x+y=6$, so $y=4$. The third gives $6z=20-8=12$, so $z=2$. **The centre is $\Omega(2\,;4\,;2)$.**

   c. Since $A$ is the origin of the coordinate system:

      $$\begin{align*} \Omega A &= \sqrt{2^2+4^2+2^2} \\ &= \sqrt{24}=2\sqrt{6} \end{align*}$$

      **The radius is $2\sqrt{6}\approx4.90$.** Similarly, $\overrightarrow{\Omega D}\begin{pmatrix}-2\\-2\\4\end{pmatrix}$, so $\Omega D^2=4+4+16=24$: we find $\Omega D=2\sqrt{6}$ again.

4.
   a. Let $\Omega(x\,;y\,;z)$ be the centre. With $AB^2=p^2$, $AC^2=q^2$ and $AD^2=s^2$, question 1) b) gives:

      $$\begin{align*} px &= \dfrac{p^2}{2} \\ qy &= \dfrac{q^2}{2} \\ sz &= \dfrac{s^2}{2} \end{align*}$$

      Since $p$, $q$ and $s$ are not zero, **$\Omega\left(\dfrac{p}{2}\,;\dfrac{q}{2}\,;\dfrac{s}{2}\right)$**. The radius is:

      $$\begin{align*} \Omega A &= \sqrt{\dfrac{p^2}{4}+\dfrac{q^2}{4}+\dfrac{s^2}{4}} \\ &= \dfrac{1}{2}\sqrt{p^2+q^2+s^2} \end{align*}$$

      Let $M$ be a vertex of the cuboid. Its $x$-coordinate is $0$ or $p$, its $y$-coordinate is $0$ or $q$, its $z$-coordinate is $0$ or $s$. So the coordinates of $\overrightarrow{\Omega M}$ are $\pm\dfrac{p}{2}$, $\pm\dfrac{q}{2}$ and $\pm\dfrac{s}{2}$. Their squares do not depend on the signs: $\Omega M=\Omega A$. **The sphere passes through the eight vertices of the cuboid.**

   b. The vectors along the six edges have two coordinates equal to $c$ or $-c$, and one coordinate equal to zero:

      $$\overrightarrow{AB}\begin{pmatrix}c\\c\\0\end{pmatrix}\,,\ \overrightarrow{AC}\begin{pmatrix}c\\0\\c\end{pmatrix}\,,\ \overrightarrow{AD}\begin{pmatrix}0\\c\\c\end{pmatrix}$$

      $$\overrightarrow{BC}\begin{pmatrix}0\\-c\\c\end{pmatrix}\,,\ \overrightarrow{BD}\begin{pmatrix}-c\\0\\c\end{pmatrix}\,,\ \overrightarrow{CD}\begin{pmatrix}-c\\c\\0\end{pmatrix}$$

      So the six edges have the same length, $\sqrt{c^2+c^2}=c\sqrt{2}$: they are diagonals of faces of the cube.

      Moreover $\vec{n}\cdot\overrightarrow{AB}=c-c=0$ and $\vec{n}\cdot\overrightarrow{AC}=c-c=0$. The vectors $\overrightarrow{AB}$ and $\overrightarrow{AC}$ are not collinear, so $\vec{n}$ is normal to the plane $(ABC)$. But $\vec{n}\cdot\overrightarrow{AD}=-2c\neq0$: $D$ is not in this plane. **$ABCD$ is a regular tetrahedron with edge $a=c\sqrt{2}$.**

   c. We apply question a) to the cube, with $p=q=s=c$. The sphere which passes through the eight vertices of the cube passes through $A$, $B$, $C$ and $D$. By question 2) d), it is the circumscribed sphere of $ABCD$. Its radius is $\dfrac{1}{2}\sqrt{3c^2}=\dfrac{c\sqrt{3}}{2}$. Since $c=\dfrac{a}{\sqrt{2}}$:

      $$\begin{align*} \dfrac{c\sqrt{3}}{2} &= \dfrac{a\sqrt{3}}{2\sqrt{2}} \\ &= \dfrac{a\sqrt{3}\times\sqrt{2}}{4} \\ &= \dfrac{a\sqrt{6}}{4} \end{align*}$$

      Two regular tetrahedra with the same edge are congruent: the result is true for all of them. **The radius is $\dfrac{a\sqrt{6}}{4}$.**

5.
   a. $I$ is the midpoint of $[AB]$, so $\overrightarrow{\Omega I}=\dfrac{1}{2}\left(\overrightarrow{\Omega A}+\overrightarrow{\Omega B}\right)$. Thus:

      $$\begin{align*} \overrightarrow{IN} &= \overrightarrow{\Omega N}-\overrightarrow{\Omega I} \\ &= \dfrac{1}{2}\left(\overrightarrow{\Omega C}+\overrightarrow{\Omega D}\right) \end{align*}$$

   b. We write $\overrightarrow{CD}=\overrightarrow{\Omega D}-\overrightarrow{\Omega C}$:

      $$\begin{align*} \overrightarrow{IN}\cdot\overrightarrow{CD} &= \dfrac{1}{2}\left(\overrightarrow{\Omega D}+\overrightarrow{\Omega C}\right)\cdot\left(\overrightarrow{\Omega D}-\overrightarrow{\Omega C}\right) \\ &= \dfrac{1}{2}\left(\Omega D^2-\Omega C^2\right) \\ &= 0 \end{align*}$$

      Indeed, $C$ and $D$ are on the sphere with centre $\Omega$, so $\Omega C=\Omega D$. The plane passing through $I$ and orthogonal to $(CD)$ has normal vector $\overrightarrow{CD}$: **the point $N$ is in this plane**.

   c. The four vertices play the same role in the definition of $N$, and they are all at the same distance from $\Omega$. So the calculation in questions a) and b) is still valid when we replace $[AB]$ with another edge and $[CD]$ with the opposite edge. **The point $N$ is common to the six planes.**

   d. With $\Omega(2\,;4\,;2)$, we obtain:

      $$\overrightarrow{\Omega A}\begin{pmatrix}-2\\-4\\-2\end{pmatrix}\,,\ \overrightarrow{\Omega B}\begin{pmatrix}2\\-4\\-2\end{pmatrix}$$

      $$\overrightarrow{\Omega C}\begin{pmatrix}4\\2\\-2\end{pmatrix}\,,\ \overrightarrow{\Omega D}\begin{pmatrix}-2\\-2\\4\end{pmatrix}$$

      The sum of these vectors has coordinates $2$, $-8$ and $-2$, so $\overrightarrow{\Omega N}\begin{pmatrix}1\\-4\\-1\end{pmatrix}$ and **$N(3\,;0\,;1)$**.

      The midpoint of $[AB]$ is $I(2\,;0\,;0)$, so $\overrightarrow{IN}\begin{pmatrix}1\\0\\1\end{pmatrix}$. We also have $\overrightarrow{CD}\begin{pmatrix}-6\\-4\\6\end{pmatrix}$. The scalar product is:

      $$1\times(-6)+0\times(-4)+1\times6=0$$

      **The point $N$ is indeed in the plane passing through $I$ and orthogonal to $(CD)$.**

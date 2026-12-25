Everything relies on the orthogonal projection of the centre: the distance from the centre to the plane, compared with the radius, tells us whether the plane cuts the sphere, touches it or misses it.

1.
   a. We substitute into the equation of the sphere, then expand:

      $$\begin{align*} (x-1)^2+(y-2)^2+(z-2)^2 &= 9 \\ x^2-2x+1+y^2-4y+4+z^2-4z+4 &= 9 \\ x^2+y^2+z^2-2x-4y-4z &= 0 \end{align*}$$

      These equalities are equivalent: **the last one is an equation of $S$**.

   b. For $O(0\,;0\,;0)$, the left-hand side is zero. For $A(3\,;3\,;4)$:

      $$9+9+16-6-12-16=0$$

      **The points $O$ and $A$ are on $S$.**

2.
   a. The line $(\Omega H)$ is orthogonal to the plane $P$, and $\overrightarrow{HM}$ is a vector of this plane: $\overrightarrow{\Omega H}\cdot\overrightarrow{HM}=0$. So:

      $$\begin{align*} \Omega M^2 &= \left(\overrightarrow{\Omega H}+\overrightarrow{HM}\right)^2 \\ &= \Omega H^2+2\,\overrightarrow{\Omega H}\cdot\overrightarrow{HM}+HM^2 \\ &= h^2+HM^2 \end{align*}$$

   b. A point $M$ of the plane $P$ is on the sphere when $\Omega M^2=R^2$, that is, when $HM^2=R^2-h^2$.

      If $h>R$, the number $R^2-h^2$ is strictly negative: **there are no common points**.

      If $h<R$, the equality is equivalent to $HM=\sqrt{R^2-h^2}$: **the common points form the circle in the plane $P$ with centre $H$ and radius $\sqrt{R^2-h^2}$**.

      If $h=R$, the equality becomes $HM=0$: **the only common point is $H$, and $P$ is tangent to the sphere at $H$**.

   c. Let $P$ be the plane passing through $A$ with normal vector $\overrightarrow{\Omega A}$. The line $(\Omega A)$ is orthogonal to $P$ and meets $P$ at $A$. So the orthogonal projection of $\Omega$ onto $P$ is $A$, and $h=\Omega A=R$. By question b), $P$ is tangent to the sphere at $A$.

      Conversely, let $P$ be a plane tangent to the sphere at $A$. It has exactly one point in common with it: by question b), $h=R$ and this point is $H$. So $H=A$, and the non-zero vector $\overrightarrow{\Omega A}$ is normal to $P$. **So the tangent plane at $A$ is the plane passing through $A$ with normal vector $\overrightarrow{\Omega A}$, and no other.**

3.
   a. The vector $\overrightarrow{\Omega A}\begin{pmatrix}2\\1\\2\end{pmatrix}$ is normal to the tangent plane, which has an equation of the form $2x+y+2z+d=0$. The point $A$ is in this plane: $6+3+8+d=0$, so $d=-17$. **The tangent plane to $S$ at $A$ has equation $2x+y+2z-17=0$.**

   b. The centre is $O$, so $\overrightarrow{ON}\begin{pmatrix}x_0\\y_0\\z_0\end{pmatrix}$ is normal to the tangent plane. A point $M(x\,;y\,;z)$ is in this plane when $\overrightarrow{NM}\cdot\overrightarrow{ON}=0$. Now:

      $$\begin{align*} \overrightarrow{NM}\cdot\overrightarrow{ON} &= \overrightarrow{OM}\cdot\overrightarrow{ON}-\overrightarrow{ON}\cdot\overrightarrow{ON} \\ &= x_0x+y_0y+z_0z-ON^2 \end{align*}$$

      Since $N$ is on the sphere, $ON^2=R^2$. **The tangent plane at $N$ has equation $x_0x+y_0y+z_0z=R^2$.**

4.
   a. The vector $\vec{n}$ is normal to the plane $Q$, so it is normal to any plane parallel to $Q$. By question 2) c), $\overrightarrow{\Omega K}$ is normal to the tangent plane at $K$. Two normal vectors to the same plane are collinear: $\overrightarrow{\Omega K}=k\,\vec{n}$, where $k$ is a real number.

      We have $\Omega K=3$ and $\|\vec{n}\|=\sqrt{1+4+4}=3$, so $|k|=1$: $k=1$ or $k=-1$. We add $\vec{n}$ or $-\vec{n}$ to the coordinates of $\Omega(1\,;2\,;2)$. **The possible points of contact are $(2\,;4\,;0)$ and $(0\,;0\,;4)$.**

   b. The planes we want have an equation of the form $x+2y-2z+d=0$.

      The point $(2\,;4\,;0)$ gives $2+8+d=0$, so $d=-10$. The point $(0\,;0\,;4)$ gives $-8+d=0$, so $d=8$.

      Each of these planes passes through a point of $S$, and the vector from $\Omega$ to this point, $\vec{n}$ or $-\vec{n}$, is normal to it: it is tangent to $S$. It is parallel to $Q$. **The two planes have equations $x+2y-2z-10=0$ and $x+2y-2z+8=0$.**

5.
   a. We have $\overrightarrow{\Omega T}\begin{pmatrix}0\\0\\5\end{pmatrix}$, so **$\Omega T=5$**. The lines $(TB)$ and $(\Omega B)$ are perpendicular: the triangle $\Omega BT$ is right-angled at $B$. By Pythagoras' theorem:

      $$\begin{align*} TB^2 &= \Omega T^2-\Omega B^2 \\ &= 25-9=16 \end{align*}$$

      **So $TB=4$.**

   b. We use $\overrightarrow{\Omega B}\cdot\overrightarrow{BT}=0$:

      $$\begin{align*} \overrightarrow{\Omega B}\cdot\overrightarrow{\Omega T} &= \overrightarrow{\Omega B}\cdot\left(\overrightarrow{\Omega B}+\overrightarrow{BT}\right) \\ &= \Omega B^2+0 \\ &= 9 \end{align*}$$

      Let $z$ be the $z$-coordinate of $B$. The first two coordinates of $\overrightarrow{\Omega T}$ are zero, so $5(z-2)=9$. **The $z$-coordinate of $B$ is $z=2+\dfrac{9}{5}=\dfrac{19}{5}$.**

   c. By question b), every point of contact is on $S$ and in the plane $P$ with equation $z=\dfrac{19}{5}$.

      Conversely, let $B$ be a point of both $S$ and $P$. Then $\overrightarrow{\Omega B}\cdot\overrightarrow{\Omega T}=5\times\dfrac{9}{5}=9$ and $\Omega B^2=9$, so:

      $$\begin{align*} \overrightarrow{\Omega B}\cdot\overrightarrow{BT} &= \overrightarrow{\Omega B}\cdot\overrightarrow{\Omega T}-\Omega B^2 \\ &= 0 \end{align*}$$

      The line $(TB)$ is perpendicular to $(\Omega B)$: it is tangent to $S$ at $B$.

      So the set we want is the intersection of $S$ and $P$. The vector with coordinates $0$, $0$ and $1$ is normal to $P$. So the orthogonal projection of $\Omega$ onto $P$ is $H\left(1\,;2\,;\dfrac{19}{5}\right)$, and $h=\dfrac{9}{5}$. Since $h<3$, question 2) b) gives a circle of radius:

      $$\begin{align*} \sqrt{9-\dfrac{81}{25}} &= \sqrt{\dfrac{144}{25}} \\ &= \dfrac{12}{5} \end{align*}$$

      **It is the circle in the plane $z=\dfrac{19}{5}$, with centre $\left(1\,;2\,;\dfrac{19}{5}\right)$ and radius $\dfrac{12}{5}$.**

6.
   a. We have $\Omega B=6371$ and $\Omega T=6371+400=6771$. The triangle $\Omega BT$ is right-angled at $B$:

      $$\begin{align*} TB &= \sqrt{6771^2-6371^2} \\ &= \sqrt{5256800} \\ &\approx 2293 \end{align*}$$

      **The horizon is about $2293$ km from the station.**

   b. In the triangle $\Omega BT$, right-angled at $B$:

      $$\cos\left(B\Omega T\right)=\dfrac{\Omega B}{\Omega T}=\dfrac{6371}{6771}$$

      **The angle $B\Omega T$ is about $19.8^\circ$.**

      The point directly below the station is on the segment $[\Omega T]$. The arc of a circle we want has radius $6371$ km and angle $B\Omega T$ at the centre. We keep the unrounded value of the angle in the calculator:

      $$2\pi\times6371\times\dfrac{B\Omega T}{360^\circ}\approx2201$$

      **So the astronauts see the Earth as far as about $2201$ km from the point directly below them**, far from half of the globe.

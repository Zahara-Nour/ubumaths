Everything relies on the orthogonal projection of the centre: the distance from the centre to the plane, compared with the radius, tells us whether the plane cuts the sphere, touches it or misses it.

1. **The common points.** Let $M$ be a point of $P$. The line $(\Omega H)$ is orthogonal to $P$, so $\overrightarrow{\Omega H}\cdot\overrightarrow{HM}=0$. Thus:

   $$\begin{align*} \Omega M^2 &= \left(\overrightarrow{\Omega H}+\overrightarrow{HM}\right)^2 \\ &= \Omega H^2+2\,\overrightarrow{\Omega H}\cdot\overrightarrow{HM}+HM^2 \\ &= h^2+HM^2 \end{align*}$$

   The point $M$ is on the sphere when $\Omega M^2=R^2$, that is, when $HM^2=R^2-h^2$.

   If $h>R$, this number is strictly negative: **there are no common points**.

   If $h<R$, we obtain $HM=\sqrt{R^2-h^2}$: **the common points form the circle in the plane $P$ with centre $H$ and radius $\sqrt{R^2-h^2}$**.

   If $h=R$, we obtain $HM=0$: **the only common point is $H$, and $P$ is tangent to the sphere at $H$**.

   **The tangent plane.** Let $P$ be the plane passing through $A$ with normal vector $\overrightarrow{\Omega A}$. The orthogonal projection of $\Omega$ onto $P$ is $A$, so $h=\Omega A=R$: $P$ is tangent to the sphere at $A$.

   Conversely, if a plane $P$ is tangent to the sphere at $A$, it has exactly one point in common with it. So we are in the case $h=R$, and this point is $H$. So $H=A$, and the non-zero vector $\overrightarrow{\Omega A}$ is normal to $P$. **So the tangent plane at $A$ is the plane passing through $A$ with normal vector $\overrightarrow{\Omega A}$, and no other.**

2. **The centre and the radius.** We complete the squares: $x^2-2x=(x-1)^2-1$, $y^2-4y=(y-2)^2-4$ and $z^2-4z=(z-2)^2-4$. So the equation of $S$ is equivalent to:

   $$(x-1)^2+(y-2)^2+(z-2)^2=9$$

   **The sphere $S$ has centre $\Omega(1\,;2\,;2)$ and radius $3$.**

   **The tangent plane.** The point $A$ is on $S$, because $9+9+16-6-12-16=0$. The vector $\overrightarrow{\Omega A}\begin{pmatrix}2\\1\\2\end{pmatrix}$ is normal to the tangent plane, which has an equation of the form $2x+y+2z+d=0$. The point $A$ gives $6+3+8+d=0$, so $d=-17$. **The tangent plane to $S$ at $A$ has equation $2x+y+2z-17=0$.**

3. **The points of contact.** The vector $\vec{n}\begin{pmatrix}1\\2\\-2\end{pmatrix}$ is normal to the given plane, so it is normal to any plane parallel to it. Let $K$ be the point of contact of a plane we want. By question 1), $\overrightarrow{\Omega K}$ is normal to this plane, so it is collinear with $\vec{n}$: $\overrightarrow{\Omega K}=k\,\vec{n}$, where $k$ is a real number.

   Now $\Omega K=3$ and $\|\vec{n}\|=\sqrt{1+4+4}=3$, so $|k|=1$. We add $\vec{n}$ or $-\vec{n}$ to the coordinates of $\Omega$: **the possible points of contact are $(2\,;4\,;0)$ and $(0\,;0\,;4)$**.

   **The planes.** They have an equation of the form $x+2y-2z+d=0$. The point $(2\,;4\,;0)$ gives $2+8+d=0$, so $d=-10$. The point $(0\,;0\,;4)$ gives $-8+d=0$, so $d=8$.

   Conversely, each of these planes passes through a point of $S$, and the vector from $\Omega$ to this point is normal to it: it is tangent to $S$. **There are two planes: $x+2y-2z-10=0$, tangent at $(2\,;4\,;0)$, and $x+2y-2z+8=0$, tangent at $(0\,;0\,;4)$.**

4. **The distance.** The line $(TB)$ is tangent to the sphere at $B$: the triangle $\Omega BT$ is right-angled at $B$. We have $\Omega B=6371$ and $\Omega T=6371+400=6771$. By Pythagoras' theorem:

   $$\begin{align*} TB &= \sqrt{6771^2-6371^2} \\ &= \sqrt{5256800} \\ &\approx 2293 \end{align*}$$

   **The horizon is about $2293$ km from the station.**

   **The arc.** In the same triangle:

   $$\cos\left(B\Omega T\right)=\dfrac{\Omega B}{\Omega T}=\dfrac{6371}{6771}$$

   The angle $B\Omega T$ is about $19.8^\circ$. The point directly below the station is on the segment $[\Omega T]$. So the arc has radius $6371$ km and angle $B\Omega T$ at the centre. With the unrounded value of the angle:

   $$2\pi\times6371\times\dfrac{B\Omega T}{360^\circ}\approx2201$$

   **The arc is about $2201$ km long**: the astronauts do not see half of the globe, far from it.

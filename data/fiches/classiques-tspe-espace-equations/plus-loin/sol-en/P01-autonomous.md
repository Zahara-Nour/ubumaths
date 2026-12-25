The vector product is built to be orthogonal to the two starting vectors; its norm measures an area, and one more scalar product gives a volume.

1. **Orthogonality.** With the coordinates in the definition:

   $$\begin{align*} & (\vec{u}\times\vec{v})\cdot\vec{u} \\ &= (bc'-cb')a+(ca'-ac')b+(ab'-ba')c \\ &= abc'-ab'c+a'bc-abc'+ab'c-a'bc \\ &= 0 \end{align*}$$

   $$\begin{align*} & (\vec{u}\times\vec{v})\cdot\vec{v} \\ &= (bc'-cb')a'+(ca'-ac')b'+(ab'-ba')c' \\ &= a'bc'-a'b'c+a'b'c-ab'c'+ab'c'-a'bc' \\ &= 0 \end{align*}$$

   **The vector $\vec{u}\times\vec{v}$ is orthogonal to $\vec{u}$ and to $\vec{v}$.**

   **The equality.** We expand the two squares on the left-hand side:

   $$\begin{align*} \|\vec{u}\times\vec{v}\|^2 &= b^2c'^2+c^2b'^2+c^2a'^2 \\ & +a^2c'^2+a^2b'^2+b^2a'^2 \\ & -2(bb'cc'+aa'cc'+aa'bb') \end{align*}$$

   $$\begin{align*} (\vec{u}\cdot\vec{v})^2 &= a^2a'^2+b^2b'^2+c^2c'^2 \\ & +2(aa'bb'+aa'cc'+bb'cc') \end{align*}$$

   In the sum, the double products cancel out. Nine terms are left, which are those of the expansion of:

   $$(a^2+b^2+c^2)(a'^2+b'^2+c'^2)=\|\vec{u}\|^2\,\|\vec{v}\|^2$$

   **The norm.** If one of the vectors is zero, they are collinear and $\vec{u}\times\vec{v}=\vec{0}$. Otherwise, let $\theta$ be the angle between $\vec{u}$ and $\vec{v}$, between $0^\circ$ and $180^\circ$. Since $\vec{u}\cdot\vec{v}=\|\vec{u}\|\,\|\vec{v}\|\cos(\theta)$:

   $$\begin{align*} \|\vec{u}\times\vec{v}\|^2 &= \|\vec{u}\|^2\,\|\vec{v}\|^2\left(1-\cos^2(\theta)\right) \\ &= \|\vec{u}\|^2\,\|\vec{v}\|^2\sin^2(\theta) \end{align*}$$

   Norms are not negative and $\sin(\theta)\geqslant0$, so $\|\vec{u}\times\vec{v}\|=\|\vec{u}\|\,\|\vec{v}\|\sin(\theta)$. This number is zero when $\sin(\theta)=0$, that is, when $\theta=0^\circ$ or $\theta=180^\circ$. **So $\vec{u}\times\vec{v}=\vec{0}$ if and only if $\vec{u}$ and $\vec{v}$ are collinear.**

   **The area.** Suppose that $\vec{u}$ and $\vec{v}$ are not collinear. The parallelogram has a base of length $\|\vec{u}\|$. The other side, of length $\|\vec{v}\|$, makes the angle $\theta$ with it: the height is $\|\vec{v}\|\sin(\theta)$. **So the area is $\|\vec{u}\|\,\|\vec{v}\|\sin(\theta)=\|\vec{u}\times\vec{v}\|$.**

2. **The equation of the plane.** We have $\overrightarrow{AB}\begin{pmatrix}-1\\2\\0\end{pmatrix}$ and $\overrightarrow{AC}\begin{pmatrix}-1\\0\\3\end{pmatrix}$. The three coordinates of $\overrightarrow{AB}\times\overrightarrow{AC}$ are:

   $$\begin{align*} 2\times3-0\times0 &= 6 \\ 0\times(-1)-(-1)\times3 &= 3 \\ (-1)\times0-2\times(-1) &= 2 \end{align*}$$

   This vector $\begin{pmatrix}6\\3\\2\end{pmatrix}$ is not zero and is orthogonal to $\overrightarrow{AB}$ and to $\overrightarrow{AC}$, which are not collinear: it is normal to the plane $(ABC)$. The plane has an equation of the form $6x+3y+2z+d=0$. The point $A$ gives $6+d=0$. **The plane $(ABC)$ has equation $6x+3y+2z-6=0$.**

   **The area of the triangle.** The norm of the vector is $\sqrt{36+9+4}=7$: this is the area of the parallelogram built on $\overrightarrow{AB}$ and $\overrightarrow{AC}$. The triangle is half of it. **Its area is $\dfrac{7}{2}$.**

   **The distance.** The line passing through $O$ and orthogonal to the plane $(ABC)$ is the set of points $(6t\,;3t\,;2t)$, where $t$ is a real number. It meets the plane when $36t+9t+4t-6=0$, so for $t=\dfrac{6}{49}$. So the orthogonal projection $H$ of $O$ onto the plane satisfies $OH=\dfrac{6}{49}\times7$. **The distance from $O$ to the plane is $\dfrac{6}{7}$.**

   **The volume.** With the base $ABC$ and the height $OH$:

   $$\dfrac{1}{3}\times\dfrac{7}{2}\times\dfrac{6}{7}=1$$

   With the base $OAB$, right-angled at $O$, of area $\dfrac{1\times2}{2}=1$, and the height $OC=3$: $\dfrac{1}{3}\times1\times3=1$. **Both calculations give a volume equal to $1$.**

3. **The height.** Let $\vec{n}=\overrightarrow{SI}\times\overrightarrow{SJ}$. The points $S$, $I$ and $J$ are not on the same line, so $\vec{n}$ is a normal vector to the plane $(SIJ)$. The vector $\overrightarrow{SL}$ is in this plane, so:

   $$\begin{align*} \vec{n}\cdot\overrightarrow{SK} &= \vec{n}\cdot\left(\overrightarrow{SL}+\overrightarrow{LK}\right) \\ &= \vec{n}\cdot\overrightarrow{LK} \end{align*}$$

   Now $\overrightarrow{LK}$ is orthogonal to the plane, so it is collinear with $\vec{n}$: this scalar product is $\|\vec{n}\|\times KL$ or $-\|\vec{n}\|\times KL$. So $\left|\vec{n}\cdot\overrightarrow{SK}\right|=\|\vec{n}\|\times KL$.

   **The volume.** By question 1), the area of the triangle $SIJ$ is $\dfrac{\|\vec{n}\|}{2}$. The height is $KL$, so the volume is:

   $$\dfrac{1}{3}\times\dfrac{\|\vec{n}\|}{2}\times KL=\dfrac{1}{6}\left|\left(\overrightarrow{SI}\times\overrightarrow{SJ}\right)\cdot\overrightarrow{SK}\right|$$

   **The example.** We have $\overrightarrow{AD}\begin{pmatrix}0\\2\\3\end{pmatrix}$ and $\left(\overrightarrow{AB}\times\overrightarrow{AC}\right)\cdot\overrightarrow{AD}=6\times0+3\times2+2\times3=12$. **The volume of $ABCD$ is $\dfrac{12}{6}=2$.**

   **The point E.** We have $\overrightarrow{AE}\begin{pmatrix}1\\-2\\0\end{pmatrix}$ and $\left(\overrightarrow{AB}\times\overrightarrow{AC}\right)\cdot\overrightarrow{AE}=6-6+0=0$. The vector $\overrightarrow{AE}$ is orthogonal to a normal vector to the plane $(ABC)$, which passes through $A$: **$E$ is in the plane $(ABC)$**.

4. **A constant scalar product.** Let $\vec{n}=\vec{u}\times\vec{v}$. By the example, $\vec{n}\begin{pmatrix}-6\\6\\-3\end{pmatrix}$, so $\|\vec{n}\|=\sqrt{36+36+9}=9$. We write $\overrightarrow{MN}=\overrightarrow{MO}+\overrightarrow{OG}+\overrightarrow{GN}$. The vector $\overrightarrow{MO}$ is collinear with $\vec{u}$ and $\overrightarrow{GN}$ with $\vec{v}$: they are orthogonal to $\vec{n}$. So:

   $$\begin{align*} \overrightarrow{MN}\cdot\vec{n} &= \overrightarrow{OG}\cdot\vec{n} \\ &= -6+18-3 \\ &= 9 \end{align*}$$

   **This number does not depend on $M$ and $N$.**

   **A minimum distance.** The vector $\overrightarrow{MN}$ is not zero. Let $\alpha$ be the angle between $\overrightarrow{MN}$ and $\vec{n}$:

   $$\begin{align*} 9 &= MN\times9\times\cos(\alpha) \\ &\leqslant 9\,MN \end{align*}$$

   because $\cos(\alpha)\leqslant1$. So $MN\geqslant1$. Equality holds when $\cos(\alpha)=1$, that is, when $\overrightarrow{MN}$ is collinear with $\vec{n}$ and in the same direction. Since $MN=1$ and $\|\vec{n}\|=9$, this means that $\overrightarrow{MN}=\dfrac{1}{9}\vec{n}$.

   **The points.** We write $M(t\,;2t\,;2t)$ and $N(1+2s\,;3+s\,;1-2s)$. We need:

   $$\begin{align*} 1+2s-t &= -\dfrac{2}{3} \\ 3+s-2t &= \dfrac{2}{3} \\ 1-2s-2t &= -\dfrac{1}{3} \end{align*}$$

   We add the first and third equations: $2-3t=-1$, so $t=1$. Then the first gives $2s=-\dfrac{2}{3}$, so $s=-\dfrac{1}{3}$. The second holds: $3-\dfrac{1}{3}-2=\dfrac{2}{3}$.

   **The shortest distance is $1$. It is reached only for $M(1\,;2\,;2)$ and $N\left(\dfrac{1}{3}\,;\dfrac{8}{3}\,;\dfrac{5}{3}\right)$.**

The vector product is built to be orthogonal to the two starting vectors; its norm measures an area, and one more scalar product gives a volume.

1.
   a. We calculate the two scalar products:

      $$\begin{align*} & (\vec{u}\times\vec{v})\cdot\vec{u} \\ &= (bc'-cb')a+(ca'-ac')b+(ab'-ba')c \\ &= abc'-ab'c+a'bc-abc'+ab'c-a'bc \\ &= 0 \end{align*}$$

      $$\begin{align*} & (\vec{u}\times\vec{v})\cdot\vec{v} \\ &= (bc'-cb')a'+(ca'-ac')b' \\ & +(ab'-ba')c' \\ &= a'bc'-a'b'c+a'b'c-ab'c' \\ & +ab'c'-a'bc' \\ &= 0 \end{align*}$$

      **The vector $\vec{u}\times\vec{v}$ is orthogonal to $\vec{u}$ and to $\vec{v}$.**

   b. We swap the roles of $\vec{u}$ and $\vec{v}$ in the definition:

      $$\vec{v}\times\vec{u}\begin{pmatrix}b'c-c'b\\c'a-a'c\\a'b-b'a\end{pmatrix}$$

      Each coordinate is the opposite of that of $\vec{u}\times\vec{v}$: for example $b'c-c'b=-(bc'-cb')$. **So $\vec{v}\times\vec{u}=-\left(\vec{u}\times\vec{v}\right)$.**

2.
   a. We first expand the square of the norm of $\vec{u}\times\vec{v}$:

      $$\begin{align*} \|\vec{u}\times\vec{v}\|^2 &= b^2c'^2+c^2b'^2+c^2a'^2 \\ & +a^2c'^2+a^2b'^2+b^2a'^2 \\ & -2(bb'cc'+aa'cc'+aa'bb') \end{align*}$$

      Then the square of the scalar product $\vec{u}\cdot\vec{v}=aa'+bb'+cc'$:

      $$\begin{align*} (\vec{u}\cdot\vec{v})^2 &= a^2a'^2+b^2b'^2+c^2c'^2 \\ & +2(aa'bb'+aa'cc'+bb'cc') \end{align*}$$

      In the sum, the double products cancel out. Nine terms are left: all the products of one of the numbers $a^2$, $b^2$, $c^2$ and one of the numbers $a'^2$, $b'^2$, $c'^2$. This is the expansion of:

      $$(a^2+b^2+c^2)(a'^2+b'^2+c'^2)=\|\vec{u}\|^2\,\|\vec{v}\|^2$$

      **The equality is proved.**

   b. We have $\vec{u}\cdot\vec{v}=\|\vec{u}\|\,\|\vec{v}\|\cos(\theta)$. By question a):

      $$\begin{align*} \|\vec{u}\times\vec{v}\|^2 &= \|\vec{u}\|^2\,\|\vec{v}\|^2\left(1-\cos^2(\theta)\right) \\ &= \|\vec{u}\|^2\,\|\vec{v}\|^2\sin^2(\theta) \end{align*}$$

      Norms are not negative, and $\sin(\theta)\geqslant0$ because $\theta$ is between $0^\circ$ and $180^\circ$. So **$\|\vec{u}\times\vec{v}\|=\|\vec{u}\|\,\|\vec{v}\|\sin(\theta)$**.

      We take the side of length $\|\vec{u}\|$ as the base of the parallelogram. The other side has length $\|\vec{v}\|$ and makes the angle $\theta$ with this base: the height is $\|\vec{v}\|\sin(\theta)$. So the area, base times height, is $\|\vec{u}\|\,\|\vec{v}\|\sin(\theta)$. **This is $\|\vec{u}\times\vec{v}\|$.**

   c. If one of the vectors is zero, they are collinear, and the definition gives $\vec{u}\times\vec{v}=\vec{0}$. Otherwise, $\|\vec{u}\|$ and $\|\vec{v}\|$ are not zero. So $\vec{u}\times\vec{v}=\vec{0}$ is equivalent to $\sin(\theta)=0$, that is, to $\theta=0^\circ$ or $\theta=180^\circ$: the vectors are collinear. **In all cases, $\vec{u}\times\vec{v}=\vec{0}$ if and only if $\vec{u}$ and $\vec{v}$ are collinear.**

      If $\vec{u}$ and $\vec{v}$ are direction vectors of a plane, they are not collinear. Then the vector $\vec{u}\times\vec{v}$ is not zero and is orthogonal to these two vectors: **it is a normal vector to the plane**.

3.
   a. We have $\overrightarrow{AB}\begin{pmatrix}-1\\2\\0\end{pmatrix}$ and $\overrightarrow{AC}\begin{pmatrix}-1\\0\\3\end{pmatrix}$. The three coordinates of $\overrightarrow{AB}\times\overrightarrow{AC}$ are:

      $$\begin{align*} 2\times3-0\times0 &= 6 \\ 0\times(-1)-(-1)\times3 &= 3 \\ (-1)\times0-2\times(-1) &= 2 \end{align*}$$

      So **$\overrightarrow{AB}\times\overrightarrow{AC}\begin{pmatrix}6\\3\\2\end{pmatrix}$, with norm $\sqrt{36+9+4}=7$**.

      This vector is not zero: it is normal to the plane $(ABC)$, which has an equation of the form $6x+3y+2z+d=0$. Since $A$ is in this plane, $6+d=0$, so $d=-6$. **The plane $(ABC)$ has equation $6x+3y+2z-6=0$.**

      The triangle $ABC$ is half of the parallelogram built on $\overrightarrow{AB}$ and $\overrightarrow{AC}$, whose area is $7$. **The area of the triangle $ABC$ is $\dfrac{7}{2}$.**

   b. The line passing through $O$ and orthogonal to the plane $(ABC)$ has the normal vector of the plane as a direction vector. Its points have coordinates $(6t\,;3t\,;2t)$, where $t$ is a real number. Such a point is in the plane when:

      $$\begin{align*} 6\times6t+3\times3t+2\times2t-6 &= 0 \\ 49t &= 6 \end{align*}$$

      So $t=\dfrac{6}{49}$ and **$H\left(\dfrac{36}{49}\,;\dfrac{18}{49}\,;\dfrac{12}{49}\right)$**. Since $\overrightarrow{OH}$ is the product of $t$ and a vector of norm $7$: **$OH=\dfrac{6}{49}\times7=\dfrac{6}{7}$**.

   c. With the base $ABC$ and the height $OH$:

      $$\dfrac{1}{3}\times\dfrac{7}{2}\times\dfrac{6}{7}=1$$

      With the base $OAB$, right-angled at $O$, of area $\dfrac{1\times2}{2}=1$, and the height $OC=3$: $\dfrac{1}{3}\times1\times3=1$. **Both calculations give a volume equal to $1$.**

4.
   a. The vectors $\vec{u}$ and $\vec{v}$ are not collinear, so $\vec{n}$ is a normal vector to the plane $(SIJ)$. The vector $\overrightarrow{SL}$ is in this plane, so $\vec{n}\cdot\overrightarrow{SL}=0$. Thus:

      $$\begin{align*} \vec{n}\cdot\vec{w} &= \vec{n}\cdot\left(\overrightarrow{SL}+\overrightarrow{LK}\right) \\ &= \vec{n}\cdot\overrightarrow{LK} \end{align*}$$

      The vector $\overrightarrow{LK}$ is orthogonal to the plane, so it is collinear with $\vec{n}$. Hence their scalar product is $\|\vec{n}\|\times KL$ or $-\|\vec{n}\|\times KL$. We deduce $|\vec{n}\cdot\vec{w}|=\|\vec{n}\|\times KL$, then **$KL=\dfrac{|\vec{n}\cdot\vec{w}|}{\|\vec{n}\|}$**.

   b. The base of the parallelepiped is the parallelogram built on $\vec{u}$ and $\vec{v}$, of area $\|\vec{n}\|$. The height is $KL$. The volume is:

      $$\|\vec{n}\|\times\dfrac{|\vec{n}\cdot\vec{w}|}{\|\vec{n}\|}=|(\vec{u}\times\vec{v})\cdot\vec{w}|$$

      The base of the tetrahedron $SIJK$ is the triangle $SIJ$, of area $\dfrac{\|\vec{n}\|}{2}$, and its height is also $KL$. Its volume is:

      $$\dfrac{1}{3}\times\dfrac{\|\vec{n}\|}{2}\times KL=\dfrac{1}{6}\,|(\vec{u}\times\vec{v})\cdot\vec{w}|$$

      **It is indeed one sixth of the volume of the parallelepiped.**

   c. The three vectors are coplanar when $K$ is in the plane $(SIJ)$, that is, when $KL=0$. **The condition is $(\vec{u}\times\vec{v})\cdot\vec{w}=0$.** (If $\vec{u}$ and $\vec{v}$ are collinear, the three vectors are coplanar, and this number is zero as well: the condition is still valid.)

   d. We have $\overrightarrow{AD}\begin{pmatrix}0\\2\\3\end{pmatrix}$, so $\left(\overrightarrow{AB}\times\overrightarrow{AC}\right)\cdot\overrightarrow{AD}=6\times0+3\times2+2\times3=12$. **The volume of $ABCD$ is $\dfrac{12}{6}=2$.**

      We have $\overrightarrow{AE}\begin{pmatrix}1\\-2\\0\end{pmatrix}$, so $\left(\overrightarrow{AB}\times\overrightarrow{AC}\right)\cdot\overrightarrow{AE}=6-6+0=0$. The vectors $\overrightarrow{AB}$, $\overrightarrow{AC}$ and $\overrightarrow{AE}$ are coplanar: **$E$ is in the plane $(ABC)$**.

5.
   a. With $\vec{n}\begin{pmatrix}-6\\6\\-3\end{pmatrix}$ and $\overrightarrow{OG}\begin{pmatrix}1\\3\\1\end{pmatrix}$:

      $$\overrightarrow{OG}\cdot\vec{n}=-6+18-3=9$$

      If $d_1$ and $d_2$ were in the same plane, the vectors $\vec{u}$, $\vec{v}$ and $\overrightarrow{OG}$ would be coplanar, and this scalar product would be zero by question 4) c). It is not: **$d_1$ and $d_2$ are not coplanar**.

   b. We write $\overrightarrow{MN}=\overrightarrow{MO}+\overrightarrow{OG}+\overrightarrow{GN}$. The vector $\overrightarrow{MO}$ is collinear with $\vec{u}$ and $\overrightarrow{GN}$ with $\vec{v}$: they are orthogonal to $\vec{n}$. So:

      $$\overrightarrow{MN}\cdot\vec{n}=0+\overrightarrow{OG}\cdot\vec{n}+0=9$$

      Moreover $\|\vec{n}\|=\sqrt{36+36+9}=9$. The vector $\overrightarrow{MN}$ is not zero. Let $\alpha$ be the angle between $\overrightarrow{MN}$ and $\vec{n}$:

      $$\begin{align*} 9 &= MN\times9\times\cos(\alpha) \\ &\leqslant 9\,MN \end{align*}$$

      because $\cos(\alpha)\leqslant1$. **So $MN\geqslant1$.**

   c. We write $M(t\,;2t\,;2t)$ and $N(1+2s\,;3+s\,;1-2s)$. We want $\overrightarrow{MN}$ to have coordinates $-\dfrac{2}{3}$, $\dfrac{2}{3}$ and $-\dfrac{1}{3}$:

      $$\begin{align*} 1+2s-t &= -\dfrac{2}{3} \\ 3+s-2t &= \dfrac{2}{3} \\ 1-2s-2t &= -\dfrac{1}{3} \end{align*}$$

      We add the first and third equations: $2-3t=-1$, so $t=1$. Then the first gives $2s=-\dfrac{2}{3}$, so $s=-\dfrac{1}{3}$. The second holds: $3-\dfrac{1}{3}-2=\dfrac{2}{3}$. **We obtain $M(1\,;2\,;2)$ and $N\left(\dfrac{1}{3}\,;\dfrac{8}{3}\,;\dfrac{5}{3}\right)$.**

      For these points, $MN=\dfrac{1}{9}\|\vec{n}\|=1$. By question b), we cannot do better: **the shortest distance is $1$**. The line $(MN)$, with direction vector $\vec{n}$, is perpendicular to $d_1$ and to $d_2$.

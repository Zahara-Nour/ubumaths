We look for the equation of each section in an orthonormal coordinate system of the cutting plane: this is the equation that gives the true shape of the curve.

1. **The equation of the cone.** Let $M(x\,;y\,;z)$ be a point different from $O$. Since $\overrightarrow{OM}\cdot\vec{k}=z$ and $\|\vec{k}\|=1$, the cosine of the angle between the lines $(OM)$ and $(Oz)$ is $\dfrac{|z|}{OM}$. The point $M$ is on $\mathcal{C}$ if and only if $\dfrac{|z|}{OM}=\cos(45^\circ)=\dfrac{1}{\sqrt{2}}$. None of the numbers is negative, so this is equivalent to $2z^2=OM^2=x^2+y^2+z^2$, that is, to $x^2+y^2=z^2$. The point $O$ also satisfies this equation. **It is an equation of $\mathcal{C}$.**

   **The section.** In the plane $x=1$, we choose $J(1\,;0\,;0)$ and $\vec{e}=\vec{k}$. A point $M(1\,;y\,;z)$ satisfies $\overrightarrow{JM}=z\,\vec{k}+y\,\vec{e}\,'$, so $X=z$ and $Y=y$. It is on $\mathcal{C}$ if and only if $1+y^2=z^2$, that is:

   $$X^2-Y^2=1$$

   **It is a hyperbola**, with $a=b=1$. Since $z^2\geqslant1$, it has one branch on each nappe.

   **The limit.** We multiply and divide by $\sqrt{1+y^2}+y$, which is strictly positive:

   $$\begin{align*} \sqrt{1+y^2}-y &= \dfrac{(1+y^2)-y^2}{\sqrt{1+y^2}+y} \\ &= \dfrac{1}{\sqrt{1+y^2}+y} \end{align*}$$

   The denominator tends to $+\infty$: **the limit is $0$**. Now $\sqrt{1+y^2}$ is the $z$-coordinate of the point with $y$-coordinate $y$ on the upper branch. So, in the cutting plane, the hyperbola gets as close as we like to the line with equation $z=y$: this line is an **asymptote**. The equation $z^2-y^2=1$ does not change when we replace $y$ with $-y$: the line with equation $z=-y$ is an asymptote as well.

2. **The generator line.** A point of the line has coordinates $(t\,;0\,;t)$, where $t$ is a real number. It satisfies $t^2+0^2=t^2$: the line is contained in $\mathcal{C}$ and passes through $O$, **it is a generator line**. The plane $P$ has equation $x-z+1=0$ and normal vector $\begin{pmatrix}1\\0\\-1\end{pmatrix}$. The scalar product of this vector and $\vec{w}$ is $1+0-1=0$, so the line is parallel to $P$. The point $O$ is not in $P$, because $0-0+1\neq0$. **So it is parallel to $P$ and not contained in it.**

   **The coordinate system.** The point $J$ is in $P$, because $-\dfrac{1}{2}+1=\dfrac{1}{2}$. The vectors $\vec{w}$ and $\vec{e}\,'$ are orthogonal to the normal vector, and orthogonal to each other. Since $\|\vec{w}\|=\sqrt{2}$, we choose $\vec{e}=\dfrac{1}{\sqrt{2}}\vec{w}$. Then:

   $$\begin{align*} x &= -\dfrac{1}{2}+\dfrac{X}{\sqrt{2}} \\ y &= Y \end{align*}$$

   **The section.** We replace $z$ with $x+1$ in the equation of the cone: $x^2+y^2=x^2+2x+1$, that is, $y^2=2x+1$. In the coordinate system of $P$:

   $$\begin{align*} Y^2 &= -1+\dfrac{2X}{\sqrt{2}}+1 \\ &= \sqrt{2}\,X \end{align*}$$

   **The section is a parabola**, with $2p=\sqrt{2}$.

3. **The coordinate system.** The point $J$ is in $\Pi$, because $9-16+7=0$. The vector $\begin{pmatrix}3\\0\\-4\end{pmatrix}$ is normal to $\Pi$. The vector $\begin{pmatrix}4\\0\\3\end{pmatrix}$ is orthogonal to it, because $12-12=0$, and its norm is $5$. So we choose $\vec{e}$ with coordinates $\dfrac{4}{5}$, $0$ and $\dfrac{3}{5}$. The vector $\vec{e}\,'$ is also a vector of $\Pi$, orthogonal to $\vec{e}$. We obtain:

   $$\begin{align*} x &= 3+\dfrac{4X}{5} \\ y &= Y \\ z &= 4+\dfrac{3X}{5} \end{align*}$$

   **The section.** In $\Pi$, we have $z=\dfrac{3x+7}{4}$. A point of $\Pi$ is on $\mathcal{C}$ if and only if $16(x^2+y^2)=(3x+7)^2$. We transform this equation:

   $$\begin{align*} 16x^2+16y^2 &= 9x^2+42x+49 \\ 7x^2-42x+16y^2 &= 49 \\ 7(x-3)^2+16y^2 &= 112 \end{align*}$$

   We replace $x-3$ with $\dfrac{4X}{5}$ and $y$ with $Y$, then divide by $112$:

   $$\begin{align*} 7\times\dfrac{16X^2}{25}+16Y^2 &= 112 \\ \dfrac{X^2}{25}+\dfrac{Y^2}{7} &= 1 \end{align*}$$

   **The section is indeed this ellipse**, with $a=5$ and $b=\sqrt{7}$.

4.
   a. **The distance to the generator lines.** Let $\Omega(0\,;0\,;s)$, with $s>0$, and let $T$ be its orthogonal projection onto a generator line. Let $\vec{d}$ be the direction vector of this generator line with norm $1$ and a positive $z$-coordinate. The angle between the generator line and the axis is $45^\circ$, so the $z$-coordinate of $\vec{d}$ is $\vec{d}\cdot\vec{k}=\dfrac{\sqrt{2}}{2}$. Then:

      $$\begin{align*} \overrightarrow{OT} &= \left(\overrightarrow{O\Omega}\cdot\vec{d}\right)\vec{d} \\ &= \dfrac{s\sqrt{2}}{2}\,\vec{d} \end{align*}$$

      So $OT=\dfrac{s}{\sqrt{2}}$, and the $z$-coordinate of $T$ is $\dfrac{s\sqrt{2}}{2}\times\dfrac{\sqrt{2}}{2}=\dfrac{s}{2}$. The triangle $OT\Omega$ is right-angled at $T$:

      $$\Omega T^2=s^2-\dfrac{s^2}{2}=\dfrac{s^2}{2}$$

      So the distance from $\Omega$ to each generator line is $\dfrac{s}{\sqrt{2}}$: this is the radius of the sphere with centre $\Omega$ which touches the cone.

      **The distance to the plane.** The line passing through $\Omega$ and orthogonal to $\Pi$ is the set of points $(3t\,;0\,;s-4t)$, where $t$ is a real number. It meets $\Pi$ when $9t-4(s-4t)+7=0$, so when $25t=4s-7$. The vector $\begin{pmatrix}3\\0\\-4\end{pmatrix}$ has norm $5$: the distance from $\Omega$ to $\Pi$ is $5|t|=\dfrac{|4s-7|}{5}$.

      **The equation.** The sphere which touches the cone also touches $\Pi$ if and only if these two distances are equal: $\dfrac{s}{\sqrt{2}}=\dfrac{|4s-7|}{5}$, that is, $5s=\sqrt{2}\,|4s-7|$. There are two cases.

      If $4s-7<0$: $5s=7\sqrt{2}-4\sqrt{2}\,s$, so $s=\dfrac{7\sqrt{2}}{4\sqrt{2}+5}\approx0.93$.

      If $4s-7\geqslant0$: $5s=4\sqrt{2}\,s-7\sqrt{2}$, so $s=\dfrac{7\sqrt{2}}{4\sqrt{2}-5}\approx15.07$.

      Since $\dfrac{7}{4}=1.75$, each value satisfies the condition of its case. **We obtain $s_1=\dfrac{7\sqrt{2}}{4\sqrt{2}+5}$ and $s_2=\dfrac{7\sqrt{2}}{4\sqrt{2}-5}$.**

   b. **Equal lengths.** Let $R_1$ be the radius of the first sphere. The point $T_1$ is the orthogonal projection of $\Omega_1$ onto $(OM)$, and $F_1$ is its orthogonal projection onto $\Pi$, which contains $M$. Pythagoras' theorem gives:

      $$\begin{align*} \Omega_1M^2 &= R_1^2+MT_1^2 \\ \Omega_1M^2 &= R_1^2+MF_1^2 \end{align*}$$

      So **$MF_1=MT_1$**. The same reasoning with the second sphere gives **$MF_2=MT_2$**.

      **The position of $M$.** By question 3), the $z$-coordinate of $M$ is $z=4+\dfrac{3X}{5}$, with $\dfrac{X^2}{25}\leqslant1$, so $-5\leqslant X\leqslant5$. Thus $1\leqslant z\leqslant7$. By question a), the $z$-coordinates of $T_1$ and $T_2$ are $\dfrac{s_1}{2}\approx0.46$ and $\dfrac{s_2}{2}\approx7.54$. The three points are on the same generator line, and the $z$-coordinate of $M$ is between the other two: **$M$ is on the segment $[T_1T_2]$**.

      **The sum.** So $MF_1+MF_2=MT_1+MT_2=T_1T_2$. Now $T_1$ and $T_2$ are on the same half-line from $O$, with $OT_1=\dfrac{s_1}{\sqrt{2}}$ and $OT_2=\dfrac{s_2}{\sqrt{2}}$:

      $$\begin{align*} T_1T_2 &= \dfrac{s_2-s_1}{\sqrt{2}} \\ &= \dfrac{7}{4\sqrt{2}-5}-\dfrac{7}{4\sqrt{2}+5} \\ &= \dfrac{7\times10}{(4\sqrt{2})^2-5^2} \\ &= \dfrac{70}{7}=10 \end{align*}$$

      **For any point $M$ of the ellipse, $MF_1+MF_2=10$.** This is also the length $2a$ of the ellipse, from $X=-5$ to $X=5$.

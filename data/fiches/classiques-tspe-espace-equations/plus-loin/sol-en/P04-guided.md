We look for the equation of each section in an orthonormal coordinate system of the cutting plane: this is the equation that gives the true shape of the curve.

1.
   a. The cosine of the angle between two lines is the absolute value of the scalar product of two direction vectors, divided by the product of their norms. Since $\overrightarrow{OM}\cdot\vec{k}=z$ and $\|\vec{k}\|=1$, this cosine is $\dfrac{|z|}{OM}$. The point $M$ is on $\mathcal{C}$ if and only if this cosine is $\cos(45^\circ)=\dfrac{1}{\sqrt{2}}$, that is, **$|z|=\dfrac{OM}{\sqrt{2}}$**.

      Neither side is negative, so the equality is equivalent to $z^2=\dfrac{OM^2}{2}$, that is, to $2z^2=x^2+y^2+z^2$. We obtain $x^2+y^2=z^2$. The point $O$ also satisfies this equation. **It is an equation of $\mathcal{C}$.**

   b. A point of the line $(OM)$ has coordinates $(tx\,;ty\,;tz)$, where $t$ is a real number. Since $x^2+y^2=z^2$:

      $$(tx)^2+(ty)^2=t^2z^2=(tz)^2$$

      So all the points of $(OM)$ are on $\mathcal{C}$: **it is a generator line**.

   c. A point of the plane is on $\mathcal{C}$ if and only if $x^2+y^2=h^2$, that is, if its distance from the point $(0\,;0\,;h)$ is $|h|$. **The intersection is the circle in the plane $z=h$ with centre $(0\,;0\,;h)$ and radius $|h|$.**

2.
   a. A point $M(1\,;y\,;z)$ of the plane satisfies $\overrightarrow{JM}=z\,\vec{k}+y\,\vec{e}\,'$, so $X=z$ and $Y=y$. It is on $\mathcal{C}$ if and only if $1+y^2=z^2$, that is:

      $$X^2-Y^2=1$$

      **It is a hyperbola**, with $a=b=1$. Moreover $z^2=1+y^2\geqslant1$, so **$z\geqslant1$ or $z\leqslant-1$**: there is one branch on each nappe.

   b. We multiply and divide by $\sqrt{1+y^2}+y$, which is strictly positive:

      $$\begin{align*} \sqrt{1+y^2}-y &= \dfrac{(1+y^2)-y^2}{\sqrt{1+y^2}+y} \\ &= \dfrac{1}{\sqrt{1+y^2}+y} \end{align*}$$

      The denominator tends to $+\infty$. **The limit is $0$.** So, in the cutting plane, the hyperbola gets as close as we like to the line with equation $z=y$: this line is an **asymptote**. The equation $z^2-y^2=1$ does not change when we replace $y$ with $-y$ or $z$ with $-z$: the line with equation $z=-y$ is an asymptote as well.

3.
   a. The point $(1\,;0\,;1)$ is on $\mathcal{C}$, because $1^2+0^2=1^2$. By question 1) b), the line passing through $O$ with direction vector $\vec{w}$ is a generator line.

      The plane $P$ has equation $x-z+1=0$ and normal vector $\begin{pmatrix}1\\0\\-1\end{pmatrix}$. The scalar product of this vector and $\vec{w}$ is $1+0-1=0$: the line is parallel to $P$. The point $O$ is not in $P$, because $0-0+1\neq0$. **So the line is parallel to $P$ and not contained in it.**

   b. We replace $z$ with $x+1$ in the equation of the cone: $x^2+y^2=(x+1)^2=x^2+2x+1$. **This equality is equivalent to $y^2=2x+1$.**

   c. The point $J$ is in $P$, because $-\dfrac{1}{2}+1=\dfrac{1}{2}$. The vectors $\vec{e}$ and $\vec{e}\,'$ are direction vectors of $P$, are orthogonal and have norm $1$. The equality $\overrightarrow{JM}=X\,\vec{e}+Y\,\vec{e}\,'$ gives:

      $$\begin{align*} x &= -\dfrac{1}{2}+\dfrac{X}{\sqrt{2}} \\ y &= Y \end{align*}$$

      We substitute into $y^2=2x+1$:

      $$\begin{align*} Y^2 &= -1+\dfrac{2X}{\sqrt{2}}+1 \\ &= \sqrt{2}\,X \end{align*}$$

      **The section is a parabola**, with $2p=\sqrt{2}$.

4.
   a. In $\Pi$, we have $z=\dfrac{3x+7}{4}$. A point of $\Pi$ is on $\mathcal{C}$ if and only if $16(x^2+y^2)=(3x+7)^2$. We transform this equation:

      $$\begin{align*} 16x^2+16y^2 &= 9x^2+42x+49 \\ 7x^2-42x+16y^2 &= 49 \\ 7(x-3)^2-63+16y^2 &= 49 \\ 7(x-3)^2+16y^2 &= 112 \end{align*}$$

   b. The point $J$ is in $\Pi$, because $9-16+7=0$. The vector $\begin{pmatrix}3\\0\\-4\end{pmatrix}$ is normal to $\Pi$, and its scalar product with $\vec{e}$ is $\dfrac{12}{5}-\dfrac{12}{5}=0$: $\vec{e}$ is a vector of $\Pi$. Its norm is $\sqrt{\dfrac{16}{25}+\dfrac{9}{25}}=1$. Similarly, $\vec{e}\,'$ is a vector of $\Pi$, orthogonal to $\vec{e}$ and of norm $1$. **So this is an orthonormal coordinate system of $\Pi$.**

      Then we have $x=3+\dfrac{4X}{5}$ and $y=Y$. We substitute, then divide by $112$:

      $$\begin{align*} 7\times\dfrac{16X^2}{25}+16Y^2 &= 112 \\ \dfrac{X^2}{25}+\dfrac{Y^2}{7} &= 1 \end{align*}$$

      **It is an ellipse**, with $a=5$ and $b=\sqrt{7}$.

   c. The equation $\dfrac{(x-3)^2}{16}+\dfrac{y^2}{7}=1$ involves the first two coordinates in space. The plane $\Pi$ is slanted: when we move $1$ unit in the direction of $\vec{e}$, the $x$-coordinate only increases by $\dfrac{4}{5}$. So this equation describes the section seen from above, projected onto the plane $z=0$. **The projection is a shortened ellipse, with $a=4$ instead of $5$.** To measure true distances, we need an orthonormal coordinate system of the cutting plane.

5.
   a. We replace $z$ with $mx+1$ in the equation of the cone:

      $$x^2+y^2=m^2x^2+2mx+1$$

      **This equality is equivalent to $(1-m^2)x^2-2mx+y^2=1$.**

   b. Let $x_J=\dfrac{m}{1-m^2}$, so $2m=2(1-m^2)x_J$. The equation becomes:

      $$\begin{align*} (1-m^2)(x^2-2x_Jx)+y^2 &= 1 \\ (1-m^2)(x-x_J)^2+y^2 &= 1+(1-m^2)x_J^2 \end{align*}$$

      The right-hand side is equal to:

      $$1+\dfrac{m^2}{1-m^2}=\dfrac{1}{1-m^2}$$

      In the chosen coordinate system, $x-x_J=\dfrac{X}{\sqrt{1+m^2}}$ and $y=Y$. We substitute, then multiply by $1-m^2$, which is not zero:

      $$\begin{align*} \dfrac{1-m^2}{1+m^2}X^2+Y^2 &= \dfrac{1}{1-m^2} \\ \dfrac{(1-m^2)^2}{1+m^2}X^2+(1-m^2)Y^2 &= 1 \end{align*}$$

   c. The coefficient of $X^2$ is strictly positive. Everything depends on the sign of $1-m^2$, the coefficient of $Y^2$.

      - If $m=0$, the equation is $X^2+Y^2=1$: **a circle**.
      - If $0<m<1$, both coefficients are strictly positive and different: **an ellipse**.
      - If $m=1$, this is the plane $P$ in question 3): **a parabola**.
      - If $m>1$, the coefficient of $Y^2$ is strictly negative: **a hyperbola**.

      In the plane with equation $y=0$, the cone has equation $x^2=z^2$: its generator lines have equations $z=x$ and $z=-x$, with gradients $1$ and $-1$. **The plane gives an ellipse or a circle if it is less steep than the generator lines, a parabola if it has the same gradient, a hyperbola if it is steeper.**

      (For $0<m<1$, if the two coefficients were equal, we would have $1-m^2=1+m^2$, so $m=0$.)

6.
   a. Let $\vec{d}$ be the direction vector of the generator line with norm $1$ and a positive $z$-coordinate. The angle between the generator line and the axis is $45^\circ$, so $\vec{d}\cdot\vec{k}=\dfrac{\sqrt{2}}{2}$. This is the $z$-coordinate of $\vec{d}$. The orthogonal projection $T$ of $\Omega$ satisfies:

      $$\begin{align*} \overrightarrow{OT} &= \left(\overrightarrow{O\Omega}\cdot\vec{d}\right)\vec{d} \\ &= \dfrac{s\sqrt{2}}{2}\,\vec{d} \end{align*}$$

      So the $z$-coordinate of $T$ is $\dfrac{s\sqrt{2}}{2}\times\dfrac{\sqrt{2}}{2}=\dfrac{s}{2}$, and $OT=\dfrac{s\sqrt{2}}{2}=\dfrac{s}{\sqrt{2}}$. The triangle $OT\Omega$ is right-angled at $T$, so:

      $$\Omega T^2=s^2-\dfrac{s^2}{2}=\dfrac{s^2}{2}$$

      **So $\Omega T=\dfrac{s}{\sqrt{2}}$, the same value for all the generator lines.**

   b. The line passing through $\Omega$ and orthogonal to $\Pi$ is the set of points $(3t\,;0\,;s-4t)$, where $t$ is a real number. It meets $\Pi$ when:

      $$\begin{align*} 9t-4(s-4t)+7 &= 0 \\ 25t &= 4s-7 \end{align*}$$

      The vector $\begin{pmatrix}3\\0\\-4\end{pmatrix}$ has norm $5$. So the distance from $\Omega$ to $\Pi$ is $5|t|$, that is, **$\dfrac{|4s-7|}{5}$**.

      By question a), the sphere with centre $\Omega$ which touches the cone has radius $\dfrac{s}{\sqrt{2}}$. It also touches $\Pi$ if and only if $\dfrac{|4s-7|}{5}=\dfrac{s}{\sqrt{2}}$, that is, $\sqrt{2}\,|4s-7|=5s$. There are two cases.

      If $4s-7<0$: $7\sqrt{2}-4\sqrt{2}\,s=5s$, so $s=\dfrac{7\sqrt{2}}{4\sqrt{2}+5}\approx0.93$.

      If $4s-7\geqslant0$: $4\sqrt{2}\,s-7\sqrt{2}=5s$, so $s=\dfrac{7\sqrt{2}}{4\sqrt{2}-5}\approx15.07$.

      Since $\dfrac{7}{4}=1.75$, each value satisfies the condition of its case. **We obtain $s_1=\dfrac{7\sqrt{2}}{4\sqrt{2}+5}$ and $s_2=\dfrac{7\sqrt{2}}{4\sqrt{2}-5}$.**

   c. Let $R_1$ be the radius of the first sphere. The point $T_1$ is the orthogonal projection of $\Omega_1$ onto $(OM)$, and $F_1$ is its orthogonal projection onto $\Pi$, which contains $M$. Pythagoras' theorem gives:

      $$\begin{align*} \Omega_1M^2 &= R_1^2+MT_1^2 \\ \Omega_1M^2 &= R_1^2+MF_1^2 \end{align*}$$

      So $MT_1^2=MF_1^2$, and **$MF_1=MT_1$**. The same reasoning with the second sphere gives **$MF_2=MT_2$**.

   d. With the coordinate system in question 4) b), the $z$-coordinate of $M$ is $z=4+\dfrac{3X}{5}$. Since $\dfrac{X^2}{25}\leqslant1$, we have $-5\leqslant X\leqslant5$. **So $1\leqslant z\leqslant7$.**

      By question a), the $z$-coordinates of $T_1$ and $T_2$ are $\dfrac{s_1}{2}\approx0.46$ and $\dfrac{s_2}{2}\approx7.54$. The three points are on the same generator line, and the $z$-coordinate of $M$ is between those of $T_1$ and $T_2$: **$M$ is on the segment $[T_1T_2]$**.

      So $MF_1+MF_2=MT_1+MT_2=T_1T_2$. Now $T_1$ and $T_2$ are on the same half-line from $O$, with $OT_1=\dfrac{s_1}{\sqrt{2}}$ and $OT_2=\dfrac{s_2}{\sqrt{2}}$. Thus:

      $$\begin{align*} T_1T_2 &= \dfrac{s_2-s_1}{\sqrt{2}} \\ &= \dfrac{7}{4\sqrt{2}-5}-\dfrac{7}{4\sqrt{2}+5} \\ &= \dfrac{7\times10}{(4\sqrt{2})^2-5^2} \\ &= \dfrac{70}{7}=10 \end{align*}$$

      **For any point $M$ of the ellipse, the sum $MF_1+MF_2$ of the distances to the two foci is the same: it is $10$.** This is also the length $2a$ of the ellipse, from $X=-5$ to $X=5$.

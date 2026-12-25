A torch lights up a wall: its beam has the shape of a cone. Depending on the angle of the torch, the edge of the patch of light changes shape. We are going to study these curves, called **conics**. The space has an orthonormal coordinate system with origin $O$, and the axis $(Oz)$ has direction vector $\vec{k}\begin{pmatrix}0\\0\\1\end{pmatrix}$.

**The cone.** Let $\mathcal{C}$ be the set made up of $O$ and the points $M$ such that the angle between the lines $(OM)$ and $(Oz)$ is $45^\circ$. It is a **cone** with vertex $O$ and axis $(Oz)$. It has two parts, its **nappes**: one above $O$ ($z>0$), the other below ($z<0$). A **generator line** is a line passing through $O$ and contained in $\mathcal{C}$.

**Three curves.** In a plane with an orthonormal coordinate system, let $(X\,;Y)$ be the coordinates of a point. Let $a$, $b$ and $p$ be strictly positive numbers.

- The curve with equation $\dfrac{X^2}{a^2}+\dfrac{Y^2}{b^2}=1$ is an **ellipse** (a circle if $a=b$).
- The curve with equation $Y^2=2pX$ is a **parabola**.
- The curve with equation $\dfrac{X^2}{a^2}-\dfrac{Y^2}{b^2}=1$ is a **hyperbola**; it has two branches.

**A coordinate system in a plane of space.** We choose a point $J$ of the plane and two vectors $\vec{e}$ and $\vec{e}\,'$ of this plane, orthogonal and of norm $1$. A point $M$ of the plane has coordinates $(X\,;Y)$ in this orthonormal coordinate system when $\overrightarrow{JM}=X\,\vec{e}+Y\,\vec{e}\,'$. Throughout the exercise, $\vec{e}\,'\begin{pmatrix}0\\1\\0\end{pmatrix}$.

1. **The cone.** Let $M(x\,;y\,;z)$ be a point in space.
   a. Suppose $M\neq O$. Prove that $M$ is on $\mathcal{C}$ if and only if $|z|=\dfrac{OM}{\sqrt{2}}$. Deduce that $\mathcal{C}$ has equation $x^2+y^2=z^2$.
   b. Let $M$ be a point of $\mathcal{C}$ different from $O$. Prove that the line $(OM)$ is a generator line.
   c. Let $h$ be a non-zero real number. What is the intersection of $\mathcal{C}$ and the plane with equation $z=h$?
2. **A plane parallel to the axis.** We cut $\mathcal{C}$ with the plane with equation $x=1$. In this plane we choose $J(1\,;0\,;0)$ and $\vec{e}=\vec{k}$.
   a. Prove that the section is a hyperbola. Check that its points have a $z$-coordinate such that $z\geqslant1$ or $z\leqslant-1$.
   b. Let $y$ be a positive real number. The point of the section with $y$-coordinate $y$ and a positive $z$-coordinate is at height $\sqrt{1+y^2}$. Find the limit of $\sqrt{1+y^2}-y$ as $y$ tends to $+\infty$. Interpret the result.
3. **A plane parallel to a generator line.** Let $P$ be the plane with equation $z=x+1$.
   a. Prove that the line passing through $O$ with direction vector $\vec{w}\begin{pmatrix}1\\0\\1\end{pmatrix}$ is a generator line, and that it is parallel to $P$ and not contained in it.
   b. Prove that a point of $P$ is on $\mathcal{C}$ if and only if $y^2=2x+1$.
   c. In $P$ we choose the point $J\left(-\dfrac{1}{2}\,;0\,;\dfrac{1}{2}\right)$ and $\vec{e}=\dfrac{1}{\sqrt{2}}\vec{w}$. Express $x$ and $y$ in terms of $X$ and $Y$. Deduce what type of curve the section is.
4. **A less steep plane.** Let $\Pi$ be the plane with equation $3x-4z+7=0$.
   a. Prove that a point of $\Pi$ is on $\mathcal{C}$ if and only if $7(x-3)^2+16y^2=112$.
   b. Check that in $\Pi$ we can choose the point $J(3\,;0\,;4)$ and the vector $\vec{e}$ with coordinates $\dfrac{4}{5}$, $0$ and $\dfrac{3}{5}$. Prove that the section is the ellipse with equation $\dfrac{X^2}{25}+\dfrac{Y^2}{7}=1$.
   c. The equation in question a) gives $\dfrac{(x-3)^2}{16}+\dfrac{y^2}{7}=1$. Why does it not give the true shape of the section?
5. **Depending on the gradient.** Let $m\geqslant0$ and let $P_m$ be the plane with equation $z=mx+1$. The number $m$ is the **gradient** of the plane.
   a. Prove that a point of $P_m$ is on $\mathcal{C}$ if and only if $(1-m^2)x^2-2mx+y^2=1$.
   b. Suppose $m\neq1$. In $P_m$ we choose the point $J$ with $y$-coordinate $0$ and $x$-coordinate $\dfrac{m}{1-m^2}$, and $\vec{e}=\dfrac{1}{\sqrt{1+m^2}}\begin{pmatrix}1\\0\\m\end{pmatrix}$. Prove that the section has equation:

      $$\dfrac{(1-m^2)^2}{1+m^2}X^2+(1-m^2)Y^2=1$$

   c. Give the type of the section depending on the value of $m$. Compare the gradient of the plane with that of the generator lines in the plane with equation $y=0$.
6. **The Dandelin spheres.** We use the plane $\Pi$ and the ellipse in question 4) again. In 1822, Dandelin placed in the cone two balls which touch both the cone and the plane $\Pi$. Their centres are $\Omega_1(0\,;0\,;s_1)$ and $\Omega_2(0\,;0\,;s_2)$, with $0<s_1<s_2$. They touch $\Pi$ at $F_1$ and at $F_2$. The figure shows the cross-section by the plane with equation $y=0$.

   ```figure
   fenetre: -7.6 ; 10.4 ; -0.9 ; 9.6
   taille: grande
   description: Cross-section by the plane y = 0: two half-lines from O form the cone, a slanted line is the trace of the plane. A small circle, above O and below the slanted line, touches it at F1; a large circle, of which only the lower part is drawn, lies above the slanted line and touches it at F2. Both circles touch the two half-lines.
   ---
   segment(point(0, 0, visible=faux), point(-7.4, 7.4, visible=faux), couleur="noir", epaisseur=2)
   segment(point(0, 0, visible=faux), point(9.4, 9.4, visible=faux), couleur="noir", epaisseur=2)
   cercle(point(0, 0.929, visible=faux), rayon=0.657, couleur="bleu", epaisseur=2)
   arc(point(-9.023, 9.4, visible=faux), point(0, 15.071, visible=faux), point(9.023, 9.4, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-3.1, -0.575, visible=faux), point(9.8, 9.1, visible=faux), couleur="orange", epaisseur=2)
   O = point(0, 0, couleur="noir", etiquette="aucune")
   texte(-0.601, -0.601, "O")
   F1 = point(-0.394, 1.454, couleur="noir", etiquette="aucune")
   texte(-0.882, 2.151, "F₁")
   F2 = point(6.394, 6.546, couleur="noir", etiquette="aucune")
   texte(5.907, 7.242, "F₂")
   texte(9.9, 8, "Π")
   ```

   **What "touch" means.** The sphere with centre $\Omega$ and radius $R$ is the set of points at distance $R$ from $\Omega$. Let $T$ be the orthogonal projection of $\Omega$ onto a line or a plane. Any other point $M$ of this line or plane satisfies $\Omega M^2=\Omega T^2+TM^2$, so $\Omega M>\Omega T$. So, if $\Omega T=R$, the point $T$ is the only point in common with the sphere: the sphere **touches** the line or the plane at $T$. A ball touches the cone when it touches all its generator lines.

   a. Let $\Omega(0\,;0\,;s)$, with $s>0$, and let $T$ be its orthogonal projection onto a generator line. Prove that $T$ has $z$-coordinate $\dfrac{s}{2}$ and that $\Omega T=\dfrac{s}{\sqrt{2}}$.
   b. Prove that the distance from $\Omega$ to the plane $\Pi$ is $\dfrac{|4s-7|}{5}$. Deduce that $s_1=\dfrac{7\sqrt{2}}{4\sqrt{2}+5}$ and $s_2=\dfrac{7\sqrt{2}}{4\sqrt{2}-5}$.
   c. Let $M$ be a point of the ellipse. The generator line $(OM)$ touches the two spheres at $T_1$ and at $T_2$. By calculating $\Omega_1M^2$ in two ways, prove that $MF_1=MT_1$. In the same way, we obtain $MF_2=MT_2$.
   d. Prove that the $z$-coordinate of $M$ is between $1$ and $7$, then that $M$ is on the segment $[T_1T_2]$. Deduce that $MF_1+MF_2=10$. The points $F_1$ and $F_2$ are the **foci** of the ellipse. State the property we have proved.

A torch lights up a wall: its beam has the shape of a cone. Depending on the angle of the torch, the edge of the patch of light changes shape. We are going to study these curves, called **conics**. The space has an orthonormal coordinate system with origin $O$, and the axis $(Oz)$ has direction vector $\vec{k}\begin{pmatrix}0\\0\\1\end{pmatrix}$.

**The cone.** Let $\mathcal{C}$ be the set made up of $O$ and the points $M$ such that the angle between the lines $(OM)$ and $(Oz)$ is $45^\circ$. It is a **cone** with vertex $O$ and axis $(Oz)$. It has two parts, its **nappes**: one above $O$ ($z>0$), the other below ($z<0$). A **generator line** is a line passing through $O$ and contained in $\mathcal{C}$.

**Three curves.** In a plane with an orthonormal coordinate system, let $(X\,;Y)$ be the coordinates of a point. Let $a$, $b$ and $p$ be strictly positive numbers.

- The curve with equation $\dfrac{X^2}{a^2}+\dfrac{Y^2}{b^2}=1$ is an **ellipse** (a circle if $a=b$).
- The curve with equation $Y^2=2pX$ is a **parabola**.
- The curve with equation $\dfrac{X^2}{a^2}-\dfrac{Y^2}{b^2}=1$ is a **hyperbola**; it has two branches.

**A coordinate system in a plane of space.** We choose a point $J$ of the plane and two vectors $\vec{e}$ and $\vec{e}\,'$ of this plane, orthogonal and of norm $1$. A point $M$ of the plane has coordinates $(X\,;Y)$ in this orthonormal coordinate system when $\overrightarrow{JM}=X\,\vec{e}+Y\,\vec{e}\,'$. Throughout the exercise, $\vec{e}\,'\begin{pmatrix}0\\1\\0\end{pmatrix}$.

1. **A plane parallel to the axis.** Prove that $\mathcal{C}$ has equation $x^2+y^2=z^2$. Deduce that the section of $\mathcal{C}$ by the plane with equation $x=1$ is a hyperbola. You may choose $\vec{e}=\vec{k}$. Let $y$ be a positive real number. Study the limit of $\sqrt{1+y^2}-y$ as $y$ tends to $+\infty$, then interpret the result.
2. **A plane parallel to a generator line.** Prove that the line passing through $O$ with direction vector $\vec{w}\begin{pmatrix}1\\0\\1\end{pmatrix}$ is a generator line, which is parallel to the plane $P$ with equation $z=x+1$ and not contained in it. Find what type of curve the section of $\mathcal{C}$ by $P$ is. You may choose $J\left(-\dfrac{1}{2}\,;0\,;\dfrac{1}{2}\right)$.
3. **A less steep plane.** Let $\Pi$ be the plane with equation $3x-4z+7=0$. By choosing $J(3\,;0\,;4)$, prove that the section of $\mathcal{C}$ by $\Pi$ is the ellipse with equation $\dfrac{X^2}{25}+\dfrac{Y^2}{7}=1$.
4. **The Dandelin spheres.** In 1822, Dandelin placed in the cone two balls which touch both the cone and the plane $\Pi$. Their centres are $\Omega_1(0\,;0\,;s_1)$ and $\Omega_2(0\,;0\,;s_2)$, with $0<s_1<s_2$. They touch $\Pi$ at $F_1$ and at $F_2$. The figure shows the cross-section by the plane with equation $y=0$.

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

   a. Prove that $s_1$ and $s_2$ are the strictly positive solutions of the equation $\dfrac{s}{\sqrt{2}}=\dfrac{|4s-7|}{5}$, then calculate them.
   b. Let $M$ be a point of the ellipse. The generator line $(OM)$ touches the two spheres at $T_1$ and at $T_2$. Prove that $MF_1=MT_1$ and $MF_2=MT_2$, then that $M$ is on the segment $[T_1T_2]$. You may compare the $z$-coordinates of $M$, $T_1$ and $T_2$. Deduce that the sum $MF_1+MF_2$ is the same for all the points of the ellipse, and calculate it. The points $F_1$ and $F_2$ are the **foci** of the ellipse.

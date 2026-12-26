A ball placed on a table touches the table at only one point. How can we find the equation of a plane which touches a sphere in this way? And how far can we see the Earth from space? The space has an orthonormal coordinate system.

**The sphere.** Let $\Omega$ be a point and $R$ a strictly positive number. The **sphere** with centre $\Omega$ and radius $R$ is the set of points $M$ such that $\Omega M=R$. A distance is not negative, so this equality is equivalent to $\Omega M^2=R^2$. So, if $\Omega$ has coordinates $(a\,;b\,;c)$, the point $M(x\,;y\,;z)$ is on the sphere if and only if:

$$(x-a)^2+(y-b)^2+(z-c)^2=R^2$$

**The tangent plane.** A plane is **tangent** to a sphere when it has exactly one point in common with it.

In questions 1) to 5), $S$ is the sphere with centre $\Omega(1\,;2\,;2)$ and radius $3$.

1. **An equation.**
   a. Prove that $S$ has equation $x^2+y^2+z^2-2x-4y-4z=0$.
   b. Check that the origin $O$ and the point $A(3\,;3\,;4)$ are on $S$.
2. **A sphere and a plane.** In this question, $\Omega$ is any point and $R$ any radius. Let $P$ be a plane, $H$ the orthogonal projection of $\Omega$ onto $P$ and $h=\Omega H$.
   a. Let $M$ be a point of $P$. Prove that $\Omega M^2=h^2+HM^2$.
   b. Describe the points common to the sphere and the plane $P$ when $h>R$, when $h<R$, then when $h=R$.
   c. Let $A$ be a point of the sphere. Prove that only one plane is tangent to the sphere at $A$: the plane passing through $A$ with normal vector $\overrightarrow{\Omega A}$.
3. **The tangent plane at a given point.**
   a. Find a Cartesian equation of the tangent plane to $S$ at $A(3\,;3\,;4)$.
   b. Let $N(x_0\,;y_0\,;z_0)$ be a point of the sphere with centre $O$ and radius $R$. Prove that the tangent plane to this sphere at $N$ has equation $x_0x+y_0y+z_0z=R^2$.
4. **Parallel tangent planes.** We are looking for the planes tangent to $S$ and parallel to the plane $Q$ with equation $x+2y-2z=0$.
   a. Let $K$ be the point of contact of such a plane. Explain why $\overrightarrow{\Omega K}$ is collinear with the vector $\vec{n}\begin{pmatrix}1\\2\\-2\end{pmatrix}$. Deduce the two possible points of contact.
   b. Find a Cartesian equation of each of the two planes.
5. **Seen from outside.** A line is **tangent** to the sphere $S$ at a point $B$ of $S$ when it passes through $B$ and is perpendicular to the line $(\Omega B)$. We are given $T(1\,;2\,;7)$. Let $B$ be a point of $S$ such that the line $(TB)$ is tangent to $S$ at $B$. The figure shows the cross-section of $S$ by a plane containing $\Omega$ and $T$.

   ```figure
   fenetre: -1.85 ; 3.75 ; -1.95 ; 1.95
   taille: moyenne
   description: Cross-section of a sphere with centre Ω by a plane containing Ω and an outside point T: a circle. Two lines passing through T touch the circle at B and at C; they are perpendicular to the radii drawn to these points.
   ---
   cercle(point(0, 0, visible=faux), rayon=1.5, couleur="bleu", epaisseur=2)
   segment(point(0, 0, visible=faux), point(3.2, 0, visible=faux), couleur="gris", trait="tirets")
   segment(point(0, 0, visible=faux), point(0.703, 1.325, visible=faux), couleur="noir", epaisseur=2)
   segment(point(3.2, 0, visible=faux), point(0.173, 1.606, visible=faux), couleur="orange", epaisseur=2)
   segment(point(0.623, 1.175, visible=faux), point(0.774, 1.095, visible=faux), couleur="noir")
   segment(point(0.774, 1.095, visible=faux), point(0.853, 1.245, visible=faux), couleur="noir")
   segment(point(0, 0, visible=faux), point(0.703, -1.325, visible=faux), couleur="noir", epaisseur=2)
   segment(point(3.2, 0, visible=faux), point(0.173, -1.606, visible=faux), couleur="orange", epaisseur=2)
   segment(point(0.623, -1.175, visible=faux), point(0.774, -1.095, visible=faux), couleur="noir")
   segment(point(0.774, -1.095, visible=faux), point(0.853, -1.245, visible=faux), couleur="noir")
   Oc = point(0, 0, couleur="noir", etiquette="aucune")
   texte(-0.272, 0.127, "Ω")
   T = point(3.2, 0, couleur="noir", etiquette="aucune")
   texte(3.393, 0.23, "T")
   B = point(0.703, 1.325, couleur="noir", etiquette="aucune")
   texte(0.853, 1.585, "B")
   C = point(0.703, -1.325, couleur="noir", etiquette="aucune")
   texte(0.853, -1.585, "C")
   ```

   a. Calculate $\Omega T$, then $TB$.
   b. Prove that $\overrightarrow{\Omega B}\cdot\overrightarrow{\Omega T}=9$. Deduce the $z$-coordinate of $B$.
   c. Prove that the set of points of contact of the lines tangent to $S$ passing through $T$ is a circle. Give its centre and its radius.
6. **The astronauts' horizon.** The International Space Station orbits the Earth at an altitude of about $400$ km. We treat the Earth as a ball of radius $6371$ km. Now let $\Omega$ be the centre of the Earth, $T$ the position of the station and $B$ a point on the horizon: the line $(TB)$ is tangent to the surface of the Earth at $B$.
   a. Calculate the distance $TB$, to the nearest kilometre.
   b. Calculate the angle $B\Omega T$, to the nearest tenth of a degree. Deduce, on the surface of the Earth, the length of the arc of a circle which goes from the point directly below the station to the point $B$, to the nearest kilometre.

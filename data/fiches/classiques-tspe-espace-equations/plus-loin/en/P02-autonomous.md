A ball placed on a table touches the table at only one point. How can we find the equation of a plane which touches a sphere in this way? And how far can we see the Earth from space? The space has an orthonormal coordinate system.

**The sphere.** Let $\Omega$ be a point and $R$ a strictly positive number. The **sphere** with centre $\Omega$ and radius $R$ is the set of points $M$ such that $\Omega M=R$. A distance is not negative, so this equality is equivalent to $\Omega M^2=R^2$. So, if $\Omega$ has coordinates $(a\,;b\,;c)$, the point $M(x\,;y\,;z)$ is on the sphere if and only if:

$$(x-a)^2+(y-b)^2+(z-c)^2=R^2$$

**The tangent plane.** A plane is **tangent** to a sphere when it has exactly one point in common with it.

1. **A sphere and a plane.** Let $P$ be a plane, $H$ the orthogonal projection of $\Omega$ onto $P$ and $h=\Omega H$. By calculating $\Omega M^2$ for a point $M$ of $P$, describe the points common to the sphere and the plane $P$ according to the values of $h$ and $R$. Let $A$ be a point of the sphere. Deduce that only one plane is tangent to the sphere at $A$: the plane passing through $A$ with normal vector $\overrightarrow{\Omega A}$.
2. **A tangent plane.** Let $S$ be the sphere with equation $x^2+y^2+z^2-2x-4y-4z=0$. Find its centre and its radius. Check that $A(3\,;3\,;4)$ is on $S$, then find a Cartesian equation of the tangent plane to $S$ at $A$.
3. **Parallel tangent planes.** Find all the planes tangent to the sphere $S$ in question 2) and parallel to the plane with equation $x+2y-2z=0$. Give the points of contact.
4. **The astronauts' horizon.** A line is **tangent** to a sphere with centre $\Omega$ at a point $B$ of this sphere when it passes through $B$ and is perpendicular to the line $(\Omega B)$. The figure shows the cross-section of a sphere with centre $\Omega$ by a plane containing $\Omega$ and an outside point $T$: two lines passing through $T$ are tangent to the sphere, at $B$ and at $C$.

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

   The International Space Station orbits the Earth at an altitude of about $400$ km. We treat the Earth as a ball of radius $6371$ km. Here, $\Omega$ is the centre of the Earth, $T$ the position of the station and $B$ a point on the horizon. Calculate the distance $TB$ between the station and the horizon. Also calculate, on the surface of the Earth, the length of the arc of a circle which goes from the point directly below the station to the point $B$. Round to the nearest kilometre.

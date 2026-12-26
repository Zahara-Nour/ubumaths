Three towns want to be linked by straight roads that all start from the same junction. Where should this junction be placed to build as little road as possible? In the 17th century, Pierre de Fermat put this problem to Evangelista Torricelli: find the point for which the sum of the distances to the three vertices of a triangle is as small as possible.

Source: V. Viviani, De maximis et minimis, 1659, which publishes Torricelli's solution.

**A new tool.** A **unit vector** is a vector of magnitude ~1~. If $\vec{d}$ is a non-zero vector, we obtain the unit vector $\vec{e}$ with the same direction by dividing $\vec{d}$ by its magnitude: $\vec{e}=\dfrac{1}{\|\vec{d}\|}\,\vec{d}$. A unit vector gives a lower bound for a length: for every vector $\vec{d}$ and every unit vector $\vec{e}$,

$$\vec{d}\cdot\vec{e}\leq\|\vec{d}\|$$

1. The tools.
   a. Practice: work out the coordinates of the unit vector $\vec{e}$ with the same direction as the vector with coordinates $(3\,;4)$. Check the inequality for this vector $\vec{e}$ and the vector $\vec{d}(2\,;1)$.
   b. Prove the inequality in the general case, using the cosine formula. Do not forget the case where $\vec{d}$ is the zero vector.
   c. Let $\vec{u}$, $\vec{v}$ and $\vec{w}$ be three unit vectors such that any two of them make an angle of $120^\circ$. Work out $\vec{u}\cdot\vec{v}$, then $\|\vec{u}+\vec{v}+\vec{w}\|^2$. What is $\vec{u}+\vec{v}+\vec{w}$?
2. The Fermat point. We assume that, if the three angles of a triangle $ABC$ are less than $120^\circ$, there is a point $F$ inside the triangle such that the angles $\widehat{AFB}$, $\widehat{BFC}$ and $\widehat{CFA}$ are equal to $120^\circ$.

   ```figure
   fenetre: -4.2 ; 4.9 ; -3.2 ; 3.4
   taille: moyenne
   description: A triangle ABC and a point F inside it, joined to the three vertices. The three angles at F are marked and measure 120°.
   ---
   F = point(0, 0, visible=faux)
   A = point(0, 2.6, couleur="noir", etiquette="haut")
   B = point(-3.118, -1.8, couleur="noir", etiquette="bas-gauche")
   C = point(3.811, -2.2, couleur="noir", etiquette="bas-droite")
   segment(A, B, couleur="noir")
   segment(B, C, couleur="noir")
   segment(C, A, couleur="noir")
   segment(F, A, couleur="bleu")
   segment(F, B, couleur="bleu")
   segment(F, C, couleur="bleu")
   angle(A, F, B, arcRadiusPx=12)
   angle(B, F, C, arcRadiusPx=12)
   angle(C, F, A, arcRadiusPx=12)
   texte(0.32, 0.55, "F", couleur="noir")
   texte(-1, 0.25, "120°", couleur="noir")
   texte(0, -0.75, "120°", couleur="noir")
   texte(1.1, 0.1, "120°", couleur="noir")
   ```

   Let $\vec{u}$, $\vec{v}$ and $\vec{w}$ be the unit vectors with the same directions as $\overrightarrow{FA}$, $\overrightarrow{FB}$ and $\overrightarrow{FC}$. Let $M$ be any point in the plane.
   a. Prove that $\overrightarrow{FA}\cdot\vec{u}=FA$.
   b. By writing $\overrightarrow{MA}=\overrightarrow{MF}+\overrightarrow{FA}$, prove that $MA\geq\overrightarrow{MF}\cdot\vec{u}+FA$.
   c. Write down the similar inequalities for $MB$ and $MC$, then prove that $MA+MB+MC\geq FA+FB+FC$. Conclude.
3. An example. In an orthonormal coordinate system with unit ~1~ km, the three towns are $A(0\,;4)$, $B(-3\,;0)$ and $C(3\,;0)$. Consider the point $F(0\,;\sqrt{3})$.
   a. Work out $\overrightarrow{FB}\cdot\overrightarrow{FC}$, $FB$ and $FC$. Deduce that $\widehat{BFC}=120^\circ$.
   b. Prove that $\widehat{AFB}=120^\circ$. We assume, by symmetry, that $\widehat{CFA}=120^\circ$.
   c. Work out $FA+FB+FC$: the exact value, then an approximate value to two decimal places.
   d. Compare with the length of the network if the junction is in town $A$, then if it is at the centroid $G\left(0\,;\dfrac{4}{3}\right)$ of the triangle.
4. When one angle is too large. Let $ABC$ be a triangle whose angle $\widehat{BAC}$ is at least $120^\circ$. Let $\vec{p}$ and $\vec{q}$ be the unit vectors with the same directions as $\overrightarrow{AB}$ and $\overrightarrow{AC}$. Let $M$ be any point in the plane.
   a. Prove that $\|\vec{p}+\vec{q}\|^2=2+2\cos\widehat{BAC}$. Deduce that $\|\vec{p}+\vec{q}\|\leq1$.
   b. By writing $\overrightarrow{MB}=\overrightarrow{MA}+\overrightarrow{AB}$, prove that $MB\geq\overrightarrow{MA}\cdot\vec{p}+AB$. Write down the similar inequality for $MC$.
   c. A cosine is always greater than or equal to ~-1~. Deduce that $\overrightarrow{MA}\cdot(\vec{p}+\vec{q})\geq-MA\times\|\vec{p}+\vec{q}\|$, then that $\overrightarrow{MA}\cdot(\vec{p}+\vec{q})\geq-MA$.
   d. Prove that $MA+MB+MC\geq AB+AC$. Where should the junction be placed?
   e. Town $A$ of question 3) is replaced by a town $D(0\,;1)$. Work out $\cos\widehat{BDC}$ and check that the angle $\widehat{BDC}$ is greater than $120^\circ$. What is the length of the shortest network, to two decimal places?

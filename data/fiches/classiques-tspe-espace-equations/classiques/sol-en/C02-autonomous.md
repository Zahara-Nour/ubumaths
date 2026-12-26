We follow each ray with parametric equations, as far as the plane on which the shadow falls.

1. The line through ~M~ with direction vector $\vec{u}$ has parametric equations:

   $$\begin{cases} x=a+t \\ y=b+2t \\ z=c-2t \end{cases}\ (t\in\mathbb{R})$$

   It meets the ground when $c-2t=0$, that is, $t=\dfrac{c}{2}$. So **$M'\left(a+\dfrac{c}{2}\,;b+c\,;0\right)$**.

   For ~A~, ~B~, ~C~ and ~D~, ~c=0~: **these points are their own shadows**. For $E(0\,;0\,;2)$, $F(2\,;0\,;2)$, $G(2\,;2\,;2)$ and $H(0\,;2\,;2)$, we obtain **$E'(1\,;2\,;0)$, $F'(3\,;2\,;0)$, $G'(3\,;4\,;0)$ and $H'(1\,;4\,;0)$**.

2. Each grid square has side ~1~ m. The line ~y=3~ is used in question 3).

   ```figure
   fenetre: -0.8 ; 4.6 ; -0.7 ; 4.7
   grille: 1
   taille: moyenne
   description: The shadow of the cube seen from above, on a grid: the hexagon ABF'G'H'D, in blue. The square ABCD, under the cube, is dashed. The line y = 3 is in orange.
   ---
   polygone(point(0, 0, visible=faux), point(2, 0, visible=faux), point(3, 2, visible=faux), point(3, 4, visible=faux), point(1, 4, visible=faux), point(0, 2, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
   A = point(0, 0, etiquette="bas-gauche")
   B = point(2, 0, etiquette="bas-droite")
   C = point(2, 2, etiquette="haut-gauche")
   D = point(0, 2, etiquette="gauche")
   E' = point(1, 2, etiquette="haut")
   F' = point(3, 2, etiquette="droite")
   G' = point(3, 4, etiquette="haut-droite")
   H' = point(1, 4, etiquette="haut-gauche")
   segment(B, C, couleur="noir", trait="tirets")
   segment(C, D, couleur="noir", trait="tirets")
   segment(point(-0.8, 3, visible=faux), point(4.6, 3, visible=faux), couleur="orange", epaisseur=2)
   texte(4.6, 3.12, "y = 3", ancre="bas-droite")
   ```

   The hexagon fits inside a rectangle with sides ~3~ and ~4~. Two corners are missing: two right-angled triangles whose perpendicular sides are ~1~ and ~2~. So the area is:

   $$3\times4-2\times\dfrac{1\times2}{2}=10$$

   **The shadow has area ~10~ m².**

3. **The vertices.** The point with parameter ~t~ of the ray through $M(a\,;b\,;c)$ is on the wall when $b+2t=3$.

   - For ~G~ and ~H~, $2+2t=3$ gives $t=\dfrac{1}{2}$. These rays hit the wall at $G_1\left(\dfrac{5}{2}\,;3\,;1\right)$ and $H_1\left(\dfrac{1}{2}\,;3\,;1\right)$.
   - The ray through ~F~ hits the ground at $F'(3\,;2\,;0)$, before the wall. Between ~F~ and ~G~, a point $I(2\,;b\,;2)$ has its shadow exactly at the foot of the wall when $b+2=3$, so ~b=1~: it is the midpoint of $[FG]$, with shadow $I'(3\,;3\,;0)$.
   - The point ~D~ is on the ground, before the wall. Between ~D~ and ~H~, a point $J(0\,;2\,;c)$ has its shadow at the foot of the wall when $2+c=3$, so ~c=1~: it is the midpoint of $[DH]$, with shadow $J'\left(\dfrac{1}{2}\,;3\,;0\right)$.

   **The vertices are $I'(3\,;3\,;0)$, $G_1\left(\dfrac{5}{2}\,;3\,;1\right)$, $H_1\left(\dfrac{1}{2}\,;3\,;1\right)$ and $J'\left(\dfrac{1}{2}\,;3\,;0\right)$.**

   **The area on the wall.** The vectors $\overrightarrow{J'I'}\begin{pmatrix}2.5\\0\\0\end{pmatrix}$ and $\overrightarrow{H_1G_1}\begin{pmatrix}2\\0\\0\end{pmatrix}$ are collinear, and $\overrightarrow{J'H_1}\begin{pmatrix}0\\0\\1\end{pmatrix}$ is orthogonal to them. **It is a right-angled trapezium**, with area:

   $$\dfrac{(2.5+2)\times1}{2}=2.25$$

   **There are ~2.25~ m² of shadow on the wall.**

   **The area on the ground.** Without the wall, the part of the hexagon beyond the line ~y=3~ is the trapezium $J'I'G'H'$, with parallel sides ~2.5~ and ~2~ and height ~1~, also with area ~2.25~ m². So $10-2.25$ remains: **~7.75~ m² of shadow on the ground**, including the part under the cube.

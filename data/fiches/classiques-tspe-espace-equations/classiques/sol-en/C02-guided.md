We follow each ray with parametric equations, as far as the plane on which the shadow falls.

1.
   a. The line has parametric equations:

      $$\begin{cases} x=a+t \\ y=b+2t \\ z=c-2t \end{cases}\ (t\in\mathbb{R})$$

      It meets the ground when $c-2t=0$, that is, $t=\dfrac{c}{2}$. Substituting, we obtain **$M'\left(a+\dfrac{c}{2}\,;b+c\,;0\right)$**.
   b. We have $E(0\,;0\,;2)$, $F(2\,;0\,;2)$, $G(2\,;2\,;2)$ and $H(0\,;2\,;2)$. For these points, ~c=2~: we add ~1~ to ~a~ and ~2~ to ~b~. So **$E'(1\,;2\,;0)$, $F'(3\,;2\,;0)$, $G'(3\,;4\,;0)$ and $H'(1\,;4\,;0)$**.

      For a point on the ground, ~c=0~: **~A~, ~B~, ~C~ and ~D~ are their own shadows**.

2.
   a. $AE'=\sqrt{1^2+2^2}$: **the shadow is $\sqrt{5}$ m long, about ~2.24~ m**.

      The triangle $AEE'$ is right-angled at ~A~. Let $\alpha$ be the angle at $E'$: it is the angle between the ray and the ground. We have $\tan\alpha=\dfrac{AE}{AE'}=\dfrac{2}{\sqrt{5}}$, so **$\alpha\approx41.8°$**.
   b. We place the foot of the pole at ~A~: its top is $(0\,;0\,;h)$. The shadow of the top is the point $\left(\dfrac{h}{2}\,;h\,;0\right)$. So the length of the shadow is:

      $$\begin{align*} \sqrt{\dfrac{h^2}{4}+h^2} &= \sqrt{\dfrac{5h^2}{4}} \\ &= \dfrac{h\sqrt{5}}{2} \end{align*}$$

      **The shadow has length $\dfrac{h\sqrt{5}}{2}$.** For ~h=2~, we find $\sqrt{5}$ again. Elsewhere on the ground, the length is the same: all the coordinates are shifted in the same way.

3.
   a. If $M(a\,;b\,;c)$, then $N(a+p\,;b+q\,;c+r)$. By question 1) a), the coordinates of $\overrightarrow{M'N'}$ are:

      $$\begin{align*} \left(a+p+\dfrac{c+r}{2}\right)-\left(a+\dfrac{c}{2}\right) &= p+\dfrac{r}{2} \\ (b+q+c+r)-(b+c) &= q+r \\ 0-0 &= 0 \end{align*}$$

      **This is the required result.** The vector $\overrightarrow{M'N'}$ depends only on $\overrightarrow{MN}$. Now two parallel segments of the same length are represented by the same vector, if we choose the order of the endpoints well. **So their shadows are parallel and have the same length** (or are reduced to points, if the segments are parallel to the rays).
   b. The face ~EFGH~ is parallel to the ground: for two of its points, ~r=0~, so $\overrightarrow{M'N'}=\overrightarrow{MN}$. Hence $\overrightarrow{E'F'}=\overrightarrow{EF}$, $\overrightarrow{F'G'}=\overrightarrow{FG}$ and $\overrightarrow{E'H'}=\overrightarrow{EH}$. All lengths and all angles are kept: **the shadow is a square with side ~2~, congruent to ~EFGH~**.

4.
   a. Each grid square has side ~1~ m. The line ~y=3~ is used in question 5).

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

      The vectors $\overrightarrow{AB}$ and $\overrightarrow{H'G'}$ are equal, with coordinates $(2\,;0\,;0)$. In the same way, $\overrightarrow{BF'}=\overrightarrow{DH'}$, with coordinates $(1\,;2\,;0)$, and $\overrightarrow{F'G'}=\overrightarrow{AD}$, with coordinates $(0\,;2\,;0)$. **The opposite sides of the hexagon are parallel and have the same length.**
   b. The hexagon fits inside a rectangle with sides ~3~ and ~4~. Two corners are missing: two right-angled triangles whose perpendicular sides are ~1~ and ~2~. So the area is:

      $$3\times4-2\times\dfrac{1\times2}{2}=10$$

      **The shadow has area ~10~ m².** The square ~ABCD~, under the cube, has area ~4~ m²: **there are ~6~ m² of shadow outside the cube**.

5.
   a. A ray hits the wall when its second coordinate is ~3~.

      - Ray through ~G~: $2+2t=3$ gives $t=\dfrac{1}{2}$, hence **$G_1\left(\dfrac{5}{2}\,;3\,;1\right)$**.
      - Ray through ~H~: $2+2t=3$ gives $t=\dfrac{1}{2}$, hence **$H_1\left(\dfrac{1}{2}\,;3\,;1\right)$**.
      - Ray through $F(2\,;0\,;2)$: it hits the ground for ~t=1~, at the point $F'(3\,;2\,;0)$. It would only reach the plane of the wall for $t=\dfrac{3}{2}$. **It hits the ground first.**
   b. We have $I(2\,;1\,;2)$ and $J(0\,;2\,;1)$. The formula of question 1) a) gives **$I'(3\,;3\,;0)$ and $J'\left(\dfrac{1}{2}\,;3\,;0\right)$**. These two points have coordinates ~y=3~ and ~z=0~: **they are both on the ground and on the wall**.
   c. $\overrightarrow{J'I'}\begin{pmatrix}2.5\\0\\0\end{pmatrix}$ and $\overrightarrow{H_1G_1}\begin{pmatrix}2\\0\\0\end{pmatrix}$ are collinear, and $\overrightarrow{J'H_1}\begin{pmatrix}0\\0\\1\end{pmatrix}$ is orthogonal to them. **It is a right-angled trapezium**, with parallel sides ~2.5~ and ~2~ and height ~1~. Its area is $\dfrac{(2.5+2)\times1}{2}$: **~2.25~ m² on the wall**.

      Without the wall, the part of the hexagon beyond the line ~y=3~ is the trapezium $J'I'G'H'$, with parallel sides ~2.5~ and ~2~ and height ~1~, also with area ~2.25~ m². So the area left on the ground is $10-2.25$: **~7.75~ m²**.

6.
   a. The coefficients of the equation of ~R~ give the normal vector $\begin{pmatrix}1\\1\\-1\end{pmatrix}$: **$\vec{v}$ is normal to ~R~**. Moreover, $\overrightarrow{EC}\begin{pmatrix}2\\2\\-2\end{pmatrix}$, so $\overrightarrow{EC}=2\vec{v}$: **$\vec{v}$ is a direction vector of $(EC)$**.

      The point $(a+t\,;b+t\,;c-t)$ of the line through ~M~ is in ~R~ if and only if:

      $$\begin{align*} (a+t)+(b+t)-(c-t) &= 0 \\ 3t &= c-a-b \end{align*}$$

      **We obtain $t=\dfrac{c-a-b}{3}$.** The image of ~M~ is its orthogonal projection onto ~R~.
   b. For $E(0\,;0\,;2)$, $t=\dfrac{2}{3}$. For $C(2\,;2\,;0)$, $t=-\dfrac{4}{3}$. **The two images are the same: $K\left(\dfrac{2}{3}\,;\dfrac{2}{3}\,;\dfrac{4}{3}\right)$.** This is to be expected, because $\vec{v}$ is a direction vector of $(EC)$.

      For ~B~, ~D~ and ~G~, $t=-\dfrac{2}{3}$. So:

      $$\begin{align*} &B_2\left(\dfrac{4}{3}\,;-\dfrac{2}{3}\,;\dfrac{2}{3}\right) \\ &D_2\left(-\dfrac{2}{3}\,;\dfrac{4}{3}\,;\dfrac{2}{3}\right) \\ &G_2\left(\dfrac{4}{3}\,;\dfrac{4}{3}\,;\dfrac{8}{3}\right) \end{align*}$$

      For ~A~, ~F~ and ~H~, ~t=0~: these points are in ~R~. **They are their own images.**
   c. We calculate the vectors from ~K~ to the vertices:

      $$\overrightarrow{KA}\begin{pmatrix}-\frac{2}{3}\\-\frac{2}{3}\\-\frac{4}{3}\end{pmatrix},\ \overrightarrow{KB_2}\begin{pmatrix}\frac{2}{3}\\-\frac{4}{3}\\-\frac{2}{3}\end{pmatrix},\ \overrightarrow{KF}\begin{pmatrix}\frac{4}{3}\\-\frac{2}{3}\\ \frac{2}{3}\end{pmatrix}$$

      The other three are their opposites: $\overrightarrow{KG_2}=-\overrightarrow{KA}$, $\overrightarrow{KH}=-\overrightarrow{KB_2}$ and $\overrightarrow{KD_2}=-\overrightarrow{KF}$. The six vectors have the same squared norm:

      $$\dfrac{4}{9}+\dfrac{4}{9}+\dfrac{16}{9}=\dfrac{8}{3}$$

      The sides of the hexagon are given by these same vectors. For example, $\overrightarrow{AB_2}=\overrightarrow{KB_2}-\overrightarrow{KA}=\overrightarrow{KF}$. In the same way, $\overrightarrow{B_2F}=\overrightarrow{KG_2}$ and $\overrightarrow{FG_2}=\overrightarrow{KH}$. The other three sides are opposite to these.

      So the six radii and the six sides have the same length $\sqrt{\dfrac{8}{3}}=\dfrac{2\sqrt{6}}{3}$. The hexagon is made of six equilateral triangles with vertex ~K~, in the plane ~R~: **it is regular, with centre ~K~**.

      ```figure
      fenetre: -2.1 ; 2.1 ; -0.5 ; 3.8
      taille: petite
      description: The image of the cube on the plane R, seen from the front: a regular hexagon with centre K, cut into six equilateral triangles.
      ---
      polygone(point(0, 0, visible=faux), point(1.414, 0.816, visible=faux), point(1.414, 2.449, visible=faux), point(0, 3.266, visible=faux), point(-1.414, 2.449, visible=faux), point(-1.414, 0.816, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      segment(point(0, 1.633, visible=faux), point(0, 0, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 1.633, visible=faux), point(1.414, 0.816, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 1.633, visible=faux), point(1.414, 2.449, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 1.633, visible=faux), point(0, 3.266, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 1.633, visible=faux), point(-1.414, 2.449, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 1.633, visible=faux), point(-1.414, 0.816, visible=faux), couleur="gris", trait="tirets")
      point(0, 1.633, etiquette="aucune")
      point(0, 0, etiquette="aucune")
      texte(0, -0.278, "A")
      point(1.414, 0.816, etiquette="aucune")
      texte(1.655, 0.678, "B₂")
      point(1.414, 2.449, etiquette="aucune")
      texte(1.655, 2.588, "F")
      point(0, 3.266, etiquette="aucune")
      texte(0, 3.544, "G₂")
      point(-1.414, 2.449, etiquette="aucune")
      texte(-1.655, 2.588, "H")
      point(-1.414, 0.816, etiquette="aucune")
      texte(-1.655, 0.678, "D₂")
      texte(0.3, 1.633, "K")
      ```

      The area of an equilateral triangle with side ~s~ is $\dfrac{\sqrt{3}}{4}s^2$. So the area of the hexagon is:

      $$6\times\dfrac{\sqrt{3}}{4}\times\dfrac{8}{3}=4\sqrt{3}$$

      **The area of the shadow is $4\sqrt{3}$ m², about ~6.93~ m².**

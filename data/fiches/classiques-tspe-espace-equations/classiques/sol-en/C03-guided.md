The image of a point is the intersection of a line from the eye with the plane of the window.

1.
   a. The line $(OM)$ has direction vector $\overrightarrow{OM}$. It has parametric equations:

      $$\begin{cases} x_t=tx \\ y_t=ty \\ z_t=tz \end{cases}\ (t\in\mathbb{R})$$

      The point with parameter ~t~ is on the window if and only if ~ty=2~, that is, $t=\dfrac{2}{y}$ (since $y\neq0$). So $M'\left(\dfrac{2x}{y}\,;2\,;\dfrac{2z}{y}\right)$: **$X=\dfrac{2x}{y}$ and $Z=\dfrac{2z}{y}$**.
   b. If two points ~M~ and ~N~ have the same image $M'$, they are both on the line $(OM')$. Conversely, if ~M~ and ~N~ are collinear with ~O~, the lines $(OM)$ and $(ON)$ are the same line and meet the window at the same point. **Two points have the same image if and only if they are collinear with the eye.**

2.
   a. For the front face, ~y=4~, so $X=\dfrac{x}{2}$ and $Z=\dfrac{z}{2}$. For the back face, ~y=6~, so $X=\dfrac{x}{3}$ and $Z=\dfrac{z}{3}$.

      | Front face | Back face |
      | --- | --- |
      | $A'(0.5\,;-1.5)$ | $A_1'\left(\frac{1}{3}\,;-1\right)$ |
      | $B'(1.5\,;-1.5)$ | $B_1'(1\,;-1)$ |
      | $C'(1.5\,;-0.5)$ | $C_1'\left(1\,;-\frac{1}{3}\right)$ |
      | $D'(0.5\,;-0.5)$ | $D_1'\left(\frac{1}{3}\,;-\frac{1}{3}\right)$ |

      The sides of each image are horizontal or vertical, and have the same length. **They are two squares, with side ~1~ for the front face and $\dfrac{2}{3}$ for the back face.**
   b. A face is visible if its plane separates the eye from the cube.

      - The cube is beyond the plane ~y=4~, and the eye is in front of it: the front face is visible.
      - The cube is below the plane ~z=-1~, and the eye is above it: the top face is visible.
      - The cube is on the side ~x>1~, and the eye is on the side ~x<1~: the left-hand face $ADD_1A_1$ is visible.

      For the other three faces, the eye and the cube are on the same side of the plane: they are hidden. **We see the front face, the top face and the left-hand face. The hidden vertex is $B_1(3\,;6\,;-3)$**, which belongs to the three hidden faces.

      In the drawing, the hidden edges are dashed. The extended lines in orange are used in question 3).

      ```figure
      fenetre: -0.25 ; 1.75 ; -1.65 ; 0.15
      taille: grande
      description: The cube drawn on the window, in blue, with hidden edges dashed. In orange, the images of the edges perpendicular to the window extend to F.
      ---
      segment(point(0.333, -1, visible=faux), point(0, 0, visible=faux), couleur="orange", epaisseur=1)
      segment(point(1, -0.333, visible=faux), point(0, 0, visible=faux), couleur="orange", epaisseur=1)
      segment(point(0.333, -0.333, visible=faux), point(0, 0, visible=faux), couleur="orange", epaisseur=1)
      segment(point(1, -1, visible=faux), point(0, 0, visible=faux), couleur="orange", epaisseur=1, trait="tirets")
      segment(point(0.5, -1.5, visible=faux), point(1.5, -1.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.333, -1, visible=faux), point(1, -1, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.5, -1.5, visible=faux), point(1.5, -0.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1, -1, visible=faux), point(1, -0.333, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.5, -0.5, visible=faux), point(0.5, -0.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1, -0.333, visible=faux), point(0.333, -0.333, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.5, -0.5, visible=faux), point(0.5, -1.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.333, -0.333, visible=faux), point(0.333, -1, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.5, -1.5, visible=faux), point(0.333, -1, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1.5, -1.5, visible=faux), point(1, -1, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.5, -0.5, visible=faux), point(1, -0.333, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.5, -0.5, visible=faux), point(0.333, -0.333, visible=faux), couleur="bleu", epaisseur=2)
      point(0.5, -1.5, etiquette="aucune")
      texte(0.42, -1.57, "A'")
      point(1.5, -1.5, etiquette="aucune")
      texte(1.58, -1.57, "B'")
      point(1.5, -0.5, etiquette="aucune")
      texte(1.6, -0.5, "C'")
      point(0.5, -0.5, etiquette="aucune")
      texte(0.6, -0.44, "D'")
      point(0.333, -1, etiquette="aucune")
      texte(0.223, -1, "A₁'")
      point(1, -1, etiquette="aucune")
      texte(1.12, -0.93, "B₁'")
      point(1, -0.333, etiquette="aucune")
      texte(1.08, -0.253, "C₁'")
      point(0.333, -0.333, etiquette="aucune")
      texte(0.213, -0.353, "D₁'")
      F = point(0, 0, etiquette="haut-gauche")
      ```

3.
   a. The point with parameter ~t~ has coordinates $(x+ta\,;y+tb\,;z+tc)$. For ~t>0~, we divide the numerator and the denominator by ~t~:

      $$\begin{align*} \dfrac{2(x+ta)}{y+tb} &= \dfrac{2\left(\frac{x}{t}+a\right)}{\frac{y}{t}+b} \\ \dfrac{2(z+tc)}{y+tb} &= \dfrac{2\left(\frac{z}{t}+c\right)}{\frac{y}{t}+b} \end{align*}$$

      As ~t~ tends to $+\infty$, the quotients by ~t~ tend to ~0~. **The image tends to the point $\left(\dfrac{2a}{b}\,;\dfrac{2c}{b}\right)$.** It does not depend on ~M~: all the lines parallel to $\vec{w}$ have the same vanishing point.
   b. These edges have direction vector $\begin{pmatrix}0\\1\\0\end{pmatrix}$: **their vanishing point is $F(0\,;0)$**, straight in front of the eye. A horizontal line satisfies ~c=0~: its vanishing point is $\left(\dfrac{2a}{b}\,;0\right)$. **The vanishing points of horizontal lines are on the line with equation ~Z=0~**, at eye level: this is the horizon line.
   c. If ~b=0~, the line is parallel to the window. The image of the point with parameter ~t~ is:

      $$\left(\dfrac{2x}{y}+t\times\dfrac{2a}{y}\,;\dfrac{2z}{y}+t\times\dfrac{2c}{y}\right)$$

      This point moves along a line with direction vector $\begin{pmatrix}a\\c\end{pmatrix}$. **There is no vanishing point: lines that are parallel to each other and parallel to the window have parallel images.** This is the case for the edges of the front face.

4.
   a. $\overrightarrow{DC_1}\begin{pmatrix}2\\2\\0\end{pmatrix}$ and $\overrightarrow{CD_1}\begin{pmatrix}-2\\2\\0\end{pmatrix}$. With the formula of question 3) a), **$V_1(2\,;0)$ and $V_2(-2\,;0)$**.

      On the window, $\overrightarrow{D'C_1'}\begin{pmatrix}\frac{1}{2}\\ \frac{1}{6}\end{pmatrix}$ and $\overrightarrow{D'V_1}\begin{pmatrix}\frac{3}{2}\\ \frac{1}{2}\end{pmatrix}$. So $\overrightarrow{D'V_1}=3\,\overrightarrow{D'C_1'}$: **the points $D'$, $C_1'$ and $V_1$ are collinear**.

      ```figure
      fenetre: -2.3 ; 2.3 ; -1.6 ; 0.35
      taille: grande
      description: The same drawing, with the horizon line. The images of the diagonals of the top face, in orange, extend to V1 and V2, on the horizon line, on either side of F.
      ---
      segment(point(-2.25, 0, visible=faux), point(2.25, 0, visible=faux), couleur="gris", epaisseur=1)
      segment(point(0.5, -1.5, visible=faux), point(1.5, -1.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.333, -1, visible=faux), point(1, -1, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.5, -1.5, visible=faux), point(1.5, -0.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1, -1, visible=faux), point(1, -0.333, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.5, -0.5, visible=faux), point(0.5, -0.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1, -0.333, visible=faux), point(0.333, -0.333, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.5, -0.5, visible=faux), point(0.5, -1.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.333, -0.333, visible=faux), point(0.333, -1, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.5, -1.5, visible=faux), point(0.333, -1, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1.5, -1.5, visible=faux), point(1, -1, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.5, -0.5, visible=faux), point(1, -0.333, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.5, -0.5, visible=faux), point(0.333, -0.333, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.5, -0.5, visible=faux), point(2, 0, visible=faux), couleur="orange", epaisseur=2)
      segment(point(1.5, -0.5, visible=faux), point(-2, 0, visible=faux), couleur="orange", epaisseur=2)
      point(0, 0, etiquette="aucune")
      texte(0, 0.17, "F")
      point(2, 0, etiquette="aucune")
      texte(2, 0.17, "V₁")
      point(-2, 0, etiquette="aucune")
      texte(-2, 0.17, "V₂")
      point(0.5, -0.5, etiquette="aucune")
      texte(0.64, -0.65, "D'")
      point(1.5, -0.5, etiquette="aucune")
      texte(1.67, -0.5, "C'")
      texte(-1, 0.08, "horizon line", ancre="bas")
      ```
   b. We have $FV_1=2$. The distance from the eye to the window is also ~2~, because ~F~ is the point $(0\,;2\,;0)$ in space, the orthogonal projection of ~O~ onto ~P~. **The two distances are equal.**

      In front of the picture, we find ~F~ by extending the edges perpendicular to the picture. We find $V_1$ by extending the diagonal of a horizontal square with one side parallel to the picture, for example a floor tile. **You should place your eye straight in front of ~F~, at a distance from the picture equal to $FV_1$.** This is why $V_1$ and $V_2$ are called distance points.

5. The point ~S~ is the midpoint of the diagonals $[DC_1]$ and $[CD_1]$ of the top face. The points ~D~, ~S~ and $C_1$ are collinear, so they are in the same plane as ~O~. This plane meets the window in a line, which contains their images. Moreover, ~S~ is between ~D~ and $C_1$, so $S'$ is on the segment $[D'C_1']$. In the same way, $S'$ is on the segment $[C'D_1']$. **Since these two segments are not parallel, $S'$ is their intersection.**

   Now $S(2\,;5\,;-1)$, so **$S'(0.8\,;-0.4)$**. The midpoint of $[D'C_1']$ is:

   $$\left(\dfrac{0.5+1}{2}\,;\dfrac{-\frac{1}{2}-\frac{1}{3}}{2}\right)=\left(0.75\,;-\dfrac{5}{12}\right)$$

   **The image of the midpoint is not the midpoint of the image**: it is closer to $C_1'$, because the half that is further away looks smaller.

6. From $Z=\dfrac{2\times(-3)}{y}$, we get **$y=-\dfrac{6}{Z}$**, which is indeed positive. Then $X=\dfrac{2x}{y}$ gives $x=\dfrac{Xy}{2}$, that is, **$x=-\dfrac{3X}{Z}$**.

   For $(1\,;-1)$, we obtain ~y=6~ and ~x=3~: **it is the point $B_1(3\,;6\,;-3)$**.

   **Without knowing that the point is on the ground, we cannot find it**: all the points of the line $(OB_1)$ behind the window have the same image. So a photograph alone does not give the distance of an object.

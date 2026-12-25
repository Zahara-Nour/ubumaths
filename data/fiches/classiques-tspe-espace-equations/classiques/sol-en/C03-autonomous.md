The image of a point is the intersection of a line from the eye with the plane of the window.

1. The points of $(OM)$ have coordinates $(tx\,;ty\,;tz)$, where ~t~ is a real number. Such a point is on the window if and only if ~ty=2~, that is, $t=\dfrac{2}{y}$. So:

   $$X=\dfrac{2x}{y},\ Z=\dfrac{2z}{y}$$

   If ~M~ and ~N~ have the same image $M'$, they are both on the line $(OM')$. Conversely, if ~M~ and ~N~ are collinear with ~O~, the lines $(OM)$ and $(ON)$ are the same line and meet the window at the same point. **Two points have the same image if and only if they are collinear with the eye.**

2. For the front face, ~y=4~, so $X=\dfrac{x}{2}$ and $Z=\dfrac{z}{2}$. For the back face, ~y=6~, so $X=\dfrac{x}{3}$ and $Z=\dfrac{z}{3}$.

   | Front face | Back face |
   | --- | --- |
   | $A'(0.5\,;-1.5)$ | $A_1'\left(\frac{1}{3}\,;-1\right)$ |
   | $B'(1.5\,;-1.5)$ | $B_1'(1\,;-1)$ |
   | $C'(1.5\,;-0.5)$ | $C_1'\left(1\,;-\frac{1}{3}\right)$ |
   | $D'(0.5\,;-0.5)$ | $D_1'\left(\frac{1}{3}\,;-\frac{1}{3}\right)$ |

   A face is visible if its plane separates the eye from the cube. This is true of the front face (plane ~y=4~), the top face (plane ~z=-1~, the eye is above) and the left-hand face (plane ~x=1~, the eye is to the left). The other three faces are hidden. **The hidden vertex is $B_1$**, which belongs to these three faces: the three edges from it are dashed.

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

   The extended lines in orange are used in question 4).

3. The point with parameter ~t~ of the line has coordinates $(x+ta\,;y+tb\,;z+tc)$. For ~t>0~, we divide the numerator and the denominator by ~t~:

   $$\begin{align*} \dfrac{2(x+ta)}{y+tb} &= \dfrac{2\left(\frac{x}{t}+a\right)}{\frac{y}{t}+b} \\ \dfrac{2(z+tc)}{y+tb} &= \dfrac{2\left(\frac{z}{t}+c\right)}{\frac{y}{t}+b} \end{align*}$$

   As ~t~ tends to $+\infty$, the quotients by ~t~ tend to ~0~. **The image tends to $\left(\dfrac{2a}{b}\,;\dfrac{2c}{b}\right)$, which depends only on $\vec{w}$.** So all the lines parallel to $\vec{w}$ have the same vanishing point.

   **Horizontal lines.** We have ~c=0~: the vanishing point is $\left(\dfrac{2a}{b}\,;0\right)$. **It is on the line with equation ~Z=0~**, at eye level: this is the horizon line.

   **If ~b=0~**, the line is parallel to the window and the image of the point with parameter ~t~ is:

   $$\left(\dfrac{2x}{y}+t\times\dfrac{2a}{y}\,;\dfrac{2z}{y}+t\times\dfrac{2c}{y}\right)$$

   This point moves along a line with direction vector $\begin{pmatrix}a\\c\end{pmatrix}$. **There is no vanishing point: lines that are parallel to each other and parallel to the window have parallel images.**

4. The edges perpendicular to the window have direction vector $\begin{pmatrix}0\\1\\0\end{pmatrix}$: **$F(0\,;0)$**. It is the point $(0\,;2\,;0)$ in space, the orthogonal projection of the eye onto the window.

   The diagonals have direction vectors $\overrightarrow{DC_1}\begin{pmatrix}2\\2\\0\end{pmatrix}$ and $\overrightarrow{CD_1}\begin{pmatrix}-2\\2\\0\end{pmatrix}$: **$V_1(2\,;0)$ and $V_2(-2\,;0)$**.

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

   We notice that $FV_1=FV_2=2$: this is exactly the distance from the eye to the window.

   In front of the picture, we find ~F~ by extending the edges perpendicular to the picture. We find $V_1$ by extending the diagonal of a horizontal square with one side parallel to the picture, for example a floor tile. **You should place your eye straight in front of ~F~, at a distance from the picture equal to $FV_1$.** This is why $V_1$ and $V_2$ are called distance points.

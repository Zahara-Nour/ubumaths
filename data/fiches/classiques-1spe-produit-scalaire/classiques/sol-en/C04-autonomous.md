We always start from the point ~O~: since ~OA=OB=OC=R~, the scalar products simplify.

1. **The point ~G~.** Let $G(x\,;y)$. The equality $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\vec{0}$ gives ~3-3x=0~ for the ~x~-coordinates and ~6-3y=0~ for the ~y~-coordinates. So **$G(1\,;2)$**.

   **The point ~H~.** The line $(BC)$ is the ~x~-axis, so the altitude from $A(0\,;6)$ is the ~y~-axis: $H(0\,;t)$. Then $\overrightarrow{BH}\begin{pmatrix}3\\t\end{pmatrix}$ and $\overrightarrow{AC}\begin{pmatrix}6\\-6\end{pmatrix}$ are perpendicular: ~18-6t=0~, so ~t=3~ and **$H(0\,;3)$**.

   **The point ~O~.** It is on the perpendicular bisector of $[BC]$, so its ~x~-coordinate is $\dfrac{-3+6}{2}=\dfrac{3}{2}$. Let ~z~ be its ~y~-coordinate. The equality ~OA^2=OB^2~ becomes:

   $$\begin{align*} \dfrac{9}{4}+(6-z)^2 &= \dfrac{81}{4}+z^2 \\ 36-12z &= 18 \end{align*}$$

   So $z=\dfrac{3}{2}$ and **$O\left(\dfrac{3}{2}\,;\dfrac{3}{2}\right)$**.

   Finally $\overrightarrow{OG}\begin{pmatrix}-1/2\\1/2\end{pmatrix}$ and $\overrightarrow{OH}\begin{pmatrix}-3/2\\3/2\end{pmatrix}$, so **$\overrightarrow{OH}=3\overrightarrow{OG}$**.

   ```figure
   fenetre: -4.2 ; 7.2 ; -4 ; 7.2
   taille: grande
   description: The triangle ABC, its circumscribed circle with centre O and its three altitudes, which meet at H. A line passes through O, G and H.
   ---
   A = point(0, 6, etiquette="haut-gauche")
   B = point(-3, 0, etiquette="gauche")
   C = point(6, 0, etiquette="droite")
   O = point(1.5, 1.5, etiquette="bas-gauche")
   G = point(1, 2, etiquette="bas-gauche")
   H = point(0, 3, etiquette="aucune")
   texte(0.75, 3.12, "H")
   cercle(O, passant=A, couleur="gris")
   polygone(A, B, C, couleur="bleu", epaisseur=2)
   segment(A, point(0, 0, visible=faux), couleur="gris", trait="tirets")
   segment(B, point(1.5, 4.5, visible=faux), couleur="gris", trait="tirets")
   segment(C, point(-1.2, 3.6, visible=faux), couleur="gris", trait="tirets")
   droite(O, H, couleur="orange", epaisseur=2)
   ```

2. By the triangle law, $\overrightarrow{AH}=\overrightarrow{OH}-\overrightarrow{OA}=\overrightarrow{OB}+\overrightarrow{OC}$ and $\overrightarrow{BC}=\overrightarrow{OC}-\overrightarrow{OB}$. So:

   $$\begin{align*} \overrightarrow{AH}\cdot\overrightarrow{BC} &= \left(\overrightarrow{OC}+\overrightarrow{OB}\right)\cdot\left(\overrightarrow{OC}-\overrightarrow{OB}\right) \\ &= OC^2-OB^2 \\ &= R^2-R^2=0 \end{align*}$$

   If $H\neq A$, the line $(AH)$ is perpendicular to $(BC)$: it is the altitude from ~A~. If ~H=A~, the point ~H~ is also on this altitude. The points ~A~, ~B~ and ~C~ play the same role in the definition of ~H~, so ~H~ is also on the altitudes from ~B~ and ~C~. **The three altitudes meet at ~H~, which is therefore the orthocentre.**

3. We write $\overrightarrow{OA}=\overrightarrow{OG}+\overrightarrow{GA}$, and similarly for ~B~ and ~C~. Adding gives:

   $$\begin{align*} \overrightarrow{OH} &= 3\overrightarrow{OG}+\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC} \\ &= 3\overrightarrow{OG} \end{align*}$$

   The vectors $\overrightarrow{OH}$ and $\overrightarrow{OG}$ are collinear: **the points ~O~, ~G~ and ~H~ are collinear**.

   If the three points are the same, then $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}=\vec{0}$, so $\overrightarrow{OA}+\overrightarrow{OB}=-\overrightarrow{OC}$. The square of the magnitude of each side gives $2R^2+2\,\overrightarrow{OA}\cdot\overrightarrow{OB}=R^2$, that is $\overrightarrow{OA}\cdot\overrightarrow{OB}=-\dfrac{R^2}{2}$. Then:

   $$\begin{align*} AB^2 &= OB^2+OA^2-2\,\overrightarrow{OA}\cdot\overrightarrow{OB} \\ &= 2R^2+R^2 \\ &= 3R^2 \end{align*}$$

   The same calculation gives ~BC^2=CA^2=3R^2~: the triangle is equilateral. Conversely, in an equilateral triangle, the perpendicular bisectors are also the medians, so ~O=G~, and $\overrightarrow{OH}=3\overrightarrow{OG}=\vec{0}$ gives ~H=O~. **The three points are the same for equilateral triangles, and only for them.**

4. Since $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}$, we have $c^2=2R^2-2\,\overrightarrow{OA}\cdot\overrightarrow{OB}$, so $2\,\overrightarrow{OA}\cdot\overrightarrow{OB}=2R^2-c^2$. In the same way, $2\,\overrightarrow{OB}\cdot\overrightarrow{OC}=2R^2-a^2$ and $2\,\overrightarrow{OC}\cdot\overrightarrow{OA}=2R^2-b^2$. We expand the square of the magnitude of $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}$:

   $$\begin{align*} OH^2 &= OA^2+OB^2+OC^2 \\ &\ \ \ +2\,\overrightarrow{OA}\cdot\overrightarrow{OB}+2\,\overrightarrow{OB}\cdot\overrightarrow{OC} \\ &\ \ \ +2\,\overrightarrow{OC}\cdot\overrightarrow{OA} \\ &= 3R^2+6R^2-c^2-a^2-b^2 \end{align*}$$

   So **~OH^2=9R^2-(a^2+b^2+c^2)~**.

   In the example, ~a^2=81~, ~b^2=72~, ~c^2=45~ and $R^2=OA^2=\dfrac{9}{4}+\dfrac{81}{4}=\dfrac{45}{2}$:

   $$9R^2-(a^2+b^2+c^2)=202.5-198=4.5$$

   On the other hand, $OH^2=\left(-\dfrac{3}{2}\right)^2+\left(\dfrac{3}{2}\right)^2=\dfrac{9}{2}=4.5$. **The formula holds.**

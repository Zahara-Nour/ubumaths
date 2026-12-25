We always start from the point ~O~: since ~OA=OB=OC=R~, the scalar products simplify.

1.
   a. Let $G(x\,;y)$. The equality $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\vec{0}$ gives, for the ~x~-coordinates, ~(0-x)+(-3-x)+(6-x)=0~, so ~3x=3~; for the ~y~-coordinates, ~(6-y)+(0-y)+(0-y)=0~, so ~3y=6~. Hence **$G(1\,;2)$**.
   b. We have $\overrightarrow{BH}\begin{pmatrix}3\\3\end{pmatrix}$, $\overrightarrow{AC}\begin{pmatrix}6\\-6\end{pmatrix}$, $\overrightarrow{CH}\begin{pmatrix}-6\\3\end{pmatrix}$ and $\overrightarrow{AB}\begin{pmatrix}-3\\-6\end{pmatrix}$. So:

      $$\begin{align*} \overrightarrow{BH}\cdot\overrightarrow{AC} &= 3\times6+3\times(-6)=0 \\ \overrightarrow{CH}\cdot\overrightarrow{AB} &= (-6)\times(-3)+3\times(-6)=0 \end{align*}$$

      The lines $(BH)$ and $(AC)$ are perpendicular, and so are $(CH)$ and $(AB)$: ~H~ is on the altitude from ~B~ and on the altitude from ~C~. **~H~ is the orthocentre of the triangle.**

   c. We calculate the squares of the distances:

      $$\begin{align*} OA^2 &= \left(-\dfrac{3}{2}\right)^2+\left(\dfrac{9}{2}\right)^2=\dfrac{45}{2} \\ OB^2 &= \left(-\dfrac{9}{2}\right)^2+\left(-\dfrac{3}{2}\right)^2=\dfrac{45}{2} \\ OC^2 &= \left(\dfrac{9}{2}\right)^2+\left(-\dfrac{3}{2}\right)^2=\dfrac{45}{2} \end{align*}$$

      So ~OA=OB=OC~: **~O~ is the circumcentre of the triangle.**

   d. $\overrightarrow{OG}\begin{pmatrix}-1/2\\1/2\end{pmatrix}$ and $\overrightarrow{OH}\begin{pmatrix}-3/2\\3/2\end{pmatrix}$, so **$\overrightarrow{OH}=3\overrightarrow{OG}$**. The three points are on one line, shown in orange in the figure.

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

2.
   a. By the triangle law, $\overrightarrow{AH}=\overrightarrow{OH}-\overrightarrow{OA}$, so **$\overrightarrow{AH}=\overrightarrow{OB}+\overrightarrow{OC}$**.
   b. $\overrightarrow{BC}=\overrightarrow{OC}-\overrightarrow{OB}$. We expand:

      $$\begin{align*} \overrightarrow{AH}\cdot\overrightarrow{BC} &= \left(\overrightarrow{OC}+\overrightarrow{OB}\right)\cdot\left(\overrightarrow{OC}-\overrightarrow{OB}\right) \\ &= OC^2-OB^2 \\ &= R^2-R^2=0 \end{align*}$$

   c. If $H\neq A$, the line $(AH)$ passes through ~A~ and is perpendicular to $(BC)$: it is the altitude from ~A~. If ~H=A~, the point ~H~ is also on this altitude, since the altitude passes through ~A~. In all cases, **~H~ is on the altitude from ~A~**.
   d. The points ~A~, ~B~ and ~C~ play the same role in the definition of ~H~. The same calculation gives $\overrightarrow{BH}\cdot\overrightarrow{CA}=0$ and $\overrightarrow{CH}\cdot\overrightarrow{AB}=0$: ~H~ is also on the altitudes from ~B~ and ~C~. **The three altitudes meet at ~H~, which is therefore the orthocentre.**

3.
   a. We write $\overrightarrow{OA}=\overrightarrow{OG}+\overrightarrow{GA}$, and similarly for ~B~ and ~C~. Adding gives:

      $$\begin{align*} &\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC} \\ &= 3\overrightarrow{OG}+\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC} \\ &= 3\overrightarrow{OG} \end{align*}$$

   b. So $\overrightarrow{OH}=3\overrightarrow{OG}$: the vectors $\overrightarrow{OH}$ and $\overrightarrow{OG}$ are collinear and **the points ~O~, ~G~ and ~H~ are collinear**. Also $\overrightarrow{OG}=\dfrac{1}{3}\overrightarrow{OH}$: **~G~ is one third of the way along the segment $[OH]$ from ~O~**.

4.
   a. Since $A'$ is the midpoint of $[BC]$, $\overrightarrow{OB}+\overrightarrow{OC}=2\overrightarrow{OA'}$. By question 2) a), **$\overrightarrow{AH}=2\overrightarrow{OA'}$**. If the triangle has a right angle at ~A~, the hypotenuse $[BC]$ is a diameter of its circumscribed circle, so $O=A'$. Then $\overrightarrow{AH}=\vec{0}$, so ~H=A~: **~O~ is the midpoint of the hypotenuse and ~H~ is the vertex of the right angle**.
   b. If ~O=G~, then $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}=\vec{0}$, so $\overrightarrow{OA}+\overrightarrow{OB}=-\overrightarrow{OC}$. We calculate the square of the magnitude of each side:

      $$\begin{align*} OA^2+2\,\overrightarrow{OA}\cdot\overrightarrow{OB}+OB^2 &= OC^2 \\ 2R^2+2\,\overrightarrow{OA}\cdot\overrightarrow{OB} &= R^2 \end{align*}$$

      So **$\overrightarrow{OA}\cdot\overrightarrow{OB}=-\dfrac{R^2}{2}$**.

   c. Since $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}$:

      $$\begin{align*} AB^2 &= OB^2+OA^2-2\,\overrightarrow{OA}\cdot\overrightarrow{OB} \\ &= 2R^2+R^2 \\ &= 3R^2 \end{align*}$$

      The same calculation gives ~BC^2=3R^2~ and ~CA^2=3R^2~. The three sides are equal: **the triangle is equilateral**.

   d. If the triangle is equilateral, each perpendicular bisector is also a median. The perpendicular bisectors meet at ~O~ and the medians at ~G~, so ~O=G~. Then $\overrightarrow{OH}=3\overrightarrow{OG}=\vec{0}$: **the three points are the same**, and there is no Euler line.

5.
   a. $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}$, so $c^2=R^2+R^2-2\,\overrightarrow{OA}\cdot\overrightarrow{OB}$. This gives **$\overrightarrow{OA}\cdot\overrightarrow{OB}=R^2-\dfrac{c^2}{2}$**.
   b. In the same way, $\overrightarrow{OB}\cdot\overrightarrow{OC}=R^2-\dfrac{a^2}{2}$ and $\overrightarrow{OC}\cdot\overrightarrow{OA}=R^2-\dfrac{b^2}{2}$. We expand the square of the magnitude of $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}$:

      $$\begin{align*} OH^2 &= OA^2+OB^2+OC^2 \\ &\ \ \ +2\,\overrightarrow{OA}\cdot\overrightarrow{OB}+2\,\overrightarrow{OB}\cdot\overrightarrow{OC} \\ &\ \ \ +2\,\overrightarrow{OC}\cdot\overrightarrow{OA} \\ &= 3R^2+6R^2-c^2-a^2-b^2 \end{align*}$$

      So **~OH^2=9R^2-(a^2+b^2+c^2)~**.

   c. ~a^2=9^2=81~, ~b^2=6^2+6^2=72~ and ~c^2=3^2+6^2=45~. Their sum is ~198~. Also $R^2=\dfrac{45}{2}$, so:

      $$9R^2-(a^2+b^2+c^2)=202.5-198=4.5$$

      On the other hand, $OH^2=\left(-\dfrac{3}{2}\right)^2+\left(\dfrac{3}{2}\right)^2=\dfrac{9}{2}=4.5$. **The formula holds.**

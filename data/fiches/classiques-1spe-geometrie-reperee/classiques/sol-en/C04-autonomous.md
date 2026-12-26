The orthogonal projection is obtained by following a normal vector to the line. The formula found then turns the questions about tangents and equal distances into equations.

1. The vector $\vec{n}\begin{pmatrix}3\\4\end{pmatrix}$ is normal to ~d~, and ~(AH)~ is perpendicular to ~d~. So there is a real number ~k~ such that $\overrightarrow{HA}=k\vec{n}$, that is, $H(5-3k\,;5-4k)$. The point ~H~ belongs to ~d~, so:

   $$\begin{align*} 3(5-3k)+4(5-4k)-10 &= 0 \\ 25-25k &= 0 \\ k &= 1 \end{align*}$$

   Thus **$H(2\,;1)$**, and $AH=\sqrt{(2-5)^2+(1-5)^2}=\sqrt{25}$, so **~AH=5~**.

   Let ~M~ be a point of ~d~ different from ~H~. The triangle ~AHM~ is right-angled at ~H~. By Pythagoras' theorem, ~AM^2=AH^2+HM^2~. Since ~HM^2>0~, we have ~AM^2>AH^2~, so ~AM>AH~: **~H~ is the point of ~d~ closest to ~A~**.

2. The point ~H~ belongs to ~d~, so:

   $$\begin{align*} a(x_0-ka)+b(y_0-kb)+c &= 0 \\ ax_0+by_0+c &= k(a^2+b^2) \end{align*}$$

   Since ~a~ and ~b~ are not both zero, ~a^2+b^2>0~ and $k=\dfrac{ax_0+by_0+c}{a^2+b^2}$.

   The vector $\overrightarrow{HA}$ has coordinates ~ka~ and ~kb~, so:

   $$\begin{align*} AH^2 &= k^2(a^2+b^2) \\ &= \dfrac{(ax_0+by_0+c)^2}{a^2+b^2} \end{align*}$$

   We take the square root. That of the numerator is $|ax_0+by_0+c|$, so:

   $$AH=\dfrac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}$$

   Check on the example: $\dfrac{|15+20-10|}{\sqrt{9+16}}=\dfrac{25}{5}=5$.

3. Consider a circle with centre $\Omega$ and radius ~R~, a line ~d~, the distance ~h~ from $\Omega$ to ~d~ and the orthogonal projection ~H~ of $\Omega$ on ~d~. For every point ~M~ of ~d~, $\Omega M^2=h^2+HM^2$, by Pythagoras' theorem or, if two of the points coincide, immediately. So ~M~ is on the circle if and only if ~HM^2=R^2-h^2~.

   If ~h>R~, then ~R^2-h^2<0~: there is no common point. If ~h<R~, then $HM=\sqrt{R^2-h^2}$, which is strictly positive: there are two common points, one on each side of ~H~. If ~h=R~, then ~HM=0~: the only common point is ~H~.

   **The line touches the circle at a single point, that is, it is a tangent to it, if and only if ~h=R~.**

   We now look for the tangents through $P(0\,;5)$. The line with equation ~x=0~ passes through the centre ~O~: it is not a tangent. Any other line through ~P~ has an equation of the form ~y=mx+5~, that is, ~mx-y+5=0~. Its distance from ~O~ is $\dfrac{5}{\sqrt{m^2+1}}$. It is a tangent if and only if this distance is ~3~. The numbers are positive, so we can square them:

   $$\begin{align*} \dfrac{25}{m^2+1} &= 9 \\ m^2+1 &= \dfrac{25}{9} \\ m^2 &= \dfrac{16}{9} \end{align*}$$

   So $m=\dfrac{4}{3}$ or $m=-\dfrac{4}{3}$. The two tangents have equations **$y=\dfrac{4}{3}x+5$ and $y=-\dfrac{4}{3}x+5$**.

   ```figure
   fenetre: -6 ; 6 ; -3.6 ; 5.8
   axes: oui
   graduations: non
   taille: moyenne
   description: The circle with centre O and radius 3 and the two tangents from the point P(0 ; 5).
   ---
   O = point(0, 0, etiquette="bas-gauche")
   cercle(O, 3, couleur="bleu", epaisseur=2)
   P = point(0, 5, etiquette="droite")
   droite(P, point(3, 1, visible=faux), couleur="orange", epaisseur=2)
   droite(P, point(-3, 1, visible=faux), couleur="orange", epaisseur=2)
   segment(O, point(2.4, 1.8, etiquette="aucune"), couleur="noir", trait="tirets")
   segment(O, point(-2.4, 1.8, etiquette="aucune"), couleur="noir", trait="tirets")
   ```

4. The distance from $M(x\,;y)$ to the line is $\dfrac{|3x+4y-10|}{5}$, and its distance from the ~x~-axis is $|y|$. These distances are equal if and only if $|3x+4y-10|=|5y|$, that is, ~3x+4y-10=5y~ or ~3x+4y-10=-5y~. The required set is made of the two lines with equations **~3x-y-10=0~ and ~3x+9y-10=0~**.

   They have normal vectors $\begin{pmatrix}3\\-1\end{pmatrix}$ and $\begin{pmatrix}3\\9\end{pmatrix}$. Their scalar product is $3\times3+(-1)\times9=0$: **these two lines are perpendicular**.

   They meet at the point $I\left(\dfrac{10}{3}\,;0\right)$, where the line ~d~ crosses the ~x~-axis. They are the **bisectors** of the angles formed by ~d~ and this axis, in orange on the figure.

   ```figure
   fenetre: -3 ; 9 ; -4 ; 5
   axes: oui
   graduations: non
   taille: moyenne
   description: The line d, the x-axis and the two perpendicular lines made of the points equidistant from d and the axis. The four lines pass through I.
   ---
   I = point(10/3, 0, etiquette="aucune")
   droite(I, point(-2, 4, visible=faux), couleur="bleu", epaisseur=2)
   droite(I, point(13/3, 3, visible=faux), couleur="orange", epaisseur=2)
   droite(I, point(-5/3, 5/3, visible=faux), couleur="orange", epaisseur=2)
   texte(4.1, 0.55, "I")
   texte(-1.4, 4.2, "d")
   ```

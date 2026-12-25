The orthogonal projection is obtained by following a normal vector to the line. The formula found then turns the questions about tangents and equal distances into equations.

1.
   a. A line with equation ~ax+by+c=0~ has normal vector $\begin{pmatrix}a\\b\end{pmatrix}$. Here, **$\vec{n}\begin{pmatrix}3\\4\end{pmatrix}$** is suitable. The line ~(AH)~ is perpendicular to ~d~, so the vector $\overrightarrow{HA}$ is collinear with $\vec{n}$: there is a real number ~k~ such that $\overrightarrow{HA}=k\vec{n}$. So $5-x_H=3k$ and $5-y_H=4k$, that is, $H(5-3k\,;5-4k)$.
   b. The coordinates of ~H~ satisfy the equation of ~d~:

      $$\begin{align*} 3(5-3k)+4(5-4k)-10 &= 0 \\ 25-25k &= 0 \\ k &= 1 \end{align*}$$

      So **~k=1~ and $H(2\,;1)$**.

   c. $AH=\sqrt{(2-5)^2+(1-5)^2}=\sqrt{25}$, so **~AH=5~**.

2.
   a. If ~M~ is different from ~H~, the line ~(AH)~ is perpendicular to ~d~, so the triangle ~AHM~ is right-angled at ~H~. By Pythagoras' theorem, ~AM^2=AH^2+HM^2~. If ~M~ is the point ~H~, then ~HM=0~ and the equality is still true.
   b. A square is positive or zero, so $AM^2\geqslant AH^2$, with equality only if ~HM=0~. Lengths are positive, so $AM\geqslant AH$, with equality only if ~M~ is the point ~H~: **~H~ is the point of ~d~ closest to ~A~**.

3.
   a. The point ~H~ belongs to ~d~, so:

      $$\begin{align*} a(x_0-ka)+b(y_0-kb)+c &= 0 \\ ax_0+by_0+c &= k(a^2+b^2) \end{align*}$$

      Since ~a~ and ~b~ are not both zero, ~a^2+b^2>0~. We can divide: **$k=\dfrac{ax_0+by_0+c}{a^2+b^2}$**.

   b. The vector $\overrightarrow{HA}$ has coordinates ~ka~ and ~kb~, so ~AH^2=k^2 a^2+k^2 b^2=k^2 (a^2+b^2)~. We replace ~k~:

      $$\begin{align*} AH^2 &= \dfrac{(ax_0+by_0+c)^2}{(a^2+b^2)^2}\times(a^2+b^2) \\ &= \dfrac{(ax_0+by_0+c)^2}{a^2+b^2} \end{align*}$$

      We take the square root. That of the numerator is $|ax_0+by_0+c|$, so:

      $$AH=\dfrac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}$$

   c. With $A(5\,;5)$ and ~3x+4y-10=0~:

      $$AH=\dfrac{|15+20-10|}{\sqrt{3^2+4^2}}=\dfrac{25}{5}=5$$

      **We find ~AH=5~ again.**

4.
   a. According to question 2) a), applied to the point $\Omega$, we have $\Omega M^2=h^2+HM^2$ (if $\Omega$ is on ~d~, it is the point ~H~, and the equality is immediate because ~h=0~). The point ~M~ is on $\mathcal{C}$ if and only if $\Omega M^2=R^2$, that is, ~h^2+HM^2=R^2~, or **~HM^2=R^2-h^2~**.
   b. The numbers ~h~ and ~R~ are positive or zero: ~R^2-h^2~ has the same sign as ~R-h~.

      If ~h>R~, then ~R^2-h^2<0~. A square is never strictly negative: **no common point**.

      If ~h=R~, then ~HM^2=0~: ~M~ is the point ~H~. There is **only one common point**.

      If ~h<R~, then $HM=\sqrt{R^2-h^2}$, which is strictly positive. There are two points of ~d~ at this distance from ~H~, one on each side: **two common points**.

      The line is a tangent to the circle when it touches it at a single point: **~d~ is a tangent to $\mathcal{C}$ if and only if ~h=R~**.

5.
   a. The line with equation ~x=0~ passes through the centre ~O~: its distance from ~O~ is ~0~, not ~3~. **It is not a tangent to the circle.**
   b. The equation ~y=mx+5~ can be written ~mx-y+5=0~. The distance from $O(0\,;0)$ to this line is:

      $$\dfrac{|m\times0-0+5|}{\sqrt{m^2+(-1)^2}}=\dfrac{5}{\sqrt{m^2+1}}$$

   c. A line through ~P~ is either the line with equation ~x=0~, which is not suitable, or a line with equation ~y=mx+5~. The latter is a tangent to the circle if and only if $\dfrac{5}{\sqrt{m^2+1}}=3$. Both sides are positive, so squaring them gives equivalent equations:

      $$\begin{align*} \dfrac{25}{m^2+1} &= 9 \\ m^2+1 &= \dfrac{25}{9} \\ m^2 &= \dfrac{16}{9} \end{align*}$$

      So $m=\dfrac{4}{3}$ or $m=-\dfrac{4}{3}$. There are two tangents, with equations **$y=\dfrac{4}{3}x+5$ and $y=-\dfrac{4}{3}x+5$**.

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

6.
   a. The distance from ~M~ to ~d~ is $\dfrac{|3x+4y-10|}{5}$. The ~x~-axis has equation ~y=0~: the distance from ~M~ to this axis is $|y|$. The point ~M~ is suitable if and only if these distances are equal, that is, multiplying by ~5~, **$|3x+4y-10|=5|y|$**.
   b. We have $5|y|=|5y|$. So the equality is equivalent to ~3x+4y-10=5y~ or ~3x+4y-10=-5y~. The required set is made of the two lines with equations **~3x-y-10=0~ and ~3x+9y-10=0~**.
   c. These lines have normal vectors $\begin{pmatrix}3\\-1\end{pmatrix}$ and $\begin{pmatrix}3\\9\end{pmatrix}$. Their scalar product is $3\times3+(-1)\times9=0$: **the two lines are perpendicular**.

      At the point of intersection, ~3x-10=y~ and ~3x-10=-9y~, so ~y=-9y~. We obtain ~y=0~, then $x=\dfrac{10}{3}$: **$I\left(\dfrac{10}{3}\,;0\right)$**. This point is on the ~x~-axis, and $3\times\dfrac{10}{3}+4\times0-10=0$: it is also on ~d~.

      These two lines, in orange on the figure, are the **bisectors** of the angles formed by ~d~ and the ~x~-axis.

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

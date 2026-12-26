In the 18th century, Leonhard Euler discovered that three special points of a triangle always lie on one line: the circumcentre ~O~, which is the centre of the circumscribed circle, the centroid ~G~ and the orthocentre ~H~, where the altitudes meet.

Source: L. Euler, "Solutio facilis problematum quorundam geometricorum difficillimorum", 1767.

**Reminder**: the centroid ~G~ of a triangle ~ABC~, where its medians meet, satisfies $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\vec{0}$.

1. An example. In a coordinate system with perpendicular axes and equal units, let $A(0\,;6)$, $B(-3\,;0)$ and $C(6\,;0)$.

   ```figure
   fenetre: -4.5 ; 7.5 ; -1.5 ; 7
   axes: non
   grille: oui
   taille: moyenne
   description: In a coordinate system, the triangle with vertices A(0 ; 6), B(-3 ; 0) and C(6 ; 0).
   ---
   droite(point(0, 0, visible=faux), point(1, 0, visible=faux), couleur="noir", epaisseur=1)
   droite(point(0, 0, visible=faux), point(0, 1, visible=faux), couleur="noir", epaisseur=1)
   texte(1, -0.45, "1")
   texte(-0.35, 1, "1")
   A = point(0, 6, etiquette="haut-droite")
   B = point(-3, 0, etiquette="haut-gauche")
   C = point(6, 0, etiquette="haut-droite")
   polygone(A, B, C, couleur="bleu", epaisseur=2)
   ```

   a. Use the reminder to calculate the coordinates of ~G~.
   b. Let $H(0\,;3)$. Show that $\overrightarrow{BH}\cdot\overrightarrow{AC}=0$ and $\overrightarrow{CH}\cdot\overrightarrow{AB}=0$. What can you deduce?
   c. Let $O\left(\dfrac{3}{2}\,;\dfrac{3}{2}\right)$. Calculate ~OA^2~, ~OB^2~ and ~OC^2~. What can you deduce?
   d. Show that $\overrightarrow{OH}=3\overrightarrow{OG}$.
2. The general case. Let ~ABC~ be any triangle, ~O~ its circumcentre and ~R~ the radius of its circumscribed circle. Define the point ~H~ by $\overrightarrow{OH}=\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}$.
   a. Show that $\overrightarrow{AH}=\overrightarrow{OB}+\overrightarrow{OC}$.
   b. Express $\overrightarrow{BC}$ in terms of $\overrightarrow{OB}$ and $\overrightarrow{OC}$, then show that $\overrightarrow{AH}\cdot\overrightarrow{BC}=0$.
   c. Deduce that ~H~ is on the altitude from ~A~.
   d. Show that the three altitudes of the triangle meet at ~H~.
3. The Euler line.
   a. Use the reminder to show that $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}=3\overrightarrow{OG}$.
   b. Deduce that ~O~, ~G~ and ~H~ are collinear. Where is ~G~ on the segment $[OH]$?
4. Special triangles. Let $A'$ be the midpoint of $[BC]$.
   a. Show that $\overrightarrow{AH}=2\overrightarrow{OA'}$. Where are the points ~O~ and ~H~ if the triangle has a right angle at ~A~?
   b. Suppose that ~O=G~. Show that $\overrightarrow{OA}+\overrightarrow{OB}=-\overrightarrow{OC}$, then that $\overrightarrow{OA}\cdot\overrightarrow{OB}=-\dfrac{R^2}{2}$.
   c. Deduce that ~AB^2=3R^2~, then that the triangle is equilateral.
   d. Conversely, what can you say about ~O~, ~G~ and ~H~ if the triangle is equilateral?
5. The distance ~OH~. Let ~a=BC~, ~b=CA~ and ~c=AB~.
   a. Show that $\overrightarrow{OA}\cdot\overrightarrow{OB}=R^2-\dfrac{c^2}{2}$.
   b. Deduce Euler's formula: ~OH^2=9R^2-(a^2+b^2+c^2)~.
   c. Check this formula with the triangle in question 1).

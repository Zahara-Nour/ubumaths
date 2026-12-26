In the 18th century, Leonhard Euler discovered that three special points of a triangle always lie on one line: the circumcentre ~O~, which is the centre of the circumscribed circle, the centroid ~G~ and the orthocentre ~H~, where the altitudes meet.

Source: L. Euler, "Solutio facilis problematum quorundam geometricorum difficillimorum", 1767.

**Reminder**: the centroid ~G~ of a triangle ~ABC~, where its medians meet, satisfies $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\vec{0}$.

1. In a coordinate system with perpendicular axes and equal units, let $A(0\,;6)$, $B(-3\,;0)$ and $C(6\,;0)$. Find the coordinates of ~G~, ~H~ and ~O~, then show that $\overrightarrow{OH}=3\overrightarrow{OG}$.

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

2. Now let ~ABC~ be any triangle and let ~O~ be its circumcentre; its circumscribed circle has radius ~R~. Define the point ~H~ by $\overrightarrow{OH}=\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}$. Express $\overrightarrow{AH}$ and $\overrightarrow{BC}$ in terms of $\overrightarrow{OB}$ and $\overrightarrow{OC}$, then prove that the three altitudes of the triangle meet at ~H~.
3. Prove that ~O~, ~G~ and ~H~ are collinear. For which triangles are these three points the same?
4. Let ~a=BC~, ~b=CA~ and ~c=AB~. Prove Euler's formula, ~OH^2=9R^2-(a^2+b^2+c^2)~, then check it with the triangle in question 1).
